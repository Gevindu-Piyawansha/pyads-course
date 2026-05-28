# Mistral PDF Reader (`pyads`)

End-to-end pipeline for adsorption paper processing:

1. OCR PDF papers with Mistral OCR.
2. Extract structured adsorption data with Mistral chat models.
3. Search/download candidate CIF files from COD.
4. Analyze CIF validity + generate XRD pattern CSV outputs.

## Architecture

- `runner.py`: orchestration pipeline (all four stages, script entrypoint).
- `pyads/ocr.py`: OCR stage.
- `pyads/extractor.py`: LLM extraction + strict validation pass.
- `cif_file_finder.py`: CIF lookup/download from COD.
- `cif_file_analyzer.py`: CIF quality checks and simulated XRD.
- `pyads/cli.py`: package CLI (`python -m pyads ...`).

Top-level scripts are preserved for easy local execution.
The packaged implementation lives in `pyads/*`, and scripts call the same modules.

## Input Requirements

Required:
- Python `>=3.11`
- Mistral API key in `.env`
- Input PDF files in `data/pdfs/` (recommended; legacy `PDF/` is also supported)

Optional environment variables (see `.env.example`):
- `PDF_DIR`, `TEXT_DIR`, `EXTRACTION_DIR`
- `EXTRACTION_MODEL`, `EXTRACTION_MAX_CHARS`, `VALIDATION_MAX_CHARS`
- `MISTRAL_PROMPT_PRICE_PER_MTOK`, `MISTRAL_COMPLETION_PRICE_PER_MTOK`
  (optional token-cost estimation in the runner summary)

## Setup

```powershell
cd mistral_PDF_reader
conda env create -f environment.yml
conda activate pyads-env
python -m pip install -e .
```

Or with `venv`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
```

Create `.env` from `.env.example` and set:

```text
MISTRAL_API_KEY=your_real_key
```

## Usage

### Full pipeline

```powershell
python runner.py
```

or

```powershell
python -m pyads run
```

### Stage-specific commands

```powershell
python -m pyads ocr
python -m pyads extract
python -m pyads cif-download
python -m pyads cif-analyze
```

### Dry-run checks

```powershell
python -m pyads.extractor --dry-run
python cif_file_finder.py --dry-run
```

## Outputs

Main outputs are written under `data/extracted/` and `cif_file/`:

- `data/extracted/adsorption_data.json`
- `data/extracted/adsorption_data.xlsx`
- `data/extracted/usage_summary.json`
- `cif_file/cif_download_report.csv`
- `cif_file/cif_analysis_report.csv`
- `cif_file/xrd_patterns/*.csv`

### Extraction schema contract (v1.1.0)

Each JSON record includes:
- `schema_version`
- `source_file`, `doi`, `title`, `year`, `material`
- `surface_area` as `{value, unit}` (`m2/g`-type units only)
- `pore_volume` as `{value, unit}` (`cm3/g`-type units only)
- `pore_size` as `{value, unit}`
- `gases` list
- `isotherm_temperatures` list of `{value, unit}`

## Testing

```powershell
python test.py
```

## Lint/Style/Docs checks

Install dev tools:

```powershell
python -m pip install -e ".[dev]"
```

Run all checks:

```powershell
python quality_check.py --strict-tools
```

Tool-specific commands:

```powershell
python -m pylint pyads runner.py cif_file_finder.py cif_file_analyzer.py
python -m pycodestyle pyads tests runner.py cif_file_finder.py cif_file_analyzer.py
python -m pydocstyle pyads
```

## Functional examples

See `examples/FUNCTIONAL_EXAMPLES.md` for reproducible sample runs and expected artifacts.

## Course evaluation mapping

See `docs/COURSE_EVALUATION.md` for direct mapping of repository features to grading criteria.
