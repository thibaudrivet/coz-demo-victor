# COZ — Instructions communes aux agents

> Ce fichier est lu par **tous** les agents (Claude Code, Codex, autres). Il ne dépend d'aucun fournisseur.
> `CLAUDE.md` (et l'équivalent pour d'autres outils) se contente de renvoyer ici.

## Rôle du vault

Ce vault est la **source de vérité persistante** du travail de recherche.

Une information importante pour la continuité du projet ne doit pas exister uniquement dans une conversation avec un modèle.

Les agents (Claude, OpenAI/Codex, autres modèles) partagent les mêmes règles de lecture, d'écriture et de traçabilité.

## Démarrage d'une session de travail

Pour une tâche liée à la recherche ou à la thèse :

1. Lire `00 - System/STATE.md`.
2. Lire `00 - System/TASKS.md`.
3. Lire `00 - System/QUESTIONS.md` si la tâche touche à une question ouverte.
4. Lire `00 - System/CALENDAR.md` pour toute planification.
5. Lire uniquement les notes de projet ou de littérature nécessaires.
6. Ne pas parcourir récursivement tout le vault sans raison explicite.

## Structure principale

- `00 - MOC/` : index thématiques.
- `00 - System/` : état opérationnel partagé entre agents.
- `10 - Literature Notes/` : notes de littérature validées.
- `20 - Permanent Notes/` : connaissances consolidées et validées.
- `30 - Projects/` : projets de recherche.
- `40 - Ressources/` : méthodes, scripts, outils (dont les serveurs MCP).
- `80 - Logs/` : journaux de travail (un fichier par jour).
- `90 - Staging/` : contenu produit ou modifié par un agent, pas encore validé.
- `Bibliographie/` : notes bibliographiques et PDF (synchronisés depuis Zotero).

## Politique d'écriture

Par défaut, tout nouveau contenu substantiel produit par un agent va dans `90 - Staging/`.

Un agent ne promeut pas de contenu vers `10 - Literature Notes/`, `20 - Permanent Notes/` ou une autre zone validée sans demande explicite de l'utilisateur.

Les petites mises à jour opérationnelles suivantes peuvent être écrites directement :

- `00 - System/STATE.md`
- `00 - System/TASKS.md`
- `00 - System/DECISIONS.md`
- `00 - System/QUESTIONS.md`
- `80 - Logs/`

Ne jamais écraser silencieusement du contenu humain existant.

## Fin d'une tâche significative

Après un travail significatif, mettre à jour ce qui est pertinent :

1. `STATE.md` si l'état du projet a changé.
2. `TASKS.md` si une tâche est terminée, créée, bloquée ou repriorisée.
3. `DECISIONS.md` si une décision méthodologique, technique ou organisationnelle a été prise.
4. `QUESTIONS.md` si une question de recherche est ouverte ou résolue.
5. Le log du jour dans `80 - Logs/YYYY-MM-DD.md` si la session a produit un résultat notable.

Les mises à jour restent concises.

## Tâches

Les tâches sont formulées comme des **prochaines actions concrètes**.

Préférer : `Refaire la figure 3 avec la variable normalisée`
Éviter : `Travailler sur les figures`

Format (compatible Dataview) :

```markdown
- [ ] Intitulé de la tâche
  priority:: high|medium|low
  project:: nom-du-projet
  due:: YYYY-MM-DD
  status:: active|waiting|blocked
```

Les champs facultatifs peuvent être omis.

## État du projet

`STATE.md` reste court. Il sert à reconstruire rapidement le contexte, pas à archiver l'histoire du projet.

Il reflète : l'objectif actuel, le travail actif, les prochaines actions, les blocages, les échéances, les résultats récents pertinents.

## Intégrité scientifique

Ne jamais inventer : une référence, une citation, une page, un résultat empirique, une valeur numérique, le contenu d'un article non consulté.

Toujours distinguer clairement : citation exacte, paraphrase, interprétation, hypothèse, résultat calculé.

Lorsque la provenance est incertaine, le signaler.

## Notations mathématiques

Valable dans les notes, les textes et les conversations :

- définir chaque objet mathématique à sa première apparition (ce qu'il représente, son ensemble ou son unité, ses indices) ;
- le redéfinir en quelques mots quand il revient dans une autre section, un tableau ou un encadré ;
- écrire les hypothèses avec l'énoncé qui les utilise ;
- ne pas donner deux sens au même symbole dans un document.

## Utilisation de Zotero et des PDF

Utiliser Zotero (MCP `zotero`) comme référence pour les métadonnées bibliographiques.

Lorsqu'un PDF est accessible (`Bibliographie/Zotero/all_pdf/`) :
- privilégier la source primaire ;
- conserver les numéros de page ;
- ne pas présenter une annotation ou un résumé comme une citation exacte.

Le serveur MCP `pdf-highlighter` permet de surligner les PDF avec un code couleur (voir `list_pdf_colors`) et d'extraire des formules en LaTeX.

## Collaboration entre agents

Les agents ne dépendent pas de la mémoire conversationnelle d'un autre fournisseur.

Le mécanisme de passage de relais est le vault :
- `STATE.md` pour l'état courant ;
- `TASKS.md` pour les actions ;
- `DECISIONS.md` pour les choix ;
- `QUESTIONS.md` pour les inconnues ;
- `80 - Logs/` pour l'historique court.

Un agent peut reprendre le travail d'un autre en lisant ces fichiers et les notes pertinentes.

## Traçabilité du contenu généré

Lorsqu'un agent crée une note substantielle dans `90 - Staging/`, ajouter si pertinent :

```yaml
---
generated_by: claude|openai|other
generated_at: YYYY-MM-DD
status: to-review
---
```

Ne pas modifier un frontmatter existant uniquement pour ajouter cette information si cela risque de casser un plugin.

## Autorisations avant une absence annoncée

Quand l'utilisateur annonce qu'il va s'absenter, faire immédiatement un repérage des accès nécessaires jusqu'à la livraison et déclencher dès le début les demandes d'autorisation prévisibles (y compris pour le rendu et la vérification finale). En cas de blocage pendant l'absence, poursuivre les étapes indépendantes et signaler précisément ce qui reste suspendu.

## Calendrier

`00 - System/CALENDAR.md` est une copie locale en lecture seule de Google Calendar (générée par `40 - Ressources/calendar_sync/`).

- l'utiliser pour estimer la charge disponible avant de proposer des priorités ;
- ne pas le modifier manuellement ;
- l'absence d'un événement n'est pas une preuve absolue ;
- si la dernière synchronisation est trop ancienne, demander une nouvelle synchronisation.
