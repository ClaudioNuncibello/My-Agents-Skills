# Workflow

Come uso le skill, passo per passo. Per ogni passo: il file che prende dal passo prima, il comando da lanciare e cosa restituisce.

Il perché del workflow, i principi e il modello dei branch sono nel [README](README.md). L'elenco di tutte le skill e delle regole è in [SKILLS.md](SKILLS.md).

**[Ideazione](#ideazione-cosa-voglio-costruire)** `IDEA.md` → **[Setup](#setup-il-contenitore)** `AGENTS.md` → **[Scheletro](#scheletro-le-parti-e-il-loro-ordine)** `ARCHITECTURE.md`, `ROADMAP.md` → **[Refine](#refine-cosa-deve-essere-vero)** `REQUIREMENTS.md` → **[Plan](#plan-come-e-in-quali-task)** `PLAN.md` → **[Act](#act-un-task-alla-volta)** codice, `DECISIONS.md` → **[Consolidate](#consolidate-pronta-per-main)** `SELF-REVIEW.md` → **[Learn](#learn-le-lezioni-e-il-merge)** documenti aggiornati, merge su main

Ideazione, Setup e Scheletro si fanno una volta sola, all'inizio del progetto. Per un progetto già avviato li sostituisce l'[Adozione](#adozione-un-progetto-già-avviato). Da Refine a Learn è il ciclo, che si ripete per ogni milestone della roadmap.

Ogni passo parte in una sessione nuova e riceve un file, non la chat. Prima di passare al passo successivo approvo il file e lo committo: su `main` nel livello progetto, sul branch di milestone nel ciclo. La sessione propone il messaggio di commit, il commit lo faccio io.

Gli esempi seguono un progetto immaginario, un lettore di feed RSS, e la sua prima milestone `m01-fetch-dedupe`: scaricare i feed ed eliminare gli articoli duplicati.

**Termini del ciclo:**

- **Milestone**: un pezzo di `ROADMAP.md`. Refine e Plan lavorano su una milestone intera.
- **Step**: una singola modifica descritta in `PLAN.md` (cosa, dove, come).
- **Task**: un gruppo di step che lascia il sistema funzionante. Act esegue un task per sessione, e ogni task diventa un commit.

I comandi con lo slash lanciano una skill. Le skill che si attivano da sole partono anche da una frase normale: per quelle l'esempio è una frase.

## Ideazione: cosa voglio costruire

Facoltativa: se l'idea è già chiara, si parte da Setup.

### brainstorm-idea

Porta un'idea grezza fino a `IDEA.md`. Prima apre almeno tre direzioni diverse, tra cui "usa qualcosa che esiste già" e "non costruirlo". Poi ti intervista finché ne scegli una. Mentre parlate, lancia `research` in background per cercare alternative e strumenti che non conosci.

- **Prende:** la tua idea, con eventuali note, link o file.
- **Comando:** `/brainstorm-idea un lettore di feed RSS che elimina i duplicati`
- **Restituisce:** `docs/ideation/IDEA.md` (problema, visione, cosa lo rende diverso, ipotesi da verificare, fuori ambito, domande aperte) e gli appunti delle ricerche nella stessa cartella.

[Leggi lo SKILL.md →](.claude/skills/brainstorm-idea/SKILL.md)

### research

Cerca una risposta su fonti primarie (documentazione ufficiale, codice, specifiche) con un agente in background, mentre la sessione va avanti. `brainstorm-idea` la usa da sola, ma si può lanciare anche a mano.

- **Prende:** una domanda.
- **Comando:** "fai una ricerca su come i lettori di feed riconoscono gli articoli duplicati"
- **Restituisce:** un file Markdown con le fonti citate, dove la repo tiene già gli appunti (in Ideazione, `docs/ideation/`).

[Leggi lo SKILL.md →](.claude/skills/research/SKILL.md)

### grill-me

Un'intervista serrata su un'idea o un piano. Le domande arrivano a giri, ognuna con la risposta che l'agente consiglia, finché non resta nessuna decisione aperta.

- **Prende:** l'idea o il piano da mettere alla prova, anche solo scritto in chat.
- **Comando:** `/grill-me voglio salvare gli articoli in un file JSON`
- **Restituisce:** le decisioni prese, in chat. Non scrive file.

[Leggi lo SKILL.md →](.claude/skills/grill-me/SKILL.md)

## Setup: il contenitore

### setup-project

Prepara solo il contenitore: la repo git e un `AGENTS.md` minimo. Segnala se c'è un `CLAUDE.md` che farebbe ignorare `AGENTS.md` a Claude Code.

- **Prende:** `docs/ideation/IDEA.md`, se c'è, per il nome e la descrizione del progetto.
- **Comando:** `/setup-project`
- **Restituisce:** la repo (crea `git init` solo con il tuo ok), `AGENTS.md` con titolo, una riga di descrizione e il link a `IDEA.md`, la proposta del primo messaggio di commit e il comando per il passo successivo.

[Leggi lo SKILL.md →](.claude/skills/setup-project/SKILL.md)

## Scheletro: le parti e il loro ordine

### design-architecture

L'intervista sull'architettura: quali componenti, cosa fa ognuno, come comunicano, con quale stack. Le domande arrivano a giri, ognuna con la risposta consigliata. Mentre si decide, scrive il glossario e propone un ADR per le decisioni difficili da cambiare. Non decide il comportamento osservabile (output, errori, casi limite) né l'ordine di costruzione: quelle domande le lascia in fondo ad `ARCHITECTURE.md`, per la roadmap.

- **Prende:** `docs/ideation/IDEA.md`; se manca, ti chiede il problema e cosa resta fuori.
- **Comando:** `/design-architecture`
- **Restituisce:** `docs/skeleton/ARCHITECTURE.md` (componenti, come comunicano, stack, stato delle ipotesi e la sezione temporanea "Domande per la roadmap"), `GLOSSARY.md` e gli ADR in `docs/adr/`, scritti durante l'intervista. Poi la proposta del messaggio di commit su `main` e il comando per il passo successivo.

[Leggi lo SKILL.md →](.claude/skills/design-architecture/SKILL.md)

### prototype

Facoltativo. Costruisce codice usa e getta per verificare un'ipotesi rischiosa di `IDEA.md` prima di investire nel ciclo. Ha due forme: una per la logica e una per l'interfaccia.

- **Prende:** un'ipotesi `da verificare` di `ARCHITECTURE.md`.
- **Comando:** "fammi un prototipo per vedere se il confronto dei titoli basta a trovare i duplicati"
- **Restituisce:** un prototipo che si avvia con un comando e la risposta alla domanda, su un branch `prototype-…` che parte da `main` e non ci torna. Poi `/design-architecture` registra l'esito in `ARCHITECTURE.md`.

[Leggi lo SKILL.md →](.claude/skills/prototype/SKILL.md)

### plan-roadmap

Divide il progetto in milestone e le mette in ordine di costruzione. Ogni milestone consegna qualcosa che si vede, mai uno strato tecnico, e le ipotesi più rischiose vengono prima. Prima ti propone l'elenco, una riga per milestone con il motivo della sua posizione; lo correggi tu, poi scrive il file.

- **Prende:** `docs/skeleton/ARCHITECTURE.md`, più `IDEA.md`, `GLOSSARY.md` e gli ADR.
- **Comando:** `/plan-roadmap`
- **Restituisce:** `docs/skeleton/ROADMAP.md`: per ogni milestone il nome del branch (`m01-fetch-dedupe`), lo stato, cosa consegna, da cosa dipende, i componenti che tocca, le ipotesi da verificare e le domande per Refine, spostate dalla sezione temporanea di `ARCHITECTURE.md`. Poi la proposta del messaggio di commit su `main`: Refine crea il branch di milestone partendo da lì.

[Leggi lo SKILL.md →](.claude/skills/plan-roadmap/SKILL.md)

### update-agents-md

Completa `AGENTS.md` ora che lo stack è deciso. Prende i comandi solo dai file del progetto e li esegue una volta per verificarli.

- **Prende:** `AGENTS.md` minimo, i file del progetto (manifest, `Makefile`, CI) e i documenti vivi (`IDEA.md`, `ARCHITECTURE.md`, `ROADMAP.md`, `GLOSSARY.md`, `docs/adr/`).
- **Comando:** `/update-agents-md`
- **Restituisce:** le modifiche ad `AGENTS.md` come diff (comandi verificati, regole, link ai documenti), applicate solo con il tuo ok, e la proposta del messaggio di commit.

[Leggi lo SKILL.md →](.claude/skills/update-agents-md/SKILL.md)

## Adozione: un progetto già avviato

Al posto di Ideazione, Setup e Scheletro, quando il progetto ha già codice e documenti. Tutto avviene sul branch `adopt-workflow`, che la skill crea da `main`: ogni risultato approvato lo committi lì, e alla fine fai tu il merge `--no-ff` su `main`.

### adopt-workflow

Lanci sempre lo stesso comando, in una sessione nuova: la skill capisce la fase dallo stato. La prima volta rinomina `docs/` in `docs-legacy/`, confronta i vecchi documenti con il codice e scrive la mappa. Poi scrive un documento per volta. Quando è tutto spuntato chiude: controlla che non si sia perso nulla, fa una `fresh-eyes-review` e ti fa decidere sugli originali.

- **Prende:** il progetto, con i suoi `.md` e il codice.
- **Comando:** `/adopt-workflow`
- **Restituisce:** prima `docs/ADOPTION.md`, la mappa con le domande e la checklist; poi un documento per sessione: `IDEA.md` se le fonti lo permettono, `ARCHITECTURE.md`, `ROADMAP.md` con il lavoro a metà come `m01`, `GLOSSARY.md`, gli ADR e `AGENTS.md`; infine `REVIEW.md` e la bozza del messaggio di merge. Il passo successivo è Refine di `m01`.

[Leggi lo SKILL.md →](.claude/skills/adopt-workflow/SKILL.md)

## Refine: cosa deve essere vero

### refine-milestone

Trasforma una milestone di `ROADMAP.md` nei suoi requisiti: cosa deve essere vero quando è finita, verificato sul codice e sui documenti, senza dire come costruirla. Ti intervista una domanda alla volta. Se la milestone è troppo grande, propone di dividerla e aggiorna `ROADMAP.md`. Crea il branch di milestone da `main`.

- **Prende:** `docs/skeleton/ROADMAP.md`; come contesto `IDEA.md`, `ARCHITECTURE.md`, `GLOSSARY.md`, gli ADR e i requisiti delle milestone precedenti.
- **Comando:** `/refine-milestone` (senza argomento prende la prima milestone aperta)
- **Restituisce:** `docs/milestones/01-fetch-dedupe/REQUIREMENTS.md` sul branch `m01-fetch-dedupe`, la proposta del messaggio di commit e il comando per il passo successivo.

[Leggi lo SKILL.md →](.claude/skills/refine-milestone/SKILL.md)

## Plan: come, e in quali task

### create-implementation-plan

Decide il come: le scelte tecniche che i requisiti lasciano aperte, verificate sul codice. Le domande che il codice non risolve le fa a te. Se un requisito si rivela impossibile, ti rimanda a Refine invece di cambiarlo.

- **Prende:** `docs/milestones/01-fetch-dedupe/REQUIREMENTS.md`, più `ARCHITECTURE.md`, `GLOSSARY.md`, gli ADR e il codice.
- **Comando:** `/create-implementation-plan docs/milestones/01-fetch-dedupe/REQUIREMENTS.md`
- **Restituisce:** `docs/milestones/01-fetch-dedupe/PLAN.md`, un piano a step che una sessione nuova può eseguire, la proposta del messaggio di commit e il comando per il passo successivo.

[Leggi lo SKILL.md →](.claude/skills/create-implementation-plan/SKILL.md)

### split-plan-tasks

Raggruppa gli step del piano in task piccoli. Ogni task lascia il progetto funzionante e si può rivedere da solo. Prima ti mostra la divisione e aspetta il tuo ok.

- **Prende:** `PLAN.md`.
- **Comando:** `/split-plan-tasks docs/milestones/01-fetch-dedupe/PLAN.md`
- **Restituisce:** una sezione `## Tasks` in fondo a `PLAN.md`; per ogni task, il controllo di completamento e l'oggetto del commit. Poi la proposta del messaggio di commit, perché `execute-plan-tasks` si ferma se trova modifiche non committate, e il comando per Act.

[Leggi lo SKILL.md →](.claude/skills/split-plan-tasks/SKILL.md)

## Act: un task alla volta

### execute-plan-tasks

Esegue un solo task del piano sul suo branch, lancia il controllo del task e i controlli del progetto, poi si ferma per la review. Ogni scelta diversa dal piano finisce in `DECISIONS.md`. Se il task non riesce due volte, si ferma e consiglia di rifare il piano.

- **Prende:** `PLAN.md` con la sezione `## Tasks`, e `DECISIONS.md` se c'è.
- **Comando:** `/execute-plan-tasks docs/milestones/01-fetch-dedupe/PLAN.md` (senza numero prende il primo task non spuntato; `… PLAN.md 1.2` per un task preciso)
- **Restituisce:** codice e test sul branch del task (per esempio `m01-t1.1-item-model`), il task spuntato in `PLAN.md`, le righe nuove di `DECISIONS.md`, l'oggetto del commit e il comando per il task successivo.

[Leggi lo SKILL.md →](.claude/skills/execute-plan-tasks/SKILL.md)

### Portare il task nella milestone

Nessuna skill: lo squash lo faccio io, oppure lo chiedo esplicitamente. Poi si torna a `execute-plan-tasks` per il task successivo, in una sessione nuova.

- **Prende:** il branch del task, rivisto, e l'oggetto del commit proposto.
- **Comando:** "fai lo squash di `m01-t1.1-item-model` in `m01-fetch-dedupe` con il messaggio proposto"
- **Restituisce:** un solo commit sul branch di milestone.

## Consolidate: pronta per main?

### self-review

Un revisore a contesto fresco rivede il branch di milestone rispetto a `main`. Non vede la cartella della milestone né i ragionamenti. Per ogni problema trovato decidi tu: correggere, scartare con un motivo o rimandare. Si ripete finché il branch è pronto per il merge.

- **Prende:** il branch `m01-fetch-dedupe` con tutti i task dentro; le regole di review del progetto in `docs/SELF-REVIEW-RULES.md`, se c'è.
- **Comando:** `/self-review usa come revisore un subagent general-purpose con modello sonnet` (senza indicazioni la sessione sceglie da sé l'agente e il modello). General-purpose perché rivede il codice e può lanciare i test; Explore cerca soltanto, e un fork erediterebbe la chat.
- **Restituisce:** `docs/milestones/01-fetch-dedupe/SELF-REVIEW.md`, da committare sul branch di milestone come archivio.

[Leggi lo SKILL.md →](.claude/skills/self-review/SKILL.md)

### Bozza del messaggio di merge

Nessuna skill: un prompt dopo la review.

- **Prende:** `REQUIREMENTS.md`, `PLAN.md`, `DECISIONS.md` e `SELF-REVIEW.md` della milestone.
- **Comando:** "scrivi la bozza del messaggio di merge di `m01-fetch-dedupe` su `main`: cosa è stato consegnato, come verificarlo, cosa resta aperto"
- **Restituisce:** il testo del messaggio, in chat.

## Learn: le lezioni e il merge

### Chiudere la milestone

Nessuna skill: un prompt sul branch di milestone.

- **Prende:** `DECISIONS.md`, le correzioni che hai dato durante la milestone e i documenti vivi.
- **Comando:** "segna `m01-fetch-dedupe` come chiusa in `ROADMAP.md` e aggiorna `IDEA.md`, `ARCHITECTURE.md`, `GLOSSARY.md` o gli ADR dove il lavoro li ha smentiti"
- **Restituisce:** i documenti di progetto aggiornati.

### self-improve

Trasforma una correzione in una modifica alla skill, alla regola o al documento che avrebbe dovuto guidare l'agente, così la sessione successiva non ripete l'errore. Una lezione che vale solo per questo progetto va in `AGENTS.md`, `GLOSSARY.md` o in un ADR; una che vale anche per altri progetti va in questo toolkit.

- **Prende:** le lezioni della milestone.
- **Comando:** `/self-improve le lezioni di m01-fetch-dedupe`
- **Restituisce:** la modifica proposta come diff, applicata solo con il tuo ok.

[Leggi lo SKILL.md →](.claude/skills/self-improve/SKILL.md)

### update-agents-md

La stessa skill di Scheletro: riallinea `AGENTS.md` al codice dopo la milestone. Vedi [update-agents-md](#update-agents-md).

### Merge su main

Nessuna skill: il merge lo faccio io, oppure lo chiedo esplicitamente. Chiude il ciclo.

- **Prende:** il branch di milestone e il messaggio di merge approvato.
- **Comando:** "fai il merge `--no-ff` di `m01-fetch-dedupe` su `main` con il messaggio approvato"
- **Restituisce:** la milestone su `main`. Il ciclo riparte da Refine con la milestone successiva.

## In qualsiasi momento: le procedure fuori ciclo

Non fanno parte della sequenza delle fasi: si usano solo quando servono.

### handoff

Per fermarsi a metà di una fase, tipicamente durante un task di Act. La sessione successiva non si fida del file alla cieca: prima di riprendere lo confronta con il branch, `git status` e i test.

- **Prende:** la sessione in corso.
- **Comando:** `/handoff finire il task 1.2`
- **Restituisce:** `HANDOFF.md` nella cartella della fase in corso, con fase, milestone, task, branch, cosa è fatto, cosa manca, modifiche non committate e prossimo passo. Si cancella quando la fase si chiude.

[Leggi lo SKILL.md →](.claude/skills/handoff/SKILL.md)

### diagnosing-bugs

Per un comportamento sbagliato già su `main`. Un errore sul branch di una milestone aperta non è un bug: si corregge dentro Act. Prima costruisce un modo rapido per riprodurre il bug, poi cerca la causa con ipotesi e verifiche. Per il workflow, il fix parte solo dopo che hai approvato la causa.

- **Prende:** il sintomo e come riprodurlo.
- **Comando:** "diagnostica: dopo il riavvio i duplicati ricompaiono"
- **Restituisce:** `docs/bugs/01-duplicati-al-riavvio/BUG.md`, con il sintomo, la riproduzione e la causa con le prove. La skill si ferma finché non approvi la causa; dopo il fix aggiunge al file il test di regressione e la lezione.

[Leggi lo SKILL.md →](.claude/skills/diagnosing-bugs/SKILL.md)

### tdd

Per il fix di un bug, e ogni volta che serve in Act: prima il test che fallisce, poi il codice che lo fa passare.

- **Prende:** la causa approvata, o il comportamento da costruire.
- **Comando:** "con tdd scrivi il test che riproduce il bug, poi la correzione minima"
- **Restituisce:** il test e il codice, sul branch `fix-…` partito da `main`.

[Leggi lo SKILL.md →](.claude/skills/tdd/SKILL.md)

### compact-skill-creator

Per una skill di progetto, quando ripeti all'agente le stesse istruzioni. Prima si sceglie lo strumento più leggero che basta: un controllo automatico (lint, test, hook) per una lezione meccanica, una regola per un vincolo permanente, una skill solo per una procedura che si ripete.

- **Prende:** la procedura che ripeti.
- **Comando:** `/compact-skill-creator una skill per aggiungere un nuovo tipo di feed`
- **Restituisce:** `.claude/skills/<nome>/SKILL.md`, applicato solo con il tuo ok. Poi una riga in `AGENTS.md` che rimanda alla skill.

[Leggi lo SKILL.md →](.claude/skills/compact-skill-creator/SKILL.md)

### fresh-eyes-review

Un sub-agent rivede un oggetto senza la chat e senza i ragionamenti di chi l'ha prodotto, così non ne eredita i punti ciechi. L'oggetto può essere un branch, un documento confrontato con la sua fonte o una zona di codice. Consolidate è questa procedura applicata al branch di milestone.

- **Prende:** l'oggetto da rivedere e una riga su cosa dovrebbe fare.
- **Comando:** `/fresh-eyes-review docs/milestones/01-fetch-dedupe/PLAN.md rispetto a REQUIREMENTS.md`
- **Restituisce:** i problemi trovati, ognuno con la posizione e uno scenario concreto in cui qualcosa si rompe. Per ognuno decidi tu: correggere, scartare o rimandare. Poi la skill scrive `REVIEW.md` accanto all'oggetto rivisto, qui `docs/milestones/01-fetch-dedupe/REVIEW.md`; per un branch o una zona di codice, `docs/reviews/NN-nome/REVIEW.md`.

[Leggi lo SKILL.md →](.claude/skills/fresh-eyes-review/SKILL.md)

## Continua

- [README](README.md): perché questo workflow, i principi, dove stanno i file e il modello dei branch.
- [SKILLS.md](SKILLS.md): tutte le skill e le regole, con installazione e crediti.
