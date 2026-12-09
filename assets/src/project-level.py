"""Genera assets/project-level.svg: le tre fasi del livello progetto affiancate, e sotto l'Adozione che le sostituisce.
Uso: python3 assets/src/project-level.py assets/project-level.svg
"""
import sys

W, CARD_H = 1000, 518
BAND_Y, BAND_H = 16 + CARD_H + 26, 150
H = BAND_Y + BAND_H + 16
M, G = 24, 26                       # margine esterno, spazio tra colonne
CW = (W - 2 * M - 2 * G) / 3        # larghezza colonna
PAD = 20
CHIP_H, CHAR_W = 26, 6.95           # chip dei file, larghezza media di un carattere mono 11.5px

o = []
a = o.append

cols = [
    dict(n="01", name="Ideazione", tag="facoltativa", dashed=True,
         q=["Cosa voglio costruire,", "e perché?"],
         bullets=["Esploro problema, contesto, alternative",
                  "Cerco strumenti che non conosco",
                  "Scelgo una direzione"],
         files=["IDEA.md", "appunti di esplorazione"], schema="diverge"),
    dict(n="02", name="Setup", tag=None, dashed=False,
         q=["Dove vivrà il progetto?", ""],
         bullets=["Creo la repo",
                  "AGENTS.md minimo"],
         files=["AGENTS.md"], schema="tree"),
    dict(n="03", name="Scheletro", tag="due sessioni", dashed=False,
         q=["Di quali parti è fatto,", "e in che ordine le costruisco?"],
         bullets=["Intervista su componenti e stack",
                  "Glossario e decisioni (ADR)",
                  "Prototipo, se serve",
                  "Roadmap in una sessione nuova"],
         files=["ARCHITECTURE.md", "ROADMAP.md", "GLOSSARY.md", "docs/adr/", "AGENTS.md completo"],
         schema="skeleton"),
]

a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="title desc">')
a('<title id="title">Il livello progetto: Ideazione, Setup, Scheletro</title>')
a('<desc id="desc">' + ' '.join(
    f'{c["name"]}: {" ".join(c["q"]).strip()} {"; ".join(c["bullets"])}. Produce {", ".join(c["files"])}.'
    for c in cols) + ' Oppure, per un progetto già avviato, l\'Adozione al posto delle tre fasi, sul branch adopt-workflow: '
  'mappa (docs/ diventa docs-legacy/, i vecchi documenti confrontati con il codice), un documento per sessione, chiusura con review e decisione sugli originali. '
  'Produce ADOPTION.md, temporaneo, e gli stessi documenti delle tre fasi.</desc>')
a('''<style>
  .t{fill:#1f2328}.m{fill:#59636e}
  .card{fill:#f6f8fa;stroke:#d0d7de}
  .cardd{fill:#f6f8fa;stroke:#5b5bd6}
  .p{fill:#eef0ff;stroke:#5b5bd6}.pt{fill:#5b5bd6}.pl{stroke:#5b5bd6;fill:none}
  .soft{fill:#5b5bd6;opacity:.07}
  .sep{stroke:#d0d7de}
  text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}
  .mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
  @media (prefers-color-scheme:dark){
    .t{fill:#e6edf3}.m{fill:#9198a1}
    .card{fill:#161b22;stroke:#30363d}
    .cardd{fill:#161b22;stroke:#8f90f5}
    .p{fill:#1d1f3d;stroke:#8f90f5}.pt{fill:#a5a6ff}.pl{stroke:#a5a6ff}
    .soft{fill:#a5a6ff;opacity:.10}
    .sep{stroke:#30363d}
  }
</style>''')
a('''<defs><marker id="ah" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="pt"/></marker></defs>''')

TOP = 16
SY = 128          # inizio schema (relativo alla card)
SH = 120          # altezza schema
BY = SY + SH + 26 # inizio bullet
FY = BY + 4 * 24 + 22  # inizio file

def schema_diverge(x, y, w):
    lx, rx, cy = x + 14, x + w - 70, y + SH / 2 - 6
    mx = (lx + rx) / 2
    a(f'<path d="M{lx} {cy} Q{mx} {cy-104} {rx} {cy} Q{mx} {cy+104} {lx} {cy} Z" class="soft"/>')
    ys = [-40, -20, 0, 20, 40]
    for dy in ys:
        a(f'<path d="M{lx} {cy} L{mx} {cy+dy} L{rx} {cy}" class="pl" stroke-width="1.3" opacity=".75"/>')
    for dy in ys:
        a(f'<circle cx="{mx}" cy="{cy+dy}" r="4.5" class="p" stroke-width="1.4"/>')
    a(f'<circle cx="{lx}" cy="{cy}" r="3.5" class="pt"/>')
    # documento finale
    dx, dy = rx + 12, cy - 18
    a(f'<path d="M{dx} {dy} H{dx+20} L{dx+28} {dy+8} V{dy+36} H{dx} Z" class="p" stroke-width="1.5"/>')
    a(f'<path d="M{dx+20} {dy} V{dy+8} H{dx+28}" class="pl" stroke-width="1.5"/>')
    a(f'<path d="M{rx+1} {cy} H{dx-3}" class="pl" stroke-width="1.5" marker-end="url(#ah)"/>')
    a(f'<text x="{(lx+mx)/2}" y="{y+SH+2}" text-anchor="middle" class="m" font-size="12">diverge</text>')
    a(f'<text x="{(mx+rx)/2}" y="{y+SH+2}" text-anchor="middle" class="m" font-size="12">converge</text>')

def schema_tree(x, y, w):
    lines = [("progetto/", ""), ("├─ .git/", "repo"), ("└─ AGENTS.md", "minimo")]
    bx, by, bw, bh = x + 8, y + 6, w - 16, SH - 14
    a(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="10" class="p" stroke-width="1.3"/>')
    for i, (l, note) in enumerate(lines):
        ty = by + 28 + i * 22
        a(f'<text x="{bx+16}" y="{ty}" class="t mono" font-size="12.5">{l}</text>')
        if note:
            a(f'<text x="{bx+bw-14}" y="{ty}" text-anchor="end" class="m" font-size="11.5">{note}</text>')

def schema_skeleton(x, y, w):
    # componenti
    bw_, bh_ = 54, 24
    comps = [(x + 10, y + 14, "A"), (x + 10, y + 74, "B"), (x + 84, y + 44, "C")]
    centers = [(cx + bw_ / 2, cy + bh_ / 2) for cx, cy, _ in comps]
    for (x1, y1), (x2, y2) in [(centers[0], centers[2]), (centers[1], centers[2]), (centers[0], centers[1])]:
        a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="pl" stroke-width="1.3" opacity=".7"/>')
    for cx, cy, l in comps:
        a(f'<rect x="{cx}" y="{cy}" width="{bw_}" height="{bh_}" rx="6" class="p" stroke-width="1.4"/>')
        a(f'<text x="{cx+bw_/2}" y="{cy+16.5}" text-anchor="middle" class="t mono" font-size="11.5">{l}</text>')
    a(f'<text x="{x+64}" y="{y+SH+2}" text-anchor="middle" class="m" font-size="12">architettura</text>')
    # freccia
    ax1, ax2, ay = x + 148, x + 168, y + 56
    a(f'<path d="M{ax1} {ay} H{ax2}" class="pl" stroke-width="1.5" marker-end="url(#ah)"/>')
    # roadmap
    rx = x + 176
    for i, l in enumerate(["m01", "m02", "m03"]):
        ry = y + 20 + i * 28
        a(f'<rect x="{rx}" y="{ry}" width="13" height="13" rx="3" class="p" stroke-width="1.4"/>')
        a(f'<text x="{rx+21}" y="{ry+11}" class="t mono" font-size="12">{l}</text>')
    a(f'<text x="{rx+28}" y="{y+SH+2}" text-anchor="middle" class="m" font-size="12">roadmap</text>')

schemas = dict(diverge=schema_diverge, tree=schema_tree, skeleton=schema_skeleton)

for i, c in enumerate(cols):
    x = M + i * (CW + G)
    y = TOP
    ch = CARD_H
    dash = ' stroke-dasharray="6 4"' if c["dashed"] else ''
    a(f'<rect x="{x:.1f}" y="{y}" width="{CW:.1f}" height="{ch}" rx="16" class="{"cardd" if c["dashed"] else "card"}" stroke-width="1.3"{dash}/>')
    ix = x + PAD
    iw = CW - 2 * PAD
    a(f'<text x="{ix:.1f}" y="{y+34}" class="pt" font-size="12" font-weight="700" letter-spacing="1.5">{c["n"]}</text>')
    a(f'<text x="{ix:.1f}" y="{y+58}" class="t" font-size="19" font-weight="700">{c["name"]}'
      + (f'<tspan class="m" font-size="12.5" font-weight="400" dx="9">{c["tag"]}</tspan>' if c["tag"] else '') + '</text>')
    for j, q in enumerate(c["q"]):
        if q:
            a(f'<text x="{ix:.1f}" y="{y+86+j*19}" class="m" font-size="14" font-style="italic">{q}</text>')
    schemas[c["schema"]](ix, y + SY, iw)
    a(f'<line x1="{ix:.1f}" y1="{y+BY-16}" x2="{ix+iw:.1f}" y2="{y+BY-16}" class="sep" stroke-width="1"/>')
    for j, b in enumerate(c["bullets"]):
        by = y + BY + 8 + j * 24
        a(f'<circle cx="{ix+4:.1f}" cy="{by-4.5}" r="2.6" class="pt"/>')
        a(f'<text x="{ix+16:.1f}" y="{by}" class="t" font-size="13.5">{b}</text>')
    # file prodotti
    a(f'<text x="{ix:.1f}" y="{y+FY}" class="m" font-size="11.5" font-weight="700" letter-spacing="1.2">PRODUCE</text>')
    cx, cy = ix, y + FY + 12
    for f in c["files"]:
        mono = not f.startswith("appunti")
        cw = len(f) * (CHAR_W if mono else 6.4) + 24
        if cx + cw > ix + iw + 0.5:
            cx, cy = ix, cy + CHIP_H + 8
        a(f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{cw:.1f}" height="{CHIP_H}" rx="7" class="p" stroke-width="1.2"/>')
        a(f'<text x="{cx+12:.1f}" y="{cy+17.5:.1f}" class="t{" mono" if mono else ""}" font-size="{11.5 if mono else 12}">{f}</text>')
        cx += cw + 8

# adozione: l'alternativa alle tre fasi
bx, by, bw = M, BAND_Y, W - 2 * M
a(f'<rect x="{bx}" y="{by}" width="{bw}" height="{BAND_H}" rx="16" class="card" stroke-width="1.3"/>')
ix = bx + PAD
a(f'<text x="{ix}" y="{by+30}" class="pt" font-size="12" font-weight="700" letter-spacing="1.5">OPPURE</text>')
a(f'<text x="{ix}" y="{by+56}" class="t" font-size="19" font-weight="700">Adozione</text>')
a(f'<text x="{ix}" y="{by+82}" class="m" font-size="14" font-style="italic">Il progetto ha già</text>')
a(f'<text x="{ix}" y="{by+101}" class="m" font-size="14" font-style="italic">codice e documenti?</text>')
steps = [("Mappa", "docs/ diventa docs-legacy/"), ("Scrittura", "un documento per sessione"),
         ("Chiusura", "review, poi gli originali")]
SX, SW, SG = ix + 240, 196, 42
for k, (name, desc) in enumerate(steps):
    sx = SX + k * (SW + SG)
    a(f'<rect x="{sx}" y="{by+22}" width="{SW}" height="58" rx="10" class="p" stroke-width="1.3"/>')
    a(f'<text x="{sx+14}" y="{by+45}" class="t" font-size="14.5" font-weight="650">{name}</text>')
    a(f'<text x="{sx+14}" y="{by+66}" class="m" font-size="12.5">{desc}</text>')
    if k:
        a(f'<path d="M{sx-SG+5} {by+51} H{sx-5}" class="pl" stroke-width="1.6" marker-end="url(#ah)"/>')
a(f'<line x1="{SX}" y1="{by+98}" x2="{bx+bw-PAD}" y2="{by+98}" class="sep" stroke-width="1"/>')
a(f'<text x="{SX}" y="{by+125}" class="m" font-size="11.5" font-weight="700" letter-spacing="1.2">PRODUCE</text>')
cx = SX + 74
for f, mono in (("ADOPTION.md", True), ("gli stessi documenti delle tre fasi", False)):
    cw = len(f) * (CHAR_W if mono else 6.0) + 24
    a(f'<rect x="{cx:.1f}" y="{by+108}" width="{cw:.1f}" height="{CHIP_H}" rx="7" class="p" stroke-width="1.2"/>')
    a(f'<text x="{cx+12:.1f}" y="{by+125.5}" class="t{" mono" if mono else ""}" font-size="{11.5 if mono else 12}">{f}</text>')
    cx += cw + 8
a(f'<text x="{bx+bw-PAD}" y="{by+125}" text-anchor="end" class="m mono" font-size="11.5">branch adopt-workflow</text>')

# frecce tra colonne
for i in range(2):
    gx = M + (i + 1) * CW + i * G
    a(f'<path d="M{gx+5:.1f} {TOP+52} H{gx+G-4:.1f}" class="pl" stroke-width="1.8" marker-end="url(#ah)"/>')

a('</svg>')
open(sys.argv[1], 'w').write('\n'.join(o) + '\n')
