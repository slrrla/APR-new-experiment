import csv
import os
import subprocess
from datetime import datetime
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter


ROOT = Path(r"C:\Users\Mitali Hukkeri\Projects\APR_new_experiment")
QISKIT_DIR = ROOT / "Bugs4Q-Framework-main" / "qiskit"
OUT = ROOT / "bugs4q_framework_validation.xlsx"

TIMEOUT = 60

ENVS = [
    ("0.25.0", Path(r"C:\Users\Mitali Hukkeri\miniconda3\envs\qiskit_025\python.exe")),
    ("0.45.0", Path(r"C:\Users\Mitali Hukkeri\miniconda3\envs\qiskit_045\python.exe")),
    ("1.0.0", Path(r"C:\Users\Mitali Hukkeri\miniconda3\envs\qiskit_100\python.exe")),
    ("1.1.1", Path(r"C:\Users\Mitali Hukkeri\miniconda3\envs\qiskit_111\python.exe")),
]

LATEST_ORDER = ["1.1.1", "1.0.0", "0.45.0", "0.25.0"]


def short(text, limit=900):
    text = (text or "").replace("\r\n", "\n").strip()
    return text if len(text) <= limit else text[:limit] + " ..."


def clean_output(text):
    text = text or ""
    lines = text.replace("\r\n", "\n").split("\n")
    cleaned = []
    skip_next_import = False

    for line in lines:
        stripped = line.strip()

        if not stripped:
            continue

        if "DeprecationWarning" in stripped:
            skip_next_import = True
            continue

        if skip_next_import and stripped.startswith("import "):
            skip_next_import = False
            continue

        if "pkg_resources is deprecated" in stripped:
            continue

        if "site-packages\\qiskit\\version.py" in stripped:
            continue

        cleaned.append(line)

    return "\n".join(cleaned).strip()


def extract_error(stderr, stdout):
    text = clean_output((stderr or "") + "\n" + (stdout or ""))

    if not text:
        return ""

    useful_patterns = [
        "SyntaxError:",
        "IndentationError:",
        "ModuleNotFoundError:",
        "ImportError:",
        "AttributeError:",
        "TypeError:",
        "AssertionError:",
        "NameError:",
        "ValueError:",
        "FileNotFoundError:",
    ]

    for pattern in useful_patterns:
        if pattern in text:
            return short(text[text.find(pattern):])

    return short(text)


def read_bug_type(case):
    info_path = QISKIT_DIR / str(case) / f"info_{case}.csv"

    if not info_path.exists():
        return ""

    with info_path.open("r", encoding="utf-8", errors="replace", newline="") as handle:
        reader = csv.DictReader(handle, delimiter=";")
        for row in reader:
            return (row.get("Bug-Type") or "").strip()

    return ""


def output_oracle_allowed(bug_type):
    normalized = bug_type.lower()

    # This matches the labmate-style behavior without hardcoding case 27.
    # Generic "Output Wrong" cases are not automatically selected because many
    # print simulator noise/circuit drawings/random counts.
    return "qft operation" in normalized


def run_python_file(py, file_path, cwd):
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"

    if not file_path.exists():
        return {
            "exit_code": None,
            "runtime": "MISSING",
            "clean_stdout": "",
            "error": "file not found",
        }

    try:
        result = subprocess.run(
            [str(py), str(file_path)],
            cwd=str(cwd),
            text=True,
            encoding="utf-8",
            errors="replace",
            capture_output=True,
            timeout=TIMEOUT,
            env=env,
        )

        runtime = "PASS" if result.returncode == 0 else "FAIL"

        return {
            "exit_code": result.returncode,
            "runtime": runtime,
            "clean_stdout": clean_output(result.stdout or ""),
            "error": "" if result.returncode == 0 else extract_error(result.stderr, result.stdout),
        }

    except subprocess.TimeoutExpired:
        return {
            "exit_code": "TIMEOUT",
            "runtime": "TIMEOUT",
            "clean_stdout": "",
            "error": "Timeout while running file",
        }


def classify_pair(buggy, fixed, bug_type):
    fixed_passes = fixed["runtime"] == "PASS"
    fixed_status = "Pass" if fixed_passes else "Fail"

    if buggy["runtime"] != "PASS":
        buggy_status = "Fail"
        reason = "Buggy code threw an error."
        return buggy_status, fixed_status, reason

    buggy_output = (buggy["clean_stdout"] or "").strip()
    fixed_output = (fixed["clean_stdout"] or "").strip()

    if (
        fixed_passes
        and output_oracle_allowed(bug_type)
        and buggy_output
        and fixed_output
        and buggy_output != fixed_output
    ):
        buggy_status = "Fail"
        reason = "Buggy output differs from fixed output for metadata-marked operation bug."
        return buggy_status, fixed_status, reason

    buggy_status = "Pass"

    if not fixed_passes:
        reason = "Fixed code failed or could not run."
    elif buggy_output and fixed_output and buggy_output != fixed_output:
        reason = "Output differs, but output comparison is not enabled for this Bug-Type."
    elif buggy_output == fixed_output:
        reason = "Buggy and fixed both passed with same output."
    else:
        reason = "Buggy and fixed both passed with no comparable output."

    return buggy_status, fixed_status, reason


def style_workbook(path):
    wb = load_workbook(path)

    dark_blue = PatternFill("solid", fgColor="FF1F3864")
    green_fill = PatternFill("solid", fgColor="FFC6EFCE")
    red_fill = PatternFill("solid", fgColor="FFFFC7CE")
    pale_blue = PatternFill("solid", fgColor="FFEEF3FB")
    white_fill = PatternFill("solid", fgColor="FFFFFFFF")

    white_font = Font(color="FFFFFFFF", bold=True)
    normal_font = Font(color="FF000000")

    thin = Side(style="thin", color="FFD9E2F3")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    for ws in wb.worksheets:
        ws.freeze_panes = "A3"
        max_col = ws.max_column

        ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=max_col)
        ws["A1"].fill = dark_blue
        ws["A1"].font = white_font
        ws["A1"].alignment = Alignment(horizontal="left", vertical="center")

        for cell in ws[2]:
            cell.fill = dark_blue
            cell.font = white_font
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

        for row in ws.iter_rows():
            for cell in row:
                cell.border = border
                cell.alignment = Alignment(wrap_text=True, vertical="top")
                if cell.row > 2:
                    cell.font = normal_font

        ws.row_dimensions[1].height = 24
        ws.row_dimensions[2].height = 42

        for col in range(1, max_col + 1):
            letter = get_column_letter(col)
            width = max(len(str(cell.value or "")) for cell in ws[letter][:150])
            ws.column_dimensions[letter].width = min(max(width + 2, 11), 45)

    ws = wb["All Versions"]
    headers = [cell.value for cell in ws[2]]
    check_col = headers.index("Framework Check") + 1

    for row_idx in range(3, ws.max_row + 1):
        check = ws.cell(row_idx, check_col).value
        fill = green_fill if check == "GREEN: Buggy Fail and Fixed Pass" else red_fill

        for col_idx in range(1, ws.max_column + 1):
            ws.cell(row_idx, col_idx).fill = fill

    ws = wb["Latest Correct"]
    headers = [cell.value for cell in ws[2]]
    latest_col = headers.index("Latest Correct Version") + 1

    for row_idx in range(3, ws.max_row + 1):
        latest = ws.cell(row_idx, latest_col).value
        fill = green_fill if latest and latest != "NO_VALID_VERSION" else red_fill

        for col_idx in range(1, ws.max_column + 1):
            ws.cell(row_idx, col_idx).fill = fill

    ws = wb["Summary"]
    for row_idx in range(3, ws.max_row + 1):
        fill = white_fill if row_idx % 2 == 1 else pale_blue
        for col_idx in range(1, ws.max_column + 1):
            ws.cell(row_idx, col_idx).fill = fill

    wb.save(path)


def main():
    print("Validating Bugs4Q framework with labmate-style metadata logic.")
    print("Throw/error bugs use runtime failure.")
    print("QFT operation bugs allow output comparison.")
    print("Generic Output Wrong cases are not automatically selected by stdout difference.")

    all_rows = []

    for case in range(1, 43):
        print(f"Case {case}/42")

        case_dir = QISKIT_DIR / str(case)
        buggy_file = case_dir / f"buggy_{case}.py"
        fixed_file = case_dir / f"fixed_{case}.py"
        bug_type = read_bug_type(case)
        oracle = "runtime + output comparison" if output_oracle_allowed(bug_type) else "runtime only"

        for version, py in ENVS:
            buggy = run_python_file(py, buggy_file, case_dir)
            fixed = run_python_file(py, fixed_file, case_dir)

            buggy_status, fixed_status, reason = classify_pair(buggy, fixed, bug_type)
            is_green = buggy_status == "Fail" and fixed_status == "Pass"

            all_rows.append(
                {
                    "Case #": case,
                    "Version": version,
                    "Bug-Type": bug_type,
                    "Oracle Used": oracle,
                    "Buggy Status": buggy_status,
                    "Fixed Status": fixed_status,
                    "Buggy Runtime": buggy["runtime"],
                    "Fixed Runtime": fixed["runtime"],
                    "Buggy Exit Code": buggy["exit_code"],
                    "Fixed Exit Code": fixed["exit_code"],
                    "Framework Check": (
                        "GREEN: Buggy Fail and Fixed Pass"
                        if is_green
                        else "RED: not Buggy Fail and Fixed Pass"
                    ),
                    "Reason": reason,
                    "Buggy Output": short(buggy["clean_stdout"]),
                    "Fixed Output": short(fixed["clean_stdout"]),
                    "Buggy Error": buggy["error"],
                    "Fixed Error": fixed["error"],
                }
            )

    latest_rows = []

    for case in range(1, 43):
        case_rows = [row for row in all_rows if row["Case #"] == case]
        green_versions = [
            row["Version"]
            for row in case_rows
            if row["Framework Check"] == "GREEN: Buggy Fail and Fixed Pass"
        ]

        latest_version = "NO_VALID_VERSION"
        selected_row = None

        for version in LATEST_ORDER:
            if version in green_versions:
                latest_version = version
                selected_row = next(row for row in case_rows if row["Version"] == version)
                break

        if selected_row is None:
            selected_row = case_rows[-1]

        latest_rows.append(
            {
                "Case #": case,
                "Latest Correct Version": latest_version,
                "All Correct Versions": ", ".join(green_versions) if green_versions else "",
                "Bug-Type": selected_row["Bug-Type"],
                "Oracle Used": selected_row["Oracle Used"],
                "Buggy Status": selected_row["Buggy Status"],
                "Fixed Status": selected_row["Fixed Status"],
                "Buggy Runtime": selected_row["Buggy Runtime"],
                "Fixed Runtime": selected_row["Fixed Runtime"],
                "Framework Check": selected_row["Framework Check"],
                "Reason": selected_row["Reason"],
                "Buggy Output": selected_row["Buggy Output"],
                "Fixed Output": selected_row["Fixed Output"],
                "Buggy Error": selected_row["Buggy Error"],
                "Fixed Error": selected_row["Fixed Error"],
            }
        )

    green_rows = [row for row in all_rows if row["Framework Check"] == "GREEN: Buggy Fail and Fixed Pass"]
    red_rows = [row for row in all_rows if row["Framework Check"] != "GREEN: Buggy Fail and Fixed Pass"]
    valid_cases = [row for row in latest_rows if row["Latest Correct Version"] != "NO_VALID_VERSION"]
    invalid_cases = [row for row in latest_rows if row["Latest Correct Version"] == "NO_VALID_VERSION"]

    output_rows = [
        row for row in all_rows
        if row["Reason"] == "Buggy output differs from fixed output for metadata-marked operation bug."
    ]
    runtime_green_rows = [
        row for row in green_rows
        if row["Reason"] == "Buggy code threw an error."
    ]

    summary_rows = [
        {
            "Metric": "Total cases",
            "Count": 42,
            "Out of": 42,
            "Notes": "Bugs4Q Qiskit cases only",
        },
        {
            "Metric": "Total case-version checks",
            "Count": len(all_rows),
            "Out of": 168,
            "Notes": "42 cases x 4 Qiskit versions",
        },
        {
            "Metric": "Green case-version rows",
            "Count": len(green_rows),
            "Out of": len(all_rows),
            "Notes": "Buggy fails by runtime error or allowed output mismatch; fixed passes",
        },
        {
            "Metric": "Red case-version rows",
            "Count": len(red_rows),
            "Out of": len(all_rows),
            "Notes": "Anything other than Buggy Fail and Fixed Pass",
        },
        {
            "Metric": "Green by runtime error",
            "Count": len(runtime_green_rows),
            "Out of": len(all_rows),
            "Notes": "Buggy crashed and fixed passed",
        },
        {
            "Metric": "Green by allowed output mismatch",
            "Count": len(output_rows),
            "Out of": len(all_rows),
            "Notes": "Output comparison enabled by Bug-Type metadata",
        },
        {
            "Metric": "Cases with at least one correct version",
            "Count": len(valid_cases),
            "Out of": 42,
            "Notes": str([row["Case #"] for row in valid_cases]),
        },
        {
            "Metric": "Cases with no correct version",
            "Count": len(invalid_cases),
            "Out of": 42,
            "Notes": str([row["Case #"] for row in invalid_cases]),
        },
        {
            "Metric": "Latest-version rule",
            "Count": "",
            "Out of": "",
            "Notes": "If multiple versions are green, keep latest: 1.1.1 > 1.0.0 > 0.45.0 > 0.25.0",
        },
    ]

    with pd.ExcelWriter(OUT, engine="openpyxl") as writer:
        pd.DataFrame(all_rows).to_excel(writer, sheet_name="All Versions", index=False, startrow=1)
        pd.DataFrame(latest_rows).to_excel(writer, sheet_name="Latest Correct", index=False, startrow=1)
        pd.DataFrame(summary_rows).to_excel(writer, sheet_name="Summary", index=False, startrow=1)

    wb = load_workbook(OUT)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    wb["All Versions"]["A1"] = (
        f"Bugs4Q Framework Validation  |  {timestamp}  |  "
        "GREEN = Buggy Fail and Fixed Pass"
    )
    wb["Latest Correct"]["A1"] = "Latest Correct Version Per Case  |  Uses latest green version only"
    wb["Summary"]["A1"] = "Bugs4Q Framework Validation Summary"

    wb.save(OUT)
    style_workbook(OUT)

    print(f"Saved: {OUT}")


if __name__ == "__main__":
    main()