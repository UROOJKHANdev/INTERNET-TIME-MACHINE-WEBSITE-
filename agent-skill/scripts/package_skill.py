#!/usr/bin/env python3
"""Validate and package the Internet Time Machine Agent Skill for upload.

Uses only the Python standard library. It never executes bundled scripts,
downloads files, reads environment variables, or includes repository secrets.
"""
from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = SKILL_DIR.parent
INCLUDED_DIRS = ("references", "templates", "data", "scripts")
EXCLUDED_PARTS = {".git", "__pycache__", ".pytest_cache", "dist"}
ALLOWED_SUFFIXES = {".md", ".py", ".json", ".txt", ".yaml", ".yml"}
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def read_frontmatter(path: Path) -> tuple[dict[str, str], list[str]]:
    errors: list[str] = []
    content = path.read_text(encoding="utf-8")
    if not content.startswith("---\n"):
        return {}, ["SKILL.md must start with YAML frontmatter"]
    end = content.find("\n---", 4)
    if end < 0:
        return {}, ["SKILL.md frontmatter closing delimiter is missing"]
    block = content[4:end]
    fields: dict[str, str] = {}
    active_list_key: str | None = None
    for line in block.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line[0].isspace() and active_list_key and line.lstrip().startswith("- "):
            item = line.lstrip()[2:].strip().strip('"').strip("'")
            fields[active_list_key] = (fields[active_list_key] + " " + item).strip()
            continue
        if not line[0].isspace() and ":" in line:
            key, value = line.split(":", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            fields[key] = value
            active_list_key = key if not value else None
    for key in ("name", "description", "summary", "version", "tags", "keywords", "use_cases"):
        if key not in fields or not fields[key]:
            errors.append(f"missing required Agensi listing metadata: {key}")
    name = fields.get("name", "")
    if not NAME_RE.fullmatch(name) or len(name) > 64:
        errors.append("name must be lowercase letters/numbers separated by single hyphens (max 64 chars)")
    if name != "internet-time-machine":
        errors.append("skill name must be internet-time-machine")
    if len(fields.get("description", "")) > 1024:
        errors.append("description exceeds 1024 characters")
    if len(fields.get("summary", "")) > 300:
        errors.append("summary exceeds 300 characters")
    return fields, errors

def collect_files() -> list[Path]:
    files = [SKILL_DIR / "SKILL.md"]
    for dirname in INCLUDED_DIRS:
        root = SKILL_DIR / dirname
        if root.exists():
            for path in sorted(root.rglob("*")):
                if not path.is_file() or any(part in EXCLUDED_PARTS for part in path.parts):
                    continue
                if path.suffix.lower() not in ALLOWED_SUFFIXES:
                    raise ValueError(f"unsupported package file type: {path.relative_to(SKILL_DIR)}")
                files.append(path)
    return sorted(set(files))


def validate_package() -> tuple[list[Path], list[str]]:
    errors: list[str] = []
    skill_file = SKILL_DIR / "SKILL.md"
    if not skill_file.is_file():
        return [], ["SKILL.md is missing"]
    _, frontmatter_errors = read_frontmatter(skill_file)
    errors.extend(frontmatter_errors)
    try:
        files = collect_files()
    except ValueError as exc:
        return [], [str(exc)]
    if len(files) > 100:
        errors.append(f"package has {len(files)} files; agent-upload limit is 100")
    total_chars = sum(len(p.read_text(encoding="utf-8")) for p in files)
    if total_chars > 6_000_000:
        errors.append("package exceeds the 6-million-character text delivery limit")
    for path in files:
        if path.is_symlink():
            errors.append(f"symlinks are not allowed: {path.relative_to(SKILL_DIR)}")
    return files, errors


def build_zip(output: Path) -> int:
    files, errors = validate_package()
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    output.parent.mkdir(parents=True, exist_ok=True)
    output = output.resolve()
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            archive.write(path, path.relative_to(SKILL_DIR).as_posix())
    with zipfile.ZipFile(output) as archive:
        bad_member = archive.testzip()
        if bad_member:
            print(f"ERROR: ZIP integrity check failed at {bad_member}", file=sys.stderr)
            return 1
    print(f"Created {output} ({len(files)} files)")
    print("ZIP integrity: OK")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and package the Internet Time Machine skill.")
    parser.add_argument("--output", type=Path, default=SKILL_DIR / "dist" / "internet-time-machine.zip")
    parser.add_argument("--check-only", action="store_true", help="Validate without writing a ZIP.")
    args = parser.parse_args()
    files, errors = validate_package()
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"Package validation passed ({len(files)} files).")
    if args.check_only:
        return 0
    return build_zip(args.output)


if __name__ == "__main__":
    raise SystemExit(main())
