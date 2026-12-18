# Tâches

> Format : prochaine action concrète + champs Dataview. Voir `AGENTS.md#Tâches`.

## Article exemple — figures

- [x] Refaire la figure 2 avec la variable normalisée.
  project:: article-exemple
  completed:: 2026-12-18
  result:: [[session01_figures_article]]

- [ ] Produire les deux variantes de la figure 3 (linéaire et log-log) à la taille finale.
  priority:: high
  project:: article-exemple
  due:: 2026-12-22
  status:: active

- [ ] Rédiger le paragraphe d'appel de la figure 3 une fois la variante choisie.
  priority:: medium
  project:: article-exemple
  status:: blocked
  note:: dépend de l'arbitrage sur les axes (`QUESTIONS.md`).

## Littérature

- [ ] Relire et valider les notes de lecture en staging.
  priority:: low
  project:: revue-litterature
  status:: waiting

## Vue Dataview des tâches ouvertes

```dataview
TASK
FROM "00 - System/TASKS"
WHERE !completed
GROUP BY project
```
