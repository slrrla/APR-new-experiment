import json
import os
import subprocess
from pathlib import Path

import pandas as pd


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

for case in range(1, 43):
    fix_path = QISKIT_DIR / str(case) / f"llm_fixed_{case}.py"
    result_path = RESULTS_DIR / f"result_{case}.json"

    row = {
        "case": case,
        "llm_fix_file": str(fix_path),
        "result_json_file": str(result_path),
        "fix_exists": fix_path.exists(),
        "result_exists": result_path.exists(),
        "execution_status": "",
        "passed_env": "",
        "execution_stdout": "",
        "execution_stderr": "",
        "all_execution_attempts": "",
        "similarity": "",
        "correctness": "",
        "reasoning": "",
        "version_notes": "",
        "ai_fix": "",
        "human_fix": "",
        "buggy_code": "",
    }

    if result_path.exists():
        with open(result_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        row["similarity"] = data.get("similarity", "")
        row["correctness"] = data.get("correctness", "")
        row["reasoning"] = data.get("reasoning", "")
        row["version_notes"] = data.get("version_notes", "")
        row["ai_fix"] = data.get("ai_fix", "")
        row["human_fix"] = data.get("human_fix", "")
        row["buggy_code"] = data.get("buggy_code", "")

    if fix_path.exists():
        attempts = []

        for env in PYTHON_ENVS:
            try:
                completed = subprocess.run(
                    [env["python"], str(fix_path)],
                    cwd=str(ROOT),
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
                    row["execution_status"] = "PASS"
                    row["passed_env"] = env["name"]
                    row["execution_stdout"] = completed.stdout
                    row["execution_stderr"] = completed.stderr
                    break

            except subprocess.TimeoutExpired as e:
                attempts.append(
                    {
                        "env": env["name"],
                        "returncode": "TIMEOUT",
                        "stdout": e.stdout or "",
                        "stderr": e.stderr or "",
                    }
                )

        if not row["execution_status"]:
            row["execution_status"] = "FAIL"
            row["passed_env"] = ""

            if attempts:
                last = attempts[-1]
                row["execution_stdout"] = last["stdout"]
                row["execution_stderr"] = last["stderr"]

        row["all_execution_attempts"] = json.dumps(attempts, indent=2)

    else:
        row["execution_status"] = "MISSING_FIX"

    rows.append(row)

df = pd.DataFrame(rows)
df.to_excel(ROOT / "gpt5mini_llm_fix_execution_results.xlsx", index=False)

print("Saved: gpt5mini_llm_fix_execution_results.xlsx")



