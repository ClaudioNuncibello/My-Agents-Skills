# Roadmap

## m01-github-repo-setup: Creare la repo GitHub con main protetto

- **Stato:** aperta
- **Consegna:** con un comando l'utente sceglie come configurare la repo GitHub; con la scelta predefinita ottiene una repo remota dove `main` cambia solo tramite pull request con i controlli CI superati, e il workflow porta il lavoro su `main` tramite pull request.
- **Dipende da:** —
- **Componenti:** setup-project, git-workflow, close-milestone, README.md, WORKFLOW.md, SKILLS.md
- **Ipotesi da verificare:**
  - `gh` permette di creare la repo e proteggere `main` senza passare dall'interfaccia web
  - la protezione di `main` è disponibile sul piano GitHub dell'utente anche per le repo private
- **Domande per Refine:**
  - Skill nuova o passo dentro `/setup-project`? (propensione: skill nuova, da usare anche su una repo già esistente)
  - Quali controlli CI rendere obbligatori al Setup, quando lo stack non è ancora deciso?
  - Quali opzioni offre la scelta, oltre a quella predefinita?
  - Anche il passaggio di un task nel branch della milestone avviene tramite pull request, o solo i merge su `main`? (propensione: solo su `main`)
