# Workflow

Come uso le skill, fase per fase: per ognuna il comando da lanciare e cosa produce per la fase dopo. Cosa fa ogni skill è in [SKILLS.md](SKILLS.md).

**In questa pagina**

**[Ideazione](#ideazione)**: [brainstorm-idea](#brainstorm-idea), [research](#research), [grill-me](#grill-me)\
**[Setup](#setup)**: [setup-project](#setup-project)\
**[Scheletro](#scheletro)**: [design-architecture](#design-architecture), [prototype](#prototype), [plan-roadmap](#plan-roadmap), [update-agents-md](#update-agents-md)\
**[Adozione](#adozione)**: [adopt-workflow](#adopt-workflow)\
**[Refine](#refine)**: [refine-milestone](#refine-milestone)\
**[Plan](#plan)**: [create-implementation-plan](#create-implementation-plan), [split-plan-tasks](#split-plan-tasks)\
**[Act](#act)**: [execute-plan-tasks](#execute-plan-tasks), [Portare il task nella milestone](#portare-il-task-nella-milestone)\
**[Consolidate](#consolidate)**: [self-review](#self-review), [Bozza del messaggio di merge](#bozza-del-messaggio-di-merge)\
**[Learn](#learn)**: [Chiudere la milestone](#chiudere-la-milestone), [self-improve](#self-improve), [update-agents-md](#update-agents-md-1), [Merge su main](#merge-su-main)\
**[In qualsiasi momento](#in-qualsiasi-momento)**: [handoff](#handoff), [diagnosing-bugs](#diagnosing-bugs), [tdd](#tdd), [compact-skill-creator](#compact-skill-creator), [fresh-eyes-review](#fresh-eyes-review)

## Ideazione

*Cosa voglio costruire, e perché?* Facoltativa: prima si allarga il campo, poi si sceglie una direzione.

### brainstorm-idea

```
/brainstorm-idea <la tua idea>
```

`docs/ideation/IDEA.md`, con gli appunti delle ricerche accanto: il punto di partenza di Setup e Scheletro.

### research

```
/research <la domanda>
```

Un file Markdown con le fonti citate, accanto agli altri appunti della fase.

### grill-me

```
/grill-me <l'idea o il piano>
```

Le decisioni prese, in chat; non scrive file.

## Setup

*Dove vivrà il progetto?* Si prepara solo il contenitore: la repo e un `AGENTS.md` minimo.

### setup-project

```
/setup-project
```

La repo e un `AGENTS.md` minimo, da committare su `main` prima dello Scheletro.

## Scheletro

*Di quali parti è fatto, e in che ordine le costruisco?* In due sessioni: prima l'architettura, poi la roadmap a milestone.

### design-architecture

```
/design-architecture
```

`docs/skeleton/ARCHITECTURE.md`, `GLOSSARY.md` e gli ADR in `docs/adr/`: la base di `plan-roadmap`.

### prototype

```
/prototype <l'ipotesi da verificare>
```

Un prototipo sul branch `prototype-nome`, che non torna su `main`; l'esito va in `ARCHITECTURE.md` con `/design-architecture`.

### plan-roadmap

```
/plan-roadmap
```

`docs/skeleton/ROADMAP.md`, le milestone in ordine di costruzione: Refine parte dalla prima.

### update-agents-md

```
/update-agents-md
```

`AGENTS.md` completo, con i comandi verificati e i link ai documenti.

## Adozione

*Come porto nel workflow un progetto già avviato?* Prende il posto di Ideazione, Setup e Scheletro, tutta sul branch `adopt-workflow`.

### adopt-workflow

```
/adopt-workflow
```

A ogni sessione il passo successivo: prima `docs/ADOPTION.md`, poi un documento di progetto alla volta, infine `REVIEW.md` e la bozza del merge su `main`.

## Refine

*Cosa deve essere vero quando la milestone è finita?* Si trasforma una milestone della roadmap nei suoi requisiti, senza dire come costruirla.

### refine-milestone

```
/refine-milestone
```

Senza argomento prende la prima milestone aperta di `ROADMAP.md`.

`docs/milestones/01-nome/REQUIREMENTS.md` sul branch `m01-nome`: l'input di Plan.

## Plan

*Come ci arrivo, e in quali task?* Si prendono le scelte tecniche e si divide il lavoro in task da una sessione l'uno.

### create-implementation-plan

```
/create-implementation-plan docs/milestones/01-nome/REQUIREMENTS.md
```

`docs/milestones/01-nome/PLAN.md`, un piano a step: l'input di `split-plan-tasks`.

### split-plan-tasks

```
/split-plan-tasks docs/milestones/01-nome/PLAN.md
```

La sezione `## Tasks` in fondo a `PLAN.md`, un task per ogni sessione di Act.

## Act

*Come implemento questo task?* Un task per sessione, sul suo branch, che poi entra nella milestone come un solo commit.

### execute-plan-tasks

```
/execute-plan-tasks docs/milestones/01-nome/PLAN.md
```

Senza numero prende il primo task non spuntato; con `… PLAN.md 1.2` esegue un task preciso.

Codice e test sul branch del task (`m01-t1.1-nome`), il task spuntato in `PLAN.md`, le righe nuove di `DECISIONS.md` e l'oggetto del commit.

### Portare il task nella milestone

```
fai lo squash di m01-t1.1-nome in m01-nome con il messaggio proposto
```

Un solo commit sul branch di milestone; poi `execute-plan-tasks` per il task successivo, in una sessione nuova.

## Consolidate

*La milestone è pronta per main?* Un revisore a contesto fresco rivede il branch, poi si scrive il messaggio di merge.

### self-review

```
/self-review usa come revisore un subagent general-purpose con modello sonnet
```

Senza indicazioni la sessione sceglie da sé l'agente e il modello. General-purpose perché rivede il codice e può lanciare i test; Explore cerca soltanto, e un fork erediterebbe la chat.

`docs/milestones/01-nome/SELF-REVIEW.md`, da committare sul branch di milestone.

### Bozza del messaggio di merge

```
scrivi la bozza del messaggio di merge di m01-nome su main: cosa è stato consegnato, come verificarlo, cosa resta aperto
```

Il testo del messaggio, in chat, da approvare prima del merge.

## Learn

*Cosa ho imparato?* Si aggiornano i documenti di progetto e le regole, poi il merge su main chiude il ciclo.

### Chiudere la milestone

```
segna m01-nome come chiusa in ROADMAP.md e aggiorna IDEA.md, ARCHITECTURE.md, GLOSSARY.md o gli ADR dove il lavoro li ha smentiti
```

I documenti di progetto aggiornati, sul branch di milestone.

### self-improve

```
/self-improve le lezioni di m01-nome
```

La modifica alla skill, alla regola o al documento, proposta come diff e applicata solo con il tuo ok.

### update-agents-md

```
/update-agents-md
```

`AGENTS.md` riallineato al codice dopo la milestone.

### Merge su main

```
fai il merge --no-ff di m01-nome su main con il messaggio approvato
```

La milestone su `main`; il ciclo riparte da Refine con la milestone successiva.

## In qualsiasi momento

*Cosa serve fuori dal percorso?* Procedure fuori ciclo, da usare solo quando servono.

### handoff

```
/handoff <cosa resta da fare>
```

`HANDOFF.md` nella cartella della fase in corso: la sessione nuova lo confronta con branch, `git status` e test, poi riprende.

### diagnosing-bugs

```
/diagnosing-bugs <il sintomo>
```

`docs/bugs/01-nome/BUG.md` con sintomo, riproduzione e causa; il fix parte solo dopo che approvi la causa.

### tdd

```
/tdd <il comportamento o il bug>
```

Prima il test che fallisce, poi il codice che lo fa passare; per un bug, sul branch `fix-nome` partito da `main`.

### compact-skill-creator

```
/compact-skill-creator <la procedura che ripeti>
```

`.claude/skills/nome/SKILL.md`, applicato solo con il tuo ok, e una riga in `AGENTS.md` che lo richiama.

### fresh-eyes-review

```
/fresh-eyes-review <l'oggetto> rispetto a <cosa dovrebbe fare>
```

`REVIEW.md` accanto all'oggetto, o in `docs/reviews/01-nome/`, con i problemi che decidi tu uno per uno.
