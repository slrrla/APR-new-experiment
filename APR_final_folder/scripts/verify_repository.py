#!/usr/bin/env python3
"""Verify the portable structure and metadata of the APR artifact."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "cases"
MODELS = ("gpt54", "gpt54mini", "gpt4omini", "gpt5omini")
PERSONAL_PATH = re.compile(r"[A-Za-z]:\\Users\\", re.I)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    expected_cases = {f"case{i}" for i in range(1, 68)}
    actual_cases = {p.name for p in CASES.glob("case*") if p.is_dir()}
    if actual_cases != expected_cases:
        errors.append(f"case directories differ: missing={sorted(expected_cases-actual_cases)}, extra={sorted(actual_cases-expected_cases)}")

    for case_number in range(1, 68):
        case_dir = CASES / f"case{case_number}"
        for name in ("buggy.py", "fixed.py", "test.py"):
            if not (case_dir / name).is_file():
                errors.append(f"missing cases/case{case_number}/{name}")
        for model in MODELS:
            model_dir = case_dir / "llm_fixes" / model
            for run in range(1, 11):
                program = model_dir / f"run_{run}.py"
                if not program.is_file():
                    errors.append(f"missing {program.relative_to(ROOT)}")
                responses = [model_dir / f"run_{run}.json", model_dir / f"run_{run}.txt"]
                if not any(p.is_file() for p in responses):
                    errors.append(f"missing response for cases/case{case_number}/llm_fixes/{model}/run_{run}")

    manifest_path = ROOT / "documentation" / "case_manifest.json"
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if len(manifest) != 67:
            errors.append(f"manifest has {len(manifest)} cases, expected 67")
        for entry in manifest:
            source = entry.get("source_directory", "")
            if Path(source).is_absolute() or PERSONAL_PATH.search(source):
                errors.append(f"non-portable manifest path for case {entry.get('case')}: {source}")
            case_dir = ROOT / source
            for record in entry.get("files", []):
                item = case_dir / record["name"]
                if not item.is_file():
                    errors.append(f"manifest file missing: {item.relative_to(ROOT)}")
                elif sha256(item) != record["sha256"]:
                    errors.append(f"hash mismatch: {item.relative_to(ROOT)}")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors.append(f"cannot validate case_manifest.json: {exc}")

    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix.lower() in {".xlsx", ".pyc"}:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError as exc:
            warnings.append(f"could not scan {path.relative_to(ROOT)}: {exc}")
            continue
        if PERSONAL_PATH.search(text):
            errors.append(f"personal path found in {path.relative_to(ROOT)}")

    cache_files = list(ROOT.rglob("*.pyc"))
    cache_dirs = [p for p in ROOT.rglob("*") if p.is_dir() and p.name in {"__pycache__", ".pytest_cache"}]
    if cache_files or cache_dirs:
        errors.append(f"cache artifacts remain: {len(cache_files)} files, {len(cache_dirs)} directories")
    if (ROOT / ".env").exists():
        errors.append(".env must not be committed; use .env.example")

    print(f"Cases checked: 67")
    print(f"Candidate programs expected: {67 * len(MODELS) * 10}")
    print(f"Warnings: {len(warnings)}")
    for warning in warnings:
        print(f"WARNING: {warning}")
    if errors:
        print(f"Errors: {len(errors)}")
        for error in errors[:100]:
            print(f"ERROR: {error}")
        if len(errors) > 100:
            print(f"... {len(errors)-100} additional errors omitted")
        return 1
    print("Repository verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
