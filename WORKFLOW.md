# Workflow personale

Routine implementativa da applicare a ogni progetto: fasi, situazioni, skill e regole.
Documento in costruzione: ogni sezione viene aggiunta dopo essere stata decisa.

Fonti: le skill di questa repo e [agent-toolkit](https://eai-org.github.io/agent-toolkit-docs/).

## Principi trasversali

Valgono in ogni fase e in ogni situazione.

1. **Ogni fase finisce con un file.** La fase successiva parte in una sessione nuova e legge quel file, non la cronologia della chat.
2. **Gate umano.** Si passa alla fase successiva solo dopo l'approvazione esplicita del documento prodotto.
3. **Mai tirare a indovinare.** Prima si legge il codice; come funziona un agente o uno strumento si verifica sulla sua documentazione ufficiale attuale, non a memoria. Se il dubbio resta, si chiede.
4. **Gli errori diventano lezioni.** Quando correggo l'agente su qualcosa che un documento governa, la correzione finisce in una regola o in una skill.

## Fasi

Il workflow ha due livelli:

- **Livello progetto**: si percorre una volta sola, all'inizio. È esplorativo e costruisce i documenti che descrivono il progetto intero.
- **Ciclo**: si ripete per ogni milestone della roadmap. È convergente e porta una milestone dall'intenzione al codice consegnato.

### Livello progetto

| # | Fase | Unità di lavoro | Output |
|---|---|---|---|
| 1 | **Ideazione** (facoltativa) | il progetto come intenzione | `IDEA.md` |
| 2 | **Setup** | il contenitore | repo, `AGENTS.md` minimo |
| 3 | **Scheletro** | i componenti e la loro sequenza | `ARCHITECTURE.md`, `ROADMAP.md`, `GLOSSARY.md`, ADR, `AGENTS.md` completo |

**1. Ideazione (facoltativa).** Prima si diverge: si esplorano problema, contesto, alternative esistenti, tecnologie e risorse che non si sa ancora di avere. Poi si converge su una direzione.
`IDEA.md` è il cuore del progetto e contiene: problema, visione, cosa lo rende diverso, strumenti e scoperte, ipotesi da verificare, fuori ambito, domande aperte.

**2. Setup.** Prepara solo il contenitore: repo e `AGENTS.md` minimo. Il contenuto vero arriva nella fase successiva. Nessuna cartella vuota: ogni fase crea la sua cartella in `docs/` quando scrive il primo documento.

**3. Scheletro.** Due documenti separati, prodotti nello stesso passo:

1. `ARCHITECTURE.md`: quali componenti esistono, che responsabilità hanno e come comunicano. Il glossario (`GLOSSARY.md`) e gli ADR nascono qui, durante l'intervista sull'architettura.
2. `ROADMAP.md`: in che ordine si costruiscono i componenti, divisi in milestone. Si ricava dall'architettura, perché le dipendenze tra componenti decidono l'ordine.

Facoltativo: un prototipo o walking skeleton, cioè il minimo codice che attraversa tutti i componenti o verifica le ipotesi più rischiose di `IDEA.md`. L'esito aggiorna `ARCHITECTURE.md`.
A fine fase `AGENTS.md` viene completato con stack e comandi.

I due file restano separati perché cambiano a ritmi diversi: l'architettura cambia di rado, la roadmap a ogni ciclo.

### Ciclo (per ogni milestone)

| # | Fase | Unità di lavoro | Output |
|---|---|---|---|
| 4 | **Refine**: il *cosa* | una milestone | `REQUIREMENTS.md` |
| 5 | **Plan**: il *come* | i task della milestone | `PLAN.md` |
| 6 | **Act** | un task alla volta | codice + test, `DECISIONS.md` |
| 7 | **Consolidate** | la milestone ricomposta | `SELF-REVIEW.md`, bozza del messaggio di merge |
| 8 | **Learn** (breve) | le lezioni del ciclo | regole/skill aggiornate, documenti di progetto aggiornati |

I file del ciclo vivono in `docs/milestones/NN-nome/`. Ogni milestone ha il suo branch: vedi [Git](#git).

**Termini del ciclo:**

- **Milestone**: un pezzo di `ROADMAP.md`. È l'unità di lavoro di Refine e Plan.
- **Task**: una parte in cui Plan divide la milestone, fatta di uno o più step. È l'unità di lavoro di Act: lascia il sistema funzionante e diventa un commit.
- **Step**: una singola modifica descritta in `PLAN.md` (cosa, dove, come). È l'ultimo livello di scomposizione scritto in un documento. Act esegue gli step di un task insieme, mai uno alla volta.

**4. Refine: il *cosa*.** Si sceglie la prossima milestone da `ROADMAP.md`, si crea il suo branch da main e si descrive cosa deve essere vero quando è finita: comportamenti osservabili, criteri di accettazione, cosa resta fuori. Non si dice nulla su come costruirla. Si leggono `IDEA.md` e `ARCHITECTURE.md` come contesto. Le domande riguardano il comportamento ("se un feed è irraggiungibile, cosa succede?").

*Milestone troppo grande.* Segnali: i requisiti descrivono due o più comportamenti che potrebbero essere consegnati separatamente, oppure si prevedono più di ~5 task. In quel caso Refine propone di dividerla in milestone più piccole (es. M3 → M3a, M3b). Ognuna deve consegnare qualcosa di osservabile, non uno strato tecnico. Dopo l'approvazione si aggiorna subito `ROADMAP.md` e si continua Refine solo sulla prima. Se è Plan ad accorgersene, si torna a Refine.

*Milestone piccola.* Nessuna variante: si segue lo stesso ciclo, i documenti saranno semplicemente brevi.

**5. Plan: il *come*.** Si prendono le decisioni tecniche che i requisiti lasciano aperte (librerie, dove stanno i dati, file toccati) e si divide la milestone in task. Ogni task sta in una sessione, ha un controllo di completamento e lascia il sistema funzionante. Le domande sono tecniche ("JSON o SQLite?"). Se un requisito si rivela impossibile o troppo costoso, si torna a Refine; non lo si cambia in silenzio dentro il piano.

Plan ha due passaggi: prima il piano a step (`create-implementation-plan`), poi gli step si raggruppano in task piccoli (`split-plan-tasks`), aggiunti in fondo a `PLAN.md`. I task possono essere riuniti in gruppi: sono solo un segnale di avanzamento.

> **Test per distinguere Refine da Plan:** se cambiassi tecnologia, il testo cambierebbe?
> No → è un requisito (Refine). Sì → è piano (Plan).

**6. Act: l'esecuzione.** Act non scompone ulteriormente: esegue un task di `PLAN.md` così com'è. Una sessione per task:

1. si crea il branch del task dal branch di milestone; si leggono `PLAN.md`, che basta da solo, e il codice coinvolto;
2. si implementano gli step del task a piccoli incrementi (per esempio test → codice → test verde);
3. si eseguono il controllo di completamento del task e i controlli del progetto;
4. si spunta il task in `PLAN.md` e ogni deviazione dal piano va in `DECISIONS.md`;
5. ci si ferma per la review del branch del task; dopo l'approvazione il task entra nel branch di milestone (squash).

Se un task non sta in una sessione, è un errore di Plan: si torna a Plan e lo si divide, con gate. Non si creano sotto-task dentro Act.

**7. Consolidate.** Una [review a occhi freschi](#review-a-occhi-freschi-un-controllo-indipendente) del branch di milestone rispetto a main produce `SELF-REVIEW.md`. Poi l'agente scrive la bozza del messaggio di merge: cosa è stato consegnato, come verificarlo, cosa resta aperto.

**8. Learn.** Si rileggono `DECISIONS.md` e le correzioni ricevute:

- le lezioni vanno in uno di due posti. Il criterio: *varrebbe anche in un altro progetto?*
  - **No, riguardano solo questo progetto** → documenti del progetto (`AGENTS.md`, `GLOSSARY.md`, ADR);
  - **Sì, riguardano il mio modo di lavorare** → regole o skill di questo toolkit;
- la milestone viene segnata come chiusa in `ROADMAP.md`;
- se la realtà ha smentito i documenti di progetto, si aggiornano `ARCHITECTURE.md` o `IDEA.md`, oppure si riapre Scheletro.

Learn lavora ancora sul branch di milestone. **Il merge su main chiude il ciclo**: main riceve codice e documenti aggiornati insieme.

### Come cambia la granularità del dato

Lungo il workflow il dato si scompone scendendo verso il codice, poi si ricompone risalendo verso i documenti di progetto. Lo step è l'ultimo livello scritto in un documento: sotto ci sono solo le modifiche al codice.

```
IDEA.md            il progetto            perché, per chi            ─┐
ARCHITECTURE.md    i componenti           di quali parti è fatto      │ scomposizione
ROADMAP.md         le milestone           in che ordine               │
REQUIREMENTS.md    i comportamenti        cosa deve fare la milestone │
PLAN.md            step e task            come, in che passi          │
codice + test      le singole modifiche   il dettaglio massimo       ─┘
SELF-REVIEW.md     il changeset           è corretto?                ─┐
merge su main      la milestone           cosa è stato consegnato     │ ricomposizione
ROADMAP.md ecc.    il progetto            cosa abbiamo imparato      ─┘
```

Ogni livello ha un orizzonte di vita diverso:

| Documento | Orizzonte | Quanto spesso cambia |
|---|---|---|
| `IDEA.md` | tutta la vita del progetto | raramente, solo se cambia la direzione |
| `ARCHITECTURE.md`, `GLOSSARY.md`, ADR | tutta la vita del progetto | quando un ciclo smentisce il disegno |
| `ROADMAP.md` | tutta la vita del progetto | a ogni ciclo |
| `REQUIREMENTS.md`, `PLAN.md`, `DECISIONS.md` | una milestone | durante il ciclo, poi restano come archivio |
| `SELF-REVIEW.md` | una milestone | scritto una volta, a fine ciclo |

I documenti di progetto sono **vivi**: li tiene aggiornati Learn. I documenti del ciclo sono **usa e getta**: servono a passare il lavoro da una sessione all'altra, poi restano come archivio.

## Procedure fuori ciclo

Non fanno parte della sequenza delle fasi: si usano solo quando servono.

### Handoff: interrompere a metà

**Quando:** devo lasciare il lavoro a metà di una fase, tipicamente durante un task di Act, e riprenderlo in un'altra sessione.

**Output:** `HANDOFF.md` nella cartella della fase in corso (per esempio `docs/milestones/01-nome/HANDOFF.md`, oppure `docs/skeleton/HANDOFF.md` durante Scheletro). Contiene:

- fase, milestone e task in corso; branch attivo;
- cosa è fatto e cosa manca;
- modifiche non ancora committate (i commit li faccio io, quindi possono essercene);
- decisioni prese nella sessione e non ancora scritte altrove;
- il prossimo passo concreto.

**Ripresa:** la nuova sessione legge `HANDOFF.md`, confronta quello che c'è scritto con lo stato reale (branch, `git status`, test) e riprende dalla fase indicata. C'è un solo `HANDOFF.md` per cartella e ogni interruzione lo sovrascrive. Quando la fase si chiude, il file si cancella: quello che conta è già passato in `PLAN.md` e `DECISIONS.md`.

### Bug: correggere un comportamento su main

**Quando:** un comportamento già su main è sbagliato. Un errore trovato sul branch di una milestone aperta non è un bug: si corregge dentro Act.

**Output:** `docs/bugs/NN-nome/BUG.md`, un solo file che cresce a ogni passo.

1. **Sintomo.** Cosa succede, cosa dovrebbe succedere, come si riproduce.
2. **Diagnosi.** Si cerca la causa con ipotesi e verifiche, senza modificare il codice a tentativi. *Gate:* si corregge solo dopo che approvo la causa trovata.
3. **Fix.** Branch `fix-nome` da main. Prima si scrive un test che riproduce il bug e fallisce, poi la correzione minima che lo fa passare.
4. **Review e merge.** Review del branch, poi merge su main. Se c'è una milestone aperta, si porta main dentro il suo branch.
5. **Lezione.** Learn in piccolo: se la causa rivela un problema di progetto, si aggiornano `ARCHITECTURE.md`, `GLOSSARY.md` o gli ADR; se rivela un errore nel modo di lavorare, si aggiorna il toolkit.

**Se il fix è grande** (richiede un nuovo disegno o più di una sessione): non è più un bug ma una milestone. Si aggiunge a `ROADMAP.md` e si passa per il ciclo.

### Skill di progetto: insegnare all'agente una procedura

**Quando:** ripeto all'agente le stesse istruzioni per un'operazione tipica del progetto (es. "aggiungi un nuovo tipo di feed", "fai il deploy"), oppure Learn trova una lezione che richiede una procedura e non basta una regola. Vale anche per migliorare una skill che ha sbagliato.

**Prima si sceglie lo strumento più leggero che basta:**

| La lezione è… | Strumento |
|---|---|
| meccanica (API vietata, posizione di un file) | un **controllo** automatico: lint, test, hook |
| un vincolo permanente | una **regola** |
| una procedura che si ripete | una **skill** |

**Poi dove va**, con lo stesso criterio di Learn: *varrebbe anche in un altro progetto?* Se sì, va in questo toolkit. Se no, è una skill del progetto in `.claude/skills/<nome>/SKILL.md`.

1. **Intervista:** scopo, quando si attiva (la chiamo io o parte da sola), cosa riceve, cosa produce.
2. **Bozza compatta:** ogni frase deve cambiare il comportamento dell'agente; ciò che fa già da solo non si scrive.
3. **Test del trigger:** tre richieste su cui deve attivarsi e tre simili su cui non deve.
4. **Gate:** approvo il diff.
5. **Registrazione:** una riga in `AGENTS.md` del progetto rimanda alla skill.

### Review a occhi freschi: un controllo indipendente

**Quando:** in qualsiasi momento, su qualsiasi oggetto: il branch di un task, `PLAN.md` rispetto a `REQUIREMENTS.md`, `ARCHITECTURE.md` rispetto a `IDEA.md`, una zona di codice di cui non mi fido. Consolidate è questa procedura applicata al branch di milestone.

**Come funziona:** un sub-agent rivede l'oggetto senza conoscere il ragionamento di chi l'ha prodotto, così non ne eredita i punti ciechi.

- **Riceve:** l'oggetto, una riga sullo scopo, il mandato (errori, omissioni, contraddizioni, ciò che non fa quello che dichiara).
- **Non riceve:** la chat, i ragionamenti, e quando rivede codice nemmeno `PLAN.md` e `DECISIONS.md`.
- **Regole del revisore:** non modifica nulla; ogni problema ha una posizione e uno scenario concreto in cui qualcosa si rompe; niente osservazioni di stile; zero problemi è un risultato valido.

**Poi decido io, un problema alla volta.** L'agente propone per ognuno una strada:

- **correggere** subito;
- **scartare**, con il motivo scritto;
- **rimandare**, indicando dove finisce (`ROADMAP.md`, un `BUG.md`, un task di `PLAN.md`).

**Output:** `REVIEW.md` nella cartella dell'oggetto rivisto, con problemi trovati e decisioni prese. Se il codice rivisto non appartiene a una milestone, `docs/reviews/NN-oggetto/REVIEW.md`. In Consolidate il file si chiama `SELF-REVIEW.md`.

## Dove stanno i file

```
AGENTS.md                   radice: l'agente lo carica da qui
.claude/skills/             skill del progetto (collegamento simbolico se serve)
GLOSSARY.md                  radice: glossario del dominio
docs/
  ideation/                 IDEA.md + appunti dell'esplorazione
  skeleton/                 ARCHITECTURE.md, ROADMAP.md + esiti dei prototipi
  adr/                      0001-…md, 0002-…md
  milestones/
    01-nome/                REQUIREMENTS.md, PLAN.md, DECISIONS.md, SELF-REVIEW.md
  bugs/
    01-nome/                BUG.md
  reviews/
    01-oggetto/             REVIEW.md, per review non legate a una milestone

HANDOFF.md                  solo quando serve, nella cartella della fase in corso
REVIEW.md                   solo quando serve, nella cartella dell'oggetto rivisto
```

Ogni cartella di fase raccoglie anche i file di contorno di quella fase.

## Git

Main contiene solo milestone complete e quindi resta sempre stabile. Ogni task ha un branch piccolo, così si può revisionare un pezzo alla volta.

```
main ─────────────────────────────────────────────●  merge della milestone completa
  └─ m01-fetch-dedupe ──●────────●────────●───────┘
        ├─ m01-t1-item-model ─┘   │        │        (squash)
        ├─ m01-t2-fetcher ────────┘        │
        └─ m01-t3-store ───────────────────┘
```

| Ciclo | Git |
|---|---|
| Refine | si crea il branch di milestone da main (`m01-fetch-dedupe`) |
| Act | un branch per task dal branch di milestone (`m01-t1-item-model`), poi review e squash nel branch di milestone |
| Consolidate | review del branch di milestone rispetto a main, bozza del messaggio di merge |
| Fine di Learn | merge su main (`--no-ff`): il messaggio di merge è il riassunto della milestone |

Regole:

- **Task in sequenza.** Ogni branch di task parte dal branch di milestone dopo il merge del task precedente.
- **Squash dei task.** Ogni task diventa un solo commit sul branch di milestone, quindi una milestone di 3 task sono 3 commit leggibili. `git log --merges` su main elenca le milestone consegnate.
- **Nomi.** Non usare `milestone/task` come nome di un branch: git non ammette un branch che ha per prefisso il nome di un altro branch seguito da `/`.
- **Bug.** Una correzione di un comportamento su main parte da main in un branch `fix-…` e torna su main. Poi si porta main dentro il branch di milestone aperto. Vedi [Bug](#bug-correggere-un-comportamento-su-main).
- **Chi fa cosa.** L'agente crea i branch e propone i messaggi di commit e di merge. **Commit e merge li faccio io**; l'agente li esegue solo quando lo chiedo esplicitamente.
