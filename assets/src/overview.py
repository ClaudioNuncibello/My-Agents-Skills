import math, sys

W, H = 1000, 710
CX, CY, R = 660, 292, 168
BW, BH = 152, 58          # cycle box
PW, PH = 240, 64          # project box
PX = 50

out = []
def a(s): out.append(s)

a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="title desc">')
a('<title id="title">Panoramica del workflow</title>')
a('<desc id="desc">Livello progetto: Ideazione (facoltativa), Setup, Scheletro, eseguiti una volta. '
  'Poi il ciclo per ogni milestone: Refine, Plan, Act (per ogni task), Consolidate, Learn. '
  'Learn aggiorna i documenti di progetto. Per un progetto già avviato, l\'Adozione sostituisce le tre fasi del livello progetto e porta allo stesso ciclo. Fuori ciclo, su necessità: Handoff, Bug, Skill di progetto e Review a occhi freschi.</desc>')
a('''<style>
  .t{fill:#1f2328}.m{fill:#59636e}
  .ln{stroke:#8c959f;fill:none}
  .p{fill:#eef0ff;stroke:#5b5bd6}.pt{fill:#5b5bd6}
  .c{fill:#e3f6f2;stroke:#139a85}.ct{fill:#139a85}.cl{stroke:#139a85;fill:none}
  .o{fill:#fff6e5;stroke:#c98a1e}.ot{fill:#b07414}
  .fb{stroke:#5b5bd6;fill:none}
  .track{stroke:#139a85;fill:none;opacity:.10}
  text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}
  .mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
  @media (prefers-color-scheme:dark){
    .t{fill:#e6edf3}.m{fill:#9198a1}
    .ln{stroke:#6e7681}
    .p{fill:#1d1f3d;stroke:#8f90f5}.pt{fill:#a5a6ff}
    .c{fill:#0f2f2a;stroke:#35c7b0}.ct{fill:#4fd8c1}.cl{stroke:#35c7b0}
    .o{fill:#33270f;stroke:#e0a540}.ot{fill:#f0b95a}
    .fb{stroke:#8f90f5}
    .track{stroke:#35c7b0;opacity:.14}
  }
</style>''')
a('''<defs>
  <marker id="ah-c" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ct"/></marker>
  <marker id="ah-p" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="pt"/></marker>
</defs>''')

# ---------- project level ----------
a(f'<text x="{PX}" y="44" class="pt" font-size="12" font-weight="700" letter-spacing="1.5">LIVELLO PROGETTO</text>')
a(f'<text x="{PX}" y="62" class="m" font-size="12.5">una volta, all\'inizio</text>')

proj = [
    ("Ideazione", "facoltativa", "IDEA.md", CY - PH // 2 - 2*(PH+26), True),
    ("Setup", None, "repo · AGENTS.md", CY - PH // 2 - (PH+26), False),
    ("Scheletro", "due sessioni", "ARCHITECTURE.md · ROADMAP.md", CY - PH // 2, False),
]
for name, tag, outp, y, dashed in proj:
    dash = ' stroke-dasharray="5 4"' if dashed else ''
    a(f'<rect x="{PX}" y="{y}" width="{PW}" height="{PH}" rx="12" class="p" stroke-width="1.6"{dash}/>')
    a(f'<text x="{PX+18}" y="{y+27}" class="t" font-size="15.5" font-weight="650">{name}'
      + (f'<tspan class="m" font-size="12" font-weight="400" dx="8">{tag}</tspan>' if tag else '') + '</text>')
    a(f'<text x="{PX+18}" y="{y+48}" class="m mono" font-size="11.5">{outp}</text>')
# adoption: the alternative entry for an already-started project
AY = CY + PH // 2 + 44
a(f'<text x="{PX}" y="{AY-10}" class="m" font-size="12" font-style="italic">oppure, per un progetto già avviato</text>')
a(f'<rect x="{PX}" y="{AY}" width="{PW}" height="{PH}" rx="12" class="p" stroke-width="1.6"/>')
a(f'<text x="{PX+18}" y="{AY+27}" class="t" font-size="15.5" font-weight="650">Adozione</text>')
a(f'<text x="{PX+18}" y="{AY+48}" class="m mono" font-size="11.5">ADOPTION.md · docs-legacy/</text>')
JX = PX + PW + 56
a(f'<path d="M{PX+PW+3} {AY+PH/2} H{JX-10} Q{JX} {AY+PH/2} {JX} {AY+PH/2-10} V{CY}" class="fb" stroke-width="1.6"/>')
a(f'<circle cx="{JX}" cy="{CY}" r="3" class="pt"/>')
# arrows between project boxes
cxp = PX + PW // 2
for (_, _, _, y1, _), (_, _, _, y2, _) in zip(proj, proj[1:]):
    a(f'<path d="M{cxp} {y1+PH+3} V{y2-4}" class="fb" stroke-width="1.6" marker-end="url(#ah-p)"/>')

# ---------- cycle ----------
cyc = [  # name, output, angle(deg)
    ("Refine", "REQUIREMENTS.md", 180),
    ("Plan", "PLAN.md", 252),
    ("Act", "codice + test", 324),
    ("Consolidate", "SELF-REVIEW.md", 396),
    ("Learn", "lezioni → merge", 468),
]
def pt(deg, r=R):
    t = math.radians(deg)
    return CX + r * math.cos(t), CY + r * math.sin(t)
centers = [pt(d) for _, _, d in cyc]

def inside(x, y, c, pad=7):
    return abs(x - c[0]) < BW / 2 + pad and abs(y - c[1]) < BH / 2 + pad

def gap(deg, c, direction):
    g = 0.0
    while True:
        x, y = pt(deg + direction * g)
        if not inside(x, y, c):
            return g
        g += 0.25

a(f'<circle cx="{CX}" cy="{CY}" r="{R}" class="track" stroke-width="22"/>')
n = len(cyc)
for i in range(n):
    d1 = cyc[i][2]
    d2 = cyc[(i + 1) % n][2]
    if d2 < d1:
        d2 += 360
    s = d1 + gap(d1, centers[i], +1)
    e = d2 - gap(d2 % 360, centers[(i + 1) % n], -1)
    x1, y1 = pt(s); x2, y2 = pt(e)
    a(f'<path d="M{x1:.1f} {y1:.1f} A{R} {R} 0 0 1 {x2:.1f} {y2:.1f}" class="cl" stroke-width="1.8" marker-end="url(#ah-c)"/>')

for (name, outp, _), (x, y) in zip(cyc, centers):
    a(f'<rect x="{x-BW/2:.1f}" y="{y-BH/2:.1f}" width="{BW}" height="{BH}" rx="12" class="c" stroke-width="1.6"/>')
    a(f'<text x="{x:.1f}" y="{y-4:.1f}" text-anchor="middle" class="t" font-size="15.5" font-weight="650">{name}</text>')
    a(f'<text x="{x:.1f}" y="{y+15:.1f}" text-anchor="middle" class="m mono" font-size="11.5">{outp}</text>')

a(f'<text x="{CX}" y="{CY-4}" text-anchor="middle" class="ct" font-size="12" font-weight="700" letter-spacing="1.5">CICLO</text>')
a(f'<text x="{CX}" y="{CY+15}" text-anchor="middle" class="m" font-size="12.5">per ogni milestone</text>')

# Act self-loop: "per ogni task"
ax, ay = centers[2]
lx, ly, lr = ax + BW / 2 + 2, ay, 15
a(f'<path d="M{lx:.1f} {ly-lr+4:.1f} A{lr} {lr} 0 1 1 {lx:.1f} {ly+lr-4:.1f}" class="cl" stroke-width="1.6" marker-end="url(#ah-c)"/>')
a(f'<text x="{lx+lr+18:.1f}" y="{ly-3:.1f}" class="ct" font-size="12" font-weight="600">per ogni</text>')
a(f'<text x="{lx+lr+18:.1f}" y="{ly+12:.1f}" class="ct" font-size="12" font-weight="600">task</text>')

# entry arrow Scheletro -> Refine
rx, ry = centers[0]
a(f'<path d="M{PX+PW+4} {CY} H{rx-BW/2-5:.1f}" class="fb" stroke-width="1.8" marker-end="url(#ah-p)"/>')
mid = (PX + PW + rx - BW / 2) / 2
a(f'<text x="{mid:.1f}" y="{CY-10}" text-anchor="middle" class="m" font-size="12">prossima milestone</text>')

# feedback Learn -> project level
lx2, ly2 = centers[4]
fx = PX - 22
FBY = ly2 + BH / 2 + 32
a(f'<path d="M{lx2:.1f} {ly2+BH/2+4:.1f} V{FBY-14} Q{lx2:.1f} {FBY} {lx2-14:.1f} {FBY} H{fx+14} Q{fx} {FBY} {fx} {FBY-14} V{CY+14} Q{fx} {CY} {fx+14} {CY} H{PX-5}" class="fb" stroke-width="1.6" stroke-dasharray="5 4" marker-end="url(#ah-p)"/>')
a(f'<text x="{(PX+PW+lx2)/2:.1f}" y="{FBY-10}" text-anchor="middle" class="m" font-size="12">se la realtà li smentisce, aggiorna i documenti di progetto</text>')

# ---------- out of cycle ----------
oy = FBY + 52
a(f'<line x1="{PX}" y1="{oy-24}" x2="{W-PX}" y2="{oy-24}" class="ln" stroke-width="1" stroke-dasharray="2 4"/>')
a(f'<text x="{PX}" y="{oy}" class="ot" font-size="12" font-weight="700" letter-spacing="1.5">FUORI CICLO</text>')
a(f'<text x="{PX+104}" y="{oy}" class="m" font-size="12.5">solo quando serve</text>')
pills = [("Handoff", "interrompere a metà e riprendere", "HANDOFF.md"),
         ("Bug", "correggere un comportamento su main", "BUG.md"),
         ("Skill di progetto", "insegnare una procedura", "SKILL.md"),
         ("Review a occhi freschi", "controllo indipendente", "REVIEW.md")]
w, gx, gy = 430, 40, 12
for i, (name, desc, f) in enumerate(pills):
    px = PX + (i % 2) * (w + gx)
    py = oy + 14 + (i // 2) * (48 + gy)
    a(f'<rect x="{px}" y="{py}" width="{w}" height="48" rx="24" class="o" stroke-width="1.6"/>')
    a(f'<text x="{px+22}" y="{py+29}" class="t" font-size="15" font-weight="650">{name}'
      f'<tspan class="m" font-size="12.5" font-weight="400" dx="10">{desc}</tspan></text>')
    a(f'<text x="{px+w-20}" y="{py+29}" text-anchor="end" class="ot mono" font-size="11.5">{f}</text>')

a('</svg>')
open(sys.argv[1], 'w').write('\n'.join(out) + '\n')
