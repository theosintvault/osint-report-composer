# OSINT Report Composer

This Python utility builds an investigation report and saves it as JSON. It can export the report as Markdown or plain text.

The report can include a title, case ID, subject details, findings, evidence, methods, risks, and source records. Supply those fields through the Python API or CLI.

## Create a report

```sh
python report_composer.py create "Case review" reports/case-review.json --case-id case-001
```

## Export or validate

```sh
python report_composer.py export reports/case-review.json --format markdown
python report_composer.py validate reports/case-review.json
```

## Local files

The CLI reads and writes files on the machine where it runs. It does not make network requests, use browser storage, or upload report contents.

JSON, Markdown, and text export are implemented. PDF and DOCX export are not.

Run the tests:

```sh
pytest
```

The browser-based Report Composer at https://theosintvault.io/report-composer is a separate application. This repository contains the Python utility, not that application's frontend.
