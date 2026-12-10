"""Genera assets/project-level.svg: le fasi del livello progetto come tabella a colonne, e l'Adozione che le sostituisce.
Uso: python3 assets/src/project-level.py assets/project-level.svg
"""
import sys

W = 1000
M, TOP = 24, 16
LW = 96                             # colonna delle etichette di riga
AG, SG = 22, 44                     # spazio con freccia tra le fasi, spazio del separatore "oppure"
CW = (W - 2 * M - LW - 2 * AG - SG) / 4
PAD = 14
HEAD_H = 66
LINE, SKILL_LINE = 18, 19
CHIP_H, CHIP_GAP = 22, 6
CHAR_W, SANS_W = 6.6, 6.3           # larghezza media carattere: mono 11px, sans 12px

cols = [
    dict(n="01", name="Ideazione", tag="facoltativa", k="p",
         do=["Si esplora l'idea: prima si", "allarga il campo (problema,", "alternative, strumenti), poi", "si sceglie una direzione."],
         skills=["/brainstorm-idea", "/research", "/grill-me"],
         files=["IDEA.md"]),
    dict(n="02", name="Setup", tag=None, k="p",
         do=["Si prepara il contenitore."],
         skills=["/setup-project"],
         files=["la repo", "AGENTS.md minimo"]),
    dict(n="03", name="Scheletro", tag="due sessioni", k="p",
         do=["Prima componenti e stack,", "poi l'ordine di costruzione."],
         skills=["/design-architecture", "/prototype", "/plan-roadmap", "/update-agents-md"],
         files=["ARCHITECTURE.md", "GLOSSARY.md", "docs/adr/", "ROADMAP.md", "AGENTS.md completo"]),
    dict(n=None, name="Adozione", tag="progetto già avviato", k="a",
         do=["Si porta nel workflow un", "progetto già avviato, un", "documento per sessione, sul", "branch adopt-workflow."],
         skills=["/adopt-workflow"],
         files=["ADOPTION.md"], note=["poi gli stessi documenti", "delle tre fasi"]),
]

DO_H = 22 + max(len(c["do"]) for c in cols) * LINE
SK_H = 20 + max(len(c["skills"]) for c in cols) * SKILL_LINE
FI_H = 18 + max(len(c["files"]) * (CHIP_H + CHIP_GAP) + len(c.get("note", [])) * LINE for c in cols)
ROWS = [("COSA SI FA", DO_H), ("SKILL", SK_H), ("PRODUCE", FI_H)]
H = TOP + HEAD_H + DO_H + SK_H + FI_H + TOP

xs = []
x = M + LW
for i in range(4):
    xs.append(x)
    x += CW + (AG if i < 2 else SG)

o = []
a = o.append

a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H:.0f}" width="{W}" height="{H:.0f}" role="img" aria-labelledby="title desc">')
a('<title id="title">Il livello progetto: Ideazione, Setup, Scheletro, oppure Adozione</title>')
a('<desc id="desc">' + ' '.join(
    f'{c["name"]}{" (" + c["tag"] + ")" if c["tag"] else ""}: {" ".join(c["do"])} '
    f'Skill: {", ".join(c["skills"])}. Produce: {", ".join(c["files"])}{" " + " ".join(c["note"]) if c.get("note") else ""}.'
    for c in cols[:3]) +
  f' Oppure, per un progetto già avviato, l\'Adozione al posto delle tre fasi: {" ".join(cols[3]["do"])} '
  f'Skill: /adopt-workflow. Produce: ADOPTION.md, poi gli stessi documenti delle tre fasi.</desc>')
a('''<style>
  .t{fill:#1f2328}.m{fill:#59636e}
  .p{fill:#eef0ff;stroke:#5b5bd6}.pt{fill:#5b5bd6}.pl{stroke:#5b5bd6;fill:none}
  .a{fill:#ffeff7;stroke:#bf3989}.at{fill:#bf3989}.al{stroke:#bf3989;fill:none}
  .chip{fill:#ffffff}
  .sep{stroke:#d0d7de}.div{stroke:#8c959f}
  text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}
  .mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
  @media (prefers-color-scheme:dark){
    .t{fill:#e6edf3}.m{fill:#9198a1}
    .p{fill:#1d1f3d;stroke:#8f90f5}.pt{fill:#a5a6ff}.pl{stroke:#a5a6ff}
    .a{fill:#2d1526;stroke:#db61a2}.at{fill:#db61a2}.al{stroke:#db61a2}
    .chip{fill:#0d1117}
    .sep{stroke:#30363d}.div{stroke:#6e7681}
  }
</style>''')
a('<defs><marker id="ah" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
  '<path d="M0,0 L10,5 L0,10 z" class="pt"/></marker></defs>')

# etichette di riga e linee di separazione
y = TOP + HEAD_H
for label, h in ROWS:
    a(f'<text x="{M}" y="{y+24:.1f}" class="m" font-size="11" font-weight="700" letter-spacing="1.2">{label}</text>')
    a(f'<path d="M{M} {y:.1f} H{W-M}" class="sep" stroke-width="1"/>')
    y += h

for i, c in enumerate(cols):
    k, x = c["k"], xs[i]
    a(f'<rect x="{x:.1f}" y="{TOP}" width="{CW:.1f}" height="{H-2*TOP:.1f}" rx="13" class="{k}" stroke-width="1.5"/>')
    ry = TOP + HEAD_H
    for _, h in ROWS:
        a(f'<path d="M{x+1:.1f} {ry:.1f} H{x+CW-1:.1f}" class="{k}l" stroke-width="1" opacity=".35"/>')
        ry += h
    tx = x + PAD
    if c["n"]:
        a(f'<text x="{tx:.1f}" y="{TOP+24}" class="{k}t" font-size="11.5" font-weight="700" letter-spacing="1">{c["n"]}</text>')
    else:
        a(f'<text x="{tx:.1f}" y="{TOP+24}" class="{k}t" font-size="11.5" font-weight="700" letter-spacing="1">OPPURE</text>')
    a(f'<text x="{tx:.1f}" y="{TOP+45}" class="t" font-size="16.5" font-weight="700">{c["name"]}</text>')
    if c["tag"]:
        a(f'<text x="{tx:.1f}" y="{TOP+60}" class="m" font-size="11.5">{c["tag"]}</text>')

    y = TOP + HEAD_H
    for j, line in enumerate(c["do"]):
        a(f'<text x="{tx:.1f}" y="{y+24+j*LINE:.1f}" class="t" font-size="12">{line}</text>')
    y += DO_H
    for j, s in enumerate(c["skills"]):
        a(f'<text x="{tx:.1f}" y="{y+24+j*SKILL_LINE:.1f}" class="{k}t mono" font-size="11.5" font-weight="600">{s}</text>')
    y += SK_H
    cy = y + 12
    for f in c["files"]:
        mono = ".md" in f or "/" in f
        w = len(f) * (CHAR_W if mono else SANS_W) + 18
        a(f'<rect x="{tx:.1f}" y="{cy:.1f}" width="{w:.1f}" height="{CHIP_H}" rx="6" class="chip {k}l" stroke-width="1.1"/>')
        a(f'<text x="{tx+9:.1f}" y="{cy+15:.1f}" class="t{" mono" if mono else ""}" font-size="{11 if mono else 12}">{f}</text>')
        cy += CHIP_H + CHIP_GAP
    for j, line in enumerate(c.get("note", [])):
        a(f'<text x="{tx:.1f}" y="{cy+12+j*LINE:.1f}" class="m" font-size="12">{line}</text>')

# frecce tra le fasi
ay = TOP + 40
for i in range(2):
    x0 = xs[i] + CW
    a(f'<path d="M{x0+3:.1f} {ay} H{x0+AG-3:.1f}" class="pl" stroke-width="1.6" marker-end="url(#ah)"/>')

# separatore prima dell'Adozione
sx = xs[2] + CW + SG / 2
a(f'<path d="M{sx:.1f} {TOP} V{H-TOP:.1f}" class="div" stroke-width="1.4" stroke-dasharray="5 5"/>')

a('</svg>')
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(o) + '\n')
