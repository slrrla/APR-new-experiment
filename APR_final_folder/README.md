# Quantum APR Experiment Artifact
 
This repository contains a reproducibility artifact for an automated program
repair (APR) experiment on 67 Qiskit cases. It preserves the buggy and reference
implementations, test oracles, ten generated repairs per model, model-response
records, provenance metadata, and aggregate result workbooks.
 
## What is included
 
- **67 cases** under `APR_final_folder/cases/case1` through `cases/case67`.
- **Four model families**: `gpt54`, `gpt54mini`, `gpt4omini`, and `gpt5omini`.
- **Ten candidate repairs per model and case**, stored as `run_1.py` through
  `run_10.py` with a matching `.json` or `.txt` response record.
- **Result workbooks** under `APR_final_folder/results/`.
- **Provenance and integrity metadata** under `APR_final_folder/documentation/`.
- `APR_final_folder/prompt.py`, the generation harness used to request and
  extract new repairs.
## Repository layout
 
```text
.
|-- APR_final_folder/
|   |-- cases/
|   |   `-- caseN/
|   |       |-- buggy.py
|   |       |-- fixed.py
|   |       |-- test.py
|   |       `-- llm_fixes/<model>/run_1.py ... run_10.py
|   |-- documentation/
|   |   |-- case_audit.json
|   |   `-- case_manifest.json
|   |-- results/
|   |-- scripts/
|   |   |-- run_case.py
|   |   `-- verify_repository.py
|   |-- prompt.py
|   |-- requirements.txt
|   |-- .env.example
|   `-- README.md
`-- tree.txt
```
 
## Quick start
 
Python 3.10 or newer is recommended for the repository utilities and generation
harness. Testing an individual repair requires a separate environment containing
the Qiskit version you want to evaluate.
 
```bash
git clone https://github.com/slrrla/APR-new-experiment.git
cd APR-new-experiment
git checkout APRFinal
cd APR_final_folder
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
 
The experiment evaluated Qiskit `0.25.0`, `0.45.0`, `1.0.0`, `1.1.1`, `2.0.0`,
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
 
The model and number of runs can be configured through `.env` or environment
variables. Supported model keys are `gpt4omini`, `gpt54`, `gpt54mini`, and
`gpt5omini`, as defined in `prompt.py`. Model access depends on your OpenAI API
account. Never commit `.env` or an API key.
 
## Results and provenance
 
- `results/` contains the published aggregate and detailed spreadsheets covering
  all 67 cases across six Qiskit versions and four models.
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
 
The 42 Bugs4Q-Framework cases originally used hardcoded test files
(`test_buggy.py`, `test_fixed.py`) that are incompatible with the MUT-based
evaluation pipeline. All 42 were rewritten as `test.py` using the MUT convention
before evaluation. The legacy files remain in the case folders for reference only;
`test.py` is the authoritative oracle for all cases.
 
## License
 
This artifact is released under the [MIT License](LICENSE).
 