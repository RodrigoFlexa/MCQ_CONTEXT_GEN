"""Medidas de redação do artigo (Figura 4 e Tabela 3) sobre o banco final v3, com a mesma régua das configurações
da ablação, para a linha "Final PetroQuest mean".

  surpresa            bits por token da pergunta no Tucano-160m (TucanoBR/Tucano-160m), sem BOS (o primeiro token
                      não é pontuado), média por pergunta
  palavras raras      % das palavras de conteúdo (spaCy pt_core_news_lg: NOUN, VERB, ADJ, ADV, sem stopword e sem nome
                      próprio) conhecidas do wordfreq (pt, Zipf > 0) que têm Zipf < 3
Conferência da régua com os valores do artigo (Figura 4, mesmas questões da ablação): Self-BLEU e sobreposição batem
(diferença <= 0,2); palavras raras 15,4 / 12,1 / 10,0 contra 15,5 / 12,1 / 9,6 (naive, regras, completo); surpresa
6,08 / 7,17 contra 6,02 / 7,18 em amostras de 25 por tema.
  sobreposição        % dos lemas de conteúdo da resposta que já estão na pergunta
  Self-BLEU           BLEU-4 de cada pergunta contra as outras do mesmo tema (ablacao.self_bleu), rarefeito ao
                      tamanho por tema da ablação (média de 10 sorteios), para comparar com a Tabela 3
  Vendi               soma, por tema, do Vendi Score de e5 (multilingual-e5-base, "query: pergunta resposta",
                      centrado pela média do conjunto)
IC 95% por reamostragem dos 40 temas (2.000 réplicas). As configurações da ablação são medidas com o mesmo código, como
conferência da régua.

Dependências locais (fora do requirements do servidor): torch, transformers, sentence-transformers, wordfreq, spacy com
pt_core_news_lg, nltk.

python -m pipeline.qa_research.experimento_ab.texto_journal [--sem-surpresa] [--amostra-ablacao 25]
"""
from __future__ import annotations

import argparse
import json
import math
import random
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

from pipeline.inventario.textutil import atomic_json

from . import comum as C
from .ablacao import self_bleu, vendi

BANCO = C.QA / "relatorios" / "petroquest_banco_v3"
ABLACAO = C.QA / "relatorios" / "ablacao_geracao_v3"
CONFIGS = ["naive", "regras", "documentos", "externos", "retro_sem_memoria"]
CONTEUDO = {"NOUN", "VERB", "ADJ", "ADV", "PROPN"}     # sobreposição; as palavras raras deixam PROPN de fora
SEMENTE = 7


def _nlp():
    import spacy
    return spacy.load("pt_core_news_lg", disable=["ner"])


def _conteudo(doc) -> list:
    return [t for t in doc if t.pos_ in CONTEUDO and t.is_alpha and not t.is_stop and len(t.text) > 1]


def _conteudo_raras(doc) -> list:
    from wordfreq import zipf_frequency
    return [t for t in _conteudo(doc) if t.pos_ != "PROPN" and zipf_frequency(t.text.lower(), "pt") > 0]


def lexicais(qs: list[dict], nlp) -> None:
    from wordfreq import zipf_frequency
    perg = list(nlp.pipe([q["pergunta"] for q in qs], batch_size=256))
    resp = list(nlp.pipe([q["resposta"] or "" for q in qs], batch_size=256))
    for q, dp, dr in zip(qs, perg, resp):
        cr = _conteudo_raras(dp)
        q["_raras"] = (100 * sum(zipf_frequency(t.text.lower(), "pt") < 3 for t in cr) / len(cr)) if cr else None
        lp = {t.lemma_.lower() for t in _conteudo(dp)}
        lr = {t.lemma_.lower() for t in _conteudo(dr)}
        q["_sobreposicao"] = (100 * len(lr & lp) / len(lr)) if lr else None


def surpresa(qs: list[dict], lote: int = 32) -> None:
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    tok = AutoTokenizer.from_pretrained("TucanoBR/Tucano-160m")
    lm = AutoModelForCausalLM.from_pretrained("TucanoBR/Tucano-160m").eval()
    torch.set_num_threads(max(1, torch.get_num_threads()))
    for i in range(0, len(qs), lote):
        bloco = qs[i:i + lote]
        ids = [tok(q["pergunta"], add_special_tokens=False)["input_ids"] for q in bloco]
        n = max(map(len, ids))
        x = torch.full((len(ids), n), tok.pad_token_id if tok.pad_token_id is not None else 0)
        m = torch.zeros((len(ids), n), dtype=torch.long)
        for k, s in enumerate(ids):
            x[k, :len(s)] = torch.tensor(s)
            m[k, :len(s)] = 1
        with torch.no_grad():
            lp = torch.log_softmax(lm(input_ids=x, attention_mask=m).logits[:, :-1].float(), -1)
        alvo = x[:, 1:]
        nll = -lp.gather(-1, alvo.unsqueeze(-1)).squeeze(-1) * m[:, 1:]
        for k, q in enumerate(bloco):
            q["_surpresa"] = float(nll[k].sum() / m[k, 1:].sum() / math.log(2))


def ic_temas(qs: list[dict], campo: str, reps: int = 2000) -> dict:
    por = defaultdict(list)
    for q in qs:
        if q.get(campo) is not None:
            por[q["item"]].append(q[campo])
    temas = sorted(por)
    tudo = [v for t in temas for v in por[t]]
    rng = np.random.default_rng(SEMENTE)
    meds = []
    for _ in range(reps):
        amostra = rng.choice(len(temas), len(temas))
        vs = [v for i in amostra for v in por[temas[i]]]
        meds.append(np.mean(vs))
    return {"media": float(np.mean(tudo)), "ic95": [float(np.percentile(meds, 2.5)), float(np.percentile(meds, 97.5))],
            "n": len(tudo)}


def self_bleu_rarefeito(qs: list[dict], m: int, reps: int = 10) -> float:
    por = defaultdict(list)
    for q in qs:
        por[q["item"]].append(q["pergunta"])
    rng = random.Random(SEMENTE)
    vals = []
    for _ in range(reps):
        sb = [self_bleu(rng.sample(v, min(m, len(v)))) for v in por.values() if len(v) >= 2]
        vals.append(float(np.nanmean(sb)))
    return float(np.mean(vals))


def vendi_total(qs: list[dict]) -> float:
    from sentence_transformers import SentenceTransformer
    E = SentenceTransformer("intfloat/multilingual-e5-base", device="cpu").encode(
        [f"query: {q['pergunta']} {q['resposta']}" for q in qs], batch_size=64, normalize_embeddings=True,
        show_progress_bar=False)
    E = np.asarray(E, dtype=np.float64)
    E = E - E.mean(0)
    por = defaultdict(list)
    for q, e in zip(qs, E):
        por[q["item"]].append(e)
    tot = 0.0
    for vs in por.values():
        V = np.array(vs)
        tot += vendi(V / np.clip(np.linalg.norm(V, axis=1, keepdims=True), 1e-12, None))
    return tot


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sem-surpresa", action="store_true")
    ap.add_argument("--sem-vendi", action="store_true")
    ap.add_argument("--amostra-ablacao", type=int, default=25, help="perguntas por tema na surpresa da ablação")
    a = ap.parse_args(argv)
    nlp = _nlp()
    conjuntos = {c: C.linhas(ABLACAO / f"questoes_{c}.jsonl") for c in CONFIGS}
    conjuntos["banco_v3"] = C.linhas(BANCO / "banco.jsonl")
    m_abl = round(np.mean([len(v) for c in CONFIGS for v in [conjuntos[c]]]) / 40)
    out = {"m_self_bleu_por_tema": m_abl}
    for nome, qs in conjuntos.items():
        lexicais(qs, nlp)
        r = {"n": len(qs), "raras": ic_temas(qs, "_raras"), "sobreposicao": ic_temas(qs, "_sobreposicao")}
        if not a.sem_surpresa:
            if nome == "banco_v3":
                alvo = qs
            else:
                rng = random.Random(SEMENTE)
                por = defaultdict(list)
                for q in qs:
                    por[q["item"]].append(q)
                alvo = [q for v in por.values() for q in rng.sample(v, min(a.amostra_ablacao, len(v)))]
            surpresa(alvo)
            r["surpresa"] = ic_temas(alvo, "_surpresa")
            if nome == "banco_v3":
                rng = random.Random(SEMENTE)
                por = defaultdict(list)
                for q in qs:
                    por[q["item"]].append(q)
                sub = [q for v in por.values() for q in rng.sample(v, min(a.amostra_ablacao, len(v)))]
                r["surpresa_amostra_25"] = ic_temas(sub, "_surpresa")
        r["self_bleu_rarefeito"] = self_bleu_rarefeito(qs, m_abl)
        if nome == "banco_v3":
            r["self_bleu_tema_completo"] = self_bleu_rarefeito(qs, 10 ** 6, reps=1)
            if not a.sem_vendi:
                r["vendi"] = vendi_total(qs)
        out[nome] = r
        print(nome, json.dumps({k: (v["media"] if isinstance(v, dict) else v) for k, v in r.items()}), flush=True)
    atomic_json(BANCO / "journal" / "texto.json", out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
