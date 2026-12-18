from __future__ import annotations

import argparse
import sys
from pathlib import Path


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Vérifie une installation COZ v2.")
    parser.add_argument("vault_path", help="Chemin du vault Obsidian/COZ")
    args = parser.parse_args()

    vault = Path(args.vault_path).expanduser().resolve()

    checks = [
        ("Vault", vault),
        ("AGENTS.md", vault / "AGENTS.md"),
        ("CLAUDE.md", vault / "CLAUDE.md"),
        ("System", vault / "00 - System"),
        ("STATE.md", vault / "00 - System" / "STATE.md"),
        ("TASKS.md", vault / "00 - System" / "TASKS.md"),
        ("DECISIONS.md", vault / "00 - System" / "DECISIONS.md"),
        ("QUESTIONS.md", vault / "00 - System" / "QUESTIONS.md"),
        ("VERSION", vault / "00 - System" / "VERSION"),
        ("Logs", vault / "80 - Logs"),
        ("Staging", vault / "90 - Staging"),
        ("Zotero PDFs", vault / "Bibliographie" / "Zotero" / "all_pdf"),
        (
            "PDF highlighter",
            vault / "40 - Ressources" / "pdf_highlight_mcp" / "server.py",
        ),
    ]

    print()
    print("COZ v2 status")
    print(f"Vault : {vault}")
    print()

    failed = 0
    for name, path in checks:
        if path.exists():
            print(f"✓ {name}")
        else:
            print(f"✗ {name}  ({path})")
            failed += 1

    legacy = vault / "90 - Claude"
    if legacy.exists():
        print("⚠ 90 - Claude existe encore (conflits possibles ou migration partielle)")

    print()
    if failed == 0:
        print("Structure COZ v2 complète.")
        return 0

    print(f"{failed} vérification(s) manquante(s).")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
