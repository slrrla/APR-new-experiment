#!/usr/bin/env python3
"""One-time cleanup used to make the archived artifact portable for GitHub."""

from __future__ import annotations

import ast
import hashlib
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "cases"
PERSONAL_PATH = re.compile(r"[A-Za-z]:\\Users\\[^\"'\r\n]*", re.I)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def clean_json_value(value, replacement: str):
    if isinstance(value, dict):
        return {key: clean_json_value(item, replacement) for key, item in value.items()}
    if isinstance(value, list):
        return [clean_json_value(item, replacement) for item in value]
    if isinstance(value, str):
        return PERSONAL_PATH.sub(replacement, value)
    return value


def main() -> None:
    old_manifest_path = ROOT / "documentation" / "case_manifest.json"
    old_manifest = json.loads(old_manifest_path.read_text(encoding="utf-8"))
    sources = {int(item["case"]): item.get("source", "Unknown") for item in old_manifest}

    for path in CASES.rglob("*.json"):
        data = json.loads(path.read_text(encoding="utf-8"))
        sibling = path.with_suffix(".py").relative_to(ROOT).as_posix()
        cleaned = clean_json_value(data, sibling)
        path.write_text(json.dumps(cleaned, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    manifest = []
    audit_cases = []
    syntax_findings = []
    issues = []
    for number in range(1, 68):
        case_dir = CASES / f"case{number}"
        files = sorted(p for p in case_dir.iterdir() if p.is_file() and p.suffix in {".py", ".qasm", ".md", ".txt"})
        manifest.append({
            "case": number,
            "source": sources.get(number, "Unknown"),
            "source_directory": f"cases/case{number}",
            "files": [{"name": p.name, "sha256": sha256(p)} for p in files],
        })
        syntax = {}
        for file in (p for p in files if p.suffix == ".py"):
            try:
                ast.parse(file.read_text(encoding="utf-8", errors="replace"))
                syntax[file.name] = "OK"
            except SyntaxError as exc:
                syntax[file.name] = f"SyntaxError line {exc.lineno}: {exc.msg}"
                if file.name == "buggy.py":
                    syntax_findings.append(f"case{number}/buggy.py: {syntax[file.name]}")
        test_path = case_dir / "test.py"
        test_text = test_path.read_text(encoding="utf-8", errors="replace") if test_path.exists() else ""
        missing = [name for name in ("buggy.py", "fixed.py", "test.py") if not (case_dir / name).is_file()]
        issues.extend(f"case{number}: missing {name}" for name in missing)
        audit_cases.append({
            "case": number,
            "source": sources.get(number, "Unknown"),
            "files": [p.name for p in files],
            "uses_MUT": "MUT" in test_text,
            "syntax": syntax,
        })

    old_manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    audit = {"case_count": 67, "issues": issues, "expected_buggy_syntax_findings": syntax_findings, "cases": audit_cases}
    (ROOT / "documentation" / "case_audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")

    env_file = ROOT / ".env"
    if env_file.exists():
        env_file.unlink()
    for directory in sorted((p for p in ROOT.rglob("*") if p.is_dir() and p.name in {"__pycache__", ".pytest_cache"}), reverse=True):
        shutil.rmtree(directory, ignore_errors=True)
    for file in ROOT.rglob("*.pyc"):
        file.unlink(missing_ok=True)
    print("Repository cleanup completed.")


if __name__ == "__main__":
    main()
