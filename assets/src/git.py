"""Genera assets/git.svg: i branch lungo una milestone, con i task, un fix e il merge su main.
Uso: python3 assets/src/git.py assets/git.svg
"""
import sys

W, H = 1000, 476
LX = 40                    # etichette delle corsie
X0, X1 = 200, 964          # estensione della linea di main
Y = dict(fix=64, main=128, ms=212, task=284)
PY = 368                   # striscia delle fasi

o = []
a = o.append

a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="title desc">')
a('<title id="title">I branch lungo una milestone</title>')
a('<desc id="desc">In Refine si crea da main il branch di milestone m01-nome. '
  'In Act ogni task ha un branch piccolo che parte dal branch di milestone dopo il task precedente; '
  'dopo la review il task diventa un solo commit sul branch di milestone (squash): t1, t2, t3. '
  'Un bug su main si corregge in un branch fix che parte da main e torna su main; poi main entra nel branch di milestone. '
  'In Consolidate si rivede il branch di milestone rispetto a main. A fine Learn il branch di milestone entra in main con un merge --no-ff: '
  'su main ci sono solo milestone complete. L\'agente crea i branch e propone i messaggi; commit e merge li faccio io.</desc>')
a('''<style>
  .t{fill:#1f2328}.m{fill:#59636e}
  .g{stroke:#57606a;fill:none}.gf{fill:#57606a}
  .c{stroke:#139a85;fill:none}.cf{fill:#139a85}.ct{fill:#139a85}.cb{fill:#e3f6f2;stroke:#139a85}
  .o{stroke:#c98a1e;fill:none}.of{fill:#c98a1e}.ot{fill:#b07414}
  .hol{fill:#ffffff}
  .lead{stroke:#d0d7de;fill:none}
  .sep{stroke:#d0d7de}
  text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}
  .mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
  @media (prefers-color-scheme:dark){
    .t{fill:#e6edf3}.m{fill:#9198a1}
    .g{stroke:#8b949e}.gf{fill:#8b949e}
    .c{stroke:#35c7b0}.cf{fill:#35c7b0}.ct{fill:#4fd8c1}.cb{fill:#0f2f2a;stroke:#35c7b0}
    .o{stroke:#e0a540}.of{fill:#e0a540}.ot{fill:#f0b95a}
    .hol{fill:#0d1117}
    .lead{stroke:#30363d}
    .sep{stroke:#30363d}
  }
</style>''')


def curve(x1, y1, x2, y2, cls, w=2.2, extra=""):
    dx = (x2 - x1) * 0.6
    a(f'<path d="M{x1} {y1} C{x1+dx} {y1} {x2-dx} {y2} {x2} {y2}" class="{cls}" stroke-width="{w}"{extra}/>')


def line(x1, x2, y, cls, w=2.2, extra=""):
    a(f'<path d="M{x1} {y} H{x2}" class="{cls}" stroke-width="{w}"{extra}/>')


def dot(x, y, fill, r=6):
    a(f'<circle cx="{x}" cy="{y}" r="{r}" class="{fill}"/>')


def hollow(x, y, stroke, r=4.5):
    a(f'<circle cx="{x}" cy="{y}" r="{r}" class="hol {stroke}" stroke-width="2"/>')


def label(x, y, text, cls="m", size=12, anchor="middle", weight=None, mono=False):
    fw = f' font-weight="{weight}"' if weight else ''
    a(f'<text x="{x}" y="{y}" text-anchor="{anchor}" class="{cls}{" mono" if mono else ""}" font-size="{size}"{fw}>{text}</text>')


# ---------- etichette delle corsie ----------
lanes = [("fix", "fix-…", "ot", 470), ("main", "main", "t", X0), ("ms", "m01-nome", "ct", 270),
         ("task", "m01-tN-…", "ct", 330)]
for key, name, cls, start in lanes:
    label(LX, Y[key] + 4.5, name, cls=cls, size=12.5, anchor="start", weight=700, mono=True)
    lx = LX + len(name) * 7.6 + 10
    a(f'<path d="M{lx:.0f} {Y[key]} H{start-12}" class="lead" stroke-width="1.2" stroke-dasharray="1 4"/>')

# ---------- main ----------
line(X0, X1, Y["main"], "g", w=3)
dot(X0 + 6, Y["main"], "gf", r=6)

# ---------- branch di milestone ----------
ms_end = 872
curve(230, Y["main"], 270, Y["ms"], "c")
line(270, ms_end, Y["ms"], "c")
curve(ms_end, Y["ms"], 912, Y["main"], "c")

# ---------- task in sequenza, ognuno schiacciato in un commit ----------
tasks = [("t1", 300, 420), ("t2", 440, 560), ("t3", 632, 752)]
for k, (name, start, squash) in enumerate(tasks):
    a0 = start + 30
    curve(start, Y["ms"], a0, Y["task"], "c", w=1.8)
    line(a0, squash - 40, Y["task"], "c", w=1.8)
    curve(squash - 40, Y["task"], squash, Y["ms"], "c", w=1.8, extra=' stroke-dasharray="5 4"')
    hollow(a0 + 22, Y["task"], "c")
    hollow(a0 + 52, Y["task"], "c")
    dot(squash, Y["ms"], "cf", r=7)
    label(squash, Y["ms"] - 14, name, cls="ct", size=12.5, weight=700)
label(420 - 42, Y["task"] + 32, "squash: un task, un commit", cls="m", size=12)

# ---------- fix da main e ritorno ----------
curve(470, Y["main"], 500, Y["fix"], "o")
line(500, 530, Y["fix"], "o")
curve(530, Y["fix"], 560, Y["main"], "o")
hollow(515, Y["fix"], "o")
dot(560, Y["main"], "gf", r=6)
label(515, Y["fix"] - 16, "test + correzione", cls="ot", size=12)
# main entra nel branch di milestone
curve(586, Y["main"], 612, Y["ms"], "g", w=1.8, extra=' stroke-dasharray="5 4"')
dot(612, Y["ms"], "cf", r=5)
label(606, (Y["main"] + Y["ms"]) / 2 - 2, "main entra", cls="m", size=12, anchor="start")
label(606, (Y["main"] + Y["ms"]) / 2 + 13, "nella milestone", cls="m", size=12, anchor="start")

# ---------- review in Consolidate ----------
rx = 818
a(f'<circle cx="{rx-2}" cy="{Y["ms"]-2}" r="8.5" class="hol c" stroke-width="2"/>')
a(f'<line x1="{rx+4}" y1="{Y["ms"]+4}" x2="{rx+10}" y2="{Y["ms"]+10}" class="c" stroke-width="2.6" stroke-linecap="round"/>')
label(rx, Y["ms"] + 34, "review rispetto a main", cls="m", size=12)

# ---------- merge della milestone ----------
mx = 912
a(f'<circle cx="{mx}" cy="{Y["main"]}" r="11" class="hol g" stroke-width="2.5"/>')
dot(mx, Y["main"], "gf", r=6)
label(mx, Y["main"] - 36, "milestone 01", cls="t", size=13, weight=700)
label(mx, Y["main"] - 20, "merge --no-ff", cls="m", size=11.5, mono=True)

# ---------- fasi del ciclo ----------
phases = [("Refine", 214, 290, "crea il branch"), ("Act", 290, 770, "un branch per task, poi review e squash"),
          ("Consolidate", 770, 880, "review"), ("Learn", 880, 964, "merge su main")]
a(f'<line x1="{LX}" y1="{PY-26}" x2="{W-LX}" y2="{PY-26}" class="sep" stroke-width="1"/>')
label(LX, PY + 18, "CICLO", cls="ct", size=11.5, anchor="start", weight=700)
for name, x1, x2, desc in phases:
    a(f'<rect x="{x1+3}" y="{PY}" width="{x2-x1-6}" height="28" rx="14" class="cb" stroke-width="1.3"/>')
    label((x1 + x2) / 2, PY + 18.5, name, cls="t", size=12.5, weight=650)
    label((x1 + x2) / 2, PY + 48, desc, cls="m", size=11.5)

# ---------- legenda ----------
ly = H - 22
hollow(LX + 6, ly - 4, "c")
label(LX + 18, ly, "lavoro sul task, sparisce con lo squash", size=12, anchor="start")
dot(LX + 270, ly - 4, "cf", r=6)
label(LX + 282, ly, "commit sul branch di milestone", size=12, anchor="start")
label(W - LX, ly, "l'agente crea i branch e propone i messaggi · commit e merge li faccio io",
      cls="t", size=12, anchor="end", weight=600)

a('</svg>')
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(o) + '\n')
