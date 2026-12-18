from __future__ import annotations

import argparse
import json
import os
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]
DEFAULT_TZ = "Europe/Paris"


def default_auth_dir() -> Path:
    local_appdata = os.environ.get("LOCALAPPDATA")
    return Path(local_appdata) / "coz-calendar" if local_appdata else Path.home() / ".coz-calendar"


def load_config(path: Path) -> dict:
    cfg = {
        "calendar_ids": ["primary"],
        "days_ahead": 14,
        "timezone": DEFAULT_TZ,
        "include_all_day": True,
        "include_location": True,
        "include_description": False,
        "max_description_chars": 220,
    }
    if path.exists():
        cfg.update(json.loads(path.read_text(encoding="utf-8")))
    return cfg


def get_credentials(auth_dir: Path) -> Credentials:
    auth_dir.mkdir(parents=True, exist_ok=True)
    credentials_path = auth_dir / "credentials.json"
    token_path = auth_dir / "token.json"

    creds = None
    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not credentials_path.exists():
                raise FileNotFoundError(
                    f"credentials.json introuvable : {credentials_path}\n"
                    "Crée un client OAuth Google de type Application de bureau et place le JSON ici."
                )
            flow = InstalledAppFlow.from_client_secrets_file(str(credentials_path), SCOPES)
            creds = flow.run_local_server(port=0)
        token_path.write_text(creds.to_json(), encoding="utf-8")
    return creds


def parse_dt(raw: dict, tz: ZoneInfo) -> tuple[datetime, bool]:
    if "dateTime" in raw:
        dt = datetime.fromisoformat(raw["dateTime"].replace("Z", "+00:00"))
        return dt.astimezone(tz), False
    return datetime.fromisoformat(raw["date"]).replace(tzinfo=tz), True


def fetch_events(service, calendar_id: str, time_min: datetime, time_max: datetime) -> list[dict]:
    events = []
    page_token = None
    while True:
        result = service.events().list(
            calendarId=calendar_id,
            timeMin=time_min.isoformat(),
            timeMax=time_max.isoformat(),
            singleEvents=True,
            orderBy="startTime",
            pageToken=page_token,
        ).execute()
        events.extend(result.get("items", []))
        page_token = result.get("nextPageToken")
        if not page_token:
            return events


def calendar_name(service, calendar_id: str) -> str:
    try:
        data = service.calendars().get(calendarId=calendar_id).execute()
        return data.get("summaryOverride") or data.get("summary") or calendar_id
    except Exception:
        return calendar_id


def clean(value: str | None) -> str:
    return " ".join((value or "").replace("\r", " ").replace("\n", " ").split())


def render(events_by_day, now_local, start_date, end_date, cfg) -> str:
    lines = [
        "# Calendrier",
        "",
        "> Fichier généré automatiquement par COZ. Ne pas modifier manuellement.",
        "",
        f"- Dernière synchronisation : {now_local.strftime('%Y-%m-%d %H:%M')}",
        f"- Période : {start_date.isoformat()} → {end_date.isoformat()}",
        f"- Fuseau : {cfg['timezone']}",
        "",
    ]

    day = start_date
    while day <= end_date:
        lines += [f"## {day.isoformat()} — {day.strftime('%A')}", ""]
        items = events_by_day.get(day, [])
        if not items:
            lines += ["- Aucun événement.", ""]
            day += timedelta(days=1)
            continue

        for item in items:
            event = item["event"]
            start = item["start"]
            end = item["end"]
            all_day = item["all_day"]
            summary = clean(event.get("summary")) or "(Sans titre)"
            timing = "Journée entière" if all_day else f"{start.strftime('%H:%M')}–{end.strftime('%H:%M')}"

            suffix = []
            if item["calendar_name"]:
                suffix.append(item["calendar_name"])
            if cfg.get("include_location", True):
                location = clean(event.get("location"))
                if location:
                    suffix.append(location)

            tail = f" — {' · '.join(suffix)}" if suffix else ""
            lines.append(f"- **{timing}** — {summary}{tail}")

            if cfg.get("include_description", False):
                desc = clean(event.get("description"))
                if desc:
                    limit = int(cfg.get("max_description_chars", 220))
                    if len(desc) > limit:
                        desc = desc[:limit - 1].rstrip() + "…"
                    lines.append(f"  - {desc}")
        lines.append("")
        day += timedelta(days=1)

    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Synchronise Google Calendar vers COZ.")
    parser.add_argument("vault_path")
    parser.add_argument("--config", default=None)
    parser.add_argument("--auth-dir", default=None)
    parser.add_argument("--days", type=int, default=None)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    vault = Path(args.vault_path).expanduser().resolve()
    system_dir = vault / "00 - System"
    if not system_dir.exists():
        raise RuntimeError(f"{system_dir} introuvable : le vault ne semble pas être COZ v2.")

    script_dir = Path(__file__).resolve().parent
    cfg_path = Path(args.config).expanduser().resolve() if args.config else script_dir / "calendar_config.json"
    cfg = load_config(cfg_path)
    if args.days is not None:
        cfg["days_ahead"] = args.days
    if int(cfg["days_ahead"]) < 1:
        raise ValueError("days_ahead doit être >= 1")

    tz = ZoneInfo(cfg.get("timezone", DEFAULT_TZ))
    now_local = datetime.now(tz)
    start_local = now_local.replace(hour=0, minute=0, second=0, microsecond=0)
    end_local = (start_local + timedelta(days=int(cfg["days_ahead"]))).replace(hour=23, minute=59, second=59)

    auth_dir = Path(args.auth_dir).expanduser().resolve() if args.auth_dir else default_auth_dir()
    creds = get_credentials(auth_dir)
    service = build("calendar", "v3", credentials=creds, cache_discovery=False)

    by_day = defaultdict(list)
    for cal_id in cfg.get("calendar_ids", ["primary"]):
        name = calendar_name(service, cal_id)
        for event in fetch_events(
            service,
            cal_id,
            start_local.astimezone(timezone.utc),
            end_local.astimezone(timezone.utc),
        ):
            if event.get("status") == "cancelled":
                continue

            start, start_all = parse_dt(event["start"], tz)
            end, end_all = parse_dt(event["end"], tz)
            all_day = start_all and end_all
            if all_day and not cfg.get("include_all_day", True):
                continue

            last_day = end.date() - timedelta(days=1) if all_day else end.date()
            d = start.date()
            while d <= last_day:
                if start_local.date() <= d <= end_local.date():
                    by_day[d].append({
                        "event": event,
                        "start": start,
                        "end": end,
                        "all_day": all_day,
                        "calendar_name": name,
                    })
                d += timedelta(days=1)

    for d in by_day:
        by_day[d].sort(key=lambda x: (0 if x["all_day"] else 1, x["start"], clean(x["event"].get("summary")).lower()))

    md = render(by_day, now_local, start_local.date(), end_local.date(), cfg)
    target = system_dir / "CALENDAR.md"

    if args.dry_run:
        print(md)
        print(f"\n[DRY-RUN] Aucun fichier écrit. Cible : {target}")
    else:
        target.write_text(md, encoding="utf-8")
        print(f"[OK] Calendrier synchronisé : {target}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except HttpError as exc:
        print(f"[GOOGLE API ERROR] {exc}", file=sys.stderr)
        raise SystemExit(2)
    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        raise SystemExit(1)
