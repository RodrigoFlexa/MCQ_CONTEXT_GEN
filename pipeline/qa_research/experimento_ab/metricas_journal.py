"""Métricas do artigo (journal) sobre o banco final v3: as tabelas e figuras da avaliação, nas definições do texto.

Lê só arquivos já gerados (sem API): relatorios/geracao_final_v3 (funil da geração) e relatorios/petroquest_banco_v3
(banco.jsonl, poda.jsonl, resumo.json, avaliacao/avaliacoes.jsonl e, se houver, verificacao.jsonl).

Definições do artigo (seções 3.3 e 6.1):
  dificuldade empírica  p(z) = fração do painel M = 4 (GPT-4.1 mini, GPT-4.1, GPT-5 mini, GPT-5) que acerta sem
                        contexto; fácil se p = 1, média se 0,5 <= p < 1, difícil se p < 0,5. Parcial conta como erro.
  acurácia              % de respostas "correta" (parcial = erro), IC 95% de Wilson; delta = aberto - fechado.
  F1                    sobreposição de tokens com o gabarito (normalização do SQuAD sem stopwords, limite.f1),
                        o máximo entre o gabarito e os sinônimos aceitos.
  médias                sem ponderar, só sobre os modelos que não geraram as questões (GPT-5.4 fica como referência).
  divisão               70/10/20 por grupo sem vazamento: questões do mesmo bloco foco (e as compostas, dos dois blocos)
                        e questões parecidas do mesmo tema (TF-IDF >= 0,45) ficam no mesmo conjunto; estratificada por
                        tema, tipo, dificuldade empírica e origem; semente fixa.

Saída em relatorios/petroquest_banco_v3/journal/: metricas.json, divisao.json (ids por conjunto) e JOURNAL.md.

python -m pipeline.qa_research.experimento_ab.metricas_journal
"""
from __future__ import annotations

import json
import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

from pipeline.inventario.textutil import atomic_json

from . import comum as C
from .ablacao import wilson
from .limite import f1

GERACAO = C.QA / "relatorios" / "geracao_final_v3"
BANCO = C.QA / "relatorios" / "petroquest_banco_v3"
PAINEL = ("gpt-4-1-mini", "gpt-4-1", "gpt-5-mini", "gpt-5")
REFERENCIA = "gpt-5-4"
MODELOS = PAINEL + (REFERENCIA,)
EXTERNOS = ("llama-3-1-8b", "llama-3-3-70b")      # fora do painel e das médias; entram se julgados (externos_v3)
NOME = {"gpt-4-1-mini": "GPT-4.1 mini", "gpt-4-1": "GPT-4.1", "gpt-5-mini": "GPT-5 mini", "gpt-5": "GPT-5",
        "gpt-5-4": "GPT-5.4†", "llama-3-1-8b": "Llama 3.1 8B", "llama-3-3-70b": "Llama 3.3 70B"}
TIPOS = ("conceito", "mecanismo", "consequencia", "diagnostico", "decisao", "procedimento")
TIPO_EN = {"conceito": "Concept", "mecanismo": "Mechanism", "consequencia": "Consequence", "diagnostico": "Diagnosis",
           "decisao": "Decision", "procedimento": "Procedure"}
NIVEIS = ("facil", "media", "dificil")
NIVEL_EN = {"facil": "Easy", "media": "Medium", "dificil": "Hard"}
AREA_EN = {
    "Gestão do Desempenho Empresarial (KPI)": "Business performance management (KPI)",
    "Produção e Processo (Medição Fiscal e Sistema de Alívio)": "Production and processing",
    "Sistemas de Lastro, Estabilidade, Ancoragem e Posicionamento, Offloading e Tanques de Carga":
        "Ballast, stability, mooring, offloading, and cargo tanks",
    "Operações submarinas, poços, risers e equipamentos submarinos": "Subsea operations, wells, and risers",
    "Utilidades, geração de energia e sistemas auxiliares": "Utilities and power generation",
    "Segurança Operacional, SGSO, Sistemas de Segurança e Gestão de Riscos": "Operational safety and risk management",
    "Manutenção, Inspeção e Integridade de Ativos": "Maintenance, inspection, and asset integrity",
    "Segurança Ocupacional, Saúde e Meio Ambiente": "Occupational safety, health, and environment",
    "Logística, Suprimentos e Movimentação de Cargas": "Logistics, supply, and cargo handling",
    "Descomissionamento e Gestão do Ciclo de Vida da Unidade": "Decommissioning and life-cycle management",
}
PROPORCOES = {"treino": 0.7, "validacao": 0.1, "teste": 0.2}
SEMENTE = 20261210
LIMIAR_SIMILAR = 0.45
DIMENSOES = ("item", "tipo", "nivel", "fonte")


# ------------------------------------------------------------------ funil
def funil(geracao: Path = GERACAO, banco: Path = BANCO) -> dict:
    """Do proposto ao banco: soma da geração principal e de todos os loops (mesma deduplicação única)."""
    resumos = {"retro_sem_memoria": json.loads((geracao / "banco_resumo.json").read_text(encoding="utf-8"))}
    for p in sorted(geracao.glob("loop_*/banco_resumo.json")):
        resumos[p.parent.name] = json.loads(p.read_text(encoding="utf-8"))
    soma = Counter()
    motivos, sust = Counter(), Counter()
    for r in resumos.values():
        for k in ("chamadas", "geradas", "aprovadas_auditor", "validas", "unicas"):
            soma[k] += r.get(k, 0)
        motivos.update(r.get("motivos_auditor", {}))
        sust.update(r.get("sustentacao", {}))
    res = json.loads((banco / "resumo.json").read_text(encoding="utf-8"))
    mont = json.loads((banco / "montagem.json").read_text(encoding="utf-8"))
    etapas = [("Proposed by the generator", soma["geradas"]),
              ("Approved by the Judge", soma["aprovadas_auditor"]),
              ("Reference answer fully supported by the source", soma["validas"]),
              ("Unique (one per knowledge item, across all runs)", res["grupos"]),
              ("After pruning and uniqueness review", res["n"])]
    linhas = []
    for i, (nome, n) in enumerate(etapas):
        ant = etapas[i - 1][1] if i else None
        linhas.append({"etapa": nome, "questoes": n, "removidas": None if ant is None else ant - n,
                       "taxa_remocao": None if ant is None else 100 * (ant - n) / ant})
    return {"etapas": linhas, "chamadas": soma["chamadas"], "unicas_antes_da_juncao": soma["unicas"],
            "por_origem": {k: {c: r.get(c) for c in ("chamadas", "geradas", "aprovadas_auditor", "validas", "unicas")}
                           for k, r in resumos.items()},
            "motivos_auditor": dict(motivos.most_common()), "sustentacao": dict(sust.most_common()),
            "grupos_sem_representante": res["grupos_esgotados"], "representantes": mont["representantes"],
            "sem_revisao": res.get("sem_revisao", 0), "poda_por_regra": {k: v for k, v in res["poda"].items() if v},
            "substitutas": res["substituidos"], "vereditos_corrigidos": res["vereditos_corrigidos"],
            "retencao_pct": 100 * res["n"] / soma["geradas"]}


# ------------------------------------------------------------------ dificuldade e respostas
def nivel(q: dict) -> tuple[str, float]:
    sc = q["dificuldade"]["sem_contexto"]
    jul = [m for m in PAINEL if sc.get(m) in ("correta", "parcial", "incorreta")] or list(PAINEL)
    p = sum(sc.get(m) == "correta" for m in jul) / len(jul)      # 6 questões têm um veredito ausente no painel
    return ("facil" if p == 1 else "media" if p >= 0.5 else "dificil"), p


def respostas(banco: Path = BANCO) -> dict:
    """(condição, uid) -> {modelo: resposta} das avaliações arquivadas."""
    out = {}
    for linha in (banco / "avaliacao" / "avaliacoes.jsonl").read_text(encoding="utf-8").splitlines():
        if not linha.strip():
            continue
        d = json.loads(linha)
        cond, uid = d["uid"].split(":", 1)
        out[(cond, uid)] = {m: d.get(f"resposta_{m}") for m in MODELOS}
    return out


def referencias(q: dict) -> list[str]:
    refs = [q["resposta"]]
    for it in (q.get("gabarito") or {}).get("itens", []):
        refs += [it["resposta"], *it.get("sinonimos", [])]
    return list(dict.fromkeys(r for r in refs if r))


# ------------------------------------------------------------------ divisão
def _foco(uid: str) -> list[str]:
    fonte, item, foco, *_ = uid.split(":")
    return [f"{item}:{int(f)}" for f in foco.split("x")]


def dividir(qs: list[dict], proporcoes: dict = PROPORCOES, semente: int = SEMENTE) -> dict:
    from sklearn.feature_extraction.text import TfidfVectorizer
    pai = {}

    def raiz(g):
        pai.setdefault(g, g)
        while pai[g] != g:
            pai[g] = pai[pai[g]]
            g = pai[g]
        return g

    def unir(a, b):
        a, b = raiz(a), raiz(b)
        if a != b:
            pai[b] = a

    for q in qs:
        fs = _foco(q["uid"])
        for f in fs[1:]:
            unir(fs[0], f)
        raiz(fs[0])
    por_item = defaultdict(list)
    for q in qs:
        por_item[q["item"]].append(q)
    for lst in por_item.values():
        V = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True).fit_transform(
            [q["pergunta"] + " " + q["resposta"] for q in lst])
        S = (V @ V.T).tocoo()
        for i, j, s in zip(S.row, S.col, S.data):
            if i < j and s >= LIMIAR_SIMILAR:
                unir(_foco(lst[i]["uid"])[0], _foco(lst[j]["uid"])[0])
    membros = defaultdict(list)
    for q in qs:
        membros[raiz(_foco(q["uid"])[0])].append(q)
    total = {d: Counter(q[d] for q in qs) for d in DIMENSOES}
    n = len(qs)
    atual = {s: {d: Counter() for d in DIMENSOES} for s in proporcoes}
    tam = Counter()
    rng = random.Random(semente)
    ordem = sorted(membros)
    rng.shuffle(ordem)
    ordem.sort(key=lambda g: -len(membros[g]))
    destino = {}
    for g in ordem:
        def deficit(s):
            p = proporcoes[s]
            d = sum((p * total[dim][q[dim]] - atual[s][dim][q[dim]]) / max(1.0, p * total[dim][q[dim]])
                    for q in membros[g] for dim in DIMENSOES)
            return d + 4 * len(membros[g]) * (p * n - tam[s]) / (p * n)
        s = max(proporcoes, key=lambda s: (deficit(s), proporcoes[s]))
        destino[g] = s
        for q in membros[g]:
            tam[s] += 1
            for dim in DIMENSOES:
                atual[s][dim][q[dim]] += 1
    split = {q["id"]: destino[raiz(_foco(q["uid"])[0])] for q in qs}
    tamanhos = Counter(len(v) for v in membros.values())
    return {"semente": semente, "proporcoes": proporcoes, "limiar_similar": LIMIAR_SIMILAR,
            "grupos": len(membros), "maior_grupo": max(len(v) for v in membros.values()),
            "grupos_de_1": tamanhos[1], "tamanho": dict(Counter(split.values())), "split": split}


# ------------------------------------------------------------------ desempenho
def desempenho(qs: list[dict], resp: dict, modelos=MODELOS) -> dict:
    out = {}
    for m in modelos:
        r = {}
        for cond, campo in (("closed_book", "sem_contexto"), ("open_book", "com_contexto")):
            vs = [q["dificuldade"][campo].get(m) for q in qs]
            jul = [v for v in vs if v in ("correta", "parcial", "incorreta")]
            k = sum(v == "correta" for v in jul)
            f1s = []
            for q in qs:
                a = (resp.get((cond, q["uid"])) or {}).get(m)
                if a:
                    f1s.append(max(f1(a, ref)[0] for ref in referencias(q)))
            r[cond] = {"n": len(jul), "corretas": k, "acc": 100 * k / len(jul) if jul else float("nan"),
                       "ic95": wilson(k, len(jul)), "parcial": 100 * sum(v == "parcial" for v in jul) / max(1, len(jul)),
                       "f1": 100 * float(np.mean(f1s)) if f1s else float("nan"), "n_f1": len(f1s)}
        r["delta"] = r["open_book"]["acc"] - r["closed_book"]["acc"]
        r["delta_f1"] = r["open_book"]["f1"] - r["closed_book"]["f1"]
        out[m] = r
    return out


def por_grupo(qs: list[dict], chave, grupos, modelos=MODELOS) -> dict:
    out = {}
    for g in grupos:
        sub = [q for q in qs if chave(q) == g]
        res = {"n": len(sub)}
        for m in modelos:
            for cond, campo in (("closed_book", "sem_contexto"), ("open_book", "com_contexto")):
                vs = [q["dificuldade"][campo].get(m) for q in sub]
                jul = [v for v in vs if v in ("correta", "parcial", "incorreta")]
                k = sum(v == "correta" for v in jul)
                res[f"{m}|{cond}"] = {"acc": 100 * k / len(jul) if jul else float("nan"), "ic95": wilson(k, len(jul)),
                                      "n": len(jul)}
        for cond in ("closed_book", "open_book"):
            res[f"media_independentes|{cond}"] = float(np.mean([res[f"{m}|{cond}"]["acc"] for m in PAINEL]))
        out[g] = res
    return out


# ------------------------------------------------------------------ composição
def composicao(qs: list[dict]) -> dict:
    n = len(qs)
    tema = Counter(q["item"] for q in qs)
    area = Counter(q["area"] for q in qs)
    temas_area = defaultdict(set)
    for q in qs:
        temas_area[q["area"]].add(q["item"])
    niveis = Counter(q["nivel"] for q in qs)
    tipo_nivel = {t: dict(Counter(q["nivel"] for q in qs if q["tipo"] == t)) for t in TIPOS}
    pw = [len(q["pergunta"].split()) for q in qs]
    rw = [len(q["resposta"].split()) for q in qs]
    return {
        "n": n, "temas": len(tema), "min_por_tema": min(tema.values()), "max_por_tema": max(tema.values()),
        "mediana_por_tema": float(np.median(list(tema.values()))),
        "tema_min": min(tema, key=tema.get), "tema_max": max(tema, key=tema.get),
        "por_tipo": {t: sum(q["tipo"] == t for q in qs) for t in TIPOS},
        "aplicacao_pct": 100 * sum(q["tipo"] in ("diagnostico", "decisao", "procedimento") for q in qs) / n,
        "cenario": sum(bool(q["cenario"]) for q in qs),
        "cenario_por_tipo": {t: sum(bool(q["cenario"]) for q in qs if q["tipo"] == t) for t in TIPOS},
        "resposta_generalista": sum(bool(q.get("resposta_padrao")) for q in qs),
        "composta": sum(q["composicao"] == "composta" for q in qs),
        "evidencia_2_blocos": sum(len(set(t["indice_documento"] for t in q["evidencia"]["trechos"])) >= 2
                                  or len(q["evidencia"].get("blocos", [])) >= 2 for q in qs),
        "trechos_por_questao": float(np.mean([len(q["evidencia"]["trechos"]) for q in qs])),
        "por_area": {AREA_EN.get(a, a): {"questoes": v, "temas": len(temas_area[a])} for a, v in area.most_common()},
        "por_origem": dict(Counter(q["fonte"] for q in qs).most_common()),
        "nivel_empirico": {k: niveis.get(k, 0) for k in NIVEIS},
        "p_distribuicao": dict(sorted(Counter(round(q["p"], 2) for q in qs).items())),
        "tipo_x_nivel": tipo_nivel,
        "estrato_v3": dict(Counter(q["dificuldade"]["estrato"] for q in qs)),
        "palavras_pergunta": {"media": float(np.mean(pw)), "mediana": float(np.median(pw)),
                              "p5": float(np.percentile(pw, 5)), "p95": float(np.percentile(pw, 95))},
        "palavras_resposta": {"media": float(np.mean(rw)), "mediana": float(np.median(rw)), "max": max(rw),
                              "ate_5": 100 * sum(w <= 5 for w in rw) / n},
        "nenhum_independente_acerta_com_contexto": sum(
            all(q["dificuldade"]["com_contexto"].get(m) != "correta" for m in PAINEL) for q in qs),
        "referencia_erra_com_contexto": sum(q["dificuldade"]["com_contexto"].get(REFERENCIA) != "correta" for q in qs),
        "todos_erram_sem_contexto": sum(
            all(q["dificuldade"]["sem_contexto"].get(m) != "correta" for m in MODELOS) for q in qs),
    }


def verificacao(banco: Path = BANCO) -> dict | None:
    arq = banco / "verificacao.jsonl"
    if not arq.exists():
        return None
    rs = [json.loads(l) for l in arq.read_text(encoding="utf-8").splitlines() if l.strip()]
    rs = [r for r in rs if r.get("status") == "verificada" and r.get("decisao")]
    if not rs:
        return None
    dec = [r["decisao"] for r in rs]
    return {"n": len(rs),
            "decisao": dict(Counter(d["decisao"] for d in dec)),
            "gabarito": dict(Counter(d["gabarito"] for d in dec)),
            "apoio_externo": dict(Counter(d.get("apoio_externo") for d in dec)),
            "criterios": {c: dict(Counter(v for d in dec for k, v in (d.get("criterios") or {}).items() if k == c))
                          for c in sorted({k for d in dec for k in (d.get("criterios") or {})})}}


# ------------------------------------------------------------------ modelos externos (Llama)
def anexar_externos(qs: list[dict], resp: dict, banco: Path = BANCO) -> tuple:
    """Vereditos e respostas dos modelos externos julgados por externos_v3 (contra o gabarito final). Um modelo só
    entra se tiver veredito em pelo menos 99% das questões nas duas condições; os vereditos vão para
    q["dificuldade"] com as chaves do modelo e não mudam a dificuldade empírica (que usa só o painel)."""
    from .externos_v3 import RESPOSTAS, vereditos
    vs = vereditos(banco / "rejulgamento_externos")
    if not vs:
        return ()
    presentes = []
    for m in EXTERNOS:
        cob = min(sum(1 for q in qs if (vs.get(q["uid"]) or {}).get(c, {}).get(m)) for c in ("closed_book", "open_book"))
        if cob >= 0.99 * len(qs):
            presentes.append(m)
        elif cob:
            print(f"[journal] {m}: vereditos em {cob} de {len(qs)} questões; fica de fora", flush=True)
    for m in presentes:
        arq = RESPOSTAS / f"{m}.jsonl"
        textos = {r["uid"]: r.get("resposta") for r in C.linhas(arq)} if arq.exists() else {}
        for q in qs:
            v = vs.get(q["uid"]) or {}
            q["dificuldade"]["sem_contexto"][m] = v.get("closed_book", {}).get(m)
            q["dificuldade"]["com_contexto"][m] = v.get("open_book", {}).get(m)
            for c in ("closed_book", "open_book"):
                resp.setdefault((c, q["uid"]), {})[m] = textos.get(f"{c}:{q['uid']}")
    return tuple(presentes)


# ------------------------------------------------------------------ execução
def calcular(banco: Path = BANCO, geracao: Path = GERACAO) -> dict:
    qs = C.linhas(banco / "banco.jsonl")
    cog = {}
    arq_cog = banco / "dificuldade_v3_1" / "dificuldade_v3.jsonl"     # dificuldade_v3 --banco <este banco>
    if arq_cog.exists():
        cog = {r["id"]: r["nivel_dimensoes"] for r in C.linhas(arq_cog) if r.get("status") == "classificada"}
    for q in qs:
        q["nivel"], q["p"] = nivel(q)
        q["cognitivo"] = cog.get(q["uid"])
    div = dividir(qs)
    for q in qs:
        q["split"] = div["split"][q["id"]]
    teste = [q for q in qs if q["split"] == "teste"]
    resp = respostas(banco)
    externos = anexar_externos(qs, resp, banco)
    avaliados = MODELOS + externos
    r = {"funil": funil(geracao, banco),
         "composicao": composicao(qs),
         "divisao": {k: v for k, v in div.items() if k != "split"},
         "divisao_composicao": {s: {"n": sum(q["split"] == s for q in qs),
                                    "por_tipo": dict(Counter(q["tipo"] for q in qs if q["split"] == s)),
                                    "por_nivel": dict(Counter(q["nivel"] for q in qs if q["split"] == s)),
                                    "temas": len({q["item"] for q in qs if q["split"] == s}),
                                    "min_por_tema": min(Counter(q["item"] for q in qs if q["split"] == s).values())}
                                for s in PROPORCOES},
         "verificacao_amostra": verificacao(banco),
         "cognitivo": None if not cog else {
             "classificadas": sum(q["cognitivo"] is not None for q in qs),
             "nivel": {k: sum(q["cognitivo"] == k for q in qs) for k in NIVEIS},
             "cognitivo_x_empirico": {k: {j: sum(q["cognitivo"] == k and q["nivel"] == j for q in qs) for j in NIVEIS}
                                      for k in NIVEIS}}}
    for nome, sub in (("teste", teste), ("banco", qs)):
        r[nome] = {"n": len(sub), "modelos": desempenho(sub, resp, avaliados),
                   "por_tipo": por_grupo(sub, lambda q: q["tipo"], TIPOS, avaliados),
                   "por_nivel": por_grupo(sub, lambda q: q["nivel"], NIVEIS, avaliados),
                   "por_cognitivo": por_grupo(sub, lambda q: q["cognitivo"], NIVEIS, avaliados) if cog else None,
                   "por_area": por_grupo(sub, lambda q: AREA_EN.get(q["area"], q["area"]), list(AREA_EN.values()),
                                         avaliados)}
    r["externos"] = list(externos)
    saida = banco / "journal"
    saida.mkdir(exist_ok=True)
    atomic_json(saida / "divisao.json", {**r["divisao"], "ids": {s: sorted(i for i, v in div["split"].items() if v == s)
                                                                 for s in PROPORCOES}})
    atomic_json(saida / "metricas.json", r)
    (saida / "JOURNAL.md").write_text(markdown(r), encoding="utf-8")
    return r


def _n(x, casas=1):
    if isinstance(x, float) and math.isnan(x):
        return "-"
    return f"{x:,.{casas}f}" if isinstance(x, float) else f"{x:,}"


def markdown(r: dict) -> str:
    f, c = r["funil"], r["composicao"]
    o = ["# Métricas do journal: banco PetroQuest v3", "",
         "Gerado por `experimento_ab/metricas_journal.py`. Definições no docstring do módulo (as mesmas do artigo).", "",
         "## Tabela 4: funil", "", "| Stage | Questions | Removed | Removal rate (%) |", "|---|---:|---:|---:|"]
    for e in f["etapas"]:
        o.append(f"| {e['etapa']} | {_n(e['questoes'])} | {'-' if e['removidas'] is None else _n(e['removidas'])} | "
                 f"{'-' if e['taxa_remocao'] is None else _n(e['taxa_remocao'])} |")
    o += ["", f"Chamadas de geração: {_n(f['chamadas'])}. Retenção do proposto ao banco: {f['retencao_pct']:.1f}%. "
          f"Grupos sem representante válido: {f['grupos_sem_representante']}; sem revisão: {f['sem_revisao']}. "
          f"Substitutas: {f['substitutas']}. Vereditos corrigidos na revisão: {f['vereditos_corrigidos']}.",
          f"Poda (tentativas cortadas por regra): {f['poda_por_regra']}.",
          f"Motivos do Judge: {f['motivos_auditor']}.", f"Sustentação: {f['sustentacao']}.", "",
          "## Tabela 5: composição", "",
          f"{c['n']} questões, {c['temas']} temas, {c['min_por_tema']} a {c['max_por_tema']} por tema "
          f"(mediana {c['mediana_por_tema']:.0f}). Aplicação (diagnóstico, decisão, procedimento): {c['aplicacao_pct']:.1f}%. "
          f"Com cenário: {c['cenario']} ({100 * c['cenario'] / c['n']:.1f}%). Com resposta generalista plausível: "
          f"{c['resposta_generalista']} ({100 * c['resposta_generalista'] / c['n']:.1f}%). Compostas: {c['composta']}. "
          f"Evidência em 2 blocos ou mais: {c['evidencia_2_blocos']}.", "",
          "| Type | Questions | % | | Level | Empirical | % |", "|---|---:|---:|---|---|---:|---:|"]
    tipos = sorted(TIPOS, key=lambda t: -c["por_tipo"][t])
    for i, t in enumerate(tipos):
        lv = NIVEIS[i] if i < 3 else None
        o.append(f"| {TIPO_EN[t]} | {_n(c['por_tipo'][t])} | {100 * c['por_tipo'][t] / c['n']:.1f} | | "
                 + (f"{NIVEL_EN[lv]} | {_n(c['nivel_empirico'][lv])} | {100 * c['nivel_empirico'][lv] / c['n']:.1f} |"
                    if lv else "| | |"))
    o += ["", "## Divisão", "",
          f"{r['divisao']['grupos']} grupos (maior: {r['divisao']['maior_grupo']}). "
          + ", ".join(f"{s}: {v['n']} ({v['temas']} temas, mínimo {v['min_por_tema']} por tema)"
                      for s, v in r["divisao_composicao"].items()) + "."]
    for nome in ("teste", "banco"):
        d = r[nome]
        o += ["", f"## Tabela 6 ({nome}, n = {d['n']})", "",
              "| Model | Closed-book | Open-book | Δ | F1 closed | F1 open | ΔF1 |", "|---|---|---|---:|---:|---:|---:|"]
        for m in d["modelos"]:
            x = d["modelos"][m]
            cb, ob = x["closed_book"], x["open_book"]
            o.append(f"| {NOME[m]} | {cb['acc']:.1f} ({cb['ic95'][0]:.1f}–{cb['ic95'][1]:.1f}) | {ob['acc']:.1f} "
                     f"({ob['ic95'][0]:.1f}–{ob['ic95'][1]:.1f}) | {x['delta']:+.1f} | {cb['f1']:.0f} | {ob['f1']:.0f} | "
                     f"+{x['delta_f1']:.0f} |")
        o += ["", f"### Tabela 7 ({nome}): fechado / aberto", "",
              "| Model | " + " | ".join(f"{TIPO_EN[t]} (n = {d['por_tipo'][t]['n']})" for t in TIPOS) + " |",
              "|---|" + "---|" * len(TIPOS)]
        for m in d["modelos"]:
            o.append(f"| {NOME[m]} | " + " | ".join(
                f"{d['por_tipo'][t][m + '|closed_book']['acc']:.1f} / {d['por_tipo'][t][m + '|open_book']['acc']:.1f}"
                for t in TIPOS) + " |")
        o.append("| Mean (four independent) | " + " | ".join(
            f"{d['por_tipo'][t]['media_independentes|closed_book']:.1f} / "
            f"{d['por_tipo'][t]['media_independentes|open_book']:.1f}" for t in TIPOS) + " |")
        o += ["", f"### Figura 5, direita ({nome}): acurácia sem contexto por dificuldade empírica", "",
              "| Model | " + " | ".join(f"{NIVEL_EN[k]} (n = {d['por_nivel'][k]['n']})" for k in NIVEIS) + " |",
              "|---|" + "---|" * 3]
        for m in d["modelos"]:
            o.append(f"| {NOME[m]} | " + " | ".join(
                f"{d['por_nivel'][k][m + '|closed_book']['acc']:.1f} / {d['por_nivel'][k][m + '|open_book']['acc']:.1f}"
                for k in NIVEIS) + " |")
        if d.get("por_cognitivo"):
            o += ["", f"### Figura 5, esquerda ({nome}): acurácia sem contexto / com contexto por dificuldade cognitiva",
                  "", "| Model | " + " | ".join(f"{NIVEL_EN[k]} (n = {d['por_cognitivo'][k]['n']})" for k in NIVEIS)
                  + " |", "|---|" + "---|" * 3]
            for m in d["modelos"]:
                o.append(f"| {NOME[m]} | " + " | ".join(
                    f"{d['por_cognitivo'][k][m + '|closed_book']['acc']:.1f} / "
                    f"{d['por_cognitivo'][k][m + '|open_book']['acc']:.1f}" for k in NIVEIS) + " |")
    if r.get("cognitivo"):
        cg = r["cognitivo"]
        o += ["", f"## Dificuldade cognitiva ({cg['classificadas']} classificadas)", "", f"Níveis: {cg['nivel']}.",
              f"Cognitiva (linhas) x empírica (colunas): {cg['cognitivo_x_empirico']}."]
    v = r.get("verificacao_amostra")
    if v:
        o += ["", f"## Verificação final (amostra de {v['n']})", "", f"Decisão: {v['decisao']}. Gabarito: {v['gabarito']}. "
              f"Fontes externas: {v['apoio_externo']}.", f"Critérios: {v['criterios']}."]
    return "\n".join(o) + "\n"


def main(argv=None) -> int:
    r = calcular()
    print(f"[journal] {r['composicao']['n']} questões; teste {r['teste']['n']}; "
          f"{C.relativo(BANCO / 'journal' / 'JOURNAL.md')}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
