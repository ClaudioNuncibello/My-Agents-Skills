"""Genera assets/git.svg: i branch lungo una milestone, con i gruppi di task, un fix e le PR.
Uso: python3 assets/src/git.py assets/git.svg
"""
import sys

W, H = 1000, 476
LX = 40                    # etichette delle corsie
X0, X1 = 200, 964          # estensione della linea di main
Y = dict(fix=64, main=128, ms=212, group=284)
PY = 368                   # striscia delle fasi

o = []
a = o.append

a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="title desc">')
a('<title id="title">I branch lungo una milestone</title>')
a('<desc id="desc">In Refine si crea da main il branch di milestone m01-nome. '
  'In Act ogni gruppo di task ha un branch che parte dal branch di milestone dopo la PR del gruppo precedente; '
  'ogni task è un commit su quel branch (t1.1, t1.2, poi t2.1, t2.2, t2.3) e il gruppo completo entra nel branch di milestone con una PR che tiene i commit. '
  'Un bug su main si corregge in un branch fix che parte da main e torna su main con una PR; poi main entra nel branch di milestone. '
  'In Consolidate si rivede il branch di milestone rispetto a main. A fine Learn il branch di milestone entra in main con una PR: '
  'su main ci sono solo milestone complete. L\'agente crea i branch e propone commit e PR; commit e merge li faccio io.</desc>')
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


def label(x, y, text, cls="m", size=12, anchor="middle", weight=None, mono=False):
    fw = f' font-weight="{weight}"' if weight else ''
    a(f'<text x="{x}" y="{y}" text-anchor="{anchor}" class="{cls}{" mono" if mono else ""}" font-size="{size}"{fw}>{text}</text>')


# ---------- etichette delle corsie ----------
lanes = [("fix", "fix-…", "ot", 470), ("main", "main", "t", X0), ("ms", "m01-nome", "ct", 270),
         ("group", "m01-gK-…", "ct", 300)]
for key, name, cls, start in lanes:
    label(LX, Y[key] + 4.5, name, cls=cls, size=12.5, anchor="start", weight=700, mono=True)
    lx = LX + len(name) * 7.6 + 10
    a(f'<path d="M{lx:.0f} {Y[key]} H{start-12}" class="lead" stroke-width="1.2" stroke-dasharray="1 4"/>')


def pr(x, y, ring, fill):
    a(f'<circle cx="{x}" cy="{y}" r="10" class="hol {ring}" stroke-width="2.2"/>')
    dot(x, y, fill, r=5)


# ---------- main ----------
line(X0, X1, Y["main"], "g", w=3)
dot(X0 + 6, Y["main"], "gf", r=6)

# ---------- branch di milestone ----------
ms_end = 872
curve(230, Y["main"], 270, Y["ms"], "c")
line(270, ms_end, Y["ms"], "c")
curve(ms_end, Y["ms"], 912, Y["main"], "c")

# ---------- gruppi: un commit per task, una PR per gruppo ----------
groups = [("g1", 300, ["t1.1", "t1.2"], 440), ("g2", 624, ["t2.1", "t2.2", "t2.3"], 776)]
for name, start, tasks, merge in groups:
    a0 = start + 30
    curve(start, Y["ms"], a0, Y["group"], "c", w=1.8)
    line(a0, merge - 40, Y["group"], "c", w=1.8)
    curve(merge - 40, Y["group"], merge, Y["ms"], "c", w=1.8)
    for k, t in enumerate(tasks):
        x = a0 + 16 + k * 30
        dot(x, Y["group"], "cf", r=5.5)
        label(x, Y["group"] + 24, t, cls="ct", size=11, weight=600)
    pr(merge, Y["ms"], "c", "cf")
    label(merge, Y["ms"] - 18, f"PR {name}", cls="ct", size=12.5, weight=700)
label(362, Y["group"] + 46, "un task, un commit", cls="m", size=12)

# ---------- fix da main e ritorno ----------
curve(470, Y["main"], 500, Y["fix"], "o")
line(500, 530, Y["fix"], "o")
curve(530, Y["fix"], 560, Y["main"], "o")
dot(515, Y["fix"], "of", r=5.5)
pr(560, Y["main"], "g", "gf")
label(515, Y["fix"] - 16, "test + correzione", cls="ot", size=12)
# main entra nel branch di milestone
curve(586, Y["main"], 612, Y["ms"], "g", w=1.8)
pr(612, Y["ms"], "c", "cf")
label(624, (Y["main"] + Y["ms"]) / 2 - 2, "main entra", cls="m", size=12, anchor="start")
label(624, (Y["main"] + Y["ms"]) / 2 + 13, "nella milestone", cls="m", size=12, anchor="start")

# ---------- review in Consolidate ----------
rx = 834
a(f'<circle cx="{rx-2}" cy="{Y["ms"]-2}" r="8.5" class="hol c" stroke-width="2"/>')
a(f'<line x1="{rx+4}" y1="{Y["ms"]+4}" x2="{rx+10}" y2="{Y["ms"]+10}" class="c" stroke-width="2.6" stroke-linecap="round"/>')
label(rx + 10, Y["ms"] + 34, "review rispetto a main", cls="m", size=12)

# ---------- merge della milestone ----------
mx = 912
pr(mx, Y["main"], "g", "gf")
label(mx, Y["main"] - 36, "milestone 01", cls="t", size=13, weight=700)
label(mx, Y["main"] - 20, "PR verso main", cls="m", size=11.5)

# ---------- fasi del ciclo ----------
phases = [("Refine", 214, 290, "crea il branch"), ("Act", 290, 790, "un branch per gruppo, un commit per task, una PR per gruppo"),
          ("Consolidate", 790, 884, "review"), ("Learn", 884, 964, "PR su main")]
a(f'<line x1="{LX}" y1="{PY-26}" x2="{W-LX}" y2="{PY-26}" class="sep" stroke-width="1"/>')
label(LX, PY + 18, "CICLO", cls="ct", size=11.5, anchor="start", weight=700)
for name, x1, x2, desc in phases:
    a(f'<rect x="{x1+3}" y="{PY}" width="{x2-x1-6}" height="28" rx="14" class="cb" stroke-width="1.3"/>')
    label((x1 + x2) / 2, PY + 18.5, name, cls="t", size=12.5, weight=650)
    label((x1 + x2) / 2, PY + 48, desc, cls="m", size=11.5)

# ---------- legenda ----------
ly = H - 22
dot(LX + 6, ly - 4, "cf", r=5.5)
label(LX + 18, ly, "commit di un task", size=12, anchor="start")
pr(LX + 150, ly - 4, "c", "cf")
label(LX + 166, ly, "merge di una PR, su GitHub", size=12, anchor="start")
label(W - LX, ly, "l'agente crea i branch e propone commit e PR · commit e merge li faccio io",
      cls="t", size=12, anchor="end", weight=600)

a('</svg>')
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(o) + '\n')
