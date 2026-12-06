"""Genera assets/principles.svg: i 4 principi trasversali in una griglia 2x2.
Uso: python3 assets/src/principles.py assets/principles.svg
"""
import sys

W, H = 1000, 330
CW, CH = 440, 134       # card
GX, GY = 40, 24         # gap tra card
X0, Y0 = (W - 2 * CW - GX) // 2, 20

cards = [
    ("Ogni fase finisce con un file",
     ["La fase successiva riparte da quel file,", "non dalla memoria della chat."], "doc"),
    ("Gate umano",
     ["Si passa alla fase successiva solo dopo", "la mia approvazione esplicita."], "gate"),
    ("Mai tirare a indovinare",
     ["Prima si legge il codice;", "se il dubbio resta, si chiede."], "search"),
    ("Gli errori diventano lezioni",
     ["Quando correggo l'agente, la correzione", "diventa una regola o una skill."], "loop"),
]

def icon(kind, cx, cy):
    """Icone semplici a tratto, centrate in (cx, cy), circa 34x34."""
    s = 'class="ic" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
    if kind == "doc":
        return (f'<path d="M{cx-11} {cy-16} H{cx+4} L{cx+12} {cy-8} V{cy+16} H{cx-11} Z" {s}/>'
                f'<path d="M{cx+4} {cy-16} V{cy-8} H{cx+12}" {s}/>'
                f'<path d="M{cx-5} {cy} H{cx+6} M{cx-5} {cy+7} H{cx+6}" {s}/>')
    if kind == "gate":
        return (f'<circle cx="{cx}" cy="{cy}" r="16" {s}/>'
                f'<path d="M{cx-7} {cy+1} L{cx-2} {cy+6} L{cx+8} {cy-6}" {s}/>')
    if kind == "search":
        return (f'<circle cx="{cx-4}" cy="{cy-4}" r="11" {s}/>'
                f'<path d="M{cx+4} {cy+4} L{cx+14} {cy+14}" {s}/>'
                f'<path d="M{cx-7.5} {cy-7.5} Q{cx-7.5} {cy-11} {cx-4} {cy-11} Q{cx-0.5} {cy-11} {cx-0.5} {cy-7.5} '
                f'Q{cx-0.5} {cy-5} {cx-4} {cy-3.5} V{cy-1.5}" {s}/>'
                f'<circle cx="{cx-4}" cy="{cy+2.5}" r="0.6" {s}/>')
    if kind == "loop":
        return (f'<path d="M{cx+13} {cy-4} A14 14 0 1 0 {cx+11} {cy+9}" {s}/>'
                f'<path d="M{cx+15} {cy-13} L{cx+13} {cy-4} L{cx+4} {cy-6}" {s}/>'
                f'<path d="M{cx} {cy-6} V{cy+3} M{cx} {cy+8} V{cy+8.5}" {s}/>')
    raise ValueError(kind)

o = []
a = o.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="title desc">')
a('<title id="title">I quattro principi del workflow</title>')
a('<desc id="desc">' + ' '.join(f'{i+1}. {t}: {" ".join(l)}' for i, (t, l, _) in enumerate(cards)) + '</desc>')
a('''<style>
  .t{fill:#1f2328}.m{fill:#59636e}
  .card{fill:#f6f8fa;stroke:#d0d7de}
  .badge{fill:#eef0ff;stroke:#5b5bd6}.num{fill:#5b5bd6}
  .ic{stroke:#5b5bd6;fill:none}
  text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}
  @media (prefers-color-scheme:dark){
    .t{fill:#e6edf3}.m{fill:#9198a1}
    .card{fill:#161b22;stroke:#30363d}
    .badge{fill:#1d1f3d;stroke:#8f90f5}.num{fill:#a5a6ff}
    .ic{stroke:#a5a6ff}
  }
</style>''')

for i, (title, lines, kind) in enumerate(cards):
    x = X0 + (i % 2) * (CW + GX)
    y = Y0 + (i // 2) * (CH + GY)
    a(f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="16" class="card" stroke-width="1.2"/>')
    icx, icy = x + 58, y + CH / 2
    a(f'<circle cx="{icx}" cy="{icy}" r="34" class="badge" stroke-width="1.4"/>')
    a(icon(kind, icx, icy))
    tx = x + 116
    a(f'<text x="{tx}" y="{y+40}" class="num" font-size="12" font-weight="700" letter-spacing="1.5">{i+1:02d}</text>')
    a(f'<text x="{tx}" y="{y+64}" class="t" font-size="17" font-weight="650">{title}</text>')
    for j, line in enumerate(lines):
        a(f'<text x="{tx}" y="{y+90+j*20}" class="m" font-size="14">{line}</text>')

a('</svg>')
open(sys.argv[1], 'w').write('\n'.join(o) + '\n')
