"""Genera assets/cycle.svg: il ciclo per ogni milestone, con skill, file, gate, ritorni e sotto-ciclo di Act.
Uso: python3 assets/src/cycle.py assets/cycle.svg
"""
import math, sys

W, H = 1000, 790
CX, CY, R = 420, 395, 270
BW = 220
CHAR = 6.6                     # larghezza media carattere mono 11px
SKILL_H = 18                   # altezza di una riga /skill

o = []
a = o.append

nodes = [  # nome, skill, file, angolo
    ("Refine", ["/refine-milestone"], ["REQUIREMENTS.md"], -90),
    ("Plan", ["/create-implementation-plan", "/split-plan-tasks"], ["PLAN.md"], -18),
    ("Act", ["/execute-plan-tasks"], ["codice", "DECISIONS.md"], 54),
    ("Consolidate", ["/self-review"], ["SELF-REVIEW.md"], 126),
    ("Learn", ["/close-milestone"], ["ROADMAP.md", "merge su main"], 198),
]

def bh(node):
    return 80 + len(node[1]) * SKILL_H

def pt(deg, r=R):
    t = math.radians(deg)
    return CX + r * math.cos(t), CY + r * math.sin(t)

centers = [pt(n[3]) for n in nodes]
heights = [bh(n) for n in nodes]

def inside(x, y, c, h, pad=8):
    return abs(x - c[0]) < BW / 2 + pad and abs(y - c[1]) < h / 2 + pad

def gap(deg, c, h, d):
    g = 0.0
    while inside(*pt(deg + d * g), c, h):
        g += 0.25
    return g

a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="title desc">')
a('<title id="title">Il ciclo per ogni milestone</title>')
a('<desc id="desc">Il ciclo prende la milestone corrente da ROADMAP.md. '
  'Refine: /refine-milestone, produce REQUIREMENTS.md. Plan: /create-implementation-plan e /split-plan-tasks, producono PLAN.md; se un requisito è impossibile si torna a Refine. '
  'Act: /execute-plan-tasks, produce codice e DECISIONS.md; per ogni gruppo di task: branch del gruppo, poi per ogni task lavoro e controlli, review e commit, infine una PR nel branch della milestone. '
  'Consolidate: /self-review, produce SELF-REVIEW.md. Learn: /close-milestone, esegue i rimandi, chiude la milestone in ROADMAP.md, aggiorna i documenti di progetto e instrada le lezioni, poi la PR verso main. '
  'Tra una fase e la successiva c\'è un gate: si prosegue solo con la mia approvazione.</desc>')
a('''<style>
  .t{fill:#1f2328}.m{fill:#59636e}
  .c{fill:#e3f6f2;stroke:#139a85}.ct{fill:#139a85}.cl{stroke:#139a85;fill:none}
  .chip{fill:#ffffff;stroke:#139a85}
  .p{fill:#eef0ff;stroke:#5b5bd6}.pt{fill:#5b5bd6}.pl{stroke:#5b5bd6;fill:none}
  .gate{fill:#ffffff;stroke:#139a85}
  .track{stroke:#139a85;fill:none;opacity:.10}
  .panel{fill:#f6f8fa;stroke:#d0d7de}
  .back{stroke:#c2410c;fill:none}.backt{fill:#c2410c}
  text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}
  .mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
  @media (prefers-color-scheme:dark){
    .t{fill:#e6edf3}.m{fill:#9198a1}
    .c{fill:#0f2f2a;stroke:#35c7b0}.ct{fill:#4fd8c1}.cl{stroke:#35c7b0}
    .chip{fill:#0d1117;stroke:#35c7b0}
    .p{fill:#1d1f3d;stroke:#8f90f5}.pt{fill:#a5a6ff}.pl{stroke:#a5a6ff}
    .gate{fill:#0d1117;stroke:#35c7b0}
    .track{stroke:#35c7b0;opacity:.14}
    .panel{fill:#161b22;stroke:#30363d}
    .back{stroke:#f0883e}.backt{fill:#f0883e}
  }
</style>''')
a('''<defs>
  <marker id="ah-c" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="ct"/></marker>
  <marker id="ah-p" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="pt"/></marker>
  <marker id="ah-b" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="backt"/></marker>
</defs>''')

def gate(x, y):
    a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" class="gate" stroke-width="1.6"/>')
    a(f'<path d="M{x-4.5:.1f} {y+0.5:.1f} L{x-1.2:.1f} {y+3.8:.1f} L{x+4.8:.1f} {y-3.5:.1f}" class="cl" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')

# titolo
a('<text x="24" y="38" class="ct" font-size="12" font-weight="700" letter-spacing="1.5">CICLO</text>')
a('<text x="24" y="56" class="m" font-size="12.5">si ripete per ogni milestone</text>')

# anello
a(f'<circle cx="{CX}" cy="{CY}" r="{R}" class="track" stroke-width="24"/>')
n = len(nodes)
for i in range(n):
    j = (i + 1) % n
    d1, d2 = nodes[i][3], nodes[j][3]
    if d2 < d1:
        d2 += 360
    s = d1 + gap(d1, centers[i], heights[i], +1)
    e = d2 - gap(d2 % 360, centers[j], heights[j], -1)
    x1, y1 = pt(s); x2, y2 = pt(e)
    a(f'<path d="M{x1:.1f} {y1:.1f} A{R} {R} 0 0 1 {x2:.1f} {y2:.1f}" class="cl" stroke-width="1.9" marker-end="url(#ah-c)"/>')
    gx, gy = pt((s + e) / 2)
    gate(gx, gy)
    if i == n - 1:  # Learn -> Refine
        a(f'<text x="{gx-18:.1f}" y="{gy-16:.1f}" text-anchor="end" class="ct" font-size="12" font-weight="600">merge su main</text>')

# card
for (name, skills, files, _), (x, y), h in zip(nodes, centers, heights):
    l, t = x - BW / 2, y - h / 2
    a(f'<rect x="{l:.1f}" y="{t:.1f}" width="{BW}" height="{h}" rx="13" class="c" stroke-width="1.6"/>')
    a(f'<text x="{l+16:.1f}" y="{t+27:.1f}" class="t" font-size="16.5" font-weight="700">{name}</text>')
    for k, sk in enumerate(skills):
        a(f'<text x="{l+16:.1f}" y="{t+48+k*SKILL_H:.1f}" class="ct mono" font-size="12" font-weight="600">{sk}</text>')
    ct = t + 42 + len(skills) * SKILL_H
    cx = l + 16
    for f in files:
        mono = f.endswith(".md")
        w = len(f) * (CHAR if mono else 6.3) + 20
        a(f'<rect x="{cx:.1f}" y="{ct:.1f}" width="{w:.1f}" height="24" rx="6" class="chip" stroke-width="1.1"/>')
        a(f'<text x="{cx+10:.1f}" y="{ct+16:.1f}" class="t{" mono" if mono else ""}" font-size="{11 if mono else 12}">{f}</text>')
        cx += w + 8

# centro: ROADMAP
rw, rh = 164, 62
rl, rt = CX - rw / 2, CY - rh / 2
a(f'<rect x="{rl}" y="{rt}" width="{rw}" height="{rh}" rx="12" class="p" stroke-width="1.5"/>')
a(f'<text x="{CX}" y="{rt+26}" text-anchor="middle" class="t mono" font-size="12.5">ROADMAP.md</text>')
a(f'<text x="{CX}" y="{rt+46}" text-anchor="middle" class="m" font-size="12.5">milestone corrente</text>')
rx_, ry_ = centers[0]
a(f'<path d="M{CX} {rt-4} V{ry_+heights[0]/2+8:.1f}" class="pl" stroke-width="1.7" marker-end="url(#ah-p)"/>')
a(f'<text x="{CX-10}" y="{(rt+ry_+heights[0]/2)/2+4:.1f}" text-anchor="end" class="pt" font-size="12" font-weight="600">prende la prossima</text>')
# Learn -> ROADMAP (tratteggiato)
lx, ly = centers[4]
a(f'<path d="M{lx+BW/2+4:.1f} {ly+24:.1f} C{lx+BW/2+40:.1f} {ly+30:.1f} {rl-36:.1f} {rt+rh/2:.1f} {rl-5:.1f} {rt+rh/2:.1f}" class="pl" stroke-width="1.6" stroke-dasharray="5 4" marker-end="url(#ah-p)"/>')
a(f'<text x="{CX}" y="{rt+rh+24:.1f}" text-anchor="middle" class="pt" font-size="12">Learn la chiude</text>')
a(f'<text x="{CX}" y="{rt+rh+40:.1f}" text-anchor="middle" class="pt" font-size="12">e aggiorna i documenti di progetto</text>')

# Plan -> Refine (ritorno)
px, py = centers[1]
a(f'<path d="M{px-BW/2+14:.1f} {py-heights[1]/2-5:.1f} Q{px-BW/2-30:.1f} {py-heights[1]/2-20:.1f} {centers[0][0]+BW/2-34:.1f} {centers[0][1]+heights[0]/2+6:.1f}" class="back" stroke-width="1.6" stroke-dasharray="5 4" marker-end="url(#ah-b)"/>')

# pannello sotto-ciclo di Act
ax, ay = centers[2]
pl_, pt_, pw, ph = 750, 500, 226, 236
a(f'<rect x="{pl_}" y="{pt_}" width="{pw}" height="{ph}" rx="14" class="panel" stroke-width="1.2"/>')
a(f'<path d="M{ax+BW/2+4:.1f} {ay:.1f} H{pl_-4}" class="cl" stroke-width="1.4" stroke-dasharray="2 4"/>')
a(f'<text x="{pl_+18}" y="{pt_+30}" class="ct" font-size="12" font-weight="700" letter-spacing="1.5">PER OGNI GRUPPO</text>')
steps = ["branch del gruppo", "lavoro + controlli", "review + commit", "PR nella milestone"]
sx, sw, sh = pl_ + 18, 170, 28
for j, s in enumerate(steps):
    sy = pt_ + 46 + j * 46
    a(f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="14" class="chip" stroke-width="1.2"/>')
    a(f'<text x="{sx+sw/2}" y="{sy+18.5}" text-anchor="middle" class="t" font-size="12.5">{s}</text>')
    if j < len(steps) - 1:
        a(f'<path d="M{sx+sw/2} {sy+sh+3} V{sy+46-4}" class="cl" stroke-width="1.5" marker-end="url(#ah-c)"/>')
# il giro riparte dal lavoro: un commit per task, finché il gruppo è completo
first_y = pt_ + 46 + 46 + sh / 2
last_y = pt_ + 46 + 2 * 46 + sh / 2
rxl = sx + sw + 20
a(f'<path d="M{sx+sw+3} {last_y} H{rxl-8} Q{rxl} {last_y} {rxl} {last_y-8} V{first_y+8} Q{rxl} {first_y} {rxl-8} {first_y} H{sx+sw+5}" class="cl" stroke-width="1.5" marker-end="url(#ah-c)"/>')

# legenda
ly0 = H - 22
gate(34, ly0 - 4)
a(f'<text x="52" y="{ly0}" class="m" font-size="12.5">gate: si prosegue solo con la mia approvazione</text>')
a(f'<path d="M352 {ly0-4} H388" class="back" stroke-width="1.6" stroke-dasharray="5 4"/>')
a(f'<text x="398" y="{ly0}" class="m" font-size="12.5">ritorno: se un requisito si rivela impossibile, Plan torna a Refine</text>')

a('</svg>')
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(o) + '\n')
