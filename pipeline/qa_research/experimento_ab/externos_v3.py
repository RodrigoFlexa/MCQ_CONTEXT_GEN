"""Juiz das respostas dos modelos abertos (Llama, vLLM) às questões do banco final v3.

As respostas chegam prontas em relatorios/respostas_externas/banco_v3/<modelo>.jsonl (responder_vllm.py com o banco v3,
rodado na máquina com GPU): uma linha por "closed_book:<uid>" e "open_book:<uid>", com a resposta e o SHA-256 da
mensagem do usuário. Cada questão do banco é julgada contra o gabarito final (respostas aceitas e sinônimos da
verificação final), com o mesmo juiz e o mesmo prompt do rejulgamento dos modelos GPT (verificacao_v3.rejulgar_um:
prompts/juiz_aceitas.md, gpt-5-4-petrobras:medium): uma chamada por questão, com as respostas dos modelos externos
nas duas condições como candidatas.

Conferência da mensagem: se existir petroquest_banco_v3/dataset.jsonl (fica só no servidor, fora do git), a mensagem
que os modelos GPT receberam é refeita aqui, {"pergunta", "contexto"} com o contexto técnico só na condição com
documento, e o SHA-256 precisa bater com o gravado pelo responder. Divergências são listadas e a execução para, a menos
que se passe --sem-conferencia.

Saída: relatorios/petroquest_banco_v3/rejulgamento_externos/<uid>.json (retomável: questões já julgadas com o mesmo
gabarito e as mesmas respostas não são refeitas) e EXTERNOS.md. Depois, metricas_journal inclui esses modelos nas
tabelas (fora do painel e das médias).

python -m pipeline.qa_research.experimento_ab.externos_v3 [--workers 8] [--modelos llama-3-1-8b,llama-3-3-70b]
"""
from __future__ import annotations

import argparse
import json
import sys
import threading
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from pipeline.inventario.textutil import atomic_json, read_json
from pipeline.qa_research.geracao_tipos.rodadas import _filtrado, _nome_arq

from . import comum as C
from .verificacao_v3 import MODELO_JUIZ, validar_juiz

BANCO = C.QA / "relatorios" / "petroquest_banco_v3"
RESPOSTAS = C.QA / "relatorios" / "respostas_externas" / "banco_v3"
SAIDA = BANCO / "rejulgamento_externos"
EXTERNOS = ("llama-3-1-8b", "llama-3-3-70b")
CONDICOES = ("closed_book", "open_book")


def mensagem(q: dict, cond: str) -> str:
    """A mensagem do usuário que os modelos GPT receberam (limite.AvaliacaoCurta via completo.DatasetCompleto)."""
    return json.dumps({"pergunta": q["pergunta"], "contexto": q.get("contexto_tecnico") if cond == "open_book" else None},
                      ensure_ascii=False)


def carregar_respostas(pasta: Path, modelos) -> dict:
    """modelo -> "cond:uid" -> registro, só modelos com o arquivo completo (meta com respondidas == questoes)."""
    out = {}
    for m in modelos:
        arq, meta_arq = pasta / f"{m}.jsonl", pasta / f"{m}.meta.json"
        if not arq.exists() or not meta_arq.exists():
            print(f"[externos v3] {m}: sem respostas em {C.relativo(pasta)}", flush=True)
            continue
        meta = read_json(meta_arq)
        rs = C.linhas(arq)
        if meta.get("respondidas") != meta.get("questoes") or len(rs) != meta.get("questoes"):
            print(f"[externos v3] {m}: respostas incompletas ({len(rs)} de {meta.get('questoes')})", flush=True)
            continue
        out[m] = {r["uid"]: r for r in rs}
    return out


def conferir(qs: list[dict], resp: dict, banco: Path) -> list[str]:
    """Problemas: questões sem resposta e mensagens diferentes das recebidas pelos modelos GPT."""
    problemas = []
    for m, rs in resp.items():
        faltam = [f"{c}:{q['uid']}" for q in qs for c in CONDICOES if f"{c}:{q['uid']}" not in rs]
        if faltam:
            problemas.append(f"{m}: {len(faltam)} respostas faltando (ex.: {faltam[:3]})")
    arq = banco / "dataset.jsonl"
    if not arq.exists():
        print("[externos v3] dataset.jsonl ausente: a mensagem do usuário não foi conferida", flush=True)
        return problemas
    ds = {q["uid"]: q for q in C.linhas(arq)}
    sem = [q["uid"] for q in qs if q["uid"] not in ds]
    if sem:
        problemas.append(f"{len(sem)} questões do banco fora do dataset.jsonl (ex.: {sem[:3]})")
    for m, rs in resp.items():
        dif = []
        for q in qs:
            if q["uid"] not in ds:
                continue
            for c in CONDICOES:
                r = rs.get(f"{c}:{q['uid']}")
                if r and r.get("usuario_sha256") != C.sha(mensagem(ds[q["uid"]], c)):
                    dif.append(f"{c}:{q['uid']}")
        if dif:
            problemas.append(f"{m}: {len(dif)} mensagens diferentes das dos modelos GPT (ex.: {dif[:3]})")
    return problemas


class Juiz:
    def __init__(self, saida: Path = SAIDA, cliente=None):
        self.saida = Path(saida)
        self.saida.mkdir(parents=True, exist_ok=True)
        self._cliente = cliente
        self._trava = threading.Lock()

    def cliente(self):
        with self._trava:
            if self._cliente is None:
                self._cliente = C.cliente_llm(MODELO_JUIZ, self.saida, "juiz_aceitas_externos")
            return self._cliente

    def arq(self, uid: str) -> Path:
        return self.saida / f"{_nome_arq(uid)}.json"

    def feito(self, uid: str, chave: str) -> bool:
        a = self.arq(uid)
        return a.exists() and (read_json(a) or {}).get("chave") == chave

    def julgar(self, q: dict, resp: dict) -> str:
        gab = q["gabarito"]
        cand, mapa = [], {}
        for m in sorted(resp):
            for c in CONDICOES:
                texto = (resp[m].get(f"{c}:{q['uid']}") or {}).get("resposta", "").strip() or "(sem resposta)"
                i = f"R{len(cand) + 1}"
                cand.append({"id": i, "resposta": texto})
                mapa[i] = (m, c)
        chave = C.sha({"gabarito": gab, "candidatas": cand, "juiz": MODELO_JUIZ})
        if self.feito(q["uid"], chave):
            return "feita"
        ids = [c["id"] for c in cand]
        vere: dict = {c: {} for c in CONDICOES}
        status = "julgada"
        try:
            d = self.cliente().json(
                C.prompt("juiz_aceitas"), json.dumps({"pergunta": q["pergunta"], "gabarito": gab, "candidatas": cand},
                                                     ensure_ascii=False),
                tag="juiz_aceitas", max_tokens=8000, item=q["item"], validate=lambda d: validar_juiz(d, ids))
            for x in d["avaliacoes"]:
                m, c = mapa[x["id"]]
                vere[c][m] = x["veredito"]
        except Exception as exc:  # noqa: BLE001
            if not _filtrado(exc):
                print(f"[externos v3] {q['uid']}: {type(exc).__name__}: {str(exc)[:200]}", flush=True)
                return "falhou"      # tenta de novo na próxima execução
            status = "bloqueada"     # filtro do provedor: fica sem veredito, como no rejulgamento dos GPT
        atomic_json(self.arq(q["uid"]), {"uid": q["uid"], "chave": chave, "gabarito_sha256": C.sha(gab),
                                         "status": status, "candidatas": cand,
                                         "mapa": {i: list(v) for i, v in mapa.items()}, "vereditos": vere})
        return status


def vereditos(saida: Path = SAIDA) -> dict:
    """uid -> {"closed_book": {modelo: veredito}, "open_book": {...}} (lido por metricas_journal)."""
    out = {}
    if not Path(saida).is_dir():
        return out
    for a in Path(saida).glob("*.json"):
        r = read_json(a)
        if r and r.get("status") == "julgada":
            out[r["uid"]] = r["vereditos"]
    return out


def relatorio(qs: list[dict], resp: dict, saida: Path) -> str:
    vs = vereditos(saida)
    o = ["# Modelos externos no banco v3", "",
         f"Juiz: {MODELO_JUIZ}, prompt juiz_aceitas, contra o gabarito final. Questões julgadas: {len(vs)} de {len(qs)}.",
         "", "| Modelo | Sem contexto | Com contexto | Parciais sem / com |", "|---|---|---|---|"]
    for m in sorted(resp):
        lin = []
        for c in CONDICOES:
            v = [vs[q["uid"]][c].get(m) for q in qs if q["uid"] in vs]
            v = [x for x in v if x]
            lin.append((100 * sum(x == "correta" for x in v) / max(1, len(v)),
                        100 * sum(x == "parcial" for x in v) / max(1, len(v))))
        o.append(f"| {m} | {lin[0][0]:.1f}% | {lin[1][0]:.1f}% | {lin[0][1]:.1f}% / {lin[1][1]:.1f}% |")
    (Path(saida) / "EXTERNOS.md").write_text("\n".join(o) + "\n", encoding="utf-8")
    return "\n".join(o)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--modelos", default=",".join(EXTERNOS))
    ap.add_argument("--respostas", default=str(RESPOSTAS))
    ap.add_argument("--sem-conferencia", action="store_true", help="julga mesmo com mensagens divergentes")
    a = ap.parse_args(argv)
    qs = C.linhas(BANCO / "banco.jsonl")
    resp = carregar_respostas(Path(a.respostas), [m for m in a.modelos.split(",") if m])
    if not resp:
        print("[externos v3] nenhuma resposta completa; rode antes o responder na máquina com GPU", flush=True)
        return 1
    problemas = conferir(qs, resp, BANCO)
    for p in problemas:
        print(f"[externos v3] {p}", flush=True)
    if problemas and not a.sem_conferencia:
        print("[externos v3] parei antes de julgar; confira as respostas ou use --sem-conferencia", flush=True)
        return 1
    juiz = Juiz(SAIDA)
    print(f"[externos v3] {len(qs)} questões | modelos: {', '.join(sorted(resp))} | juiz {MODELO_JUIZ}", flush=True)
    cont = Counter()
    with ThreadPoolExecutor(max_workers=max(1, a.workers)) as ex:
        fut = [ex.submit(juiz.julgar, q, resp) for q in qs]
        for k, f in enumerate(as_completed(fut), 1):
            cont[f.result()] += 1
            if k % 500 == 0:
                print(f"[externos v3] {k}/{len(qs)} {dict(cont)}", flush=True)
    print(f"[externos v3] {dict(cont)}", flush=True)
    print(relatorio(qs, resp, SAIDA), flush=True)
    return 0 if cont["falhou"] == 0 else 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
