"""Tabelas LaTeX do artigo a partir de journal/metricas.json e texto.json (banco v3).

python pipeline/qa_research/experimento_ab/tabelas_journal.py <pasta journal> <saida.tex>
"""
import json
import sys
from pathlib import Path

J = Path(sys.argv[1])
r = json.loads((J / "metricas.json").read_text())
t = json.loads((J / "texto.json").read_text()) if (J / "texto.json").exists() else None
OUT = Path(sys.argv[2])

M = ["gpt-4-1-mini", "gpt-4-1", "gpt-5-mini", "gpt-5", "gpt-5-4"]
NM = {"gpt-4-1-mini": "GPT-4.1 mini", "gpt-4-1": "GPT-4.1", "gpt-5-mini": "GPT-5 mini", "gpt-5": "GPT-5",
      "gpt-5-4": "GPT-5.4$^\\dagger$"}
T = ["conceito", "mecanismo", "consequencia", "diagnostico", "decisao", "procedimento"]
TE = {"conceito": "Concept", "mecanismo": "Mechanism", "consequencia": "Consequence", "diagnostico": "Diagnosis",
      "decisao": "Decision", "procedimento": "Procedure"}
LV = ["facil", "media", "dificil"]
LE = {"facil": "Easy", "media": "Medium", "dificil": "Hard"}


def n(x):
    return f"{x:,}"


def p(x, c=1):
    return f"{x:.{c}f}"


o = []
f = r["funil"]
o += ["% ---------------- Table 4", r"\begin{tabular}{lrrr}", r"\toprule",
      r"Stage & Questions & Removed & Removal rate (\%) \\", r"\midrule"]
for e in f["etapas"]:
    o.append(f"{e['etapa']} & {n(e['questoes'])} & {'--' if e['removidas'] is None else n(e['removidas'])} & "
             f"{'--' if e['taxa_remocao'] is None else p(e['taxa_remocao'])} \\\\")
o += [r"\bottomrule", r"\end{tabular}", ""]

c = r["composicao"]
tipos = sorted(T, key=lambda k: -c["por_tipo"][k])
cog = r.get("cognitivo")
o += ["% ---------------- Table 5", r"\begin{tabular}{lrr@{\hspace{2em}}lrrrr}", r"\toprule",
      r"\multicolumn{3}{c}{(a) Question type} & \multicolumn{5}{c}{(b) Difficulty} \\",
      r" & & & & \multicolumn{2}{c}{Cognitive} & \multicolumn{2}{c}{Empirical} \\",
      r"Type & Questions & \% & Level & Questions & \% & Questions & \% \\", r"\midrule"]
for i, k in enumerate(tipos):
    lv = LV[i] if i < 3 else None
    cg = (f"{n(cog['nivel'][lv])} & {p(100 * cog['nivel'][lv] / cog['classificadas'])}" if cog and lv else
          ("TBD & TBD" if lv else " & "))
    em = f"{n(c['nivel_empirico'][lv])} & {p(100 * c['nivel_empirico'][lv] / c['n'])}" if lv else " & "
    o.append(f"{TE[k]} & {n(c['por_tipo'][k])} & {p(100 * c['por_tipo'][k] / c['n'])} & "
             f"{LE[lv] if lv else ''} & {cg} & {em} \\\\")
o += [r"\midrule", f"Total & {n(c['n'])} & 100.0 & Total & {n(c['n']) if cog else 'TBD'} & 100.0 & {n(c['n'])} & 100.0 \\\\",
      r"\bottomrule", r"\end{tabular}", ""]

for nome in ("teste", "banco"):
    d = r[nome]
    o += [f"% ---------------- Table 6 ({nome}, n = {d['n']})", r"\begin{tabular}{lccrrrr}", r"\toprule",
          r" & \multicolumn{3}{c}{Accuracy (\%)} & \multicolumn{3}{c}{F1 (\%)} \\",
          r"\cmidrule(lr){2-4}\cmidrule(lr){5-7}",
          r"Model & Closed-book & Open-book & $\Delta$ & Closed & Open & $\Delta$ \\", r"\midrule"]
    for m in M:
        x = d["modelos"][m]
        cb, ob = x["closed_book"], x["open_book"]
        if m == "gpt-5-4":
            o.append(r"\midrule")
        o.append(f"{NM[m]} & {p(cb['acc'])} ({p(cb['ic95'][0])}--{p(cb['ic95'][1])}) & {p(ob['acc'])} "
                 f"({p(ob['ic95'][0])}--{p(ob['ic95'][1])}) & +{p(x['delta'])} & {cb['f1']:.0f} & {ob['f1']:.0f} & "
                 f"+{x['delta_f1']:.0f} \\\\")
    o += [r"\bottomrule", r"\end{tabular}", ""]
    o += [f"% ---------------- Table 7 ({nome})", r"\begin{tabular}{l" + "c" * 6 + "}", r"\toprule",
          " & " + " & ".join(TE[k] for k in T) + r" \\",
          "Model & " + " & ".join(f"($n = {n(d['por_tipo'][k]['n'])}$)" for k in T) + r" \\", r"\midrule"]
    for m in M:
        o.append(f"{NM[m]} & " + " & ".join(
            f"{p(d['por_tipo'][k][m + '|closed_book']['acc'])} / {p(d['por_tipo'][k][m + '|open_book']['acc'])}"
            for k in T) + r" \\")
    o += [r"\midrule", r"Mean (four models)$^\ddagger$ & " + " & ".join(
        f"{p(d['por_tipo'][k]['media_independentes|closed_book'])} / {p(d['por_tipo'][k]['media_independentes|open_book'])}"
        for k in T) + r" \\", r"\bottomrule", r"\end{tabular}", ""]
    o += [f"% ---------------- Figure 5 data ({nome}), closed-book accuracy (%)",
          "% empirical: " + ", ".join(f"{LE[k]} n={d['por_nivel'][k]['n']}" for k in LV)]
    for m in M:
        o.append(f"% {NM[m]:<22} empirical " + " ".join(p(d['por_nivel'][k][m + '|closed_book']['acc']) for k in LV)
                 + ("   cognitive " + " ".join(p(d['por_cognitivo'][k][m + '|closed_book']['acc']) for k in LV)
                    if d.get("por_cognitivo") else ""))
    o.append("")

if t:
    b = t["banco_v3"]
    o += ["% ---------------- Figure 4: Final PetroQuest mean (v3 bank, 95% CI by resampling themes)",
          f"% surprisal (bits/token, all {b['surpresa']['n']} questions): {p(b['surpresa']['media'], 2)} "
          f"({p(b['surpresa']['ic95'][0], 2)}-{p(b['surpresa']['ic95'][1], 2)}); "
          f"25 per theme: {p(b['surpresa_amostra_25']['media'], 2)}",
          f"% rare words (% content words, Zipf<3): {p(b['raras']['media'])} ({p(b['raras']['ic95'][0])}-{p(b['raras']['ic95'][1])})",
          f"% answer overlap (% answer content lemmas in question): {p(b['sobreposicao']['media'])} "
          f"({p(b['sobreposicao']['ic95'][0])}-{p(b['sobreposicao']['ic95'][1])})",
          f"% Self-BLEU rarefied to {t['m_self_bleu_por_tema']} per theme: {p(b['self_bleu_rarefeito'], 2)}; "
          f"full themes: {p(b['self_bleu_tema_completo'], 2)}",
          f"% Vendi (sum over themes): {p(b.get('vendi', float('nan')))}"]
OUT.write_text("\n".join(o) + "\n")
print(OUT)
