"""Contagem, só de leitura, das questões que já completaram a geração final v3: geradas, aprovadas pelo auditor e pela
sustentação e mantidas pela deduplicação (as que entram no banco), por origem (geração principal e cada loop) e por
tipo. Pode rodar com a geração em andamento: não escreve nada nem chama modelos.

    python -m pipeline.qa_research.experimento_ab.contagem_v3
"""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

from . import comum as C

SAIDA = C.ROOT / "pipeline" / "qa_research" / "relatorios" / "geracao_final_v3"
CONFIG = "retro_sem_memoria"
TIPOS = ("conceito", "mecanismo", "consequencia", "diagnostico", "procedimento", "decisao")


def _ler(p: Path):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001 - arquivo sendo escrito agora ou corrompido: fica de fora desta contagem
        return None


def mantidas(pasta_dedup: Path) -> list[str]:
    """uids que a deduplicação manteve: decididas como novas ou substitutas, menos as redundantes e as substituídas."""
    decididas, removidas = [], set()
    for p in sorted(pasta_dedup.glob("*/*.json")):
        d = _ler(p)
        if not d:
            continue
        decididas.append(d["uid"])
        if d["decisao"] == "redundante":
            removidas.add(d["uid"])
        elif d["decisao"] == "substitui":
            removidas.add(d["substituida"])
    return [u for u in decididas if u not in removidas]


def tipo(saida: Path, uid: str, cache: dict) -> str:
    """Tipo declarado pelo gerador (todas as configurações da geração final usam regras); sem ele, o do auditor."""
    c, item, foco, visita, k = uid.split(":")
    arq = saida / c / "geracao" / f"{item}_{foco}_{visita}.json"
    if arq not in cache:
        cache[arq] = _ler(arq) if arq.exists() else None
    d = cache[arq]
    try:
        t = d["questoes"][int(k) - 1].get("tipo")
    except Exception:  # noqa: BLE001
        t = None
    if not t:
        aud = _ler(saida / c / "auditoria" / f"{uid.replace(':', '_')}.json") or {}
        t = aud.get("tipo_sugerido")
    return t or "?"


def contar(saida: Path = SAIDA) -> dict:
    us = mantidas(saida / CONFIG / "dedup_validas")
    cache: dict = {}
    por = defaultdict(Counter)
    for u in us:
        por[u.split(":")[0]][tipo(saida, u, cache)] += 1
    return {o: dict(c) for o, c in por.items()}


def tabela(por: dict) -> str:
    ordem = sorted(por, key=lambda o: (o != CONFIG, o))
    tipos = [t for t in TIPOS if any(t in por[o] for o in por)] + sorted(
        {t for o in por for t in por[o]} - set(TIPOS))
    nome = lambda o: "principal" if o == CONFIG else o.removeprefix("loop_")  # noqa: E731
    larg = max([len("origem"), *(len(nome(o)) for o in ordem)])
    cab = f"{'origem':{larg}s} " + " ".join(f"{t[:12]:>12s}" for t in tipos) + f" {'total':>7s}"
    linhas = [cab, "-" * len(cab)]
    tot = Counter()
    for o in ordem:
        tot.update(por[o])
        linhas.append(f"{nome(o):{larg}s} " + " ".join(f"{por[o].get(t, 0):12d}" for t in tipos)
                      + f" {sum(por[o].values()):7d}")
    n = sum(tot.values())
    linhas += ["-" * len(cab), f"{'TOTAL':{larg}s} " + " ".join(f"{tot.get(t, 0):12d}" for t in tipos) + f" {n:7d}",
               f"{'%':{larg}s} " + " ".join(f"{100 * tot.get(t, 0) / max(n, 1):11.1f}%" for t in tipos)]
    return "\n".join(linhas)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--saida", type=Path, default=SAIDA)
    a = ap.parse_args()
    if not (a.saida / CONFIG / "dedup_validas").is_dir():
        raise SystemExit(f"Sem deduplicação em {a.saida / CONFIG / 'dedup_validas'}")
    print("Questões válidas (auditor e sustentação) mantidas pela deduplicação, por origem e tipo:\n")
    print(tabela(contar(a.saida)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
