# Selenium + Python framework

[![tests](https://github.com/DShikha11/selenium-python-framework/actions/workflows/tests.yml/badge.svg)](https://github.com/DShikha11/selenium-python-framework/actions/workflows/tests.yml)

Browser and API tests with Selenium, pytest and page objects. CI runs the suite on Chrome and Firefox.

## Run it

You need Python 3.11 or newer, and Chrome or Firefox.

```bash
pip install -r requirements.txt
pytest                      # everything, headless Chrome
pytest --browser firefox
pytest --headed             # watch the browser
pytest -m smoke
pytest -m api               # no browser needed
```

The report is written to `reports/report.html`. Failed browser tests have a screenshot attached.

## How it is put together

| Part | Job |
|---|---|
| `pages/` | Page objects: locators and actions |
| `tests/conftest.py` | Fixtures for the app, browser, signed-in page and API session |
| `tests/data.py` | Boundary values; the rejected ones run through both the API and the UI |
| `app/` | A small insurance quote app, started by the tests on a free port |

## Design choices

- **Explicit waits only.** There is no `time.sleep` and no implicit wait.
- **One browser per run, fresh sign in per test.** This keeps the suite quick without tests sharing data.
- **No driver downloads to manage.** Selenium Manager finds the right driver.
- **The app under test is in the repo.** A red build means a real problem, not a public demo site being down.

Built with AI assistance (Claude Code). The app and all data are made up for this demo.
