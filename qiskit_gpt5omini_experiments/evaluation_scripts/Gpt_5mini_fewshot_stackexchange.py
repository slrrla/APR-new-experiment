import ast
import json
import os
import re

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

QISKIT_DIR = os.path.join("Bugs4Q-Framework-main", "qiskit")
RESULTS_DIR = "results"
FAILED_DIR = "failed_ai_fixes"
os.makedirs(RESULTS_DIR, exist_ok=True)
os.makedirs(FAILED_DIR, exist_ok=True)

MODEL = "gpt-5-mini"
CASES_TO_RUN = os.getenv("CASES_TO_RUN")


def generate_fix(buggy_code: str) -> str:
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
    return content


def _is_python_code_line(line: str) -> bool:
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


def _trim_to_valid_python(code_lines):
    cleaned = [line.rstrip() for line in code_lines]
    while cleaned and not cleaned[-1].strip():
        cleaned.pop()

    for start in range(len(cleaned)):
        candidate_lines = cleaned[start:]
        while candidate_lines and not candidate_lines[-1].strip():
            candidate_lines.pop()
        while candidate_lines:
            code = "\n".join(candidate_lines).rstrip() + "\n"
            try:
                ast.parse(code)
                return code
            except SyntaxError:
                candidate_lines = candidate_lines[:-1]
    raise ValueError("Extracted code is not valid Python")


def _extract_valid_python_from_lines(lines):
    normalized = [line[2:] if line.startswith("- ") else line for line in lines]
    for idx, line in enumerate(normalized):
        candidate = line.lstrip("- ")
        if _is_python_code_line(candidate) and candidate.strip():
            try:
                return _trim_to_valid_python(normalized[idx:])
            except ValueError:
                continue
    raise ValueError("Extracted code is not valid Python")
def extract_corrected_code(ai_fix: str) -> str:
    code_blocks = re.findall(r"```(?:python|py)?\s*(.*?)```", ai_fix, flags=re.IGNORECASE | re.DOTALL)
    for block in sorted((block.strip() for block in code_blocks), key=len, reverse=True):
        try:
            return _extract_valid_python_from_lines(block.splitlines())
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
        if _is_python_code_line(candidate) and candidate.strip():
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

    return _extract_valid_python_from_lines(code_lines)

def extract_version_notes(ai_fix: str) -> str:
    lines = ai_fix.splitlines()
    for idx, line in enumerate(lines):
        if "version-specific" in line.lower():
            return "\n".join(lines[idx:]).strip()
    return ""


def parse_comparison(comparison: str):
    sim_pct, correctness, reasoning = "", "", ""
    current = None
    reasoning_lines = []
    for raw_line in comparison.splitlines():
        line = raw_line.strip()
        if line.startswith("Similarity Percentage:"):
            sim_pct = line.replace("Similarity Percentage:", "", 1).strip()
            current = None
        elif line.startswith("Correctness:"):
            correctness = line.replace("Correctness:", "", 1).strip()
            current = None
        elif line.startswith("Reasoning:"):
            first = line.replace("Reasoning:", "", 1).strip()
            reasoning_lines = [first] if first else []
            current = "reasoning"
        elif current == "reasoning":
            reasoning_lines.append(raw_line.rstrip())
    reasoning = "\n".join(reasoning_lines).strip()
    return sim_pct, correctness, reasoning

def compare_fixes(buggy_code: str, human_fix: str, ai_fix: str) -> str:
    system_prompt = """You are a quantum programming expert. Compare a human/reference fixed solution with an AI-generated fixed solution. Focus mainly on functional correctness, not exact wording."""

    user_prompt = f"""The `so_question` column is the buggy question/code.
The `so_solution` column is the human/reference fixed solution.
The `ai_solution` column is the AI-generated fixed solution.

Compare the human/reference solution and the AI solution.
Give a similarity percentage from 0% to 100%.

BUGGY QUESTION/CODE:
{buggy_code}

HUMAN/REFERENCE FIX:
{human_fix}

AI FIX:
{ai_fix}

Return in this format:
Similarity Percentage: <number>%
Correctness: <Correct / Partially Correct / Incorrect>
Reasoning: <short explanation>"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        max_completion_tokens=3000,
    )
    return response.choices[0].message.content or ""


total, success, failed = 0, 0, []
all_results = []

print(f"Pipeline started (model: {MODEL})\n")

case_numbers = [int(case.strip()) for case in CASES_TO_RUN.split(",") if case.strip()] if CASES_TO_RUN else list(range(1, 43))

for case_num in case_numbers:
    buggy_path = os.path.join(QISKIT_DIR, str(case_num), f"buggy_{case_num}.py")
    fixed_path = os.path.join(QISKIT_DIR, str(case_num), f"fixed_{case_num}.py")
    out_fix = os.path.join(QISKIT_DIR, str(case_num), f"llm_fixed_{case_num}.py")
    out_result = os.path.join(RESULTS_DIR, f"result_{case_num}.json")

    if not os.path.exists(buggy_path) or not os.path.exists(fixed_path):
        print(f"  [SKIP] Case {case_num} - missing files")
        failed.append(case_num)
        continue

    if os.path.exists(out_result):
        print(f"  [SKIP] Case {case_num} - already processed")
        with open(out_result, "r", encoding="utf-8") as f:
            existing_result = json.load(f)
        existing_ai_fix = existing_result.get("ai_fix", "")
        if existing_ai_fix:
            with open(out_fix, "w", encoding="utf-8") as f:
                f.write(extract_corrected_code(existing_ai_fix))
        success += 1
        total += 1
        continue

    with open(buggy_path, "r", encoding="utf-8") as f:
        buggy_code = f.read()
    with open(fixed_path, "r", encoding="utf-8") as f:
        human_fix = f.read()

    print(f"  [RUN]  Case {case_num}...", end=" ", flush=True)
    try:
        ai_fix = generate_fix(buggy_code)

        try:
            corrected_code = extract_corrected_code(ai_fix)
        except Exception:
            failed_path = os.path.join(FAILED_DIR, f"failed_ai_fix_{case_num}.txt")
            with open(failed_path, "w", encoding="utf-8") as f:
                f.write(ai_fix)
            raise

        with open(out_fix, "w", encoding="utf-8") as f:
            f.write(corrected_code)

        comparison = compare_fixes(buggy_code, human_fix, ai_fix)

        version_notes = extract_version_notes(ai_fix)
        sim_pct, correctness, reasoning = parse_comparison(comparison)

        result = {
            "case": case_num,
            "buggy_code": buggy_code,
            "human_fix": human_fix,
            "ai_fix": ai_fix,
            "similarity": sim_pct,
            "correctness": correctness,
            "reasoning": reasoning,
            "version_notes": version_notes,
            "full_comparison": comparison,
        }

        with open(out_result, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2)

        all_results.append(result)
        print(f"OK ({sim_pct} | {correctness})")
        success += 1

    except Exception as e:
        print(f"Error: {e}")
        failed.append(case_num)

    total += 1

combined_results = []
for result_name in sorted(os.listdir(RESULTS_DIR), key=lambda name: int(re.search(r"\d+", name).group()) if re.search(r"\d+", name) else 0):
    if result_name.startswith("result_") and result_name.endswith(".json"):
        with open(os.path.join(RESULTS_DIR, result_name), "r", encoding="utf-8") as f:
            combined_results.append(json.load(f))

with open("all_results.json", "w", encoding="utf-8") as f:
    json.dump(combined_results, f, indent=2)

print(f"\nPipeline complete: {success}/{total} cases processed")
if failed:
    print(f"Failed or missing: {failed}")













