#!/usr/bin/env python3
"""Run one case oracle against a buggy, fixed, or generated program."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODELS = ("gpt54", "gpt54mini", "gpt4omini", "gpt5omini")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", type=int, required=True, choices=range(1, 68))
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--target", choices=("buggy", "fixed"))
    selection.add_argument("--model", choices=MODELS)
    parser.add_argument("--run", type=int, choices=range(1, 11))
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.model and args.run is None:
        raise SystemExit("--run is required when --model is used")
    if args.target and args.run is not None:
        raise SystemExit("--run can only be used with --model")

    case_dir = ROOT / "cases" / f"case{args.case}"
    test_file = case_dir / "test.py"
    if args.target:
        candidate = case_dir / f"{args.target}.py"
    else:
        candidate = case_dir / "llm_fixes" / args.model / f"run_{args.run}.py"

    for required in (test_file, candidate):
        if not required.is_file():
            raise SystemExit(f"Missing required file: {required.relative_to(ROOT)}")

    env = os.environ.copy()
    env["MUT"] = str(candidate.resolve())
    print(f"Case: case{args.case}")
    print(f"Program: {candidate.relative_to(ROOT)}")
    print(f"Python: {sys.executable}")
    return subprocess.call([sys.executable, str(test_file)], cwd=case_dir, env=env)


if __name__ == "__main__":
    raise SystemExit(main())
