# Synchronisation Google Calendar → `00 - System/CALENDAR.md`

Copie en lecture seule de l'agenda, pour que les agents tiennent compte de la charge réelle avant de proposer des priorités.

1. `pip install -r requirements.txt`
2. Google Cloud : activer **Google Calendar API**, créer un client OAuth « Application de bureau », télécharger le JSON sous le nom `credentials.json` dans `%LOCALAPPDATA%\coz-calendar\` (**jamais dans le vault**).
3. Test : `python sync_calendar.py "C:\chemin\vers\vault" --dry-run`
4. Synchro : `python sync_calendar.py "C:\chemin\vers\vault"`
5. Automatiser avec le Planificateur de tâches Windows (à l'ouverture de session puis toutes les heures).

Scope OAuth : `calendar.readonly`. Agendas et horizon dans `calendar_config.json`.
