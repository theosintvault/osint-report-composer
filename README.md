# OSINT Report Composer

A Python utility that builds an investigation report, saves it as JSON, and exports Markdown or text.

## Input and output

- **Input:** Report title, case ID, subject details, findings, evidence, methods, risks, and source records supplied through the Python API or CLI.
- **Output:** A JSON report file, or a Markdown/text representation printed by the export command.

## Privacy and storage

This repository contains Python code, not the browser application. The CLI reads and writes files on the local filesystem. The code does not make network requests or use browser storage. It does not upload report contents.

The current exporter supports JSON, Markdown, and text. PDF and DOCX export are not implemented.

## Run

Create a report file:

```sh
python report_composer.py create "Case review" reports/case-review.json --case-id case-001
```

Export or validate an existing report:

```sh
python report_composer.py export reports/case-review.json --format markdown
python report_composer.py validate reports/case-review.json
```

## What is in this repo

- `.env.example`, `.gitattributes`, `.gitignore`: repository settings.
- `.github/workflows/ci.yml`: test workflow.
- `LICENSE`: license.
- `README.md`: project instructions.
- `SECURITY.md`: security reporting instructions.
- `pyproject.toml`: package and pytest configuration.
- `report_composer.py`: report model, JSON persistence, Markdown/text export, and validation.
- `tests/test_smoke.py`: report save/load/export test.

Live site: https://theosintvault.io
