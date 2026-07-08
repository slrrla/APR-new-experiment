import ast
import csv
import json
import os
import re
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

ROOT = Path(__file__).resolve().parent
CASES_DIR = ROOT / "cases"

MODEL_IDS = {
    "gpt54": "gpt-5.4",
    "gpt54mini": "gpt-5.4-mini",
    "gpt4omini": "gpt-4o-mini",
    "gpt5mini": "gpt-5-mini",
}

MODEL_KEY = os.getenv("MODEL_KEY", "gpt54")
if MODEL_KEY not in MODEL_IDS:
    valid_keys = ", ".join(MODEL_IDS)
    raise ValueError(f"Unknown MODEL_KEY {MODEL_KEY!r}. Choose one of: {valid_keys}")

MODEL = MODEL_IDS[MODEL_KEY]
RUN_LABEL = os.getenv("RUN_LABEL", f"{MODEL_KEY}_attempt1")

RESULTS_DIR = ROOT / f"results_{RUN_LABEL}"
FAILED_DIR = ROOT / f"failed_ai_fixes_{RUN_LABEL}"
RESULTS_DIR.mkdir(exist_ok=True)
FAILED_DIR.mkdir(exist_ok=True)


def generate_fix(buggy_code: str) -> str:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY is not set. Copy .env.example to .env and add your key."
        )
    client = OpenAI(api_key=api_key)
    system_prompt = """You are a quantum programming expert, not just a Qiskit expert. You understand quantum circuits, quantum algorithms, simulators, backends, measurement, transpilation, API changes, and debugging across quantum programming frameworks. You will be given a buggy quantum programming question/code. Your task is to identify the problem, explain your reasoning, and provide a corrected solution. Your response format: 1. Root cause of the bug 2. Reasoning: explain why the bug happens 3. Corrected solution: provide corrected code or corrected explanation 4. Version-specific notes if relevant Keep the answer clear, technical, and concise."""

    user_prompt = f"""The following is a buggy quantum programming question/code.
BUGGY QUESTION/CODE:
{buggy_code}

Please provide:
1. The root cause of the bug
2. Your reasoning for why this bug happens
3. The fixed/corrected solution
4. Any version-specific notes if relevant

Important: Do not use examples. Do not compare with the human/reference solution here. Only generate your own AI fix based on the buggy question/code."""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        max_completion_tokens=8000,
    )

    content = response.choices[0].message.content or ""

    if not content.strip():
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            max_completion_tokens=12000,
        )
        content = response.choices[0].message.content or ""

    return content, response.usage


def is_python_code_line(line: str) -> bool:
    stripped = line.strip()
    if not stripped:
        return True
    if stripped.startswith(("from ", "import ", "#", "@")):
        return True
    if re.match(r"^(def|class|for|if|elif|else:|try:|except|finally:|with|while|return|raise|print\(|assert\b|pass\b|break\b|continue\b)\b", stripped):
        return True
    if re.match(r"^[A-Za-z_]\w*\s*=", stripped):
        return True
    if re.match(r"^[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*\(", stripped):
        return True
    return line.startswith((" ", "\t"))


def trim_to_valid_python(code_lines):
    cleaned = [line.rstrip() for line in code_lines]
    while cleaned and not cleaned[-1].strip():
        cleaned.pop()

    for start in range(len(cleaned)):
        candidate_lines = cleaned[start:]
        while candidate_lines:
            code = "\n".join(candidate_lines).rstrip() + "\n"
            try:
                ast.parse(code)
                return code
            except SyntaxError:
                candidate_lines = candidate_lines[:-1]

    raise ValueError("Extracted code is not valid Python")


def extract_valid_python_from_lines(lines):
    normalized = [line[2:] if line.startswith("- ") else line for line in lines]
    for idx, line in enumerate(normalized):
        candidate = line.lstrip("- ")
        if is_python_code_line(candidate) and candidate.strip():
            try:
                return trim_to_valid_python(normalized[idx:])
            except ValueError:
                continue
    raise ValueError("Extracted code is not valid Python")


def extract_corrected_code(ai_fix: str) -> str:
    code_blocks = re.findall(
        r"```(?:python|py)?\s*(.*?)```",
        ai_fix,
        flags=re.IGNORECASE | re.DOTALL,
    )

    for block in sorted((block.strip() for block in code_blocks), key=len, reverse=True):
        try:
            return extract_valid_python_from_lines(block.splitlines())
        except ValueError:
            pass

    lines = ai_fix.splitlines()
    start = 0

    for idx, line in enumerate(lines):
        if "corrected solution" in line.lower() or "fixed/corrected solution" in line.lower():
            start = idx + 1
            break

    code_start = None
    for idx in range(start, len(lines)):
        candidate = lines[idx].lstrip("- ")
        if is_python_code_line(candidate) and candidate.strip():
            code_start = idx
            break

    if code_start is None:
        raise ValueError("Could not find Python code in the AI fix")

    code_lines = []
    for line in lines[code_start:]:
        stripped = line.strip()
        if re.match(r"^(\d+[\).]\s*|Version-specific notes|Version-specific|Notes|Alternative\b|Notes about\b)", stripped, flags=re.IGNORECASE):
            break
        code_lines.append(line[2:] if line.startswith("- ") else line)

    return extract_valid_python_from_lines(code_lines)


def usage_dict(usage):
    if usage is None:
        return {"prompt_tokens": "", "completion_tokens": "", "total_tokens": ""}

    return {
        "prompt_tokens": getattr(usage, "prompt_tokens", ""),
        "completion_tokens": getattr(usage, "completion_tokens", ""),
        "total_tokens": getattr(usage, "total_tokens", ""),
    }


def main():
    token_rows = []
    failed = []
    success = 0

    print(f"Pipeline started: model={MODEL}, run={RUN_LABEL}")

    for case_num in range(1, 68):
        case_dir = CASES_DIR / f"case{case_num}"
        buggy_path = case_dir / "buggy.py"
        output_path = case_dir / f"{RUN_LABEL}.py"
        result_path = RESULTS_DIR / f"case{case_num}_{RUN_LABEL}.json"

        if not buggy_path.exists():
            print(f"[SKIP] Case {case_num}: missing buggy.py")
            failed.append(case_num)
            continue

        if output_path.exists() and result_path.exists():
            print(f"[SKIP] Case {case_num}: already exists")
            continue

        buggy_code = buggy_path.read_text(encoding="utf-8", errors="replace")

        print(f"[RUN] Case {case_num}...", end=" ", flush=True)

        try:
            ai_fix, usage = generate_fix(buggy_code)
            corrected_code = extract_corrected_code(ai_fix)

            output_path.write_text(corrected_code, encoding="utf-8")

            result = {
                "case": case_num,
                "model": MODEL,
                "run_label": RUN_LABEL,
                "buggy_code": buggy_code,
                "ai_fix": ai_fix,
                "output_file": str(output_path),
                "usage": usage_dict(usage),
            }

            result_path.write_text(json.dumps(result, indent=2), encoding="utf-8")

            row = {
                "case": case_num,
                "model": MODEL,
                "run_label": RUN_LABEL,
                **usage_dict(usage),
                "output_file": str(output_path),
            }
            token_rows.append(row)

            print(f"OK | tokens={row['total_tokens']}")
            success += 1

        except Exception as e:
            print(f"ERROR: {e}")
            failed.append(case_num)
            failed_path = FAILED_DIR / f"case{case_num}_{RUN_LABEL}_error.txt"
            failed_path.write_text(str(e), encoding="utf-8")

    token_csv = RESULTS_DIR / f"token_usage_{RUN_LABEL}.csv"
    with token_csv.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "case",
                "model",
                "run_label",
                "prompt_tokens",
                "completion_tokens",
                "total_tokens",
                "output_file",
            ],
        )
        writer.writeheader()
        writer.writerows(token_rows)

    print(f"\nDone: {success}/67 generated")
    print(f"Token usage saved to: {token_csv}")

    if failed:
        print(f"Failed/skipped cases: {failed}")


if __name__ == "__main__":
    main()
