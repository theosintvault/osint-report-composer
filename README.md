# OSINT Report Composer

A Python utility for creating structured investigation reports, recording evidence, validating report completeness, and exporting JSON or Markdown.

## Run

```sh
python report_composer.py create "Case review" report.json
python report_composer.py validate report.json
python report_composer.py export report.json --format markdown
```

Reports are saved locally as JSON. The tool does not transmit report contents.

## Tests

```sh
python -m pip install pytest
pytest
```
