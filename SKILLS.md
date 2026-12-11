# Skill e regole

Le skill e le regole che uso nel workflow, raggruppate per fase. Il nome porta al passo di [WORKFLOW.md](WORKFLOW.md) in cui la skill si usa; il link sotto apre il suo file. Autori e originali sono nei [Crediti](#crediti).

## Ideazione

- **[brainstorm-idea](WORKFLOW.md#brainstorm-idea)**: porta un'idea grezza fino a `IDEA.md`, prima allargando e poi scegliendo.\
  [Leggi lo SKILL.md →](.claude/skills/brainstorm-idea/SKILL.md)
- **[research](WORKFLOW.md#research)**: cerca su fonti primarie affidabili e salva quello che trova in Markdown.\
  [Leggi lo SKILL.md →](.claude/skills/research/SKILL.md)
- **[grill-me](WORKFLOW.md#grill-me)**: un'intervista serrata su un'idea o un piano, finché non resta nessuna decisione aperta.\
  [Leggi lo SKILL.md →](.claude/skills/grill-me/SKILL.md)

## Setup

- **[setup-project](WORKFLOW.md#setup-project)**: prepara la repo, se manca, e un `AGENTS.md` minimo.\
  [Leggi lo SKILL.md →](.claude/skills/setup-project/SKILL.md)

## Scheletro

- **[design-architecture](WORKFLOW.md#design-architecture)**: con un'intervista su `IDEA.md` scrive `ARCHITECTURE.md`, glossario e ADR.\
  [Leggi lo SKILL.md →](.claude/skills/design-architecture/SKILL.md)
- **[prototype](WORKFLOW.md#prototype)**: costruisce un prototipo usa e getta per verificare un'ipotesi rischiosa.\
  [Leggi lo SKILL.md →](.claude/skills/prototype/SKILL.md)
- **[plan-roadmap](WORKFLOW.md#plan-roadmap)**: divide il progetto in milestone in ordine di costruzione e scrive `ROADMAP.md`.\
  [Leggi lo SKILL.md →](.claude/skills/plan-roadmap/SKILL.md)
- **[update-agents-md](WORKFLOW.md#update-agents-md)**: riallinea `AGENTS.md` al codice, con comandi verificati e documenti vivi.\
  [Leggi lo SKILL.md →](.claude/skills/update-agents-md/SKILL.md)

## Adozione

- **[adopt-workflow](WORKFLOW.md#adopt-workflow)**: porta nel workflow un progetto già avviato, un documento per sessione.\
  [Leggi lo SKILL.md →](.claude/skills/adopt-workflow/SKILL.md)

## Refine

- **[refine-milestone](WORKFLOW.md#refine-milestone)**: trasforma una milestone di `ROADMAP.md` in `REQUIREMENTS.md`, il *cosa* verificato sul codice.\
  [Leggi lo SKILL.md →](.claude/skills/refine-milestone/SKILL.md)

## Plan

- **[create-implementation-plan](WORKFLOW.md#create-implementation-plan)**: trasforma i requisiti in `PLAN.md`, un piano a step eseguibile da una sessione nuova.\
  [Leggi lo SKILL.md →](.claude/skills/create-implementation-plan/SKILL.md)
- **[split-plan-tasks](WORKFLOW.md#split-plan-tasks)**: raggruppa gli step del piano in task piccoli, ognuno un commit, e i task in gruppi, ognuno una PR.\
  [Leggi lo SKILL.md →](.claude/skills/split-plan-tasks/SKILL.md)

## Act

- **[execute-plan-tasks](WORKFLOW.md#execute-plan-tasks)**: esegue un solo task del piano sul branch del suo gruppo, poi si ferma per la review.\
  [Leggi lo SKILL.md →](.claude/skills/execute-plan-tasks/SKILL.md)

## Consolidate

- **[self-review](WORKFLOW.md#self-review)**: fa rivedere il branch della milestone a un revisore a contesto fresco e scrive `SELF-REVIEW.md`.\
  [Leggi lo SKILL.md →](.claude/skills/self-review/SKILL.md)

## Learn

- **[close-milestone](WORKFLOW.md#close-milestone)**: tutta la fase Learn in un comando: esegue i rimandi della milestone, riallinea i documenti di progetto e `AGENTS.md`, instrada le lezioni e prepara la PR verso main.\
  [Leggi lo SKILL.md →](.claude/skills/close-milestone/SKILL.md)

## In qualsiasi momento

- **[handoff](WORKFLOW.md#handoff)**: riassume la sessione in `HANDOFF.md`, da cui un'altra sessione riparte.\
  [Leggi lo SKILL.md →](.claude/skills/handoff/SKILL.md)
- **[diagnosing-bugs](WORKFLOW.md#diagnosing-bugs)**: un ciclo di diagnosi per bug difficili e regressioni di prestazioni.\
  [Leggi lo SKILL.md →](.claude/skills/diagnosing-bugs/SKILL.md)
- **[tdd](WORKFLOW.md#tdd)**: sviluppo guidato dai test, prima il test che fallisce e poi il codice.\
  [Leggi lo SKILL.md →](.claude/skills/tdd/SKILL.md)
- **[compact-skill-creator](WORKFLOW.md#compact-skill-creator)**: scrive o affina una skill con meno parole possibili, senza perderne l'intento.\
  [Leggi lo SKILL.md →](.claude/skills/compact-skill-creator/SKILL.md)
- **[self-improve](WORKFLOW.md#self-improve)**: trasforma una correzione ricevuta in una modifica alla skill, al documento o al controllo che la governa.\
  [Leggi lo SKILL.md →](.claude/skills/self-improve/SKILL.md)
- **[fresh-eyes-review](WORKFLOW.md#fresh-eyes-review)**: fa rivedere un changeset a un agente che non ha visto il ragionamento.\
  [Leggi lo SKILL.md →](.claude/skills/fresh-eyes-review/SKILL.md)
- **[protect-main](WORKFLOW.md#protect-main)**: protegge `main` su GitHub, solo PR e niente force push né cancellazione, e fa cancellare i branch uniti.\
  [Leggi lo SKILL.md →](.claude/skills/protect-main/SKILL.md)

## Skill primitive

- **grilling**: il meccanismo dell'intervista serrata, usato da altre skill.\
  [Leggi lo SKILL.md →](.claude/skills/grilling/SKILL.md)
- **grill-with-docs**: come `grill-me`, ma durante l'intervista scrive glossario e ADR.\
  [Leggi lo SKILL.md →](.claude/skills/grill-with-docs/SKILL.md)
- **domain-modeling**: costruisce e affina il modello di dominio, glossario e ADR.\
  [Leggi lo SKILL.md →](.claude/skills/domain-modeling/SKILL.md)
- **codebase-design**: un vocabolario per progettare moduli profondi, interfacce e punti di separazione.\
  [Leggi lo SKILL.md →](.claude/skills/codebase-design/SKILL.md)
- **karpathy-guidelines**: linee guida contro gli errori tipici degli LLM quando scrivono codice.\
  [Leggi lo SKILL.md →](.claude/skills/karpathy-guidelines/SKILL.md)
- **explain-in-simple-language**: spiega codice, decisioni e domande in modo che si capiscano alla prima lettura.\
  [Leggi lo SKILL.md →](.claude/skills/explain-in-simple-language/SKILL.md)
- **compact-docs-writer**: scrive i documenti che gli agenti rileggono spesso, con meno parole possibili.\
  [Leggi lo SKILL.md →](.claude/skills/compact-docs-writer/SKILL.md)

## Regole

- **workflow-principles**: i quattro principi del workflow, validi in ogni fase.\
  [Leggi la regola →](.claude/rules/workflow-principles.md)
- **workflow**: le fasi, cosa produce ognuna e dove stanno i suoi documenti.\
  [Leggi la regola →](.claude/rules/workflow.md)
- **git-workflow**: il modello dei branch; commit e merge solo su mia richiesta.\
  [Leggi la regola →](.claude/rules/git-workflow.md)
- **use-my-mothertongue**: chat e documenti delle fasi in italiano, il resto in inglese.\
  [Leggi la regola →](.claude/rules/use-my-mothertongue.md)
- **no-ai-attribution**: nessuna attribuzione all'AI nei commit e nelle PR.\
  [Leggi la regola →](.claude/rules/no-ai-attribution.md)
- **no-nonsense-comments**: commenti nel codice scritti per chi legge dopo, senza contesto sulla sessione.\
  [Leggi la regola →](.claude/rules/no-nonsense-comments.md)
- **self-contained-docs**: piani e prompt di passaggio funzionano per una sessione nuova, senza contesto.\
  [Leggi la regola →](.claude/rules/self-contained-docs.md)
- **read-other-repos-governing-docs**: prima di toccare un'altra repo si leggono i suoi `AGENTS.md` e `CLAUDE.md`.\
  [Leggi la regola →](.claude/rules/read-other-repos-governing-docs.md)

## Crediti

Skill e regole prese da autori che le pubblicano con licenza MIT, alcune adattate. Le licenze sono in [`licenses/`](licenses/).

- [mattpocock/skills](https://github.com/mattpocock/skills) di Matt Pocock: `codebase-design`, `diagnosing-bugs`, `domain-modeling`, `grill-me`, `grill-with-docs`, `grilling`, `handoff`, `prototype`, `research`, `tdd`.
- [agent-toolkit](https://github.com/eai-org/agent-toolkit) di Engineering in the age of AI: `compact-docs-writer`, `compact-skill-creator`, `create-implementation-plan`, `execute-plan-tasks`, `explain-in-simple-language`, `fresh-eyes-review`, `refine-milestone`, `self-improve`, `self-review`, `split-plan-tasks` e le regole `git-workflow`, `no-ai-attribution`, `no-nonsense-comments`, `read-other-repos-governing-docs`, `self-contained-docs`, `use-my-mothertongue`.
- [andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills): `karpathy-guidelines`.
