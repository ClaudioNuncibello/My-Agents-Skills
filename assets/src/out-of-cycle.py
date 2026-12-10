"""Genera assets/out-of-cycle.svg: le quattro procedure fuori ciclo come tabella a colonne.
Uso: python3 assets/src/out-of-cycle.py assets/out-of-cycle.svg
"""
import sys

W = 1000
M, TOP = 24, 16
LW = 96                             # colonna delle etichette di riga
AG = 22                             # spazio tra le colonne
CW = (W - 2 * M - LW - 3 * AG) / 4
PAD = 14
HEAD_H = 52
LINE, SKILL_LINE = 18, 19
CHIP_H, CHIP_GAP = 22, 6
CHAR_W = 6.6                        # larghezza media carattere mono 11px

cols = [
    dict(name="Handoff",
         when=["Devo fermarmi a metà", "di una fase."],
         skills=["/handoff"], files=["HANDOFF.md"]),
    dict(name="Bug",
         when=["Un comportamento già", "su main è sbagliato."],
         skills=["/diagnosing-bugs", "/tdd"], files=["BUG.md"]),
    dict(name="Skill di progetto",
         when=["Ripeto all'agente le", "stesse istruzioni."],
         skills=["/compact-skill-creator"], files=["SKILL.md"]),
    dict(name="Review a occhi freschi",
         when=["Voglio un controllo", "indipendente su un branch,", "un documento o del codice."],
         skills=["/fresh-eyes-review"], files=["REVIEW.md"]),
]

WHEN_H = 22 + max(len(c["when"]) for c in cols) * LINE
SK_H = 20 + max(len(c["skills"]) for c in cols) * SKILL_LINE
FI_H = 18 + max(len(c["files"]) for c in cols) * (CHIP_H + CHIP_GAP)
ROWS = [("QUANDO", WHEN_H), ("SKILL", SK_H), ("PRODUCE", FI_H)]
H = TOP + HEAD_H + WHEN_H + SK_H + FI_H + TOP

o = []
a = o.append

a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H:.0f}" width="{W}" height="{H:.0f}" role="img" aria-labelledby="title desc">')
a('<title id="title">Le procedure fuori ciclo: Handoff, Bug, Skill di progetto, Review a occhi freschi</title>')
a('<desc id="desc">' + ' '.join(
    f'{c["name"]}: quando {" ".join(c["when"])[0].lower() + " ".join(c["when"])[1:]} '
    f'Skill: {", ".join(c["skills"])}. Produce: {", ".join(c["files"])}.'
    for c in cols) + '</desc>')
a('''<style>
  .t{fill:#1f2328}.m{fill:#59636e}
  .o{fill:#fff6e5;stroke:#c98a1e}.ot{fill:#b07414}.ol{stroke:#c98a1e;fill:none}
  .chip{fill:#ffffff}
  .sep{stroke:#d0d7de}
  text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}
  .mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
  @media (prefers-color-scheme:dark){
    .t{fill:#e6edf3}.m{fill:#9198a1}
    .o{fill:#33270f;stroke:#e0a540}.ot{fill:#f0b95a}.ol{stroke:#e0a540}
    .chip{fill:#0d1117}
    .sep{stroke:#30363d}
  }
</style>''')

y = TOP + HEAD_H
for label, h in ROWS:
    a(f'<text x="{M}" y="{y+24:.1f}" class="m" font-size="11" font-weight="700" letter-spacing="1.2">{label}</text>')
    a(f'<path d="M{M} {y:.1f} H{W-M}" class="sep" stroke-width="1"/>')
    y += h

for i, c in enumerate(cols):
    x = M + LW + i * (CW + AG)
    a(f'<rect x="{x:.1f}" y="{TOP}" width="{CW:.1f}" height="{H-2*TOP:.1f}" rx="13" class="o" stroke-width="1.5"/>')
    ry = TOP + HEAD_H
    for _, h in ROWS:
        a(f'<path d="M{x+1:.1f} {ry:.1f} H{x+CW-1:.1f}" class="ol" stroke-width="1" opacity=".35"/>')
        ry += h
    tx = x + PAD
    a(f'<text x="{tx:.1f}" y="{TOP+33}" class="t" font-size="16.5" font-weight="700">{c["name"]}</text>')

    y = TOP + HEAD_H
    for j, line in enumerate(c["when"]):
        a(f'<text x="{tx:.1f}" y="{y+24+j*LINE:.1f}" class="t" font-size="12">{line}</text>')
    y += WHEN_H
    for j, s in enumerate(c["skills"]):
        a(f'<text x="{tx:.1f}" y="{y+24+j*SKILL_LINE:.1f}" class="ot mono" font-size="11.5" font-weight="600">{s}</text>')
    y += SK_H
    cy = y + 12
    for f in c["files"]:
        w = len(f) * CHAR_W + 18
        a(f'<rect x="{tx:.1f}" y="{cy:.1f}" width="{w:.1f}" height="{CHIP_H}" rx="6" class="chip ol" stroke-width="1.1"/>')
        a(f'<text x="{tx+9:.1f}" y="{cy+15:.1f}" class="t mono" font-size="11">{f}</text>')
        cy += CHIP_H + CHIP_GAP

a('</svg>')
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(o) + '\n')
