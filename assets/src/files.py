"""Genera assets/files.svg: dove stanno i file, colorati per chi li scrive ed etichettati per quanto vivono.
Uso: python3 assets/src/files.py assets/files.svg
"""
import sys

W = 1000
X0 = 40                  # inizio albero
FX = 300                 # inizio colonna dei file
LW = 100                 # larghezza etichetta di durata
LX = W - X0 - LW         # inizio colonna durata
TY = 128                 # prima riga dell'albero
RH = 40                  # altezza riga
CHAR_W = 6.95            # larghezza media carattere mono 11.5px
LABEL_W = 7.55           # larghezza media carattere mono 12.5px

# profondità, cartella, file, livello (p, c, o), durata, nota
rows = [
    (0, "progetto/", ["AGENTS.md", "GLOSSARY.md"], "p", "vivo", "l'agente li carica da qui"),
    (1, ".claude/skills/&lt;nome&gt;/", ["SKILL.md"], "o", "vivo", "skill del progetto"),
    (1, "docs/", [], None, None, None),
    (2, "ideation/", ["IDEA.md"], "p", "vivo", "+ appunti dell'esplorazione"),
    (2, "skeleton/", ["ARCHITECTURE.md", "ROADMAP.md"], "p", "vivo", "prima l'architettura, poi la roadmap"),
    (2, "adr/", ["0001-….md"], "p", "vivo", "una decisione per file"),
    (2, "milestones/01-nome/", ["REQUIREMENTS.md", "PLAN.md", "DECISIONS.md", "SELF-REVIEW.md"], "c", "archivio", None),
    (2, "bugs/01-nome/", ["BUG.md"], "o", "archivio", "un bug per cartella"),
    (2, "reviews/01-oggetto/", ["REVIEW.md"], "o", "archivio", "review fuori da una milestone"),
]
HY = TY + len(rows) * RH + 34    # riga di HANDOFF.md, sotto la linea
H = HY + RH + 46

o = []
a = o.append


def plain(s):
    return s.replace("&lt;", "<").replace("&gt;", ">")


a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="title desc">')
a('<title id="title">Dove stanno i file</title>')
a('<desc id="desc">Il colore dice chi scrive il file: livello progetto, ciclo o procedure fuori ciclo. '
  'L\'etichetta dice quanto vive: vivo se Learn lo tiene aggiornato, archivio se resta com\'era a fine lavoro, temporaneo se si cancella a fine fase. '
  'Nella radice: AGENTS.md e GLOSSARY.md, vivi. In .claude/skills/nome/: SKILL.md, vivo. '
  'In docs/: ideation/ con IDEA.md, skeleton/ con ARCHITECTURE.md e ROADMAP.md, adr/ con un file per decisione, tutti vivi; '
  'milestones/01-nome/ con REQUIREMENTS.md, PLAN.md, DECISIONS.md e SELF-REVIEW.md, d\'archivio; '
  'bugs/01-nome/ con BUG.md e reviews/01-oggetto/ con REVIEW.md, d\'archivio. '
  'HANDOFF.md è temporaneo e sta nella cartella della fase in corso. '
  'Durante l\'Adozione di un progetto già avviato ci sono anche docs/ADOPTION.md e docs-legacy/, temporanei.</desc>')
a('''<style>
  .t{fill:#1f2328}.m{fill:#59636e}
  .tree{stroke:#afb8c1;fill:none}
  .p{fill:#eef0ff;stroke:#5b5bd6}.pt{fill:#5b5bd6}
  .c{fill:#e3f6f2;stroke:#139a85}.ct{fill:#139a85}
  .o{fill:#fff6e5;stroke:#c98a1e}.ot{fill:#b07414}
  .live{fill:#ffffff;stroke:#59636e}.arch{fill:#f6f8fa;stroke:#d0d7de}.tmp{fill:#ffffff;stroke:#8c959f}
  .sep{stroke:#d0d7de}
  text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}
  .mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
  @media (prefers-color-scheme:dark){
    .t{fill:#e6edf3}.m{fill:#9198a1}
    .tree{stroke:#484f58}
    .p{fill:#1d1f3d;stroke:#8f90f5}.pt{fill:#a5a6ff}
    .c{fill:#0f2f2a;stroke:#35c7b0}.ct{fill:#4fd8c1}
    .o{fill:#33270f;stroke:#e0a540}.ot{fill:#f0b95a}
    .live{fill:#0d1117;stroke:#9198a1}.arch{fill:#161b22;stroke:#30363d}.tmp{fill:#0d1117;stroke:#6e7681}
    .sep{stroke:#30363d}
  }
</style>''')


def life(x, y, kind):
    cls = {"vivo": "live", "archivio": "arch", "temporaneo": "tmp"}[kind]
    dash = ' stroke-dasharray="4 3"' if kind == "temporaneo" else ''
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{LW}" height="24" rx="12" class="{cls}" stroke-width="1.3"{dash}/>')
    tcls = "m" if kind == "archivio" else "t"
    fw = ' font-weight="650"' if kind == "vivo" else ''
    a(f'<text x="{x+LW/2:.1f}" y="{y+16.5:.1f}" text-anchor="middle" class="{tcls}" font-size="12.5"{fw}>{kind}</text>')


def chips(x, y, files, lvl):
    for f in files:
        cw = len(plain(f)) * CHAR_W + 22
        a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw:.1f}" height="26" rx="7" class="{lvl}" stroke-width="1.2"/>')
        a(f'<text x="{x+11:.1f}" y="{y+17.5:.1f}" class="t mono" font-size="11.5">{f}</text>')
        x += cw + 8
    return x


# ---------- legenda ----------
a(f'<text x="{X0}" y="34" class="m" font-size="11.5" font-weight="700" letter-spacing="1.2">IL COLORE DICE CHI LO SCRIVE</text>')
lx = X0
for cls, label in (("p", "livello progetto"), ("c", "ciclo"), ("o", "fuori ciclo")):
    a(f'<rect x="{lx}" y="48" width="16" height="16" rx="4" class="{cls}" stroke-width="1.3"/>')
    a(f'<text x="{lx+24}" y="61" class="t" font-size="13">{label}</text>')
    lx += 24 + len(label) * 7 + 26
rx = 540
a(f'<text x="{rx}" y="34" class="m" font-size="11.5" font-weight="700" letter-spacing="1.2">L\'ETICHETTA DICE QUANTO VIVE</text>')
legend = (("vivo", "aggiornato da Learn"), ("archivio", "non cambia più"), ("temporaneo", "si cancella"))
# tre etichette affiancate, ognuna con la sua spiegazione sotto
for k, (kind, desc) in enumerate(legend):
    x = rx + k * (LW + 46)
    life(x, 45, kind)
    a(f'<text x="{x+LW/2:.1f}" y="88" text-anchor="middle" class="m" font-size="11.5">{desc}</text>')

a(f'<line x1="{X0}" y1="{TY-24}" x2="{W-X0}" y2="{TY-24}" class="sep" stroke-width="1"/>')

# ---------- albero ----------
def ind(d):
    return X0 + 6 + (d - 1) * 26    # x della linea verticale del genitore


mids = [TY + i * RH + RH / 2 for i in range(len(rows))]
# linee verticali: figli della radice e figli di docs/
for parent_row, depth in ((0, 1), (2, 2)):
    last = max(i for i, r in enumerate(rows) if r[0] == depth and i > parent_row
               and all(rows[j][0] >= depth for j in range(parent_row + 1, i + 1)))
    vx = ind(depth)
    a(f'<path d="M{vx} {mids[parent_row]+10:.1f} V{mids[last]:.1f}" class="tree" stroke-width="1.4"/>')

for i, (d, folder, files, lvl, dur, note) in enumerate(rows):
    my = mids[i]
    if d == 0:
        tx = X0
    else:
        vx = ind(d)
        a(f'<path d="M{vx} {my:.1f} H{vx+14}" class="tree" stroke-width="1.4"/>')
        tx = vx + 20
    a(f'<text x="{tx}" y="{my+4.5:.1f}" class="t mono" font-size="12.5" font-weight="600">{folder}</text>')
    if files:
        # filo tratteggiato dalla cartella ai suoi file
        ex = tx + len(plain(folder)) * LABEL_W + 10
        a(f'<path d="M{ex:.1f} {my:.1f} H{FX-8}" class="tree" stroke-width="1" stroke-dasharray="1 4"/>')
        nx = chips(FX, my - 13, files, lvl)
        if note:
            a(f'<text x="{nx+6:.1f}" y="{my+4.5:.1f}" class="m" font-size="12.5">{note}</text>')
        life(LX, my - 12, dur)

# ---------- HANDOFF.md ----------
a(f'<line x1="{X0}" y1="{HY-28}" x2="{W-X0}" y2="{HY-28}" class="sep" stroke-width="1" stroke-dasharray="2 4"/>')
a(f'<text x="{X0}" y="{HY+4.5}" class="m" font-size="12.5" font-style="italic">solo quando serve</text>')
nx = chips(FX, HY - 13, ["HANDOFF.md"], "o")
a(f'<text x="{nx+6:.1f}" y="{HY+4.5}" class="m" font-size="12.5">nella cartella della fase in corso</text>')
life(LX, HY - 12, "temporaneo")
nx = chips(FX, HY + RH - 13, ["docs/ADOPTION.md", "docs-legacy/"], "p")
a(f'<text x="{nx+6:.1f}" y="{HY+RH+4.5}" class="m" font-size="12.5">durante l\'Adozione</text>')
life(LX, HY + RH - 12, "temporaneo")

a('</svg>')
open(sys.argv[1], 'w').write('\n'.join(o) + '\n')
