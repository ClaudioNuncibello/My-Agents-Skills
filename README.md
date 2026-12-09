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

## Perché questo workflow

Molti workflow per agenti AI sono pensati per lavorare **in catena**: il ticket arriva già scritto, lo si raffina, lo si implementa e lo si consegna. Funziona bene quando qualcun altro ha già deciso cosa costruire.

Il mio workflow invece è pensato per lavorare **in autonomia**.Anche l'idea è parte del lavoro: la curo io, insieme all'agente, prima di scrivere una riga di codice.

| | In catena | In autonomia |
|---|---|---|
| **Da dove parte il lavoro** | un ticket assegnato | un'idea mia, da chiarire |
| **Chi sceglie il prossimo pezzo** | il backlog | la roadmap, che scrivo io |
| **Dove sta la visione d'insieme** | fuori dal workflow | dentro: `IDEA.md`, `ARCHITECTURE.md`, `ROADMAP.md` |
| **Se il disegno si rivela sbagliato** | si apre un altro ticket | Learn aggiorna idea, architettura e roadmap |

Il ciclo riprende lo schema Refine → Plan → Act → Consolidate di [agent-toolkit](https://eai-org.github.io/agent-toolkit-docs/). Quello che aggiungo è tutto ciò che viene prima del primo ticket, e la strada per tornare indietro quando il lavoro smentisce il disegno.

Ne derivano tre scelte:

- **Esplorare prima di decidere.** L'Ideazione allarga il campo, cercando anche strumenti e soluzioni che non conosco ancora, prima di restringerlo.
- **Il cuore del progetto è scritto.** Idea, architettura e roadmap sono documenti vivi che restano aggiornati, non appunti iniziali da dimenticare.
- **Controllo a pezzi piccoli.** Task brevi, un branch per task e commit fatti da me: in ogni momento so cosa è cambiato e perché.

## I principi

Quattro regole valgono in ogni fase, e anche nelle procedure fuori ciclo.

<p align="center">
  <img src="assets/principles.svg" alt="I quattro principi: 1. Ogni fase finisce con un file: la fase successiva riparte da quel file, non dalla memoria della chat. 2. Gate umano: si passa alla fase successiva solo dopo la mia approvazione esplicita. 3. Mai tirare a indovinare: prima si legge il codice; se il dubbio resta, si chiede. 4. Gli errori diventano lezioni: quando correggo l'agente, la correzione diventa una regola o una skill." width="100%">
</p>

Il primo e il secondo principio si sostengono a vicenda: siccome ogni passaggio produce un file, c'è sempre qualcosa di concreto da approvare prima di andare avanti.

## Livello progetto

Si percorre una volta sola, all'inizio. Costruisce i documenti che descrivono il progetto intero e che il ciclo userà come bussola.

<p align="center">
  <img src="assets/project-level.svg" alt="Le tre fasi del livello progetto. 01 Ideazione, facoltativa: cosa voglio costruire e perché; si diverge esplorando problema, contesto, alternative e strumenti, poi si converge su una direzione; produce IDEA.md e gli appunti di esplorazione. 02 Setup: dove vivrà il progetto; si crea la repo con un AGENTS.md minimo. 03 Scheletro, in due sessioni: di quali parti è fatto e in che ordine costruirle; un'intervista su componenti e stack fa nascere glossario e decisioni, poi un prototipo se serve, poi la roadmap a milestone in una sessione nuova; produce ARCHITECTURE.md, ROADMAP.md, GLOSSARY.md, docs/adr/ e AGENTS.md completo. Oppure, per un progetto che ha già codice e documenti, l'Adozione al posto delle tre fasi, sul branch adopt-workflow: mappa, in cui docs/ diventa docs-legacy/; un documento per sessione; chiusura con review e decisione sugli originali; produce ADOPTION.md e gli stessi documenti delle tre fasi." width="100%">
</p>

- **Ideazione** è l'unica fase *divergente* del workflow: prima allarga il campo, poi lo restringe. Il risultato, `IDEA.md`, è il cuore del progetto: problema, visione, cosa lo rende diverso, ipotesi da verificare, cosa resta fuori. Se l'idea è già chiara, la si può saltare.
- **Setup** prepara solo il contenitore. `AGENTS.md` resta minimo apposta: stack e comandi non si conoscono ancora.
- **Scheletro** produce due documenti separati, in due sessioni: prima `ARCHITECTURE.md` (quali componenti, come comunicano), da un'intervista su `IDEA.md`; poi `ROADMAP.md` (in che ordine costruirli, diviso in milestone). Restano separati perché cambiano a ritmi diversi: l'architettura di rado, la roadmap a ogni ciclo. Se un'ipotesi di `IDEA.md` è rischiosa, un prototipo la verifica prima di investire nel ciclo.
- **Adozione** sostituisce le tre fasi quando il progetto ha già codice e documenti. I vecchi documenti finiscono in `docs-legacy/` e una mappa, `ADOPTION.md`, dice dove va ogni loro parte dopo averla confrontata con il codice. Poi si scrive un documento per sessione, e alla fine una review a occhi freschi controlla che non si sia perso nulla prima che io decida cosa fare degli originali.

## Il ciclo

Si ripete per ogni milestone della roadmap. Ogni giro porta una milestone dall'intenzione al codice su main.

<p align="center">
  <img src="assets/cycle.svg" alt="Il ciclo per ogni milestone. Dal centro, ROADMAP.md fornisce la milestone corrente a Refine. Refine, il cosa: cosa deve essere vero? Produce REQUIREMENTS.md. Plan, il come: come, e in quali task? Produce PLAN.md; se un requisito si rivela impossibile si torna a Refine. Act, l'esecuzione: un task per sessione; produce codice e DECISIONS.md; per ogni task: branch del task, lavoro e controlli, review, squash nella milestone. Consolidate, la verifica: è pronta per main? Produce SELF-REVIEW.md. Learn, le lezioni: chiude la milestone in ROADMAP.md, aggiorna i documenti di progetto, poi merge su main. Tra ogni fase c'è un gate: si prosegue solo con la mia approvazione." width="100%">
</p>

| Fase | Domanda | Unità di lavoro | Produce |
|---|---|---|---|
| **Refine** | Cosa deve essere vero quando la milestone è finita? | una milestone | `REQUIREMENTS.md` |
| **Plan** | Come ci arrivo, e in quali task? | i task della milestone | `PLAN.md` |
| **Act** | Implementare un task | un task per sessione | codice + test, `DECISIONS.md` |
| **Consolidate** | La milestone è corretta e pronta per main? | la milestone ricomposta | `SELF-REVIEW.md`, bozza del messaggio di merge |
| **Learn** | Cosa ho imparato? | le lezioni del ciclo | regole aggiornate, documenti di progetto aggiornati, merge su main |

**Refine o Plan?** Basta chiedersi: *se cambiassi tecnologia, questo testo cambierebbe?* Se no, è un requisito e sta in Refine. Se sì, è una scelta tecnica e sta in Plan.

Alcune regole che tengono il ciclo sotto controllo:

- **Il task è l'unità di Act.** Plan scrive gli step e li raggruppa in task; Act esegue un task intero e non crea sotto-task. Se un task non sta in una sessione, si torna a Plan e lo si divide.
- **Milestone troppo grande?** Se i requisiti descrivono più comportamenti consegnabili separatamente, o servono più di ~5 task, Refine la divide in milestone più piccole. Ognuna deve consegnare qualcosa di osservabile.
- **Le deviazioni si scrivono.** Ogni scelta presa in Act diversa dal piano finisce in `DECISIONS.md`.
- **Learn ha due destinazioni.** Se la lezione vale solo per questo progetto, va in `AGENTS.md`, `GLOSSARY.md` o negli ADR. Se vale anche per altri progetti, diventa una regola o una skill di questo toolkit.

## Procedure fuori ciclo

Non fanno parte della sequenza delle fasi: si usano solo quando servono, in qualsiasi momento.

<p align="center">
  <img src="assets/out-of-cycle.svg" alt="Le quattro procedure fuori ciclo. Handoff, per fermarsi a metà di una fase: la sessione interrotta scrive HANDOFF.md nella cartella della fase, la nuova sessione lo confronta con lo stato reale (branch, git status, test) e riprende. Bug, per un comportamento già su main: sintomo, diagnosi, gate in cui approvo la causa, fix su un branch fix-nome partendo da un test che fallisce, review e merge su main, lezione; se il fix è grande diventa una milestone; produce BUG.md. Skill di progetto, quando ripeto all'agente le stesse istruzioni: si sceglie lo strumento più leggero che basta (controllo, regola o skill), poi intervista, bozza, test del trigger, gate e una riga in AGENTS.md; produce .claude/skills/nome/SKILL.md. Review a occhi freschi: un sub-agent rivede l'oggetto senza la chat e senza i ragionamenti; per ogni problema decido io se correggerlo, scartarlo o rimandarlo; produce REVIEW.md." width="100%">
</p>

- **Handoff** salva lo stato quando devo fermarmi a metà, tipicamente durante un task di Act. La sessione successiva non si fida del file alla cieca: prima di riprendere lo confronta con branch, `git status` e test.
- **Bug** vale solo per comportamenti già su main: un errore sul branch di una milestone aperta si corregge dentro Act. Il punto chiave è il gate dopo la diagnosi: niente correzioni a tentativi finché non approvo la causa. Se il fix richiede un nuovo disegno, non è più un bug ma una milestone.
- **Skill di progetto** nasce quando mi accorgo di ripetere le stesse istruzioni. Prima di scriverla si cerca lo strumento più leggero: se bastano un controllo automatico o una regola, la skill non serve.
- **Review a occhi freschi** affida la verifica a un sub-agent che non ha visto il ragionamento, così non ne eredita i punti ciechi. Consolidate è questa procedura applicata al branch della milestone.

## Dove stanno i file

Ogni documento ha un posto fisso, così sia io sia l'agente sappiamo dove cercarlo.

<p align="center">
  <img src="assets/files.svg" alt="La disposizione dei file in un progetto. Il colore dice chi scrive il file: livello progetto, ciclo o fuori ciclo. L'etichetta dice quanto vive: vivo se Learn lo tiene aggiornato, archivio se non cambia più, temporaneo se si cancella. Nella radice AGENTS.md e GLOSSARY.md, vivi. In .claude/skills/nome/ SKILL.md, vivo. In docs/: ideation/ con IDEA.md, skeleton/ con ARCHITECTURE.md e ROADMAP.md, adr/ con una decisione per file, tutti vivi; milestones/01-nome/ con REQUIREMENTS.md, PLAN.md, DECISIONS.md e SELF-REVIEW.md, bugs/01-nome/ con BUG.md e reviews/01-oggetto/ con REVIEW.md, d'archivio. HANDOFF.md, temporaneo, sta nella cartella della fase in corso. Durante l'Adozione ci sono anche docs/ADOPTION.md e docs-legacy/, temporanei." width="100%">
</p>

- **Nella radice** restano solo i file che l'agente deve trovare da solo: `AGENTS.md`, `GLOSSARY.md` e le skill del progetto. Tutto il resto sta in `docs/`.
- **Una cartella per unità di lavoro:** una per fase del livello progetto, una per milestone, una per bug, una per review. Ogni cartella raccoglie anche i file di contorno di quel lavoro.
- **Vivi e d'archivio.** I documenti vivi descrivono il progetto com'è oggi, e li tiene aggiornati Learn. Quelli d'archivio servono a passare il lavoro da una sessione all'altra, poi restano a raccontare com'è andata ogni milestone.

## Git

I branch seguono il ciclo: uno per milestone, uno piccolo per ogni task. Su main arrivano solo milestone complete.

<p align="center">
  <img src="assets/git.svg" alt="I branch lungo una milestone. In Refine si crea da main il branch di milestone m01-fetch-dedupe. In Act ogni task ha un branch piccolo che parte dal branch di milestone dopo il task precedente; dopo la review il task diventa un solo commit sul branch di milestone (squash): t1, t2, t3. Un bug su main si corregge in un branch fix che parte da main e torna su main, poi main entra nel branch di milestone. In Consolidate si rivede il branch di milestone rispetto a main. A fine Learn il branch di milestone entra in main con un merge --no-ff. L'agente crea i branch e propone i messaggi; commit e merge li faccio io." width="100%">
</p>

- **Main resta stabile.** Contiene solo milestone complete, più i documenti del livello progetto, e `git log --merges` su main elenca le milestone consegnate.
- **Un task, un commit.** I task vanno in sequenza: ogni branch di task parte dal branch di milestone dopo lo squash del precedente. Una milestone di tre task diventa tre commit leggibili.
- **I bug partono da main.** Il branch `fix-…` torna su main, poi main entra nel branch della milestone aperta.
- **L'Adozione ha il suo branch.** `adopt-workflow` parte da main e ci torna con un merge `--no-ff` quando i documenti sono pronti.
- **I prototipi restano fuori da main.** Un branch `prototype-…` parte da main e tiene il prototipo, con l'esito nel messaggio di commit; non torna mai su main.
- **Nomi con il trattino:** `m01-t1-item-model`, non `m01/t1`. Git non ammette un branch che ha per prefisso il nome di un altro branch seguito da `/`.
