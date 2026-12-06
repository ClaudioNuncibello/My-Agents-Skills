# Skill e regole

Le skill e le regole che uso nel [workflow](WORKFLOW.md): quali servono in ogni fase, da dove vengono e chi le ha scritte.

Quasi nessuna è mia. Le ho raccolte da autori che le hanno pubblicate con licenza MIT, e ne ho adattate alcune. Per ognuna trovi l'autore e il link all'originale in [Fonti e crediti](#fonti-e-crediti).

## Installazione

Skill e regole stanno in `.claude/`, già pronte per Claude Code:

```
.claude/skills/<nome>/SKILL.md    le skill
.claude/rules/*.md                le regole
```

Per usarle in ogni progetto basta collegarle alla configurazione utente:

```sh
ln -s "$PWD/.claude/skills" ~/.claude/skills
mkdir -p ~/.claude/rules && ln -s "$PWD/.claude/rules" ~/.claude/rules/my-workflow
```

Il nome `my-workflow` serve: la regola sui principi lo usa per trovare questa repo quando una lezione va salvata nel toolkit.

## Skill per fase

| Fase | Skill | Cosa fa |
|---|---|---|
| **Ideazione** | `brainstorm-idea` | Porta un'idea grezza fino a `IDEA.md`: prima apre almeno tre direzioni diverse, poi ne sceglie una con te. |
| | `research` | Cerca su fonti primarie affidabili e salva quello che trova in un file Markdown. Serve ad allargare il campo: problema, alternative, strumenti. |
| | `grill-me` | Un'intervista serrata che affina l'idea, una domanda alla volta. Serve a convergere su una direzione. |
| **Setup** | `setup-project` | Prepara il contenitore: la repo, se manca, e un `AGENTS.md` minimo. Segnala un `CLAUDE.md` che nasconderebbe `AGENTS.md`. |
| **Scheletro** | `grill-with-docs` | Come `grill-me`, ma durante l'intervista sull'architettura scrive glossario e ADR. |
| | `prototype` | Costruisce un prototipo usa e getta per verificare un'ipotesi rischiosa, di logica o di interfaccia. |
| | `update-agents-md` | Riallinea `AGENTS.md` al codice: comandi verificati, documenti vivi, regole contraddette dal codice. |
| **Refine** | `refine-milestone` | Trasforma una milestone di `ROADMAP.md` in `REQUIREMENTS.md`: il *cosa*, verificato sul codice e sui documenti di progetto. Se la milestone è troppo grande, propone come dividerla. |
| **Plan** | `create-implementation-plan` | Trasforma i requisiti in `PLAN.md`, un piano a step che una sessione nuova può eseguire. Decide il *come*, non il *cosa*. |
| | `split-plan-tasks` | Raggruppa gli step del piano in task piccoli, ognuno revisionabile e committabile da solo, e li aggiunge a `PLAN.md`. |
| **Act** | `execute-plan-tasks` | Esegue un solo task del piano sul suo branch, poi si ferma per la review. |
| **Consolidate** | `self-review` | Fa rivedere il branch della milestone a un revisore a contesto fresco, finché è pronto per il merge, e scrive `SELF-REVIEW.md`. |
| **Learn** | `self-improve` | Trasforma una correzione ricevuta in una modifica alla skill, al documento o al controllo che la governa, oppure propone una skill nuova. |
| | `update-agents-md` | Riallinea `AGENTS.md` al codice: comandi verificati, documenti vivi, regole contraddette dal codice. |

## Skill primitive

Non corrispondono a una fase. Le richiamano altre skill, oppure valgono ogni volta che serve quel tipo di lavoro.

| Skill | Cosa fa | Dove serve |
|---|---|---|
| `grilling` | Il meccanismo dell'intervista serrata. | dentro `grill-me` e `grill-with-docs` |
| `domain-modeling` | Costruisce e affina il modello di dominio: glossario e ADR. | dentro `grill-with-docs`; in Learn, quando il dominio cambia |
| `codebase-design` | Un vocabolario per progettare moduli profondi: interfacce, punti di separazione, testabilità. | Scheletro, Plan |
| `tdd` | Sviluppo guidato dai test: prima il test che fallisce, poi il codice che lo fa passare. | Act, Bug |
| `karpathy-guidelines` | Linee guida contro gli errori tipici degli LLM quando scrivono codice: semplicità, modifiche mirate, assunzioni dichiarate, criteri di successo verificabili. | ogni volta che si scrive codice |
| `explain-in-simple-language` | Spiega codice, decisioni e domande in modo che si capiscano alla prima lettura. | ogni volta che l'agente spiega o chiede |
| `compact-docs-writer` | Scrive o riscrive i documenti che gli agenti rileggono spesso, con meno parole possibili e senza perdere regole. | Learn, quando aggiorna `AGENTS.md` e gli altri documenti di progetto |

## Skill fuori ciclo

| Procedura | Skill | Cosa fa |
|---|---|---|
| **Handoff** | `handoff` | Riassume la sessione in un documento da cui un'altra sessione riparte. |
| **Bug** | `diagnosing-bugs` | Un ciclo di diagnosi per bug difficili e regressioni di prestazioni: ipotesi, verifiche, causa. |
| | `tdd` | Il test che riproduce il bug, prima della correzione. |
| **Skill di progetto** | `compact-skill-creator` | Scrive o affina una skill con meno parole possibili, senza perderne l'intento. |
| **Review a occhi freschi** | `fresh-eyes-review` | Fa rivedere un changeset a un agente che non ha visto il ragionamento, così coglie quello che chi l'ha scritto non vede più. |

## Regole

Le regole valgono sempre, senza bisogno di richiamarle. Stanno in `.claude/rules/`.

| Regola | Cosa dice |
|---|---|
| `workflow-principles` | I quattro principi del workflow, validi in ogni fase e procedura. |
| `workflow` | Le fasi, cosa produce ognuna e dove stanno i suoi documenti. |
| `git-workflow` | Il modello dei branch. Git è in sola lettura, tranne per creare i branch previsti; commit e merge solo su mia richiesta. |
| `use-my-mothertongue` | Chat e documenti delle fasi in italiano; skill, regole, codice e commit in inglese. |
| `no-ai-attribution` | Nessuna attribuzione all'AI nei commit e nelle PR. |
| `no-nonsense-comments` | I commenti nel codice sono scritti per chi legge dopo, senza contesto sulla sessione. |
| `self-contained-docs` | Piani, documenti di design e prompt di passaggio devono funzionare per una sessione nuova, senza contesto. |
| `read-other-repos-governing-docs` | Prima di toccare un'altra repo, si leggono i suoi `AGENTS.md` e `CLAUDE.md`. |

## Cosa manca

Niente, per ora.

## Fonti e crediti

Le licenze complete sono in [`licenses/`](licenses/).

**[Matt Pocock](https://github.com/mattpocock), [mattpocock/skills](https://github.com/mattpocock/skills)** (MIT). Versioni prese il 6 dicembre 2026.

| Skill | Stato |
|---|---|
| [`codebase-design`](https://github.com/mattpocock/skills/tree/main/skills/engineering/codebase-design) | invariata |
| [`diagnosing-bugs`](https://github.com/mattpocock/skills/tree/main/skills/engineering/diagnosing-bugs) | invariata |
| [`domain-modeling`](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling) | invariata |
| [`grill-me`](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me) | invariata |
| [`grill-with-docs`](https://github.com/mattpocock/skills/tree/main/skills/engineering/grill-with-docs) | invariata |
| [`grilling`](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling) | invariata |
| [`handoff`](https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff) | adattata: salva `HANDOFF.md` nella cartella della fase in corso, con i campi che il workflow chiede |
| [`prototype`](https://github.com/mattpocock/skills/tree/main/skills/engineering/prototype) | invariata |
| [`research`](https://github.com/mattpocock/skills/tree/main/skills/engineering/research) | invariata |
| [`tdd`](https://github.com/mattpocock/skills/tree/main/skills/engineering/tdd) | invariata |

**[Engineering in the age of AI](https://github.com/eai-org), [agent-toolkit](https://github.com/eai-org/agent-toolkit)** (MIT, [documentazione](https://eai-org.github.io/agent-toolkit-docs/)). Versioni prese il 6 dicembre 2026. Da agent-toolkit viene anche lo schema Refine → Plan → Act → Consolidate del ciclo.

| Skill o regola | Stato |
|---|---|
| [`compact-docs-writer`](https://github.com/eai-org/agent-toolkit/tree/main/skills/compact-docs-writer) | invariata |
| [`compact-skill-creator`](https://github.com/eai-org/agent-toolkit/tree/main/skills/compact-skill-creator) | invariata |
| [`create-implementation-plan`](https://github.com/eai-org/agent-toolkit/tree/main/skills/create-implementation-plan) | adattata: parte dal `REQUIREMENTS.md` di una milestone e scrive `PLAN.md` nella stessa cartella |
| [`execute-plan-tasks`](https://github.com/eai-org/agent-toolkit/tree/main/skills/execute-plan-tasks) | adattata: lavora su un branch per task e propone `/self-review` solo alla fine del piano |
| [`explain-in-simple-language`](https://github.com/eai-org/agent-toolkit/tree/main/skills/explain-in-simple-language) | invariata |
| [`fresh-eyes-review`](https://github.com/eai-org/agent-toolkit/tree/main/skills/fresh-eyes-review) | invariata |
| `refine-milestone`, da [`refine-ticket`](https://github.com/eai-org/agent-toolkit/tree/main/skills/refine-ticket) | adattata: parte da una milestone di `ROADMAP.md` invece che da un ticket |
| [`self-improve`](https://github.com/eai-org/agent-toolkit/tree/main/skills/self-improve) | invariata |
| [`self-review`](https://github.com/eai-org/agent-toolkit/tree/main/skills/self-review) | adattata: rivede il branch di milestone rispetto a `main` e scrive `SELF-REVIEW.md` nella cartella della milestone |
| [`split-plan-tasks`](https://github.com/eai-org/agent-toolkit/tree/main/skills/split-plan-tasks) | invariata |
| regole `no-ai-attribution`, `no-nonsense-comments`, `read-other-repos-governing-docs`, `self-contained-docs` | invariate |
| regola `git-workflow` | adattata da `git-read-only-by-default` |
| regola `use-my-mothertongue` | adattata dallo snippet in `docs/use-my-mothertongue-rule.md` |

**[andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills)** (MIT, dichiarata nell'intestazione della skill), basata su [un post di Andrej Karpathy](https://x.com/karpathy/status/2015883857489522876) sugli errori tipici degli LLM quando scrivono codice.

| Skill | Stato |
|---|---|
| [`karpathy-guidelines`](https://github.com/multica-ai/andrej-karpathy-skills/tree/main/skills/karpathy-guidelines) | invariata |

**Mie:** le skill `brainstorm-idea` (ispirata a [`brainstorming`](https://github.com/obra/superpowers/tree/main/skills/brainstorming) di [obra/superpowers](https://github.com/obra/superpowers), da cui non copia testo), `setup-project` e `update-agents-md`; le regole `workflow` e `workflow-principles`, il workflow descritto in [WORKFLOW.md](WORKFLOW.md) e i grafici del [README](README.md).
