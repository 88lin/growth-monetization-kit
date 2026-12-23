#!/usr/bin/env python3
"""Local repository validation: CSV integrity, Markdown links, privacy/secret rules.

Runs from repository root with no third-party dependencies:
    python3 scripts/validate_repo.py

The same checks are executed by the GitHub Actions workflow in
`.github/workflows/validate.yml`.
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
PRIVATE = ROOT / "private"

ERRORS: list[str] = []
WARNINGS: list[str] = []

SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9]{16,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"ghio_[A-Za-z0-9]{20,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"(?i)(api[_-]?key|token|secret|password)\s*[:=]\s*[\"']?[A-Za-z0-9_\-]{12,}"),
]

LINK_RE = re.compile(r"\]\(([^)#]+)(?:#[^)]*)?\)")


def fail(message: str) -> None:
    ERRORS.append(message)


def check_csvs() -> None:
    csv_files = sorted(
        p for p in PUBLIC.rglob("*.csv")
        if ".sources" not in p.parts and "examples" not in p.parts
    )
    if not csv_files:
        fail("No CSV files found under public/")
        return

    for csv_path in csv_files:
        rel = csv_path.relative_to(ROOT)
        with csv_path.open(encoding="utf-8-sig", newline="") as fh:
            reader = csv.DictReader(fh)
            headers = reader.fieldnames or []
            if "id" not in headers:
                fail(f"{rel}: missing 'id' column; headers={headers}")
                continue
            rows = list(reader)
            if not rows:
                fail(f"{rel}: empty CSV")
                continue
            ids: set[str] = set()
            for line_no, row in enumerate(rows, start=2):
                row_id = (row.get("id") or "").strip()
                if not row_id:
                    fail(f"{rel}:{line_no}: empty id")
                if row_id in ids:
                    fail(f"{rel}:{line_no}: duplicate id '{row_id}'")
                ids.add(row_id)
                url = (row.get("source_url") or "").strip()
                if "source_url" in headers and url and not url.startswith("http"):
                    fail(f"{rel}:{line_no}: source_url not a URL: {url!r}")
        print(f"OK  CSV  {rel} ({len(rows)} rows)")


def check_markdown() -> None:
    md_files = sorted(
        p for p in PUBLIC.rglob("*.md") if ".sources" not in p.parts
    )
    if not md_files:
        fail("No Markdown files found under public/")
        return

    for md_path in md_files:
        rel = md_path.relative_to(ROOT)
        text = md_path.read_text(encoding="utf-8")
        if not text.strip():
            fail(f"{rel}: empty Markdown file")
            continue

        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                fail(f"{rel}: possible secret matching {pattern.pattern}")

        for match in LINK_RE.finditer(text):
            target = match.group(1)
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (md_path.parent / target).resolve()
            if not resolved.exists():
                fail(f"{rel}: broken local link -> {target}")
        print(f"OK  MD   {rel}")


def check_private_dir() -> None:
    allowed = {"README.md", ".env.example"}
    if not PRIVATE.exists():
        fail("private/ directory missing")
        return

    entries = {p.name for p in PRIVATE.iterdir() if p.name not in {".", ".."}}
    unknown = entries - allowed
    if unknown:
        fail(f"private/ contains non-placeholder files: {sorted(unknown)}")

    env_example = PRIVATE / ".env.example"
    if env_example.exists():
        for line in env_example.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            if value.strip():
                fail(f"private/.env.example: real value assigned to {key.strip()}; placeholders must stay empty")

    print(f"OK  PRIVATE {sorted(entries)} (placeholders only)")


def check_required_files() -> None:
    required = [
        ROOT / "README.md",
        PUBLIC / "README.md",
        PRIVATE / "README.md",
        PRIVATE / ".env.example",
    ]
    for path in required:
        if not path.exists():
            fail(f"Missing required file: {path.relative_to(ROOT)}")
    print("OK  Required files present")


def main() -> int:
    check_required_files()
    check_csvs()
    check_markdown()
    check_private_dir()

    if WARNINGS:
        for warning in WARNINGS:
            print(f"WARN {warning}")
    if ERRORS:
        print("\nValidation FAILED:")
        for error in ERRORS:
            print(f"  - {error}")
        return 1

    print("\nValidation passed: CSV, Markdown links, placeholders and privacy rules OK.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
