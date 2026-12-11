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
**[Consolidate](#consolidate)**: [self-review](#self-review)\
**[Learn](#learn)**: [close-milestone](#close-milestone)\
**[Una funzionalità nuova](#una-funzionalità-nuova)**: [brainstorm-idea](#brainstorm-idea), [design-architecture](#design-architecture), [plan-roadmap](#plan-roadmap)\
**[In qualsiasi momento](#in-qualsiasi-momento)**: [handoff](#handoff), [diagnosing-bugs](#diagnosing-bugs), [tdd](#tdd), [compact-skill-creator](#compact-skill-creator), [self-improve](#self-improve), [fresh-eyes-review](#fresh-eyes-review)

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

*La milestone è pronta per main?* Un revisore a contesto fresco rivede il branch, e ogni finding rimandato resta scritto con quanto serve a eseguirlo.

### self-review

```
/self-review usa come revisore un subagent general-purpose con modello sonnet
```

Senza indicazioni la sessione sceglie da sé l'agente e il modello. General-purpose perché rivede il codice e può lanciare i test; Explore cerca soltanto, e un fork erediterebbe la chat.

`docs/milestones/01-nome/SELF-REVIEW.md`, da committare sul branch di milestone: i suoi rimandi e le sue lezioni sono l'input di Learn.

## Learn

*Cosa ho imparato?* Un solo comando: si esegue quello che la milestone ha lasciato a Learn, si aggiornano documenti di progetto, `AGENTS.md` e regole, poi il merge su main chiude il ciclo.

### close-milestone

```
/close-milestone
```

Senza argomento prende la milestone del branch corrente. Raccoglie i rimandi di `SELF-REVIEW.md`, le deviazioni di `REQUIREMENTS.md`, `PLAN.md` e `DECISIONS.md`; aggiorna `ROADMAP.md` e gli altri documenti di progetto, poi `AGENTS.md` con `update-agents-md`; propone le lezioni con `self-improve`.

Si ferma tre volte, ognuna con il messaggio proposto: il commit sul branch di milestone, quello nel toolkit se una lezione ci è finita, il merge `--no-ff` su `main`. Poi il ciclo riparte da Refine con la milestone successiva.

## Una funzionalità nuova

*Serve una parte che la roadmap non prevede?* Si rilancia il livello progetto solo dal punto che la funzionalità tocca, e a ogni skill che trova il suo documento si risponde *aggiorna*:

- sta nell'architettura attuale → `/plan-roadmap`;
- richiede una parte nuova in `ARCHITECTURE.md` → `/design-architecture`, poi `/plan-roadmap`;
- contraddice `IDEA.md` → `/brainstorm-idea`, poi `/design-architecture` e `/plan-roadmap`.

`ROADMAP.md` con la nuova milestone, numerata dopo l'ultima; le milestone chiuse o già avviate restano com'erano. Poi il ciclo riparte da [Refine](#refine) su quella milestone.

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

### self-improve

```
/self-improve <la correzione da ricordare>
```

La modifica alla skill, alla regola o al documento, proposta come diff e applicata solo con il tuo ok.

### fresh-eyes-review

```
/fresh-eyes-review <l'oggetto> rispetto a <cosa dovrebbe fare>
```

`REVIEW.md` accanto all'oggetto, o in `docs/reviews/01-nome/`, con i problemi che decidi tu uno per uno.
