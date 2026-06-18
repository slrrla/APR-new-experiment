import json
import os
import shutil
import subprocess
import tempfile
from datetime import datetime
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter


ROOT = Path(r"C:\Users\Mitali Hukkeri\Projects\APR_new_experiment")
QISKIT_DIR = ROOT / "Bugs4Q-Framework-main" / "qiskit"
RESULTS_DIR = ROOT / "results"
OUT = ROOT / "qiskit_evaluation_final.xlsx"

TIMEOUT = 60

ENVS = [
    ("0.25.0", Path(r"C:\Users\Mitali Hukkeri\miniconda3\envs\qiskit_025\python.exe")),
    ("0.45.0", Path(r"C:\Users\Mitali Hukkeri\miniconda3\envs\qiskit_045\python.exe")),
    ("1.0.0", Path(r"C:\Users\Mitali Hukkeri\miniconda3\envs\qiskit_100\python.exe")),
    ("1.1.1", Path(r"C:\Users\Mitali Hukkeri\miniconda3\envs\qiskit_111\python.exe")),
]


def short(x, n=700):
    x = (x or "").replace("\r\n", "\n").strip()
    return x if len(x) <= n else x[:n] + " ..."


def clean_test_output(raw_text):
    text = raw_text or ""
    lines = text.replace("\r\n", "\n").split("\n")
    cleaned = []
    skip_next_import_line = False

    for line in lines:
        stripped = line.strip()

        if not stripped:
            continue

        if "DeprecationWarning" in stripped:
            skip_next_import_line = True
            continue

        if skip_next_import_line and stripped.startswith("import "):
            skip_next_import_line = False
            continue

        if "pkg_resources is deprecated" in stripped:
            continue

        if "site-packages\\qiskit\\version.py" in stripped:
            continue

        if stripped == ".":
            continue

        if stripped.startswith("Ran ") and " test" in stripped:
            continue

        if stripped == "OK":
            continue

        if stripped.startswith("------"):
            continue

        if stripped.startswith("======"):
            continue

        cleaned.append(line)

    return "\n".join(cleaned).strip()


def read_json(case):
    path = RESULTS_DIR / f"result_{case}.json"
    if not path.exists():
        return {}

    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def test_style(case_dir, case):
    test_b = case_dir / f"test_b{case}.py"
    test_f = case_dir / f"test_f{case}.py"

    if not test_b.exists() and not test_f.exists():
        return "— No Test"

    text = ""
    for path in [test_b, test_f]:
        if path.exists():
            text += path.read_text(encoding="utf-8", errors="replace")

    if "self.fail" in text or "assertRaises" in text or "except TypeError" in text:
        return "⚡ Exception"

    if (
        "assertEqual" in text
        or "assertTrue" in text
        or "assertFalse" in text
        or "assertAlmostEqual" in text
    ):
        return "📋 Assertion"

    return "Manual / Mixed"


def run_file(py, test_file, cwd):
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"

    try:
        result = subprocess.run(
            [str(py), str(test_file)],
            cwd=str(cwd),
            text=True,
            encoding="utf-8",
            errors="replace",
            capture_output=True,
            timeout=TIMEOUT,
            env=env,
        )

        return {
            "raw": "PASS" if result.returncode == 0 else "FAIL",
            "stdout": result.stdout or "",
            "stderr": result.stderr or "",
        }

    except subprocess.TimeoutExpired as exc:
        return {
            "raw": "TIMEOUT",
            "stdout": exc.stdout or "",
            "stderr": exc.stderr or "",
        }


def run_test(case, py, test_name, use_llm=False):
    case_dir = QISKIT_DIR / str(case)
    test_file = case_dir / test_name

    if not test_file.exists():
        return {
            "raw": "NO_TEST",
            "stdout": "",
            "stderr": "test file not found",
        }

    with tempfile.TemporaryDirectory() as temp_name:
        temp_case = Path(temp_name)

        for src in case_dir.iterdir():
            if src.is_file():
                shutil.copy2(src, temp_case / src.name)

        if use_llm:
            llm_fix = temp_case / f"llm_fixed_{case}.py"
            if not llm_fix.exists():
                return {
                    "raw": "NO_LLM",
                    "stdout": "",
                    "stderr": "Missing llm_fixed file",
                }

            shutil.copy2(llm_fix, temp_case / f"fixed_{case}.py")

        return run_file(py, temp_case / test_name, temp_case)


def fix_works(raw, style):
    if raw in {"NO_TEST", "NO_LLM", "TIMEOUT"}:
        return None

    if style == "⚡ Exception":
        return raw == "FAIL"

    return raw == "PASS"


def extract_error(result, style, role):
    raw = result.get("raw", "")
    text = clean_test_output(
        (result.get("stderr") or "") + "\n" + (result.get("stdout") or "")
    )

    if raw == "NO_TEST":
        return "test file not found"

    if raw == "NO_LLM":
        return "Missing llm_fixed file"

    if raw == "TIMEOUT":
        return "Timeout while running test"

    if raw == "PASS":
        if role in {"human", "llm"} and style == "⚡ Exception":
            return "Exception test: PASS means bug NOT fixed; expected failure did not occur."
        return None

    if not text:
        return None

    useful_patterns = [
        "SyntaxError:",
        "IndentationError:",
        "ModuleNotFoundError:",
        "ImportError:",
        "AttributeError:",
        "TypeError:",
        "AssertionError:",
        "self.fail(",
    ]

    for pattern in useful_patterns:
        if pattern in text:
            idx = text.find(pattern)
            return short(text[idx:], 500)

    return short(text, 500)


def failure_explanation(result, style):
    raw = result.get("raw", "")

    if style == "⚡ Exception" and raw == "PASS":
        return "Exception test: PASS = bug NOT fixed; the code still triggered the expected buggy behavior."

    if style in {"📋 Assertion", "Manual / Mixed"} and raw == "FAIL":
        return "Assertion-style test: FAIL = wrong output or test failure."

    if raw == "TIMEOUT":
        return "Test timed out."

    if raw in {"NO_TEST", "NO_LLM"}:
        return "Test could not run."

    return extract_error(result, style, "llm")


def errcat(text):
    text = clean_test_output(text or "")

    if "SyntaxError" in text or "IndentationError" in text:
        return "Syntax Error in LLM code"

    if "ModuleNotFoundError" in text or "ImportError" in text:
        return "Import / Missing Module"

    if "AttributeError" in text:
        return "API Removed / Attribute Error"

    if "AssertionError" in text:
        return "Wrong Output (assertion failed)"

    if "TypeError" in text:
        return "TypeError"

    if "Timeout" in text or "TIMEOUT" in text:
        return "Timeout"

    if not text:
        return None

    return "Other Error"


def bug_meaning(raw):
    if raw == "PASS":
        return "✅ Bug Confirmed"
    if raw == "FAIL":
        return "❌ Bug Not Triggered"
    if raw in {"NO_TEST", "NO_LLM"}:
        return "— No Test"
    return "⚠ Error"


def fix_meaning(raw, style):
    ok = fix_works(raw, style)

    if ok is True:
        return "✅ Fix Works"
    if ok is False:
        return "❌ Fix Failed"
    if raw in {"NO_TEST", "NO_LLM"}:
        return "— No Test"
    return "⚠ Error"


def icon_bug(raw):
    if raw == "PASS":
        return "✅"
    if raw == "FAIL":
        return "❌"
    if raw in {"NO_TEST", "NO_LLM"}:
        return "—"
    return "⚠"


def icon_fix(raw, style):
    ok = fix_works(raw, style)

    if ok is True:
        return "✅"
    if ok is False:
        return "❌"
    if raw in {"NO_TEST", "NO_LLM"}:
        return "—"
    return "⚠"


def style_book(path):
    wb = load_workbook(path)

    dark_blue = PatternFill("solid", fgColor="FF1F3864")
    header_blue = PatternFill("solid", fgColor="FF2E75B6")
    subtitle_gray = PatternFill("solid", fgColor="FFF2F2F2")
    pale_blue = PatternFill("solid", fgColor="FFEEF3FB")
    white_fill = PatternFill("solid", fgColor="FFFFFFFF")

    white_font = Font(color="FFFFFFFF", bold=True)
    bold_font = Font(bold=True)
    normal_font = Font(color="FF000000")

    thin = Side(style="thin", color="FFD9E2F3")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    for ws in wb.worksheets:
        header_row = 3 if ws.title == "Results" else 2
        ws.freeze_panes = "A4" if ws.title == "Results" else "A3"

        max_col = ws.max_column

        ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=max_col)
        ws["A1"].fill = dark_blue
        ws["A1"].font = white_font
        ws["A1"].alignment = Alignment(horizontal="left", vertical="center")

        if ws.title == "Results":
            ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=max_col)
            ws["A2"].fill = subtitle_gray
            ws["A2"].font = bold_font
            ws["A2"].alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

        for cell in ws[header_row]:
            cell.fill = dark_blue if ws.title in {"Results", "Summary"} else header_blue
            cell.font = white_font
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

        for row in ws.iter_rows():
            for cell in row:
                cell.border = border
                cell.alignment = Alignment(wrap_text=True, vertical="top")
                if cell.row > header_row:
                    cell.font = normal_font

        ws.row_dimensions[1].height = 24
        if ws.title == "Results":
            ws.row_dimensions[2].height = 36
            ws.row_dimensions[3].height = 48
        else:
            ws.row_dimensions[2].height = 42

        for col in range(1, max_col + 1):
            letter = get_column_letter(col)
            max_len = 0
            for cell in ws[letter][:120]:
                max_len = max(max_len, len(str(cell.value or "")))
            ws.column_dimensions[letter].width = min(max(max_len + 2, 11), 42)

    ws = wb["Results"]
    headers = [cell.value for cell in ws[3]]
    style_col = headers.index("Test\nStyle") + 1
    failure_col = headers.index("LLM Failure\nExplanation") + 1

    for row_idx in range(4, ws.max_row + 1):
        test_style_value = ws.cell(row_idx, style_col).value
        failure = ws.cell(row_idx, failure_col).value

        fill = pale_blue if test_style_value == "— No Test" or failure else white_fill

        for col_idx in range(1, ws.max_column + 1):
            ws.cell(row_idx, col_idx).fill = fill

    ws = wb["Version Detail"]
    headers = [cell.value for cell in ws[2]]
    style_col = headers.index("Test Style") + 1
    llm_meaning_col = headers.index("LLM Fix Meaning") + 1

    for row_idx in range(3, ws.max_row + 1):
        test_style_value = ws.cell(row_idx, style_col).value
        llm_meaning = str(ws.cell(row_idx, llm_meaning_col).value or "")

        fill = (
            pale_blue
            if test_style_value == "— No Test" or "❌" in llm_meaning or "⚠" in llm_meaning
            else white_fill
        )

        for col_idx in range(1, ws.max_column + 1):
            ws.cell(row_idx, col_idx).fill = fill

    ws = wb["LLM Failures"]
    for row_idx in range(3, ws.max_row + 1):
        fill = white_fill if row_idx % 2 == 1 else pale_blue
        for col_idx in range(1, ws.max_column + 1):
            ws.cell(row_idx, col_idx).fill = fill

    ws = wb["Summary"]
    for row_idx in range(3, ws.max_row + 1):
        if all(ws.cell(row_idx, col_idx).value is None for col_idx in range(1, ws.max_column + 1)):
            continue

        fill = white_fill if row_idx % 2 == 1 else pale_blue
        for col_idx in range(1, ws.max_column + 1):
            ws.cell(row_idx, col_idx).fill = fill

    wb.save(path)


def main():
    print("Running cleaned labmate-style Bugs4Q test evaluation...")

    results_rows = []
    detail_rows = []
    llm_failure_rows = []

    cases_with_tests = []
    cases_without_tests = []
    exception_cases = []
    assertion_cases = []
    manual_cases = []

    for case in range(1, 43):
        print(f"Case {case}/42")

        case_dir = QISKIT_DIR / str(case)
        style = test_style(case_dir, case)
        meta = read_json(case)

        if style == "— No Test":
            cases_without_tests.append(case)
        else:
            cases_with_tests.append(case)
            if style == "⚡ Exception":
                exception_cases.append(case)
            elif style == "📋 Assertion":
                assertion_cases.append(case)
            else:
                manual_cases.append(case)

        bug = {}
        human = {}
        llm = {}

        for version, py in ENVS:
            bug[version] = run_test(case, py, f"test_b{case}.py")
            human[version] = run_test(case, py, f"test_f{case}.py")
            llm[version] = run_test(case, py, f"test_f{case}.py", use_llm=True)

        llm_ok_versions = [
            version for version in llm if fix_works(llm[version]["raw"], style)
        ]
        human_ok_versions = [
            version for version in human if fix_works(human[version]["raw"], style)
        ]

        if style == "— No Test":
            failure_reason = None
        elif not llm_ok_versions:
            failure_reason = "LLM fix did not work on any tested version."
        elif len(llm_ok_versions) < len(ENVS):
            failed_versions = [version for version, _ in ENVS if version not in llm_ok_versions]
            failure_reason = (
                "LLM fix worked on "
                + ", ".join(llm_ok_versions)
                + " but failed on "
                + ", ".join(failed_versions)
                + ". Version-compatibility issue."
            )
        else:
            failure_reason = None

        bug_error = next(
            (
                extract_error(bug[version], style, "bug")
                for version in bug
                if bug[version]["raw"] != "PASS"
            ),
            None,
        )

        human_error = next(
            (
                extract_error(human[version], style, "human")
                for version in human
                if not fix_works(human[version]["raw"], style)
            ),
            None,
        )

        llm_error = next(
            (
                extract_error(llm[version], style, "llm")
                for version in llm
                if not fix_works(llm[version]["raw"], style)
            ),
            None,
        )

        row = {
            "Case #": case,
            "Test\nStyle": style,
            "Bug\nConfirmed?": (
                "— No Test"
                if style == "— No Test"
                else "✅ Yes"
                if any(bug[version]["raw"] == "PASS" for version in bug)
                else "❌ No"
            ),
            "Bug Test Error": bug_error,
            "Human Fix\nWorks?": (
                "— No Test"
                if style == "— No Test"
                else "✅ Yes"
                if human_ok_versions
                else "❌ No"
            ),
            "Human Fix Error": human_error,
            "LLM Fix\nWorks?": (
                "— No Test"
                if style == "— No Test"
                else "✅ Yes"
                if llm_ok_versions
                else "❌ No"
            ),
            "LLM Fix Error": llm_error,
        }

        for version, _ in ENVS:
            row[f"Bug\n{version}"] = icon_bug(bug[version]["raw"])
            row[f"Human\n{version}"] = icon_fix(human[version]["raw"], style)
            row[f"LLM\n{version}"] = icon_fix(llm[version]["raw"], style)

        if style == "— No Test":
            versions_llm_worked_on = "— No Test"
        elif llm_ok_versions:
            versions_llm_worked_on = "✅ " + ", ".join(llm_ok_versions)
        else:
            versions_llm_worked_on = "❌ Failed all: " + ", ".join(version for version, _ in ENVS)

        if len(human_ok_versions) > len(llm_ok_versions):
            better = "🏆 Human Better"
        elif len(llm_ok_versions) > len(human_ok_versions):
            better = "🤖 LLM Better"
        elif llm_ok_versions:
            better = "🤖 LLM Competitive"
        else:
            better = "⚠ Manual Review"

        if failure_reason and style == "⚡ Exception":
            failure_reason = (
                failure_reason
                + " | Exception-based test: PASS means bug NOT fixed; FAIL means fix works."
            )

        results_rows.append(
            {
                **row,
                "Versions LLM\nWorked On": versions_llm_worked_on,
                "Similarity\nScore": meta.get("similarity", ""),
                "Correctness\n(GPT)": meta.get("correctness", ""),
                "Who is\nBetter?": better,
                "Why / Reasoning": short(meta.get("reasoning", ""), 900),
                "LLM Failure\nExplanation": failure_reason,
            }
        )

        for version, _ in ENVS:
            llm_reason = None
            if not fix_works(llm[version]["raw"], style):
                llm_reason = failure_explanation(llm[version], style)

            detail_rows.append(
                {
                    "Case #": case,
                    "Version": version,
                    "Test Style": style,
                    "Bug Test": bug[version]["raw"],
                    "Bug Meaning": bug_meaning(bug[version]["raw"]),
                    "Human Fix Test": human[version]["raw"],
                    "Human Fix Meaning": fix_meaning(human[version]["raw"], style),
                    "LLM Fix Test": llm[version]["raw"],
                    "LLM Fix Meaning": fix_meaning(llm[version]["raw"], style),
                    "LLM Error / Reason": llm_reason,
                }
            )

            if style != "— No Test" and not fix_works(llm[version]["raw"], style):
                llm_detail = failure_explanation(llm[version], style)
                llm_failure_rows.append(
                    {
                        "Case #": case,
                        "Version": version,
                        "Test Style": style,
                        "LLM Raw Result": llm[version]["raw"],
                        "Error Category": errcat(llm_detail or ""),
                        "Error Detail": llm_detail,
                        "Human Fix Worked?": (
                            "✅ Yes"
                            if fix_works(human[version]["raw"], style)
                            else "❌ No"
                        ),
                        "Similarity": meta.get("similarity", ""),
                        "Full Explanation": short(
                            (llm_detail or "")
                            + " | GPT: "
                            + meta.get("reasoning", ""),
                            1000,
                        ),
                    }
                )

    summary_rows = [
        {
            "Metric": "Total cases",
            "Count": 42,
            "Out of": 42,
            "Notes": "Full Bugs4Q dataset",
        },
        {
            "Metric": "Cases with test files",
            "Count": len(cases_with_tests),
            "Out of": 42,
            "Notes": str(cases_with_tests),
        },
        {
            "Metric": "Cases without test files",
            "Count": len(cases_without_tests),
            "Out of": 42,
            "Notes": "No automated testing: " + str(cases_without_tests),
        },
        {
            "Metric": "Exception-based tests",
            "Count": len(exception_cases),
            "Out of": len(cases_with_tests),
            "Notes": "FAIL=fix works (inverted logic)",
        },
        {
            "Metric": "Assertion-based tests",
            "Count": len(assertion_cases),
            "Out of": len(cases_with_tests),
            "Notes": "PASS=fix works (normal logic)",
        },
        {
            "Metric": "Manual / mixed tests",
            "Count": len(manual_cases),
            "Out of": len(cases_with_tests),
            "Notes": str(manual_cases),
        },
        {
            "Metric": "LLM fails all versions",
            "Count": sum(
                "Failed all" in str(row["Versions LLM\nWorked On"])
                for row in results_rows
            ),
            "Out of": 42,
            "Notes": "LLM never fixed the bug on any version",
        },
        {
            "Metric": "LLM works some versions only",
            "Count": sum(
                str(row["Versions LLM\nWorked On"]).startswith("✅")
                and str(row["Versions LLM\nWorked On"]).count(",") < 3
                for row in results_rows
            ),
            "Out of": 42,
            "Notes": "Version-specific fix",
        },
        {
            "Metric": "Versions tested",
            "Count": 4,
            "Out of": 4,
            "Notes": "0.25.0, 0.45.0, 1.0.0, 1.1.1",
        },
    ]

    with pd.ExcelWriter(OUT, engine="openpyxl") as writer:
        pd.DataFrame(results_rows).to_excel(
            writer,
            sheet_name="Results",
            index=False,
            startrow=2,
        )
        pd.DataFrame(detail_rows).to_excel(
            writer,
            sheet_name="Version Detail",
            index=False,
            startrow=1,
        )
        pd.DataFrame(llm_failure_rows).to_excel(
            writer,
            sheet_name="LLM Failures",
            index=False,
            startrow=1,
        )
        pd.DataFrame(summary_rows).to_excel(
            writer,
            sheet_name="Summary",
            index=False,
            startrow=1,
        )

    wb = load_workbook(OUT)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    wb["Results"]["A1"] = f"Qiskit LLM Bug Fix Evaluation  |  {timestamp}"
    wb["Results"]["A2"] = (
        "Convention: ✅ = Works/Confirmed   ❌ = Failed/Not triggered   "
        "⚠ = Error/No env   — = No test   "
        "⚡ Exception test: FAIL=fix works   📋 Assertion test: PASS=fix works"
    )
    wb["Version Detail"]["A1"] = "Per-Version Results — Every Case × Every Version"
    wb["LLM Failures"]["A1"] = "LLM Fix Failure Analysis"
    wb["Summary"]["A1"] = "Evaluation Summary Statistics"

    wb.save(OUT)
    style_book(OUT)

    print(f"Saved: {OUT}")


if __name__ == "__main__":
    main()