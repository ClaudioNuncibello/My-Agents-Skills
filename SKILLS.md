# Skill e regole

Tutte le skill e le regole che uso nel workflow, raggruppate come in [WORKFLOW.md](WORKFLOW.md). Il nome porta al passo del workflow in cui la skill si usa; il link alla fine apre il suo file.

Quasi nessuna è mia. Le ho raccolte da autori che le hanno pubblicate con licenza MIT, e ne ho adattate alcune. Per ognuna trovi l'autore e il link all'originale in [Fonti e crediti](#fonti-e-crediti).

## Installazione

Skill e regole stanno in `.claude/`, già pronte per Claude Code:

```
.claude/skills/<nome>/SKILL.md    le skill
.claude/rules/*.md                le regole
```

Per usarle in ogni progetto basta collegarle alla configurazione utente, lanciando i comandi dalla radice della repo.

macOS e Linux:

```sh
ln -s "$PWD/.claude/skills" ~/.claude/skills
mkdir -p ~/.claude/rules && ln -s "$PWD/.claude/rules" ~/.claude/rules/my-workflow
```

Windows, in PowerShell. Le junction non chiedono permessi di amministratore; `ln -s` in Git Bash invece copia le cartelle, e la copia non segue più la repo:

```powershell
New-Item -ItemType Junction -Path "$HOME\.claude\skills" -Target "$PWD\.claude\skills"
New-Item -ItemType Directory -Force "$HOME\.claude\rules" | Out-Null
New-Item -ItemType Junction -Path "$HOME\.claude\rules\my-workflow" -Target "$PWD\.claude\rules"
```

Il nome `my-workflow` serve: la regola sui principi lo usa per trovare questa repo quando una lezione va salvata nel toolkit.

## Ideazione

[Cosa voglio costruire →](WORKFLOW.md#ideazione-cosa-voglio-costruire)

- **[brainstorm-idea](WORKFLOW.md#brainstorm-idea)** porta un'idea grezza fino a `IDEA.md`: prima apre almeno tre direzioni diverse, poi ne sceglie una con te. [Leggi lo SKILL.md →](.claude/skills/brainstorm-idea/SKILL.md)
- **[research](WORKFLOW.md#research)** cerca su fonti primarie affidabili e salva quello che trova in un file Markdown. [Leggi lo SKILL.md →](.claude/skills/research/SKILL.md)
- **[grill-me](WORKFLOW.md#grill-me)** un'intervista serrata che affina un'idea o un piano, finché non resta nessuna decisione aperta. [Leggi lo SKILL.md →](.claude/skills/grill-me/SKILL.md)

## Setup

[Il contenitore →](WORKFLOW.md#setup-il-contenitore)

- **[setup-project](WORKFLOW.md#setup-project)** prepara la repo, se manca, e un `AGENTS.md` minimo; segnala un `CLAUDE.md` che nasconderebbe `AGENTS.md`. [Leggi lo SKILL.md →](.claude/skills/setup-project/SKILL.md)

## Scheletro

[Le parti e il loro ordine →](WORKFLOW.md#scheletro-le-parti-e-il-loro-ordine)

- **[design-architecture](WORKFLOW.md#design-architecture)** con un'intervista su `IDEA.md` decide componenti, comunicazione e stack, e scrive `ARCHITECTURE.md`, glossario e ADR. [Leggi lo SKILL.md →](.claude/skills/design-architecture/SKILL.md)
- **[prototype](WORKFLOW.md#prototype)** costruisce un prototipo usa e getta per verificare un'ipotesi rischiosa, di logica o di interfaccia. [Leggi lo SKILL.md →](.claude/skills/prototype/SKILL.md)
- **[plan-roadmap](WORKFLOW.md#plan-roadmap)** divide il progetto in milestone in ordine di costruzione e scrive `ROADMAP.md` in un formato fisso, che Refine legge. [Leggi lo SKILL.md →](.claude/skills/plan-roadmap/SKILL.md)
- **[update-agents-md](WORKFLOW.md#update-agents-md)** riallinea `AGENTS.md` al codice: comandi verificati, documenti vivi, regole contraddette dal codice. Si usa di nuovo in Learn. [Leggi lo SKILL.md →](.claude/skills/update-agents-md/SKILL.md)

## Adozione

[Un progetto già avviato →](WORKFLOW.md#adozione-un-progetto-già-avviato)

- **[adopt-workflow](WORKFLOW.md#adopt-workflow)** porta nel workflow un progetto già avviato: mappa i vecchi documenti, li confronta con il codice e li riscrive come documenti di progetto, uno per sessione, su un branch dedicato. [Leggi lo SKILL.md →](.claude/skills/adopt-workflow/SKILL.md)

## Refine

[Cosa deve essere vero →](WORKFLOW.md#refine-cosa-deve-essere-vero)

- **[refine-milestone](WORKFLOW.md#refine-milestone)** trasforma una milestone di `ROADMAP.md` in `REQUIREMENTS.md`, il *cosa* verificato sul codice e sui documenti di progetto; se la milestone è troppo grande, propone come dividerla. [Leggi lo SKILL.md →](.claude/skills/refine-milestone/SKILL.md)

## Plan

[Come, e in quali task →](WORKFLOW.md#plan-come-e-in-quali-task)

- **[create-implementation-plan](WORKFLOW.md#create-implementation-plan)** trasforma i requisiti in `PLAN.md`, un piano a step che una sessione nuova può eseguire; decide il *come*, non il *cosa*. [Leggi lo SKILL.md →](.claude/skills/create-implementation-plan/SKILL.md)
- **[split-plan-tasks](WORKFLOW.md#split-plan-tasks)** raggruppa gli step del piano in task piccoli, ognuno revisionabile e committabile da solo, e li aggiunge a `PLAN.md`. [Leggi lo SKILL.md →](.claude/skills/split-plan-tasks/SKILL.md)

## Act

[Un task alla volta →](WORKFLOW.md#act-un-task-alla-volta)

- **[execute-plan-tasks](WORKFLOW.md#execute-plan-tasks)** esegue un solo task del piano sul suo branch, poi si ferma per la review. [Leggi lo SKILL.md →](.claude/skills/execute-plan-tasks/SKILL.md)

## Consolidate

[Pronta per main? →](WORKFLOW.md#consolidate-pronta-per-main)

- **[self-review](WORKFLOW.md#self-review)** fa rivedere il branch della milestone a un revisore a contesto fresco, finché è pronto per il merge, e scrive `SELF-REVIEW.md`. [Leggi lo SKILL.md →](.claude/skills/self-review/SKILL.md)

## Learn

[Le lezioni e il merge →](WORKFLOW.md#learn-le-lezioni-e-il-merge)

- **[self-improve](WORKFLOW.md#self-improve)** trasforma una correzione ricevuta in una modifica alla skill, al documento o al controllo che la governa, oppure propone una skill nuova. [Leggi lo SKILL.md →](.claude/skills/self-improve/SKILL.md)
- **[update-agents-md](WORKFLOW.md#update-agents-md)** la stessa di Scheletro: riallinea `AGENTS.md` al codice dopo la milestone. [Leggi lo SKILL.md →](.claude/skills/update-agents-md/SKILL.md)

## In qualsiasi momento

[Le procedure fuori ciclo →](WORKFLOW.md#in-qualsiasi-momento-le-procedure-fuori-ciclo)

- **[handoff](WORKFLOW.md#handoff)** riassume la sessione in `HANDOFF.md`, da cui un'altra sessione riparte. [Leggi lo SKILL.md →](.claude/skills/handoff/SKILL.md)
- **[diagnosing-bugs](WORKFLOW.md#diagnosing-bugs)** un ciclo di diagnosi per bug difficili e regressioni di prestazioni: ipotesi, verifiche, causa. [Leggi lo SKILL.md →](.claude/skills/diagnosing-bugs/SKILL.md)
- **[tdd](WORKFLOW.md#tdd)** sviluppo guidato dai test: prima il test che fallisce, poi il codice che lo fa passare; serve nel fix di un bug e in Act. [Leggi lo SKILL.md →](.claude/skills/tdd/SKILL.md)
- **[compact-skill-creator](WORKFLOW.md#compact-skill-creator)** scrive o affina una skill con meno parole possibili, senza perderne l'intento. [Leggi lo SKILL.md →](.claude/skills/compact-skill-creator/SKILL.md)
- **[fresh-eyes-review](WORKFLOW.md#fresh-eyes-review)** fa rivedere un changeset a un agente che non ha visto il ragionamento, così coglie quello che chi l'ha scritto non vede più. [Leggi lo SKILL.md →](.claude/skills/fresh-eyes-review/SKILL.md)

## Skill primitive

Non corrispondono a un passo del workflow: le richiamano altre skill, oppure valgono ogni volta che serve quel tipo di lavoro.

- **grilling** il meccanismo dell'intervista serrata, dentro `grill-me`, `grill-with-docs`, `design-architecture` e `plan-roadmap`. [Leggi lo SKILL.md →](.claude/skills/grilling/SKILL.md)
- **grill-with-docs** come `grill-me`, ma durante l'intervista scrive glossario e ADR; per una decisione di design fuori dallo Scheletro. [Leggi lo SKILL.md →](.claude/skills/grill-with-docs/SKILL.md)
- **domain-modeling** costruisce e affina il modello di dominio, glossario e ADR; dentro `design-architecture` e `grill-with-docs`, e in Learn quando il dominio cambia. [Leggi lo SKILL.md →](.claude/skills/domain-modeling/SKILL.md)
- **codebase-design** un vocabolario per progettare moduli profondi: interfacce, punti di separazione, testabilità; serve in Scheletro e in Plan. [Leggi lo SKILL.md →](.claude/skills/codebase-design/SKILL.md)
- **karpathy-guidelines** linee guida contro gli errori tipici degli LLM quando scrivono codice: semplicità, modifiche mirate, assunzioni dichiarate, criteri di successo verificabili. [Leggi lo SKILL.md →](.claude/skills/karpathy-guidelines/SKILL.md)
- **explain-in-simple-language** spiega codice, decisioni e domande in modo che si capiscano alla prima lettura; vale ogni volta che l'agente spiega o chiede. [Leggi lo SKILL.md →](.claude/skills/explain-in-simple-language/SKILL.md)
- **compact-docs-writer** scrive o riscrive i documenti che gli agenti rileggono spesso, con meno parole possibili e senza perdere regole; serve in Learn, quando si aggiornano `AGENTS.md` e gli altri documenti di progetto. [Leggi lo SKILL.md →](.claude/skills/compact-docs-writer/SKILL.md)

## Regole

Le regole valgono sempre, senza bisogno di richiamarle.

- **workflow-principles** i quattro principi del workflow, validi in ogni fase e procedura. [Leggi la regola →](.claude/rules/workflow-principles.md)
- **workflow** le fasi, cosa produce ognuna e dove stanno i suoi documenti. [Leggi la regola →](.claude/rules/workflow.md)
- **git-workflow** il modello dei branch; git è in sola lettura, tranne per creare i branch previsti, e commit e merge solo su mia richiesta; al push, la bozza della PR. [Leggi la regola →](.claude/rules/git-workflow.md)
- **use-my-mothertongue** chat e documenti delle fasi in italiano; skill, regole, codice e commit in inglese. [Leggi la regola →](.claude/rules/use-my-mothertongue.md)
- **no-ai-attribution** nessuna attribuzione all'AI nei commit e nelle PR. [Leggi la regola →](.claude/rules/no-ai-attribution.md)
- **no-nonsense-comments** i commenti nel codice sono scritti per chi legge dopo, senza contesto sulla sessione. [Leggi la regola →](.claude/rules/no-nonsense-comments.md)
- **self-contained-docs** piani, documenti di design e prompt di passaggio devono funzionare per una sessione nuova, senza contesto. [Leggi la regola →](.claude/rules/self-contained-docs.md)
- **read-other-repos-governing-docs** prima di toccare un'altra repo, si leggono i suoi `AGENTS.md` e `CLAUDE.md`. [Leggi la regola →](.claude/rules/read-other-repos-governing-docs.md)

## Fonti e crediti

Le licenze complete sono in [`licenses/`](licenses/).

**[Matt Pocock](https://github.com/mattpocock), [mattpocock/skills](https://github.com/mattpocock/skills)** (MIT). Versioni prese il 6 dicembre 2026.

- [`codebase-design`](https://github.com/mattpocock/skills/tree/main/skills/engineering/codebase-design): invariata.
- [`diagnosing-bugs`](https://github.com/mattpocock/skills/tree/main/skills/engineering/diagnosing-bugs): adattata, per un bug già su `main` scrive `BUG.md` e si ferma finché non approvi la causa.
- [`domain-modeling`](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling): invariata.
- [`grill-me`](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me): invariata.
- [`grill-with-docs`](https://github.com/mattpocock/skills/tree/main/skills/engineering/grill-with-docs): invariata.
- [`grilling`](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling): invariata.
- [`handoff`](https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff): adattata, salva `HANDOFF.md` nella cartella della fase in corso, con i campi che il workflow chiede.
- [`prototype`](https://github.com/mattpocock/skills/tree/main/skills/engineering/prototype): adattata, tiene il prototipo su un branch `prototype-…` da `main`, con l'esito nel messaggio di commit, senza issue.
- [`research`](https://github.com/mattpocock/skills/tree/main/skills/engineering/research): invariata.
- [`tdd`](https://github.com/mattpocock/skills/tree/main/skills/engineering/tdd): invariata.

**[Engineering in the age of AI](https://github.com/eai-org), [agent-toolkit](https://github.com/eai-org/agent-toolkit)** (MIT, [documentazione](https://eai-org.github.io/agent-toolkit-docs/)). Versioni prese il 6 dicembre 2026. Da agent-toolkit vengono anche lo schema Refine → Plan → Act → Consolidate del ciclo e lo stile di [WORKFLOW.md](WORKFLOW.md) e di questa pagina.

- [`compact-docs-writer`](https://github.com/eai-org/agent-toolkit/tree/main/skills/compact-docs-writer): invariata.
- [`compact-skill-creator`](https://github.com/eai-org/agent-toolkit/tree/main/skills/compact-skill-creator): invariata.
- [`create-implementation-plan`](https://github.com/eai-org/agent-toolkit/tree/main/skills/create-implementation-plan): adattata, parte dal `REQUIREMENTS.md` di una milestone e scrive `PLAN.md` nella stessa cartella.
- [`execute-plan-tasks`](https://github.com/eai-org/agent-toolkit/tree/main/skills/execute-plan-tasks): adattata, lavora su un branch per task e propone `/self-review` solo alla fine del piano.
- [`explain-in-simple-language`](https://github.com/eai-org/agent-toolkit/tree/main/skills/explain-in-simple-language): invariata.
- [`fresh-eyes-review`](https://github.com/eai-org/agent-toolkit/tree/main/skills/fresh-eyes-review): adattata, quando la lanci tu ti fa decidere ogni problema e scrive `REVIEW.md`.
- `refine-milestone`, da [`refine-ticket`](https://github.com/eai-org/agent-toolkit/tree/main/skills/refine-ticket): adattata, parte da una milestone di `ROADMAP.md` invece che da un ticket.
- [`self-improve`](https://github.com/eai-org/agent-toolkit/tree/main/skills/self-improve): invariata.
- [`self-review`](https://github.com/eai-org/agent-toolkit/tree/main/skills/self-review): adattata, rivede il branch di milestone rispetto a `main` e scrive `SELF-REVIEW.md` nella cartella della milestone.
- [`split-plan-tasks`](https://github.com/eai-org/agent-toolkit/tree/main/skills/split-plan-tasks): adattata, propone il messaggio di commit dei task, che `execute-plan-tasks` richiede prima di partire.
- Regole `no-ai-attribution`, `no-nonsense-comments`, `read-other-repos-governing-docs`, `self-contained-docs`: invariate.
- Regola `git-workflow`: adattata da `git-read-only-by-default`.
- Regola `use-my-mothertongue`: adattata dallo snippet in `docs/use-my-mothertongue-rule.md`.

**[andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills)** (MIT, dichiarata nell'intestazione della skill), basata su [un post di Andrej Karpathy](https://x.com/karpathy/status/2015883857489522876) sugli errori tipici degli LLM quando scrivono codice.

- [`karpathy-guidelines`](https://github.com/multica-ai/andrej-karpathy-skills/tree/main/skills/karpathy-guidelines): invariata.

**Mie:** le skill `brainstorm-idea` (ispirata a [`brainstorming`](https://github.com/obra/superpowers/tree/main/skills/brainstorming) di [obra/superpowers](https://github.com/obra/superpowers), da cui non copia testo), `setup-project`, `design-architecture`, `plan-roadmap`, `update-agents-md` e `adopt-workflow`; le regole `workflow` e `workflow-principles`, il workflow descritto in [WORKFLOW.md](WORKFLOW.md) e i grafici del [README](README.md).
