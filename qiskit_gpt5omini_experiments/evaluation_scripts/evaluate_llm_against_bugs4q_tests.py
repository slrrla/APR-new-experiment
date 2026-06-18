import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import PatternFill


ROOT = Path(__file__).parent
QISKIT_DIR = ROOT / "Bugs4Q-Framework-main" / "qiskit"
RESULTS_DIR = ROOT / "results"

PYTHON_ENVS = [
    {
        "name": "conda_bugs4q",
        "python": r"C:\Users\Mitali Hukkeri\miniconda3\envs\bugs4q\python.exe",
    },
    {
        "name": "conda_qiskit_extra",
        "python": r"C:\Users\Mitali Hukkeri\miniconda3\envs\qiskit_extra\python.exe",
    },
    {
        "name": "global_python310",
        "python": r"C:\Users\Mitali Hukkeri\AppData\Local\Programs\Python\Python310\python.exe",
    },
]

run_env = os.environ.copy()
run_env["PYTHONIOENCODING"] = "utf-8"

rows = []


def run_test_with_envs(test_file: Path, case_dir: Path):
    attempts = []

    for env in PYTHON_ENVS:
        try:
            completed = subprocess.run(
                [env["python"], str(test_file)],
                cwd=str(case_dir),
                text=True,
                encoding="utf-8",
                errors="replace",
                capture_output=True,
                timeout=60,
                env=run_env,
            )

            attempt = {
                "env": env["name"],
                "returncode": completed.returncode,
                "stdout": completed.stdout,
                "stderr": completed.stderr,
            }
            attempts.append(attempt)

            if completed.returncode == 0:
                return "PASS", env["name"], completed.stdout, completed.stderr, attempts

        except subprocess.TimeoutExpired as e:
            attempts.append(
                {
                    "env": env["name"],
                    "returncode": "TIMEOUT",
                    "stdout": e.stdout or "",
                    "stderr": e.stderr or "",
                }
            )

    last = attempts[-1] if attempts else {}
    return "FAIL", "", last.get("stdout", ""), last.get("stderr", ""), attempts


for case in range(1, 43):
    case_dir = QISKIT_DIR / str(case)
    llm_fix = case_dir / f"llm_fixed_{case}.py"
    buggy_file = case_dir / f"buggy_{case}.py"
    fixed_file = case_dir / f"fixed_{case}.py"
    test_b = case_dir / f"test_b{case}.py"
    test_f = case_dir / f"test_f{case}.py"
    result_json = RESULTS_DIR / f"result_{case}.json"

    row = {
        "case": case,
        "llm_fix_exists": llm_fix.exists(),
        "test_b_exists": test_b.exists(),
        "test_f_exists": test_f.exists(),
        "buggy_test_status": "",
        "buggy_test_expected_for_fix": "FAIL",
        "fixed_test_status": "",
        "fixed_test_expected_for_fix": "PASS",
        "final_label": "",
        "highlight_reason": "",
        "buggy_test_env": "",
        "fixed_test_env": "",
        "buggy_test_stdout": "",
        "buggy_test_stderr": "",
        "fixed_test_stdout": "",
        "fixed_test_stderr": "",
        "buggy_test_attempts": "",
        "fixed_test_attempts": "",
        "similarity": "",
        "correctness": "",
        "reasoning": "",
        "version_notes": "",
    }

    if result_json.exists():
        with open(result_json, "r", encoding="utf-8") as f:
            data = json.load(f)
        row["similarity"] = data.get("similarity", "")
        row["correctness"] = data.get("correctness", "")
        row["reasoning"] = data.get("reasoning", "")
        row["version_notes"] = data.get("version_notes", "")

    if not llm_fix.exists():
        row["final_label"] = "MISSING_LLM_FIX"
        row["highlight_reason"] = "No llm_fixed file exists"
        rows.append(row)
        continue

    with tempfile.TemporaryDirectory() as tmp:
        tmp_case = Path(tmp)

        for src in case_dir.iterdir():
            if src.is_file():
                shutil.copy2(src, tmp_case / src.name)

        # Replace buggy_N.py and fixed_N.py with LLM code so tests import/run LLM version.
        shutil.copy2(llm_fix, tmp_case / f"buggy_{case}.py")
        shutil.copy2(llm_fix, tmp_case / f"fixed_{case}.py")

        if test_b.exists():
            status, env_name, stdout, stderr, attempts = run_test_with_envs(
                tmp_case / f"test_b{case}.py",
                tmp_case,
            )
            row["buggy_test_status"] = status
            row["buggy_test_env"] = env_name
            row["buggy_test_stdout"] = stdout
            row["buggy_test_stderr"] = stderr
            row["buggy_test_attempts"] = json.dumps(attempts, indent=2)
        else:
            row["buggy_test_status"] = "NO_TEST"

        if test_f.exists():
            status, env_name, stdout, stderr, attempts = run_test_with_envs(
                tmp_case / f"test_f{case}.py",
                tmp_case,
            )
            row["fixed_test_status"] = status
            row["fixed_test_env"] = env_name
            row["fixed_test_stdout"] = stdout
            row["fixed_test_stderr"] = stderr
            row["fixed_test_attempts"] = json.dumps(attempts, indent=2)
        else:
            row["fixed_test_status"] = "NO_TEST"

    if row["buggy_test_status"] == "FAIL" and row["fixed_test_status"] == "PASS":
        row["final_label"] = "GOOD_FIX"
    elif row["buggy_test_status"] == "PASS":
        row["final_label"] = "STILL_BUGGY"
        row["highlight_reason"] = "Buggy test passed, so LLM code still reproduces buggy behavior"
    elif row["fixed_test_status"] == "FAIL":
        row["final_label"] = "DOES_NOT_PASS_FIXED_TEST"
        row["highlight_reason"] = "LLM code does not pass fixed-version test"
    else:
        row["final_label"] = "CHECK_MANUALLY"
        row["highlight_reason"] = "Missing/ambiguous test outcome"

    rows.append(row)


output_path = ROOT / "gpt5mini_bugs4q_test_results.xlsx"
df = pd.DataFrame(rows)
df.to_excel(output_path, index=False)

wb = load_workbook(output_path)
ws = wb.active

light_blue = PatternFill(fill_type="solid", fgColor="ADD8E6")

headers = [cell.value for cell in ws[1]]
label_col = headers.index("final_label") + 1

for row_idx in range(2, ws.max_row + 1):
    label = ws.cell(row_idx, label_col).value
    if label != "GOOD_FIX":
        for col_idx in range(1, ws.max_column + 1):
            ws.cell(row_idx, col_idx).fill = light_blue

wb.save(output_path)

print(f"Saved: {output_path}")