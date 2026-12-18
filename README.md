# COZ — un vault Obsidian pour travailler sa recherche avec des IA

Version minimale et anonymisée du vault que j'utilise pour ma thèse. La structure, les règles et les outils sont ceux que j'utilise vraiment ; le contenu est fictif et sert d'exemple.

**L'idée :** le vault est la mémoire du projet, pas la conversation avec l'IA. N'importe quel agent (Claude Code, Codex, Claude Desktop…) lit les mêmes fichiers en début de session et les met à jour en fin de session. On peut changer de modèle, de jour ou de machine sans perdre le fil.

---

## 1. La boucle de travail

```
            ┌──────────────────────── vault Obsidian (source de vérité) ────────────────────────┐
            │                                                                                    │
 début  ──► │  AGENTS.md ─► 00 - System/STATE.md ─► TASKS.md ─► (QUESTIONS.md, CALENDAR.md)     │
 session    │                                                                                    │
            │                          l'agent travaille (code, figures, notes…)                 │
            │                                         │                                          │
            │                                         ▼                                          │
            │                    90 - Staging/  ◄── tout ce qu'il produit                       │
            │                                         │                                          │
 fin    ──► │  met à jour STATE / TASKS / DECISIONS / QUESTIONS + 80 - Logs/AAAA-MM-JJ.md        │
 session    │                                                                                    │
            └────────────────────────────────────────────────────────────────────────────────────┘
                                                      │
                               moi : je relis le staging, je tranche (Arbitrages humains/),
                               je déplace ce qui est validé vers 10 / 20 / 30
```

Trois règles font tenir l'ensemble :

1. **Un seul fichier de règles pour tous les agents** : `AGENTS.md`. `CLAUDE.md` ne fait que renvoyer vers lui (Codex lit `AGENTS.md` directement).
2. **L'IA n'écrit jamais dans les zones validées.** Elle écrit dans `90 - Staging/` avec un frontmatter `generated_by / generated_at / status: to-review`. C'est moi qui valide et déplace.
3. **Le passage de relais passe par des fichiers courts** dans `00 - System/`, pas par la mémoire du chatbot.

## 2. Structure

| Dossier / fichier | Rôle | Qui écrit |
|---|---|---|
| `AGENTS.md` | Règles communes à tous les agents (lecture, écriture, intégrité scientifique, notations, tâches…) | moi |
| `CLAUDE.md` | Renvoi vers `AGENTS.md` + spécificités Claude | moi |
| `00 - System/STATE.md` | Où en est le projet, en une page : objectif, travail actif, prochaines actions, blocages, échéances | agents + moi |
| `00 - System/TASKS.md` | Prochaines actions concrètes, au format Dataview (`priority::`, `status::`, `due::`…) | agents + moi |
| `00 - System/DECISIONS.md` | Décisions qui doivent survivre aux sessions (date, qui, pourquoi, lien) | agents + moi |
| `00 - System/QUESTIONS.md` | Questions ouvertes / résolues | agents |
| `00 - System/CALENDAR.md` | Copie lecture seule de Google Calendar (script) | script |
| `00 - MOC/` | Pages d'index (accueil, requêtes Dataview) | moi |
| `10 - Literature Notes/`, `20 - Permanent Notes/`, `30 - Projects/` | Contenu **validé** | moi |
| `40 - Ressources/` | Outils : serveur MCP PDF, synchro agenda | — |
| `80 - Logs/` | Un journal court par jour | agents |
| `90 - Staging/` | Tout ce que l'IA produit, à relire. `sessionNN_sujet.md`, notes de lecture, arbitrages | agents |
| `Bibliographie/` | Notes biblio + PDF copiés depuis Zotero | moi / agents (via staging) |
| `BaseRecherche.base` | Vue « Bases » d'Obsidian : tableau des notes biblio avec statut de lecture et lien PDF | — |
| `Carnet de bord/` | Journal personnel (heures, énergie, humeur) | moi |

Ouvrir `00 - MOC/Accueil.md` pour voir les liens entre tout ça.

## 3. Les connexions (MCP)

Les agents accèdent à trois choses via des serveurs MCP (exemples de config dans `config/`) :

| Serveur | Ce qu'il donne à l'IA |
|---|---|
| **filesystem** (ou directement Claude Code / Codex lancés dans le dossier du vault) | lire et écrire les notes |
| **zotero** (`zotero-mcp`, API locale de Zotero) | métadonnées fiables, recherche dans la bibliothèque, annotations → l'IA n'invente pas de références |
| **pdf-highlighter** (`40 - Ressources/pdf_highlight_mcp/server.py`, maison) | surligner les PDF avec un code couleur (jaune citation, vert résultat, bleu définition, violet méthode, rose lien avec ma recherche…) et extraire des formules en LaTeX (pix2tex) |

Chaîne bibliographique : **Zotero** (connecteur navigateur) → **ZotMoov** copie le PDF dans `Bibliographie/Zotero/all_pdf/` → l'agent crée la note de lecture dans le staging et surligne le PDF → **PDF++** dans Obsidian rend les surlignages cliquables.

## 4. Plugins Obsidian utilisés

Listés dans `.obsidian/community-plugins.json` (à installer depuis Obsidian) :
Dataview (tâches et tableaux), Templater (modèles dans `templates/`), PDF++, Citations (Zotero), Kanban, Omnisearch, Smart Connections (recherche sémantique), Local REST API + MCP Tools (accès d'agents à Obsidian en direct).

## 5. Mise en route

1. Cloner le dépôt et l'ouvrir comme vault dans Obsidian. Installer les plugins.
2. Remplir `00 - System/STATE.md` et `TASKS.md` pour son propre projet (modèles vierges dans `templates/`).
3. Lancer un agent **dans le dossier du vault** :
   - Claude Code : `claude` → il lit `CLAUDE.md` puis `AGENTS.md` ;
   - Codex : `codex` → il lit `AGENTS.md` ;
   - Claude Desktop : config MCP `config/claude_desktop_config.json.example`.
4. (Optionnel) MCP : `pip install -r "40 - Ressources/pdf_highlight_mcp/requirements.txt"`, `pip install zotero-mcp`, activer l'API locale dans Zotero, puis copier `config/mcp.json.example` en `.mcp.json` à la racine (Claude Code).
5. (Optionnel) Agenda : voir `40 - Ressources/calendar_sync/README.md`.
6. Vérifier la structure : `python scripts/coz_status.py .`

## 6. Une session type

> « Lis STATE et TASKS, puis refais la figure 3 en log-log. »

L'agent lit `STATE.md`/`TASKS.md`, fait le travail, écrit un compte rendu `90 - Staging/sessionNN_….md` (ce qu'il a fait, résultats, **points à arbitrer**), puis met à jour `TASKS.md`, `QUESTIONS.md` et le log du jour. Le lendemain, un autre agent (ou le même sans mémoire) repart de là.

Exemple complet dans le dépôt : `90 - Staging/session01_figures_article.md` et les fichiers de `00 - System/` qui y renvoient.

## 7. Garde-fous qui comptent vraiment

- **Intégrité scientifique** (dans `AGENTS.md`) : ne jamais inventer de référence, de citation, de page ou de chiffre ; distinguer citation exacte, paraphrase, interprétation, hypothèse, résultat calculé.
- **Rien n'est validé sans moi** : le staging est la zone tampon.
- **Les arbitrages sont écrits** : quand l'IA a besoin d'une décision, elle prépare un questionnaire (`90 - Staging/Arbitrages humains/`), je coche, elle reporte dans `DECISIONS.md`.
- **Secrets hors du vault** (OAuth, tokens : voir `.gitignore`).
