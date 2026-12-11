# Review: skill contro l'uso proposto

## Intento

Ogni skill in `.claude/skills/` deve comportarsi come la descrivono `README.md`, `WORKFLOW.md`,
`SKILLS.md` e le regole in `.claude/rules/`, e ogni uso documentato deve avere una skill che lo
supporta.

## Oggetto

Le skill in `.claude/skills/<nome>/` (esclusi `synced/`, `.trash/`, `licenses/`) contro i documenti
e le regole sopra, su `main` a `90acad9`. Revisore: sub-agent general-purpose a contesto pulito,
in sola lettura.

Non letti o letti in parte: `prototype/UI.md` (prime 83 righe), `karpathy-guidelines/SKILL.md`
(prime 39), `codebase-design/SKILL.md` (prime 20), `compact-docs-writer/scripts/check-doc.sh`
(solo grep); non letti `codebase-design/DEEPENING.md`, `codebase-design/DESIGN-IT-TWICE.md`,
`tdd/tests.md`, `tdd/mocking.md`, `diagnosing-bugs/scripts/hitl-loop.template.sh`; gli SVG di
`assets/` giudicati dal testo alternativo.

## Decisioni di fondo

Prese durante la review, valgono per tutte le correzioni:

- **Ogni merge passa da una pull request su GitHub**, verso `main` e verso qualsiasi altro branch,
  anche senza collaboratori: permette la CI e tiene pulita la history. Niente commit o merge locali
  su `main`, niente merge locali tra branch. L'agente propone push del branch, titolo e
  descrizione della PR; il merge lo fa l'utente su GitHub. I branch nuovi partono da `origin/main`
  dopo un `git fetch`.
- **Raccomandazione**: `main` protetto su GitHub (branch protection, niente push diretti). Resta
  una raccomandazione di una riga (README, `git-workflow.md`, consiglio di `/setup-project`);
  nessuna skill che configura GitHub, nessuna CI imposta.
- **Modello a gruppi** in Act: un gruppo di `PLAN.md` è un branch, ogni task è un commit su quel
  branch (un task per sessione), il gruppo entra nel branch di milestone con una PR che tiene i
  commit. I task piccoli sono voluti: la revisione procede un commit alla volta.
- **Numeri di milestone stabili**: una milestone divisa in Refine tiene il suo nome per la prima
  parte (`m02-nome`, il branch esiste già) e le altre prendono una lettera (`m02b-…`, `m02c-…`,
  cartella `docs/milestones/02b-…/`, branch dei gruppi `m02b-…`); una milestone già divisa prende
  la prima lettera libera. Nessuna milestone viene mai rinumerata.

## Problemi

| # | Dove | Problema e scenario | Decisione | Perché / correzione |
|---|---|---|---|---|
| 1 | `plan-roadmap/SKILL.md:20-23, 80-81`; `refine-milestone/SKILL.md:26-38`; `git-workflow.md:8-12`; `README.md:103`; `WORKFLOW.md:199` | Da `main` una milestone avviata sembra non iniziata (la sua cartella esiste solo sul suo branch) e la divisione in Refine rinumera le successive solo sul branch: `/plan-roadmap` su `main` può rimaneggiare m02 e dare a una funzionalità nuova un numero già preso (due m04 dopo il merge). | Correggere | Refine divide con le lettere (vedi Decisioni di fondo). `/plan-roadmap`: una milestone con un branch `mNN…` non ancora unito a `main` (locale o su `origin`) è avviata e resta intatta; se esiste, `ROADMAP.md` si aggiorna su quel branch; altrimenti su un branch dedicato, che entra in `main` con una PR. Il formato `mNN` con lettera opzionale va aggiornato ovunque compare: `plan-roadmap`, `refine-milestone`, `close-milestone`, `execute-plan-tasks`, `workflow.md`, `git-workflow.md`, README. |
| 2 | `diagnosing-bugs/SKILL.md:22-28`; `tdd/SKILL.md`; `WORKFLOW.md:227`; `workflow.md:54-57`; `git-workflow.md:17-27` | Nessuna skill crea `fix-…` e la regola git non lo permette: lanciato su un branch di task, il fix entra nella milestone invece che su `main`. | Correggere | `/diagnosing-bugs`, per un bug su `main`, crea `fix-<slug>` da `origin/main` prima di scrivere `BUG.md`; `git-workflow.md` aggiunge `fix-` ai branch che l'agente può creare; a fine fix la skill propone la PR verso `main` e poi quella di `main` nel branch di milestone aperto, e si ferma. |
| 3 | `split-plan-tasks/SKILL.md:33-37` | Il task è "il pezzo più piccolo", non il lavoro di una sessione; nessun controllo sul limite di ~5. | Scartato | I task piccoli sono voluti: diventano commit di un branch di gruppo, rivisti uno alla volta (modello a gruppi, vedi Decisioni di fondo e #14). |
| 4 | `prototype/SKILL.md:30`; `prototype/LOGIC.md:56-58`; `design-architecture/SKILL.md:56-73`; `WORKFLOW.md:77` | La skill porta la decisione "nel codice vero" (su `main` durante lo Scheletro), fa il commit senza fermarsi, e il verdetto resta in un messaggio di commit che `/design-architecture` non legge. | Correggere | Modifica minima, la skill è poco usata: niente codice vero durante lo Scheletro; la skill crea `prototype-<slug>` da `origin/main`, propone il messaggio di commit con verdetto e domanda e si ferma; rimanda a `/design-architecture`, che legge i messaggi di commit dei branch `prototype-*` per segnare l'ipotesi `verificata (<prova>)`. |
| 5 | `fresh-eyes-review/SKILL.md:45-49`; `workflow.md:61-63` | Lanciata in una sessione nuova su codice, il revisore può leggere `PLAN.md` e `DECISIONS.md` dal branch. | Correggere | Quando l'oggetto è codice, escludere sempre `PLAN.md` e `DECISIONS.md` delle milestone, chiunque abbia scritto il codice; `REQUIREMENTS.md` resta leggibile. |
| 6 | `brainstorm-idea/SKILL.md:19-20, 53`; `README.md:93, 101`; `WORKFLOW.md:193-197` | Nessuna domanda "aggiorna o ricomincia" e rimando fisso a `/setup-project`, che su un progetto avviato devia verso `/update-agents-md`: architettura e roadmap saltate. | Correggere | Con un `IDEA.md` esistente chiede una volta: **aggiorna** (consigliato, lavora solo su ciò che cambia) o **ricomincia**. Rimanda a `/setup-project` solo senza `AGENTS.md` e senza `ARCHITECTURE.md`, altrimenti a `/design-architecture`. |
| 7 | `adopt-workflow/SKILL.md:59-63`; `design-architecture/SKILL.md:49-62`; `plan-roadmap/SKILL.md:25-26, 73` | L'Adozione scrive `ARCHITECTURE.md` senza i titoli esatti e senza `## Ipotesi`: le ipotesi non arrivano alle milestone, le skill successive non trovano le sezioni. | Correggere | `ARCHITECTURE.md` "nel formato del passo 3 di `design-architecture`", `## Ipotesi` inclusa: `verificata` se il codice esistente la dimostra, altrimenti `da verificare`. |
| 8 | `use-my-mothertongue.md:10-13`; `refine-milestone/SKILL.md:97-121`; `create-implementation-plan/SKILL.md:129-172`; `split-plan-tasks/SKILL.md:60-72`; `execute-plan-tasks/SKILL.md:23, 30-31`; `self-review/SKILL.md:216-256` | Etichette inglesi in documenti da scrivere in italiano, senza dire se tradurle: un `## Task` o `*Dipende da*` rompe `execute-plan-tasks`. | Correggere (A) | Ogni skill dichiara che le sue etichette strutturali restano verbatim, come sono oggi; testo in italiano, etichette in inglese. Nessuna skill lettrice cambia. |
| 9 | `workflow.md:52-53`; `README.md:119`; `handoff/SKILL.md:14-16`; `close-milestone/SKILL.md:15-16`; `update-agents-md/SKILL.md:36` | Nessuna skill cancella `HANDOFF.md`: entra nei commit e arriva su `main`. | Correggere | `handoff`: la sessione che riprende lo cancella alla chiusura della fase, prima di proporne il commit (anche a livello progetto). `close-milestone`: prima di proporre la PR verso `main` cancella ogni `HANDOFF.md` rimasto nella cartella della milestone (unica eccezione al "non si modifica"). `update-agents-md`: non è un documento d'archivio. |
| 10 | `compact-skill-creator/SKILL.md:151, 191-194`; `WORKFLOW.md:235`; `workflow.md:58-60` | Alla prima skill di un progetto non trova skill vicine, quindi non scrive la riga in `AGENTS.md`; il test dei trigger della regola non si fa per le skill manuali. | Correggere | `compact-skill-creator` scrive sempre la riga in `AGENTS.md` per una skill in `.claude/skills/` di un progetto. La regola `workflow.md` cambia: test dei trigger solo per le skill che si attivano da sole. |
| 11 | `self-review/SKILL.md:25-32, 45-47` | Confronta con `origin/main`, che sarebbe vecchio se il merge su `main` fosse locale. | Scartato | Il merge su `main` avviene sempre con una PR su GitHub: `origin/main` dopo un `git fetch` è il confronto giusto. |
| 12 | `self-review/SKILL.md:118-119`; `fresh-eyes-review/SKILL.md:86`; `close-milestone/SKILL.md:15-16, 41-42` | Rimandare a "un task di `PLAN.md`" non porta da nessuna parte: nessuna skill lo scrive in `## Tasks`. | Correggere | Togliere quella destinazione: dentro la milestone si corregge subito; fuori si rimanda a `ROADMAP.md` (milestone nuova) o a un `BUG.md`. |
| 13 | `grill-me/SKILL.md:4`; `grill-with-docs/SKILL.md:4`; `compact-skill-creator/SKILL.md:40-42` | `disable-model-invocation: true` senza `type: flow`: `check-skill.sh` fallisce. L'effetto dichiarato (skill nascosta anche a mano) non è verificato sulla documentazione ufficiale. | Correggere | Aggiungere `type: flow` a entrambe. |
| 14 | `split-plan-tasks/SKILL.md:14-15, 38`; `execute-plan-tasks/SKILL.md:119`; `git-workflow.md:13-16`; `README.md:124, 131` | Il gruppo è "una PR" ma il modello dei branch non ha né PR né branch per gruppo. | Correggere | Adottare il modello a gruppi (vedi Decisioni di fondo): il gruppo è una PR verso il branch di milestone. Aggiornare `split-plan-tasks`, `execute-plan-tasks` (branch per gruppo, un commit per task, propone la PR a gruppo completo), `git-workflow.md`, `workflow.md` (il limite di ~5 conta i gruppi), README, `assets/src/git.py` e `assets/git.svg`, la sezione "Portare il task nella milestone" di `WORKFLOW.md`. |
| 15 | `tdd/SKILL.md:38`; `research/SKILL.md:12`; `WORKFLOW.md:37` | `tdd` rimanda a una skill `code-review` che non esiste; `research` salva la prima nota "in un posto sensato". | Correggere | `tdd` rimanda alla fase di review (`/self-review` in Consolidate); `research` salva nella cartella `docs/` della fase in corso (es. `docs/ideation/`). |
| 16 | `git-workflow.md:3-16`; `close-milestone/SKILL.md:88-94`; `setup-project`, `design-architecture/SKILL.md:71`, `plan-roadmap/SKILL.md:80`; `refine-milestone/SKILL.md:38`; README sezione Git | Trovato durante la decisione, non dal revisore. Skill e regole danno per scontato che `main` si modifichi in locale (commit dei documenti di progetto su `main`, merge `--no-ff` locale in Learn, branch dal `main` locale), mentre ogni merge passa da una PR. | Correggere | Applicare le Decisioni di fondo: nessun commit diretto su `main`, i documenti di progetto passano da un branch e una PR; Learn propone la PR della milestone (titolo e descrizione, il riepilogo che oggi va nel messaggio di merge); branch nuovi da `origin/main` dopo `git fetch`; raccomandazione di `main` protetto nel README, in `git-workflow.md` e come consiglio di `/setup-project`. |

## Come applicare

Ogni modifica a un `SKILL.md` passa da `compact-skill-creator` (con aumento di versione), ogni
modifica a un documento da `compact-docs-writer`; ogni diff si mostra e si applica solo con
l'approvazione dell'utente. Gli SVG si rigenerano dagli script in `assets/src/`. Aggiornare
`SKILLS.md` e `WORKFLOW.md` dove cambiano comandi, branch o prodotti di una skill.

Si lavora file per file: aperta una skill, si applicano insieme tutti i problemi che la
riguardano. Branch `fix-skills-vs-workflow`, da `origin/main`; una sessione per gruppo, in ordine.
A fine sessione: spuntare il gruppo qui sotto e proporre il messaggio di commit. Finiti i quattro,
proporre push e PR verso `main` (titolo e descrizione).

## Avanzamento

- [x] **Sessione 1, regole e documenti** (prima, fissano il modello git):
  `git-workflow.md` (1, 2, 14, 16), `workflow.md` (1, 10, 14), `README.md` con
  `assets/src/git.py` e `assets/git.svg` (1, 14, 16), `WORKFLOW.md` (sezione "Portare il task
  nella milestone", nomi dei branch; 1, 14).
- [x] **Sessione 2, skill del ciclo**: `refine-milestone` (1, 8, 16), `create-implementation-plan`
  (8), `split-plan-tasks` (8, 14), `execute-plan-tasks` (1, 8, 14), `self-review` (8, 12),
  `close-milestone` (1, 9, 16).
- [ ] **Sessione 3, skill del livello progetto**: `brainstorm-idea` (6), `setup-project` (16),
  `design-architecture` (4, 16), `prototype` (4), `plan-roadmap` (1, 16), `adopt-workflow` (7, 16).
- [ ] **Sessione 4, fuori ciclo e piccole**: `diagnosing-bugs` (2), `fresh-eyes-review` (5, 12),
  `handoff` e `update-agents-md` (9), `compact-skill-creator` (10), `grill-me` e
  `grill-with-docs` (13), `tdd` e `research` (15).
