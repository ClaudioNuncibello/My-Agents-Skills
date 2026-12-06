"""Genera assets/out-of-cycle.svg: le quattro procedure fuori ciclo in una griglia 2x2.
Uso: python3 assets/src/out-of-cycle.py assets/out-of-cycle.svg
"""
import sys

W, H = 1000, 860
M, G = 24, 26                       # margine esterno, spazio tra le card
CW = (W - 2 * M - G) / 2            # larghezza card
CH = (H - 2 * M - G) / 2            # altezza card
PAD = 20
IW = CW - 2 * PAD                   # larghezza interna
SY = 104                            # inizio schema (relativo alla card)
CHAR_W = 6.95                       # larghezza media carattere mono 11.5px

o = []
a = o.append

a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="title desc">')
a('<title id="title">Le procedure fuori ciclo: Handoff, Bug, Skill di progetto, Review a occhi freschi</title>')
a('<desc id="desc">'
  'Handoff, quando devo fermarmi a metà di una fase: la sessione interrotta scrive HANDOFF.md nella cartella della fase '
  '(fase, milestone, task, branch; cosa è fatto e cosa manca; modifiche non committate; decisioni non scritte altrove; prossimo passo); '
  'la nuova sessione lo confronta con lo stato reale (branch, git status, test) e riprende. Uno per cartella, si cancella a fine fase. '
  'Bug, quando un comportamento già su main è sbagliato: sintomo, diagnosi, gate in cui approvo la causa, fix su un branch fix-nome da main partendo da un test che fallisce, '
  'review e merge su main, lezione. Se il fix è grande diventa una milestone in ROADMAP.md. Produce docs/bugs/NN-nome/BUG.md. '
  'Skill di progetto, quando ripeto all\'agente le stesse istruzioni: si sceglie lo strumento più leggero che basta, cioè un controllo per le lezioni meccaniche, '
  'una regola per i vincoli permanenti, una skill per le procedure che si ripetono. Se vale anche in altri progetti va nel toolkit, altrimenti nel progetto. '
  'Passi: intervista, bozza, test del trigger con tre richieste sì e tre no, gate, riga in AGENTS.md. Produce .claude/skills/nome/SKILL.md. '
  'Review a occhi freschi: un sub-agent rivede l\'oggetto ricevendo solo l\'oggetto, una riga sullo scopo e il mandato, senza la chat, i ragionamenti e, sul codice, PLAN.md e DECISIONS.md. '
  'Per ogni problema decido io: correggere subito, scartare con il motivo, rimandare in ROADMAP.md, BUG.md o PLAN.md. Produce REVIEW.md.'
  '</desc>')
a('''<style>
  .t{fill:#1f2328}.m{fill:#59636e}
  .card{fill:#f6f8fa;stroke:#d0d7de}
  .o{fill:#fff6e5;stroke:#c98a1e}.ot{fill:#b07414}.ol{stroke:#c98a1e;fill:none}
  .of{fill:#c98a1e}.oft{fill:#ffffff}
  .chip{fill:#ffffff;stroke:#c98a1e}
  .gate{fill:#ffffff;stroke:#c98a1e}
  .back{stroke:#c2410c;fill:none}.backt{fill:#c2410c}
  .sep{stroke:#d0d7de}
  text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}
  .mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
  @media (prefers-color-scheme:dark){
    .t{fill:#e6edf3}.m{fill:#9198a1}
    .card{fill:#161b22;stroke:#30363d}
    .o{fill:#33270f;stroke:#e0a540}.ot{fill:#f0b95a}.ol{stroke:#e0a540}
    .of{fill:#e0a540}.oft{fill:#0d1117}
    .chip{fill:#0d1117;stroke:#e0a540}
    .gate{fill:#0d1117;stroke:#e0a540}
    .back{stroke:#f0883e}.backt{fill:#f0883e}
    .sep{stroke:#30363d}
  }
</style>''')
a('''<defs>
  <marker id="ah" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="ot"/></marker>
  <marker id="ah-b" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="backt"/></marker>
</defs>''')


def arrow(x1, y1, x2, y2, cls="ol", w=1.5, extra=""):
    marker = "ah-b" if cls == "back" else "ah"
    a(f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}" class="{cls}" stroke-width="{w}"{extra} marker-end="url(#{marker})"/>')


def gate(x, y, r=10):
    a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" class="gate" stroke-width="1.6"/>')
    a(f'<path d="M{x-4.5:.1f} {y+0.5:.1f} L{x-1.2:.1f} {y+3.8:.1f} L{x+4.8:.1f} {y-3.5:.1f}" class="ol" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')


def pill(x, y, w, h, label, cls="chip", tcls="t", size=12, mono=False, bold=False):
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="{h/2}" class="{cls}" stroke-width="1.2"/>')
    fw = ' font-weight="650"' if bold else ''
    a(f'<text x="{x+w/2:.1f}" y="{y+h/2+4.2:.1f}" text-anchor="middle" class="{tcls}{" mono" if mono else ""}" font-size="{size}"{fw}>{label}</text>')


def doc_icon(x, y, cls="o"):
    """Icona di documento con l'angolo piegato; (x, y) è l'angolo in alto a sinistra, 22x28."""
    a(f'<path d="M{x} {y} H{x+15} L{x+22} {y+7} V{y+28} H{x} Z" class="{cls}" stroke-width="1.5"/>')
    a(f'<path d="M{x+15} {y} V{y+7} H{x+22}" class="ol" stroke-width="1.5"/>')
    for k in range(3):
        a(f'<line x1="{x+5}" y1="{y+13+k*5}" x2="{x+17}" y2="{y+13+k*5}" class="ol" stroke-width="1.2" opacity=".7"/>')


# ---------- Handoff ----------
def schema_handoff(x, y, w):
    xs = [x + w * f for f in (0.125, 0.375, 0.625, 0.875)]
    iy = y + 44
    # sessioni A e B, separate da una linea tratteggiata
    dx = (xs[1] + xs[2]) / 2
    a(f'<line x1="{dx:.1f}" y1="{y+2}" x2="{dx:.1f}" y2="{y+100}" class="sep" stroke-width="1.3" stroke-dasharray="4 4"/>')
    a(f'<text x="{(xs[0]+xs[1])/2:.1f}" y="{y+10}" text-anchor="middle" class="m" font-size="11.5" font-weight="700" letter-spacing="1.2">SESSIONE A</text>')
    a(f'<text x="{(xs[2]+xs[3])/2:.1f}" y="{y+10}" text-anchor="middle" class="m" font-size="11.5" font-weight="700" letter-spacing="1.2">SESSIONE B</text>')
    for i in range(3):
        arrow(xs[i] + 20, iy, xs[i + 1] - 21, iy)
    # 1: pausa
    a(f'<circle cx="{xs[0]:.1f}" cy="{iy}" r="15" class="o" stroke-width="1.5"/>')
    for d in (-4, 2):
        a(f'<rect x="{xs[0]+d:.1f}" y="{iy-6}" width="3" height="12" rx="1" class="ot"/>')
    # 2: documento
    doc_icon(xs[1] - 11, iy - 14)
    # 3: lente sullo stato reale
    a(f'<circle cx="{xs[2]-2:.1f}" cy="{iy-2}" r="9" class="o" stroke-width="1.7"/>')
    a(f'<line x1="{xs[2]+4.5:.1f}" y1="{iy+4.5}" x2="{xs[2]+11:.1f}" y2="{iy+11}" class="ol" stroke-width="2.4" stroke-linecap="round"/>')
    # 4: riprende
    a(f'<circle cx="{xs[3]:.1f}" cy="{iy}" r="15" class="o" stroke-width="1.5"/>')
    a(f'<path d="M{xs[3]-4:.1f} {iy-7} L{xs[3]+7:.1f} {iy} L{xs[3]-4:.1f} {iy+7} Z" class="ot"/>')
    labels = [("lavoro", "interrotto", False), ("HANDOFF.md", "nella fase", True),
              ("confronta con", "lo stato reale", False), ("riprende", "dalla fase", False)]
    for cx, (l1, l2, mono) in zip(xs, labels):
        a(f'<text x="{cx:.1f}" y="{y+80}" text-anchor="middle" class="t{" mono" if mono else ""}" font-size="{11.5 if mono else 12.5}">{l1}</text>')
        a(f'<text x="{cx:.1f}" y="{y+96}" text-anchor="middle" class="m" font-size="12">{l2}</text>')
    # contenuto del file
    ly = y + 122
    a(f'<text x="{x}" y="{ly}" class="m" font-size="11" font-weight="700" letter-spacing="1.2">CONTIENE</text>')
    items = ["fase, milestone, task, branch", "cosa è fatto, cosa manca", "modifiche non committate",
             "decisioni non scritte altrove", "il prossimo passo"]
    for j, it in enumerate(items):
        by = ly + 20 + j * 18
        a(f'<circle cx="{x+4}" cy="{by-4}" r="2.4" class="ot"/>')
        a(f'<text x="{x+14}" y="{by}" class="t" font-size="12.5">{it}</text>')
    # stato reale
    rx = dx + 14
    a(f'<text x="{rx:.1f}" y="{ly}" class="m" font-size="11" font-weight="700" letter-spacing="1.2">STATO REALE</text>')
    cx = rx
    for f in ("branch", "git status", "test"):
        cw = len(f) * CHAR_W + 18
        pill(cx, ly + 10, cw, 24, f, mono=True, size=11.5)
        cx += cw + 6
    a(f'<text x="{rx:.1f}" y="{ly+64}" class="m" font-size="12">uno per cartella:</text>')
    a(f'<text x="{rx:.1f}" y="{ly+80}" class="m" font-size="12">ogni interruzione lo sovrascrive,</text>')
    a(f'<text x="{rx:.1f}" y="{ly+96}" class="m" font-size="12">a fine fase si cancella</text>')


# ---------- Bug ----------
def schema_bug(x, y, w):
    steps = [("Sintomo", "come si riproduce", 12), ("Diagnosi", "ipotesi e verifiche", 50),
             ("Fix", "prima un test che fallisce", 112), ("Review e merge", "su main", 150),
             ("Lezione", "Learn in piccolo", 188)]
    sx = x + 12
    for (_, _, y1), (_, _, y2) in zip(steps, steps[1:]):
        arrow(sx, y + y1 + 12, sx, y + y2 - 13)
    gy = y + 81
    gate(sx, gy)
    a(f'<text x="{sx+20:.1f}" y="{gy+4.5:.1f}" class="ot" font-size="12.5" font-weight="700">gate: approvo la causa</text>')
    for k, (name, det, dy) in enumerate(steps):
        cy = y + dy
        a(f'<circle cx="{sx}" cy="{cy}" r="11" class="o" stroke-width="1.5"/>')
        a(f'<text x="{sx}" y="{cy+4.2}" text-anchor="middle" class="ot" font-size="12" font-weight="700">{k+1}</text>')
        a(f'<text x="{sx+22}" y="{cy+4.5}" class="t" font-size="13.5" font-weight="650">{name}'
          f'<tspan class="m" font-size="12" font-weight="400" dx="8">{det}</tspan></text>')
    # se il fix è grande: diventa una milestone
    bx, bw = x + w - 162, 162
    by, bh = y + 20, 62
    arrow(x + 232, y + 50, bx - 4, y + 50, cls="back", w=1.5, extra=' stroke-dasharray="5 4"')
    a(f'<rect x="{bx:.1f}" y="{by}" width="{bw}" height="{bh}" rx="10" class="card back" stroke-width="1.4" stroke-dasharray="5 4"/>')
    a(f'<text x="{bx+14:.1f}" y="{by+21}" class="backt" font-size="12.5" font-weight="700">fix grande?</text>')
    a(f'<text x="{bx+14:.1f}" y="{by+38}" class="t" font-size="12">diventa una milestone</text>')
    a(f'<text x="{bx+14:.1f}" y="{by+54}" class="m" font-size="12">in <tspan class="mono" font-size="11.5">ROADMAP.md</tspan></text>')
    # branch fix-nome da main e ritorno su main
    gx0, gx1 = bx, bx + bw
    my, fy = y + 178, y + 136
    a(f'<line x1="{gx0:.1f}" y1="{my}" x2="{gx1:.1f}" y2="{my}" class="ol" stroke-width="2"/>')
    b0, b1 = gx0 + 26, gx1 - 26
    a(f'<path d="M{b0:.1f} {my} C{b0+16:.1f} {my} {b0+12:.1f} {fy} {b0+30:.1f} {fy} H{b1-30:.1f} C{b1-12:.1f} {fy} {b1-16:.1f} {my} {b1:.1f} {my}" class="ol" stroke-width="1.8" stroke-dasharray="5 3"/>')
    for cx in (gx0 + 8, b0, b1):
        a(f'<circle cx="{cx:.1f}" cy="{my}" r="4.5" class="of"/>')
    for cx in (b0 + 46, b1 - 46):
        a(f'<circle cx="{cx:.1f}" cy="{fy}" r="4.5" class="chip" stroke-width="1.8"/>')
    a(f'<text x="{(b0+b1)/2:.1f}" y="{fy-10}" text-anchor="middle" class="ot mono" font-size="11.5">fix-nome</text>')
    a(f'<text x="{gx0:.1f}" y="{my+20}" class="m mono" font-size="11.5">main</text>')
    a(f'<text x="{b1:.1f}" y="{my+20}" text-anchor="middle" class="m" font-size="11.5">merge</text>')


# ---------- Skill di progetto ----------
def schema_skill(x, y, w):
    a(f'<text x="{x}" y="{y+12}" class="m" font-size="12.5" font-style="italic">lo strumento più leggero che basta</text>')
    base = y + 132
    bars = [("controllo", ["meccanica:", "lint, test, hook"], 42, False),
            ("regola", ["vincolo", "permanente"], 64, False),
            ("skill", ["procedura", "che si ripete"], 86, True)]
    bw, step = 76, 82
    for i, (name, desc, h, hi) in enumerate(bars):
        bx = x + i * step
        a(f'<rect x="{bx}" y="{base-h}" width="{bw}" height="{h}" rx="8" class="{"of" if hi else "o"}" stroke-width="1.4"/>')
        a(f'<text x="{bx+bw/2}" y="{base-h+21}" text-anchor="middle" class="{"oft" if hi else "t"}" font-size="13" font-weight="700">{name}</text>')
        for k, d in enumerate(desc):
            a(f'<text x="{bx+bw/2}" y="{base+17+k*15}" text-anchor="middle" class="m" font-size="11.5">{d}</text>')
    # dove va
    rx, rw = x + w - 162, 162
    a(f'<text x="{rx+rw/2:.1f}" y="{y+40}" text-anchor="middle" class="t" font-size="12.5" font-weight="650">vale anche in un</text>')
    a(f'<text x="{rx+rw/2:.1f}" y="{y+56}" text-anchor="middle" class="t" font-size="12.5" font-weight="650">altro progetto?</text>')
    tx = rx + 10
    a(f'<path d="M{rx+rw/2:.1f} {y+64} V{y+70} H{tx:.1f} V{y+118}" class="ol" stroke-width="1.3"/>')
    for k, (ans, dest) in enumerate((("sì", "nel toolkit"), ("no", "nel progetto"))):
        py = y + 76 + k * 34
        arrow(tx, py + 13, tx + 14, py + 13, w=1.3)
        a(f'<rect x="{tx+18:.1f}" y="{py}" width="{rw-28}" height="26" rx="13" class="chip" stroke-width="1.2"/>')
        a(f'<text x="{tx+32:.1f}" y="{py+17.5}" class="ot" font-size="12.5" font-weight="700">{ans}<tspan class="t" font-weight="400" dx="8">{dest}</tspan></text>')
    # passi
    py = y + 176
    labels = ["intervista", "bozza", "3 sì, 3 no", "gate", "AGENTS.md"]
    pw, gp = 72, (w - 5 * 72) / 4
    for i, l in enumerate(labels):
        px = x + i * (pw + gp)
        if l == "gate":
            a(f'<rect x="{px:.1f}" y="{py}" width="{pw}" height="26" rx="13" class="chip" stroke-width="1.2"/>')
            gate(px + 18, py + 13, r=8)
            a(f'<text x="{px+32:.1f}" y="{py+17.5}" class="ot" font-size="12" font-weight="700">gate</text>')
        else:
            pill(px, py, pw, 26, l, mono=l.endswith(".md"), size=11 if l.endswith(".md") else 12)
        if i < 4:
            arrow(px + pw + 2, py + 13, px + pw + gp - 3, py + 13, w=1.3)


# ---------- Review a occhi freschi ----------
def schema_review(x, y, w):
    rx, rw = x + w - 168, 168
    pill(x, y + 4, 96, 28, "l'oggetto")
    pill(x + 124, y + 4, 106, 28, "sub-agent", cls="of", tcls="oft", bold=True)
    pill(rx, y + 4, rw, 28, "problemi trovati")
    arrow(x + 99, y + 18, x + 121, y + 18)
    arrow(x + 233, y + 18, rx - 3, y + 18)
    # cosa riceve e cosa no
    def lst(ty, title, items, mark):
        a(f'<text x="{x}" y="{ty}" class="m" font-size="11" font-weight="700" letter-spacing="1.2">{title}</text>')
        for j, it in enumerate(items):
            by = ty + 19 + j * 17
            a(f'<text x="{x+2}" y="{by}" class="{"ot" if mark == "+" else "m"}" font-size="13" font-weight="700">{mark}</text>')
            a(f'<text x="{x+16}" y="{by}" class="t" font-size="12.5">{it}</text>')
    lst(y + 62, "RICEVE", ["l'oggetto", "una riga sullo scopo", "il mandato: errori, omissioni"], "+")
    lst(y + 136, "NON RICEVE", ["la chat", "i ragionamenti", "PLAN e DECISIONS, sul codice"], "−")
    # decido io, uno per uno
    tx = rx + 8
    a(f'<text x="{rx+rw:.1f}" y="{y+52}" text-anchor="end" class="m" font-size="12" font-style="italic">decido io, uno per uno</text>')
    a(f'<path d="M{tx:.1f} {y+35} V{y+60}" class="ol" stroke-width="1.3"/>')
    outs = [("correggere", "subito"), ("scartare", "con il motivo"), ("rimandare", "ROADMAP, BUG, PLAN")]
    ox, ow = tx + 18, rw - 26
    a(f'<path d="M{tx:.1f} {y+60} V{y+80+2*44}" class="ol" stroke-width="1.3"/>')
    for k, (h, s) in enumerate(outs):
        oy = y + 62 + k * 44
        arrow(tx, oy + 18, ox - 3, oy + 18, w=1.3)
        a(f'<rect x="{ox:.1f}" y="{oy}" width="{ow}" height="36" rx="9" class="chip" stroke-width="1.2"/>')
        a(f'<text x="{ox+12:.1f}" y="{oy+15}" class="t" font-size="12.5" font-weight="650">{h}</text>')
        a(f'<text x="{ox+12:.1f}" y="{oy+29}" class="m" font-size="11">{s}</text>')


cards = [
    dict(tag="INTERROMPERE A METÀ", name="Handoff", when="Devo fermarmi a metà di una fase",
         schema=schema_handoff, files=["HANDOFF.md"], note="nella cartella della fase in corso"),
    dict(tag="UN ERRORE SU MAIN", name="Bug", when="Un comportamento già su main è sbagliato",
         schema=schema_bug, files=["docs/bugs/NN-nome/BUG.md"], note="cresce a ogni passo"),
    dict(tag="INSEGNARE UNA PROCEDURA", name="Skill di progetto", when="Ripeto all'agente le stesse istruzioni",
         schema=schema_skill, files=[".claude/skills/&lt;nome&gt;/SKILL.md"], note=None),
    dict(tag="UN CONTROLLO INDIPENDENTE", name="Review a occhi freschi",
         when="Un sub-agent rivede senza conoscere il ragionamento",
         schema=schema_review, files=["REVIEW.md"], note="SELF-REVIEW.md in Consolidate"),
]

for i, c in enumerate(cards):
    x = M + (i % 2) * (CW + G)
    y = M + (i // 2) * (CH + G)
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{CW:.1f}" height="{CH:.1f}" rx="16" class="card" stroke-width="1.3"/>')
    ix = x + PAD
    a(f'<text x="{ix:.1f}" y="{y+32:.1f}" class="ot" font-size="11.5" font-weight="700" letter-spacing="1.5">{c["tag"]}</text>')
    a(f'<text x="{ix:.1f}" y="{y+57:.1f}" class="t" font-size="19" font-weight="700">{c["name"]}</text>')
    a(f'<text x="{ix:.1f}" y="{y+81:.1f}" class="m" font-size="14" font-style="italic">{c["when"]}</text>')
    c["schema"](ix, y + SY, IW)
    fy = y + CH - 50
    a(f'<line x1="{ix:.1f}" y1="{fy-14:.1f}" x2="{ix+IW:.1f}" y2="{fy-14:.1f}" class="sep" stroke-width="1"/>')
    a(f'<text x="{ix:.1f}" y="{fy+18:.1f}" class="m" font-size="11.5" font-weight="700" letter-spacing="1.2">PRODUCE</text>')
    cx = ix + 74
    for f in c["files"]:
        n = len(f.replace("&lt;", "<").replace("&gt;", ">"))
        cw = n * CHAR_W + 24
        a(f'<rect x="{cx:.1f}" y="{fy:.1f}" width="{cw:.1f}" height="26" rx="7" class="o" stroke-width="1.2"/>')
        a(f'<text x="{cx+12:.1f}" y="{fy+17.5:.1f}" class="t mono" font-size="11.5">{f}</text>')
        cx += cw + 12
    if c["note"]:
        a(f'<text x="{cx:.1f}" y="{fy+17.5:.1f}" class="m" font-size="12">{c["note"]}</text>')

a('</svg>')
open(sys.argv[1], 'w').write('\n'.join(o) + '\n')
