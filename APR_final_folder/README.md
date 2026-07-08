# Quantum APR Experiment Artifact

This repository contains a reproducibility artifact for an automated program
repair (APR) experiment on 67 Qiskit cases. It preserves the buggy and reference
implementations, test oracles, ten generated repairs per model, model-response
records, provenance metadata, and aggregate result workbooks.

## What is included

- **67 cases** under `cases/case1` through `cases/case67`.
- **Four model families**: `gpt54`, `gpt54mini`, `gpt4omini`, and `gpt5omini`.
- **Ten candidate repairs per model and case**, stored as `run_1.py` through
  `run_10.py` with a matching `.json` or `.txt` response record.
- **Result workbooks** under `results/`.
- **Provenance and integrity metadata** under `documentation/`.
- `prompt.py`, the generation harness used to request and extract new repairs.

## Repository layout

```text
.
|-- cases/
|   `-- caseN/
|       |-- buggy.py
|       |-- fixed.py
|       |-- test.py
|       `-- llm_fixes/<model>/run_1.py ... run_10.py
|-- documentation/
|   |-- SOURCE_MAPPING.txt
|   |-- case_audit.json
|   `-- case_manifest.json
|-- results/
|-- scripts/
|   |-- run_case.py
|   `-- verify_repository.py
|-- prompt.py
`-- requirements.txt
```

## Quick start

Python 3.10 or newer is recommended for the repository utilities and generation
harness. Testing an individual repair requires a separate environment containing
the Qiskit version you want to evaluate.

```bash
git clone <repository-url>
cd <repository-directory>
python -m venv .venv
```

Activate the environment:

```bash
# Linux/macOS
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install the base dependencies and verify the artifact:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python scripts/verify_repository.py
```

The verifier is standard-library-only, so it can also run before installing the
requirements.

## Run a case

Create or activate an environment with the Qiskit version being tested. For
example:

```bash
python -m venv .venv-qiskit-111
# activate it, then:
python -m pip install "qiskit==1.1.1" pytest
```

Run the reference fix, buggy program, or a generated candidate:

```bash
python scripts/run_case.py --case 1 --target fixed
python scripts/run_case.py --case 1 --target buggy
python scripts/run_case.py --case 1 --model gpt5omini --run 1
```

`run_case.py` sets the test oracle's `MUT` environment variable to the selected
program. It does not modify the case files.

The experiment evaluated Qiskit `0.25.0`, `0.45.0`, `1.0.0`, `1.1.1`, `2.0.x`,
and `2.3.1` in separate environments because these versions cannot coexist.
Some cases also require version-compatible optional packages such as
`qiskit-aer`. If a dependency or API is unavailable, the archived workbooks
record the outcome as incompatible rather than silently changing the test.

## Generate new repairs

Generating repairs uses the OpenAI API and may incur cost.

```bash
cp .env.example .env                 # Windows: Copy-Item .env.example .env
# Add your OPENAI_API_KEY to .env
python prompt.py
```

Select a model and unique run label through `.env` or environment variables:

```bash
MODEL_KEY=gpt5mini RUN_LABEL=my_run python prompt.py
```

Supported model keys are defined in `prompt.py`. Model access depends on your API
account. Never commit `.env` or an API key.

## Results and provenance

- `results/` contains the published aggregate and detailed spreadsheets.
- `documentation/SOURCE_MAPPING.txt` explains where each archived run came from.
- `documentation/case_manifest.json` records portable case paths and SHA-256
  hashes for integrity checks.
- `documentation/case_audit.json` records structural and syntax checks.

Two buggy programs intentionally contain syntax errors; these are documented in
`case_audit.json` and are part of the benchmark rather than repository defects.

## Reproducibility notes

The repository preserves the original candidate programs and response records.
Re-running all 67 cases across six historical Qiskit versions requires separate
environments and can expose platform-specific dependency availability. Start with
`scripts/verify_repository.py`, then use `scripts/run_case.py` inside the desired
Qiskit environment.

## License

No license has been selected yet. Add an appropriate `LICENSE` file before making
the repository public if you want others to reuse or redistribute the artifact.
