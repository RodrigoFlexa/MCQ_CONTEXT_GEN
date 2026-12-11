"""Respostas de modelos abertos (Llama) às questões do banco final, com vLLM local (sem API e sem o juiz).

Roda na máquina com GPU (DL-28). Usa exatamente o protocolo dos modelos já avaliados: o mesmo prompt de sistema
(respondente_curta, resposta de até 20 palavras) e a mesma mensagem do usuário, o JSON {"pergunta", "contexto"} com o
contexto nulo (sem documento) ou com os blocos de origem (com documento), tirados de petroquest_final_v2/questoes.jsonl.
Com --banco v1 (padrão), só as questões do banco final v1 (petroquest_banco_v1/banco.jsonl), nas duas condições.
Com --banco v3, as do banco final v3 (petroquest_banco_v3/banco.jsonl), com uid "closed_book:<uid>" e
"open_book:<uid>"; o contexto é montado como BancoV3._contexto, com os blocos do documento do tema
(contextos_finais_v1, lidos por piloto_janela.core.blocos), e conferido antes de carregar o modelo (conferir_v3).
Temperatura 0 e saída em JSON guiado quando a versão do vLLM permite.

Saída: pipeline/qa_research/relatorios/respostas_externas/<nome>.jsonl (uma linha por uid) e <nome>.meta.json; no
banco v3, em respostas_externas/banco_v3/. Retomável: uids já respondidos não são repetidos. O juiz roda depois no
servidor (comando avaliar-externos). Só precisa do vLLM instalado (o banco v3 usa também piloto_janela.core).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path

QA = Path(__file__).resolve().parents[1]
RAIZ = QA.parents[1]
QUESTOES = QA / "relatorios" / "petroquest_final_v2" / "questoes.jsonl"
BANCO = QA / "relatorios" / "petroquest_banco_v1" / "banco.jsonl"
BANCO_V3 = QA / "relatorios" / "petroquest_banco_v3" / "banco.jsonl"
DOCS_V3 = QA / "relatorios" / "contextos_finais_v1"         # = final_v3.DOCS_FINAIS
GERACAO_V3 = QA / "relatorios" / "geracao_final_v3"         # config.json (e loop_*/config.json) com docs_sha256
PROMPT = Path(__file__).resolve().parent / "prompts" / "respondente_curta.md"
SAIDA = QA / "relatorios" / "respostas_externas"
SAIDAS = {"v1": SAIDA, "v3": SAIDA / "banco_v3"}
LIMITE = 20
SONDA = {"pergunta": "Qual a função de um separador trifásico?", "contexto": None}   # a mesma do servidor
MODELOS = {
    "llama-3-1-8b": {"hf": "meta-llama/Llama-3.1-8B-Instruct"},
    # 70B: bf16 precisa de ~140 GB só de pesos (2 GPUs de 80 GB); com GPUs menores, a versão FP8 (~70 GB)
    "llama-3-3-70b": {"hf": "meta-llama/Llama-3.3-70B-Instruct", "hf_fp8": "RedHatAI/Llama-3.3-70B-Instruct-FP8-dynamic"},
}
# revisões fixas, as da rodada do banco v1 (a main do FP8 trocou o tokenizer em 2026-12-02; os pesos são os mesmos)
REVISOES = {"meta-llama/Llama-3.1-8B-Instruct": "0e9e39f249a16976918f6564b8830bc894c89659",
            "RedHatAI/Llama-3.3-70B-Instruct-FP8-dynamic": "f50dbad2c84590ca17dc51e207c34321b65ff14b"}
ESQUEMA = {"type": "object", "properties": {"resposta": {"type": "string"}}, "required": ["resposta"],
           "additionalProperties": False}


def sistema(limite: int = LIMITE) -> str:
    return PROMPT.read_text(encoding="utf-8").strip().format(limite=limite)


def usuario(q: dict | None) -> str:
    """Mesma serialização do servidor (limite.AvaliacaoCurta.responder_um)."""
    if q is None:
        return json.dumps(SONDA, ensure_ascii=False)
    return json.dumps({"pergunta": q["pergunta"], "contexto": q.get("contexto_tecnico")}, ensure_ascii=False)


def sha(t: str) -> str:
    return hashlib.sha256(t.encode("utf-8")).hexdigest()


def linhas(p: Path) -> list[dict]:
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def questoes(banco: Path = BANCO, todas: Path = QUESTOES) -> list[dict]:
    """As duas condições (closed_book e open_book) das questões do banco final."""
    uids = {q["uid"] for q in linhas(banco)}
    out = [q for q in linhas(todas) if q["uid"].split(":", 1)[1] in uids]
    faltam = len(uids) * 2 - len(out)
    if faltam:
        raise SystemExit(f"{faltam} questões do banco não estão em {todas}; atualize o repositório (git pull)")
    return out


def _sha_doc(p: Path) -> str:
    """Hash de documento.json como na geração v3 (C.sha(read_json(...)))."""
    obj = json.loads(p.read_text(encoding="utf-8-sig"))
    return sha(json.dumps(obj, ensure_ascii=False, sort_keys=True))


def conferir_v3(qs: list[dict], docs: dict[str, list[dict]], docs_dir: Path = DOCS_V3,
                geracao: Path = GERACAO_V3) -> dict:
    """Antes de responder, confere que os contextos montados aqui são os que os modelos GPT receberam.

    O banco v3 guarda só (item, indice_documento) de cada bloco; o texto que os GPT viram veio dos blocos do documento
    do tema na geração. Confere: uids únicos; blocos do mesmo tema da questão e com índice dentro do documento; texto do
    bloco, quando o banco o tiver, igual ao do documento; trechos de evidência contidos no bloco de mesmo índice; e o
    hash de cada documento igual ao registrado na geração v3 (principal e loops). Qualquer divergência para tudo."""
    erros: dict[str, list] = {"uid_repetido": [], "outro_tema": [], "indice_fora": [], "texto_diferente": [],
                              "trecho_fora": [], "documento_mudou": []}
    vistos, trechos, com_texto = set(), 0, 0
    for q in qs:
        if q["uid"] in vistos:
            erros["uid_repetido"].append(q["uid"])
        vistos.add(q["uid"])
        bs = docs[q["item"]]
        for b in q["blocos_contexto"]:
            i = b["indice_documento"]
            if b.get("item", q["item"]) != q["item"]:
                erros["outro_tema"].append((q["uid"], b.get("item"), i))
            elif not 0 <= i < len(bs):
                erros["indice_fora"].append((q["uid"], i, len(bs)))
            elif "texto" in b:
                com_texto += 1
                if b["texto"] != bs[i]["texto"]:
                    erros["texto_diferente"].append((q["uid"], i, b["texto"][:150], bs[i]["texto"][:150]))
        for t in ((q.get("evidencia") or {}).get("trechos") or []):
            trechos += 1
            i = t["indice_documento"]
            if not 0 <= i < len(bs) or t["trecho"] not in bs[i]["texto"]:
                erros["trecho_fora"].append((q["uid"], i, t["trecho"][:150]))
    cfgs = sorted([geracao / "config.json", *geracao.glob("loop_*/config.json")])
    for cfg in cfgs:
        registrado = json.loads(cfg.read_text(encoding="utf-8")).get("docs_sha256") or {}
        for item in docs:
            if item in registrado and registrado[item] != _sha_doc(docs_dir / item / "documento.json"):
                erros["documento_mudou"].append((cfg.parent.name, item))
    ruins = {k: v for k, v in erros.items() if v}
    if ruins:
        linhas_ = [f"{k}: {len(v)}; exemplos: {v[:3]}" for k, v in ruins.items()]
        raise SystemExit("Contextos do banco v3 divergem dos documentos:\n  " + "\n  ".join(linhas_))
    return {"questoes": len(qs), "documentos": len(docs), "blocos": sum(len(q["blocos_contexto"]) for q in qs),
            "blocos_com_texto_no_banco": com_texto, "trechos_de_evidencia": trechos,
            "configs_da_geracao": len(cfgs)}


def questoes_v3(banco: Path = BANCO_V3, docs_dir: Path = DOCS_V3, geracao: Path = GERACAO_V3) -> tuple[list[dict], dict]:
    """As duas condições (closed_book e open_book) das questões do banco v3, com o contexto de BancoV3._contexto:
    "<titulo_capitulo> / <subtitulo>\\n<texto>" de cada bloco, unidos por "\\n\\n"."""
    if str(RAIZ) not in sys.path:
        sys.path.insert(0, str(RAIZ))
    from pipeline.qa_research.piloto_janela.core import blocos
    qs = linhas(banco)
    docs = {i: blocos(i, docs_dir)[1] for i in sorted({q["item"] for q in qs})}
    conf = conferir_v3(qs, docs, docs_dir, geracao)
    out = []
    for q in qs:
        bs = docs[q["item"]]
        ctx = "\n\n".join(f"{bs[b['indice_documento']]['titulo_capitulo']} / {bs[b['indice_documento']]['subtitulo']}\n"
                          f"{b.get('texto', bs[b['indice_documento']]['texto'])}" for b in q["blocos_contexto"])
        base = {"item": q["item"], "pergunta": q["pergunta"]}
        out += [{**base, "uid": f"closed_book:{q['uid']}", "contexto_tecnico": None},
                {**base, "uid": f"open_book:{q['uid']}", "contexto_tecnico": ctx}]
    return out, conf


def extrair(texto: str) -> tuple[str, str]:
    """(resposta, como foi obtida): JSON válido, campo extraído do texto ou o texto inteiro."""
    t = texto.strip()
    t = re.sub(r"^```(?:json)?\s*|\s*```$", "", t)
    try:
        d = json.loads(t)
        if isinstance(d, dict) and isinstance(d.get("resposta"), str):
            return d["resposta"].strip(), "json"
    except json.JSONDecodeError:
        pass
    m = re.search(r'"resposta"\s*:\s*"((?:[^"\\]|\\.)*)"', t)
    if m:
        return json.loads(f'"{m.group(1)}"').strip(), "extraida"
    return t, "texto"


def parametros(max_tokens: int):
    from vllm import SamplingParams
    base = dict(temperature=0.0, max_tokens=max_tokens)
    try:                                              # vLLM >= 0.10
        from vllm.sampling_params import StructuredOutputsParams
        return SamplingParams(**base, structured_outputs=StructuredOutputsParams(json=ESQUEMA)), "structured_outputs"
    except (ImportError, TypeError):
        pass
    try:                                              # vLLM 0.6 a 0.9
        from vllm.sampling_params import GuidedDecodingParams
        return SamplingParams(**base, guided_decoding=GuidedDecodingParams(json=ESQUEMA)), "guided_decoding"
    except (ImportError, TypeError):
        return SamplingParams(**base), "nenhum"


def memoria_livre() -> float:
    """Fração da memória que o vLLM pode reservar em todas as GPUs visíveis (GPUs compartilhadas: o que está livre
    agora, com 8% de folga porque o uso dos outros oscila, no máximo 92%)."""
    import torch
    fr = []
    for i in range(torch.cuda.device_count()):
        livre, total = torch.cuda.mem_get_info(i)
        fr.append(livre / total)
    return round(min(0.92, min(fr) - 0.08), 2)


def escolher_hf(nome: str, forcar: str | None, memoria: float) -> str:
    if forcar:
        return forcar
    cfg = MODELOS[nome]
    if "hf_fp8" not in cfg:
        return cfg["hf"]
    import torch
    n = torch.cuda.device_count()
    por_gpu = memoria * min(torch.cuda.get_device_properties(i).total_memory for i in range(n)) / 2 ** 30
    # pesos bf16 de 70B (~132 GiB, divididos entre as GPUs) + ~8 GiB por GPU de cache e ativações
    return cfg["hf"] if por_gpu >= 132 / n + 8 else cfg["hf_fp8"]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("modelo", choices=sorted(MODELOS))
    ap.add_argument("--hf", help="checkpoint do Hugging Face (substitui a escolha automática)")
    ap.add_argument("--tp", type=int, default=0, help="tensor parallel (padrão: todas as GPUs visíveis)")
    ap.add_argument("--memoria", type=float, default=0.0,
                    help="fração da memória de cada GPU para o vLLM (padrão: o que está livre, até 0,92)")
    ap.add_argument("--max-model-len", type=int, default=4096, help="a maior mensagem tem ~2,5 mil tokens")
    ap.add_argument("--max-tokens", type=int, default=200)
    ap.add_argument("--lote", type=int, default=1024, help="questões por chamada ao vLLM (grava a cada lote)")
    ap.add_argument("--limite", type=int, default=0, help="só as N primeiras (teste rápido)")
    ap.add_argument("--banco", choices=sorted(SAIDAS), default="v1",
                    help="v1: petroquest_banco_v1 (padrão); v3: petroquest_banco_v3, saída em respostas_externas/banco_v3")
    ap.add_argument("--revisao", help="revisão do checkpoint no Hugging Face (padrão: a fixa de REVISOES)")
    ap.add_argument("--eager", action="store_true", help="sem CUDA graphs (sobra memória para o cache de KV)")
    ap.add_argument("--kv-cache-dtype", default="auto", help="tipo do cache de KV (auto ou fp8)")
    a = ap.parse_args(argv)

    import torch
    from vllm import LLM, __version__ as versao_vllm

    conferencia = None
    if a.banco == "v3":
        qs, conferencia = questoes_v3()
        print(f"[vllm] banco v3 conferido: {conferencia}", flush=True)
    else:
        qs = questoes()
    if a.limite:
        # teste rápido: as duas condições das N/2 primeiras questões (no v3 vêm em pares fechada/aberta)
        qs = qs[: a.limite]
    saida = SAIDAS[a.banco]
    saida.mkdir(parents=True, exist_ok=True)
    nome = a.modelo + ("_teste" if a.limite else "")          # teste rápido não mistura com o resultado
    arq, meta_arq = saida / f"{nome}.jsonl", saida / f"{nome}.meta.json"
    feitos = {r["uid"] for r in linhas(arq)} if arq.exists() else set()
    pendentes = [q for q in qs if q["uid"] not in feitos]
    memoria = a.memoria or memoria_livre()
    hf = escolher_hf(a.modelo, a.hf, memoria)
    revisao = a.revisao or REVISOES.get(hf)
    tp = a.tp or torch.cuda.device_count()
    eager = a.eager or ("70b" in a.modelo and memoria < 0.6)
    sp, guiado = parametros(a.max_tokens)
    meta = {"modelo": a.modelo, "hf": hf, "vllm": versao_vllm, "tensor_parallel": tp, "memoria": memoria, "gpus": [
        torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())], "temperatura": 0.0,
        "max_tokens": a.max_tokens, "saida_guiada": guiado, "limite_palavras": LIMITE,
        "prompt_sha256": sha(sistema()), "questoes": len(qs)}
    if a.banco == "v3":
        meta.update(banco=str(BANCO_V3.relative_to(RAIZ)), banco_sha256=sha(BANCO_V3.read_text(encoding="utf-8")),
                    documentos=str(DOCS_V3.relative_to(RAIZ)), conferencia=conferencia, revisao=revisao,
                    gpu_ids=os.environ.get("CUDA_VISIBLE_DEVICES"), max_model_len=a.max_model_len,
                    enforce_eager=eager, kv_cache_dtype=a.kv_cache_dtype)
    antigo = json.loads(meta_arq.read_text(encoding="utf-8")) if meta_arq.exists() else {}
    if antigo:
        chaves = ("hf", "prompt_sha256", "max_tokens", "limite_palavras",
                  *(k for k in ("revisao", "kv_cache_dtype", "banco_sha256") if k in antigo))
        mudou = [k for k in chaves if antigo.get(k) != meta.get(k)]
        if mudou and feitos:
            raise SystemExit(f"{arq} foi gerado com outro {', '.join(mudou)}; apague-o para refazer")
        if "tempo_geracao_s" in antigo:
            meta["tempo_geracao_s"] = antigo["tempo_geracao_s"]
    print(f"[vllm] {a.modelo} = {hf}@{revisao or 'main'} | TP {tp} | {meta['gpus']} | GPU "
          f"{os.environ.get('CUDA_VISIBLE_DEVICES')} | memória {memoria} | eager {eager} | KV {a.kv_cache_dtype} | "
          f"saída guiada: {guiado} | {len(pendentes)} de {len(qs)} questões a responder", flush=True)
    if not pendentes and feitos:
        meta_arq.write_text(json.dumps({**antigo, **meta, "respondidas": len(feitos)}, ensure_ascii=False, indent=1),
                            encoding="utf-8")
        return 0
    t0 = time.time()
    llm = LLM(model=hf, revision=revisao, tokenizer_revision=revisao, tensor_parallel_size=tp,
              gpu_memory_utilization=memoria, max_model_len=a.max_model_len, dtype="auto", seed=0,
              kv_cache_dtype=a.kv_cache_dtype,
              # GPUs ligadas por PCIe (DL-28): o all-reduce customizado travava na iniciação; fica o NCCL
              disable_custom_all_reduce=tp > 1,
              # 70B com pouca memória livre: sem CUDA graphs, sobra memória para o cache de KV
              enforce_eager=eager)
    meta["tempo_carga_s"] = round(time.time() - t0)
    s = sistema()
    conv = lambda u: [{"role": "system", "content": s}, {"role": "user", "content": u}]   # noqa: E731
    # a maior mensagem precisa caber no contexto, com espaço para a resposta (senão o vLLM recusa o lote inteiro)
    tok = llm.get_tokenizer()
    maior = max(len(tok(tok.apply_chat_template(conv(usuario(q)), add_generation_prompt=True, tokenize=False),
                        add_special_tokens=False)["input_ids"]) for q in pendentes)
    meta["maior_mensagem_tokens"] = max(maior, antigo.get("maior_mensagem_tokens", 0))
    print(f"[vllm] maior mensagem: {maior} tokens (max_model_len {a.max_model_len})", flush=True)
    if maior + a.max_tokens > a.max_model_len:
        raise SystemExit(f"mensagem de {maior} tokens + {a.max_tokens} de resposta não cabe em --max-model-len "
                         f"{a.max_model_len}")
    sonda = llm.chat([conv(usuario(None))], sp, use_tqdm=False)[0].outputs[0].text
    meta["sonda"] = {"usuario": usuario(None), "resposta": extrair(sonda)[0]}
    print(f"[vllm] sonda: {meta['sonda']['resposta']}", flush=True)
    inicio = time.time()
    with arq.open("a", encoding="utf-8") as f:
        for k in range(0, len(pendentes), a.lote):
            lote = pendentes[k:k + a.lote]
            outs = llm.chat([conv(usuario(q)) for q in lote], sp, use_tqdm=True)
            for q, o in zip(lote, outs):
                bruta = o.outputs[0].text
                resp, como = extrair(bruta)
                f.write(json.dumps({"uid": q["uid"], "modelo": a.modelo, "usuario_sha256": sha(usuario(q)),
                                    "resposta": resp, "como": como, "bruta": bruta,
                                    "palavras": len(resp.split())}, ensure_ascii=False) + "\n")
            f.flush()
            print(f"[vllm] {min(k + a.lote, len(pendentes))}/{len(pendentes)} ({time.time() - inicio:.0f} s)", flush=True)
    rs = linhas(arq)
    meta["tempo_geracao_s"] = meta.get("tempo_geracao_s", 0) + round(time.time() - inicio)   # soma das retomadas
    meta.update(respondidas=len(rs), como={c: sum(r["como"] == c for r in rs) for c in ("json", "extraida", "texto")},
                vazias=sum(not r["resposta"] for r in rs),
                acima_do_limite=sum(r["palavras"] > LIMITE for r in rs))
    meta_arq.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[vllm] {a.modelo}: {len(rs)} respostas em {arq}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
