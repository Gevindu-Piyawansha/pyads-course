# Functional Examples

All commands below assume current directory is project root.

## Example 1: Validate setup without API calls

```powershell
python -m pyads.extractor --dry-run --text-dir data/text --limit 3
python cif_file_finder.py --dry-run --input data/extracted/adsorption_data.json
```

Expected:
- list of input text files detected
- list of unique useful material names

## Example 2: Run extraction only

```powershell
python -m pyads extract
```

Expected artifacts:
- `data/extracted/adsorption_data.json`
- `data/extracted/adsorption_data.xlsx`
- `data/extracted/usage_summary.json`

## Example 3: Run CIF download + analysis only

```powershell
python -m pyads cif-download
python -m pyads cif-analyze
```

Expected artifacts:
- `cif_file/cif_download_report.csv`
- `cif_file/cif_analysis_report.csv`
- `cif_file/xrd_patterns/*.csv`

## Example 4: Full pipeline

```powershell
python -m pyads run
```

Expected:
- stage-by-stage logs (OCR, extraction, CIF download, CIF analysis)
- all artifacts from examples 2 and 3
