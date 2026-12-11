# My Agents Skills

**Il mio workflow per costruire progetti insieme a un agente AI**: dall'idea grezza al codice su main, una fase alla volta.

<p align="center">
  <img src="assets/workflow-overview.svg" alt="Panoramica del workflow: il livello progetto (Ideazione, Setup, Scheletro, oppure l'Adozione per un progetto già avviato) porta al ciclo che si ripete per ogni milestone (Refine, Plan, Act, Consolidate, Learn); Handoff, Bug, Skill di progetto e Review a occhi freschi sono procedure fuori ciclo" width="100%">
</p>

Ogni progetto attraversa due livelli:

- **Livello progetto**, una volta sola: si esplora l'idea, si prepara il contenitore, si disegnano lo scheletro e la roadmap. Un progetto già avviato ci arriva con l'Adozione.
- **Ciclo**, per ogni milestone della roadmap: si decide *cosa* fare, poi *come* farlo, lo si fa un task alla volta, lo si verifica e si impara.

Ogni fase finisce con un documento, e la fase successiva riparte da quel documento, non dalla memoria della chat. Quando il lavoro smentisce il disegno iniziale, Learn riporta la correzione nei documenti di progetto.

> Come uso le skill passo per passo, con comandi ed esempi, è in [WORKFLOW.md](WORKFLOW.md). L'elenco di tutte le skill e delle regole è in [SKILLS.md](SKILLS.md).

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


## I principi

Quattro regole valgono in ogni fase, e anche nelle procedure fuori ciclo.

<p align="center">
  <img src="assets/principles.svg" alt="I quattro principi: 1. Ogni fase finisce con un file: la fase successiva riparte da quel file, non dalla memoria della chat. 2. Gate umano: si passa alla fase successiva solo dopo la mia approvazione esplicita. 3. Mai tirare a indovinare: prima si legge il codice; se il dubbio resta, si chiede. 4. Gli errori diventano lezioni: quando correggo l'agente, la correzione diventa una regola o una skill." width="100%">
</p>

Il primo e il secondo principio si sostengono a vicenda: siccome ogni passaggio produce un file, c'è sempre qualcosa di concreto da approvare prima di andare avanti.

## Livello progetto

Si percorre all'inizio; più avanti se ne ripercorre solo un pezzo, per [una funzionalità nuova](#una-funzionalità-nuova). Costruisce i documenti che descrivono il progetto intero e che il ciclo userà come bussola.

<p align="center">
  <img src="assets/project-level.svg" alt="Le fasi del livello progetto, in colonne da sinistra a destra. 01 Ideazione, facoltativa: si esplora l'idea, prima si allarga il campo (problema, alternative, strumenti), poi si sceglie una direzione; skill /brainstorm-idea, /research, /grill-me; produce IDEA.md. 02 Setup: si prepara il contenitore; skill /setup-project; produce la repo e AGENTS.md minimo. 03 Scheletro, in due sessioni: prima componenti e stack, poi l'ordine di costruzione; skill /design-architecture, /prototype, /plan-roadmap, /update-agents-md; produce ARCHITECTURE.md, GLOSSARY.md, docs/adr/, ROADMAP.md e AGENTS.md completo. Oppure, separata, l'Adozione per un progetto già avviato: un documento per sessione sul branch adopt-workflow; skill /adopt-workflow; produce ADOPTION.md, poi gli stessi documenti delle tre fasi." width="100%">
</p>


## Il ciclo

Si ripete per ogni milestone della roadmap. Ogni giro porta una milestone dall'intenzione al codice su main.

<p align="center">
  <img src="assets/cycle.svg" alt="Il ciclo per ogni milestone. Dal centro, ROADMAP.md fornisce la milestone corrente a Refine. Refine: /refine-milestone, produce REQUIREMENTS.md. Plan: /create-implementation-plan e /split-plan-tasks, producono PLAN.md; se un requisito si rivela impossibile si torna a Refine. Act: /execute-plan-tasks, produce codice e DECISIONS.md; per ogni gruppo di task: branch del gruppo, poi per ogni task lavoro e controlli, review e commit, infine una PR nel branch della milestone. Consolidate: /self-review, produce SELF-REVIEW.md. Learn: /close-milestone, esegue i rimandi, chiude la milestone in ROADMAP.md, aggiorna i documenti di progetto e instrada le lezioni, poi la PR verso main. Tra ogni fase c'è un gate: si prosegue solo con la mia approvazione." width="100%">
</p>

| Fase | Domanda | Unità di lavoro | Produce |
|---|---|---|---|
| **Refine** | Cosa deve essere vero quando la milestone è finita? | una milestone | `REQUIREMENTS.md` |
| **Plan** | Come ci arrivo, e in quali task? | i task della milestone | `PLAN.md` |
| **Act** | Implementare un task | un task per sessione | codice + test, `DECISIONS.md` |
| **Consolidate** | La milestone è corretta e pronta per main? | la milestone ricomposta | `SELF-REVIEW.md` |
| **Learn** | Cosa ho imparato? | le lezioni del ciclo | documenti di progetto aggiornati, regole aggiornate, PR verso main |

**Refine o Plan?** Basta chiedersi: *se cambiassi tecnologia, questo testo cambierebbe?* Se no, è un requisito e sta in Refine. Se sì, è una scelta tecnica e sta in Plan.

Alcune regole che tengono il ciclo sotto controllo:

- **Il task è l'unità di Act.** Plan scrive gli step, li raggruppa in task e i task in gruppi; Act esegue un task intero e non crea sotto-task. Se un task non sta in una sessione, si torna a Plan e lo si divide.
- **Milestone troppo grande?** Se i requisiti descrivono più comportamenti consegnabili separatamente, o servono più di ~5 gruppi di task, Refine la divide in milestone più piccole. Ognuna deve consegnare qualcosa di osservabile. La prima parte tiene il nome, le altre prendono una lettera (`m02b-…`, `m02c-…`): nessuna milestone viene rinumerata.
- **Le deviazioni si scrivono.** Ogni scelta presa in Act diversa dal piano finisce in `DECISIONS.md`.
- **Learn ha due destinazioni.** Se la lezione vale solo per questo progetto, va in `AGENTS.md`, `GLOSSARY.md` o negli ADR. Se vale anche per altri progetti, diventa una regola o una skill di questo toolkit.

## Una funzionalità nuova

Con la roadmap già scritta, una funzionalità che non avevo previsto non fa ripartire il livello progetto da capo. Si rilanciano solo le skill che servono: ognuna trova il suo documento e chiede se aggiornarlo o ricominciare, e si risponde *aggiorna*.

Da dove si riparte dipende da cosa tocca la funzionalità:

| La funzionalità… | Si riparte da | Poi |
|---|---|---|
| sta nell'architettura attuale | `/plan-roadmap` | il ciclo, sulla nuova milestone |
| richiede una parte nuova in `ARCHITECTURE.md` | `/design-architecture` | `/plan-roadmap`, poi il ciclo |
| contraddice `IDEA.md` (per esempio era fuori scope) | `/brainstorm-idea` | `/design-architecture`, `/plan-roadmap`, poi il ciclo |

Quando aggiorna, `/plan-roadmap` lascia com'erano le milestone chiuse e quelle già avviate (con un branch `mNN-…` non ancora entrato in main); la nuova milestone prende il numero dopo l'ultima. Se c'è una milestone avviata, `ROADMAP.md` si aggiorna sul suo branch; altrimenti su un branch `docs-…` che entra in main con una PR. Se scopre che serve una parte nuova nell'architettura, si ferma e rimanda a `/design-architecture`.

## Procedure fuori ciclo

Non fanno parte della sequenza delle fasi: si usano solo quando servono, in qualsiasi momento.

<p align="center">
  <img src="assets/out-of-cycle.svg" alt="Le quattro procedure fuori ciclo, in colonne. Handoff, quando devo fermarmi a metà di una fase: skill /handoff, produce HANDOFF.md. Bug, quando un comportamento già su main è sbagliato: skill /diagnosing-bugs e /tdd, produce BUG.md. Skill di progetto, quando ripeto all'agente le stesse istruzioni: skill /compact-skill-creator, produce SKILL.md. Review a occhi freschi, quando voglio un controllo indipendente su un branch, un documento o del codice: skill /fresh-eyes-review, produce REVIEW.md." width="100%">
</p>


## Dove stanno i file

Ogni documento ha un posto fisso, così sia io sia l'agente sappiamo dove cercarlo.

<p align="center">
  <img src="assets/files.svg" alt="La disposizione dei file in un progetto. Il colore dice chi scrive il file: livello progetto, ciclo o fuori ciclo. L'etichetta dice quanto vive: vivo se Learn lo tiene aggiornato, archivio se non cambia più, temporaneo se si cancella. Nella radice AGENTS.md e GLOSSARY.md, vivi. In .claude/skills/nome/ SKILL.md, vivo. In docs/: ideation/ con IDEA.md, skeleton/ con ARCHITECTURE.md e ROADMAP.md, adr/ con una decisione per file, tutti vivi; milestones/01-nome/ con REQUIREMENTS.md, PLAN.md, DECISIONS.md e SELF-REVIEW.md, bugs/01-nome/ con BUG.md e reviews/01-oggetto/ con REVIEW.md, d'archivio. HANDOFF.md, temporaneo, sta nella cartella della fase in corso. Durante l'Adozione ci sono anche docs/ADOPTION.md e docs-legacy/, temporanei." width="100%">
</p>

## Git

I branch seguono il ciclo: uno per milestone, uno per ogni gruppo di task. Ogni merge passa da una pull request su GitHub, anche senza collaboratori: così gira la CI e la history resta pulita.

<p align="center">
  <img src="assets/git.svg" alt="I branch lungo una milestone. In Refine si crea da main il branch di milestone m01-nome. In Act ogni gruppo di task ha un branch che parte dal branch di milestone dopo la PR del gruppo precedente; ogni task è un commit su quel branch (t1.1, t1.2, poi t2.1, t2.2, t2.3) e il gruppo completo entra nel branch di milestone con una PR che tiene i commit. Un bug su main si corregge in un branch fix che parte da main e torna su main con una PR, poi main entra nel branch di milestone. In Consolidate si rivede il branch di milestone rispetto a main. A fine Learn il branch di milestone entra in main con una PR. L'agente crea i branch e propone commit e PR; commit e merge li faccio io." width="100%">
</p>

- **Main resta stabile.** Contiene solo milestone complete, fix e documenti del livello progetto; dopo il primo commit della repo nessuno ci scrive direttamente. Conviene proteggerlo su GitHub (niente push diretti): lo fa `/protect-main`.
- **Ogni merge è una PR.** L'agente propone il push, il titolo e la descrizione della PR; il merge lo faccio io su GitHub. I branch nuovi partono da `origin` dopo un `git fetch`.
- **Un gruppo, una PR; un task, un commit.** Ogni gruppo di `PLAN.md` ha il suo branch (`m01-g1-nome`), che parte dal branch di milestone dopo la PR del gruppo precedente; ogni task è un commit, uno per sessione. La PR del gruppo si unisce senza squash, così la rivedo un task alla volta.
- **I documenti di progetto passano da un branch.** Ogni fase del livello progetto lavora su un branch `docs-…`; la fase dopo parte quando la sua PR è unita.
- **I bug partono da main.** Il branch `fix-…` torna su main con una PR, poi un'altra PR porta main nel branch della milestone aperta.
- **L'Adozione ha il suo branch.** `adopt-workflow` parte da main e ci torna con una PR quando i documenti sono pronti.
- **I prototipi restano fuori da main.** Un branch `prototype-…` parte da main e tiene il prototipo, con l'esito nel messaggio di commit; non torna mai su main.
- **Nomi con il trattino:** `m01-g1-nome`, non `m01/g1`. Git non ammette un branch che ha per prefisso il nome di un altro branch seguito da `/`.
