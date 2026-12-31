#!/usr/bin/env python3
"""Validate the extracted Internet Time Machine website-content inventory."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "archive-content.json"
EXPECTED_YEARS = {1990, 2000, 2010, 2020, 2030, 2050}
EXPECTED_CATEGORIES = {
    "Technology", "Internet", "Communication", "Mobile Phones",
    "Entertainment", "Fashion", "Lifestyle", "Education",
    "Daily Life", "Digital Culture", "Online Services",
}
PLACEHOLDERS = {"Daily Life", "Digital Culture", "Online Services"}


def validate(data: dict) -> list[str]:
    errors: list[str] = []
    if set(data.get("categories", [])) != EXPECTED_CATEGORIES:
        errors.append("categories must match the eleven website categories")
    records = data.get("eras", [])
    if len(records) != 66:
        errors.append(f"expected 66 year/category records, found {len(records)}")
    seen: set[tuple[int, str]] = set()
    for record in records:
        key = (record.get("year"), record.get("category"))
        if key in seen:
            errors.append(f"duplicate record: {key}")
        seen.add(key)
        if record.get("year") not in EXPECTED_YEARS:
            errors.append(f"unsupported year: {record.get('year')}")
        if record.get("category") not in EXPECTED_CATEGORIES:
            errors.append(f"unsupported category: {record.get('category')}")
        if not isinstance(record.get("items"), list) or len(record["items"]) != 3:
            errors.append(f"{key}: items must contain exactly three strings")
            continue
        if not all(isinstance(item, str) and item.strip() for item in record["items"]):
            errors.append(f"{key}: items must be non-empty strings")
        expected_type = "future-simulation" if record.get("year") >= 2030 else "historical-era-label"
        if record.get("era_type") != expected_type:
            errors.append(f"{key}: incorrect era_type for year")
        if record.get("year") >= 2030 and record.get("content_status") != "explicitly-speculative":
            errors.append(f"{key}: future records must be marked explicitly-speculative")
        if record.get("category") in PLACEHOLDERS and record.get("content_origin") != "generic-frontend-fallback":
            errors.append(f"{key}: placeholder category must be marked as generic frontend fallback")
        if record.get("category") not in PLACEHOLDERS and record.get("content_origin") != "frontend-eraData":
            errors.append(f"{key}: expected content from frontend eraData")
    if len(seen) != 66:
        errors.append(f"expected all 66 year/category combinations, found {len(seen)}")
    return errors


def main() -> int:
    try:
        data = json.loads(DATA.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Cannot load archive inventory: {exc}")
        return 1
    errors = validate(data)
    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors))
        return 1
    print("Archive inventory valid: 66 records, 6 years, 11 categories.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
