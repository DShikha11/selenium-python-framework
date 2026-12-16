# Selenium + Python framework

[![tests](https://github.com/DShikha11/selenium-python-framework/actions/workflows/tests.yml/badge.svg)](https://github.com/DShikha11/selenium-python-framework/actions/workflows/tests.yml)

A small Selenium and pytest framework. It tests an insurance quote form.

```bash
pip install -r requirements.txt
pytest
```

You need Python 3.11 or newer and Chrome. The report is written to `reports/report.html`.

| File | Job |
|---|---|
| `test_quotes.py` | Tests and fixtures |
| `quote_page.py` | Page object with explicit waits |
| `app.py`, `index.html` | The demo app, started by the tests |

Built with AI assistance (Claude Code). The app and data are made up for this demo.
