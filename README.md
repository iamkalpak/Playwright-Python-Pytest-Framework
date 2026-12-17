# 🛳️ Playwright-Python-PyTest

## 🙋 What is this project?

This project is a **robot tester** for web applications. It opens a real web browser by itself, logs in, clicks through the screens and fills in forms, just as a person would. After each step it checks that the application shows the right result. When something is wrong, it takes a screenshot and records it in a report.

It covers two applications:

| Short name | What it is |
|---|---|
| **Agent** | The portal used by **Agents** |
| **Admin** | The admin portal used by **Authorities** (for example, to review and approve what agents submit). |

It also includes a **demo suite** that runs against free public practice websites, so the framework can be tried without Agent or Admin access. See [Framework Demo](#-framework-demo-public-practice-apps).

**Why it exists:** it replaces repetitive manual checking. The same scenarios can be re-run in minutes after every change, and the results are easy to share.

**Who is this README for?**
- **Anyone who wants to run the tests or read the results** — follow [Quick Start](#-quick-start-first-time-setup), then [Running Tests](#-running-tests) and [Allure Reporting](#-allure-reporting).
- **Testers and developers who write tests** — the later sections (Validation Strategy, Code Quality, Contributing) are for you.

> **Technical stack (for developers):** Python 3.12+ · Playwright · pytest · Allure · Faker
> **Status:** Active development

### Words you will see in this document

| Term | Plain-language meaning |
|---|---|
| **Test** | One automated scenario, for example "create a vessel visit and check it appears in Admin". |
| **Environment** | Which copy of the applications the tests run against: `test` (safe for experiments), `uat` (pre-release checks) or `prod` (the live system, so be careful). |
| **Terminal / command line** | A window where you type commands. On Windows, open **PowerShell** from the Start menu. |
| **Repository ("repo")** | The project's folder of files, stored on GitHub. |
| **Allure report** | A web page that shows what each test did, whether it passed, and screenshots of any failures. |
| **Headless** | Running the browser invisibly in the background. "Headed" means you can watch the browser work. |
| **Credentials** | The usernames and passwords the robot uses to log in. They are kept in private files and never shared in the project. |

---

## 📑 Table of Contents

1. [What is this project?](#-what-is-this-project)
2. [Features](#-features)
3. [Prerequisites](#-prerequisites)
4. [Installation](#-installation)
5. [Credentials](#-credentials-envtest--envuat--envprod)
6. [Running Tests](#-running-tests)
7. [Framework Demo](#-framework-demo-public-practice-apps)
8. [Environment Management](#-environment-management)
9. [Allure Reporting](#-allure-reporting)
10. [Validation Strategy](#-validation-strategy)
11. [Cleanup Commands](#-cleanup-commands)
12. [Troubleshooting](#-troubleshooting)
13. [Contributing](#-contributing)
14. [License](#-license)
15. [Author](#-author)

---

## ✨ Features

- ✅ **Multi-application support** — drive Agent, Admin, and other apps in a single test via persona fixtures
- ✅ **Multi-environment** — switch between `test`, `dev`, `staging`, `prod` via a single CLI flag
- ✅ **Soft & hard validations** — collect multiple UI failures *or* stop immediately on critical errors
- ✅ **Auto-attached screenshots** — every validation/test failure attaches a screenshot to Allure
- ✅ **Allure reporting** — rich, hierarchical reports with steps, screenshots, attachments, environment info
- ✅ **Page Object Model** — clean separation of locators, actions, and tests
- ✅ **Data factory** — reusable variant-based test data construction with overrides
- ✅ **Runtime data store** — persist test data across tests in the same module (JSON-backed)
- ✅ **API testing support** — call REST APIs alongside UI flows, with auth/header handling and redacted request/response artifacts
- ✅ **Faker integration** — realistic synthetic data with deterministic seeding for CI
- ✅ **Centralized orchestrator** — single entry point for browser contexts, logging, reporting
- ✅ **Headless/headed switch** — run locally with full UI or in CI fully headless
- ✅ **Framework demo** — runnable examples against public practice apps (soft/hard fail, skips, two windows, API CRUD)

---

## 🔧 Prerequisites

Install these once on your computer:

| Tool       | Version | What it's for                                                                  | How to check it is installed |
|------------|---------|--------------------------------------------------------------------------------|------------------------------|
| Python     | 3.12+   | The language the tests are written in                                          | `python --version`           |
| Git        | any     | Downloads the project from GitHub                                              | `git --version`              |
| Java       | 8+      | Needed only to **view** Allure reports                                         | `java -version`              |
| Allure CLI | 2.x or 3.x | Turns test results into a readable web report ([installation guide](https://docs.qameta.io/allure/#_installing_a_commandline)). 3.x (`npm install -g allure`, needs Node.js) adds the testing pyramid chart and is what CI uses | `allure --version` |

> Running the tests needs only Python and Git. Java and Allure are needed only to open the report.

### Install Allure CLI

**Windows (Scoop):**
```powershell
scoop install allure
```

**macOS:**
```bash
brew install allure
```

**Linux:**
```bash
# see https://docs.qameta.io/allure/#_installing_a_commandline
```

Verify:
```bash
allure --version
```

---

## 📦 Installation

Open a **terminal** (on Windows: Start menu → type `PowerShell` → Enter) and run the commands below one at a time. Lines starting with `#` are explanations, not commands. You do not need to type them.

**1. Download the project**
```bash
# Downloads a copy of the project into a new folder
git clone https://github.com/iamkalpak/Playwright-Python-Pytest-Framework.git

# Moves into that folder. All later commands must be run from here
cd Playwright-Python-Pytest-Framework
```

**2. Create a private workspace for the project's tools** *(recommended)*

This keeps the tools this project needs separate from the rest of your computer. It is called a *virtual environment*. Create it once, then "activate" it **every time you open a new terminal**. When it is active, you will see `(.venv)` at the start of the line.
```bash
# Create it (one time only)
python -m venv .venv

# Activate it, Windows
.venv\Scripts\activate
# Activate it, macOS / Linux
source .venv/bin/activate
```
> On Windows, if PowerShell refuses with a "running scripts is disabled" message, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then try again.

**3. Install the tools the project needs**
```bash
pip install -r requirements.txt
```
This downloads the required libraries and can take a few minutes.

**4. Install the web browser the robot will drive**
```bash
# Chromium only (smaller download, enough for most runs)
playwright install chromium

# Or all supported browsers (Chromium, Firefox, WebKit)
playwright install
```

Setup is done once the commands finish without errors. Next, set up your [Credentials](#-credentials-envtest--envuat--envprod).

---

## 🔐 Credentials (`.env.test` / `.env.uat` / `.env.prod`)

**Why:** the robot has to log in to Agent and Admin, so it needs usernames and passwords. For security they are **never saved in the project's code**. Each person keeps them in a small private file on their own computer. That file is never uploaded to GitHub.

**One-time setup (for the `test` environment):**

1. In the project folder, make a copy of the template file `.env.example` and name the copy `.env.test`.
   ```bash
   copy .env.example .env.test      # Windows
   cp .env.example .env.test        # macOS / Linux
   ```
2. Open `.env.test` in any text editor (Notepad is fine).
3. Keep only the section headed `.env.test` and delete the `.env.uat` and `.env.prod` sections. Do the same for the other files if you need them.
4. Type your username and password after each `=` sign, with no spaces, for example `Agent_TEST_DEFAULT_USER=your.name`. Use the accounts you were given for the test system. If you don't have them, ask the project maintainer ([Author](#-author)).
5. Save the file.

**If you skip this**, the run stops straight away with a `MissingEnvVarError` message naming the variable that is missing. Nothing is broken; fill in that value and run again.

| File | Used when you run with | Variables inside |
|---|---|---|
| `.env.test` | `--env=test` (the default) | `Agent_TEST_*`, `Admin_TEST_*` |
| `.env.uat`  | `--env=uat`  | `Agent_UAT_*`, `Admin_UAT_*` |
| `.env.prod` | `--env=prod` | `Agent_AGENT_*`, `Admin_ADMIN_*` |

Good to know:
- Only the file for the environment you run against is read, so you don't need all three.
- Values containing `$`, `#` or spaces must be wrapped in single quotes, for example `Agent_TEST_DEFAULT_PASS='pa$$ word'`.
- **Never share these files or commit them.** All `.env*` files except `.env.example` are ignored by Git automatically.
- Extra accounts (names containing `KALPAK`) are optional.
- The `DEMO_*` values in `.env.test` are for the [Framework Demo](#-framework-demo-public-practice-apps). They are public demo logins, not company accounts.
- On the build server, the same values are supplied as secret environment variables, and they take precedence over these files.
- Developers: add any new variable to `.env.example`. The default environment can be changed with `TEST_ENV=uat`, for example in an optional `.env`.

---

## 🚀 Running Tests

Run all commands from the project folder, with your virtual environment active (you should see `(.venv)` in the terminal). The robot starts a browser, performs the scenario, then prints how many tests passed or failed.

> **Tip for beginners:** start with the single test below. Running everything can take a long time.

### Your first run (single test)
This runs one Vessel Visit scenario (a vessel with a single berth stop). The agent creates the visit in Agent, then the port authority approves it and completes every stop in Admin, with a check after each phase.
```bash
pytest -q test/test_001_Vessel_Visit/test_001_VesselVisit.py::test_Single_Berth_Stop -s
```
By default a browser window opens and you can watch the robot work. To run it invisibly, see [Headed / headless](#headed--headless-show-or-hide-the-browser).

### Run everything
```bash
pytest -q
```

### Run a specific file
```bash
pytest -q test/test_001_Vessel_Visit/test_001_VesselVisit.py -s
```

### Run a specific test
```bash
pytest -q test/test_001_Vessel_Visit/test_001_VesselVisit.py::test_Single_Berth_Stop -s
```

### Run by marker
```bash
pytest -q -m ui
pytest -q -m demo                      # the Framework Demo only
pytest -q -m "regression and not slow"
```

### Run in parallel (pytest-xdist)
```bash
pytest -q -n 4
```

### Run with retries (for flaky tests)
```bash
pytest -q --reruns 1 --reruns-delay 2
```

### Headed / headless (show or hide the browser)
The browser window is **visible by default**. Set `HEADLESS=true` to run it invisibly, or `HEADLESS=false` to be explicit.
```bash
HEADLESS=true pytest -q                  # macOS / Linux
set "HEADLESS=true" && pytest -q           # Windows (cmd)
$env:HEADLESS="true"; pytest -q          # Windows (PowerShell)
```

---

### ▶️ How to run with each browser

```bash
# Default — Playwright's bundled Chromium (installed by `playwright install chromium`)
pytest -q

# Real Microsoft Edge
BROWSER=chromium BROWSER_CHANNEL=msedge pytest -q

# Bundled Chromium (empty channel = no system Chrome needed)
BROWSER=chromium BROWSER_CHANNEL= pytest -q

# Firefox
BROWSER=firefox pytest -q

# WebKit (Safari engine)
BROWSER=webkit pytest -q

# Headless mode (CI)
HEADLESS=true BROWSER=chromium pytest -q
```

> **Note:** An empty `BROWSER_CHANNEL=` value means "no channel" — Playwright uses its own bundled Chromium instead of a system-installed browser.

On Windows (cmd), prefix with `set`:
```cmd
set BROWSER=firefox
pytest -q
```

On Windows (PowerShell):
```powershell
$env:BROWSER="firefox"
pytest -q
```

---

### 🧪 Quick sanity check

```bash
# Print which browsers Playwright knows about + paths
python -c "from playwright.sync_api import sync_playwright; \
p = sync_playwright().start(); \
print('chromium executable:', p.chromium.executable_path); \
print('firefox  executable:', p.firefox.executable_path); \
print('webkit   executable:', p.webkit.executable_path); \
p.stop()"
```

If a path is missing, install it:
```bash
playwright install chromium firefox webkit
```

---

## 🎓 Framework Demo (public practice apps)

The folder `test/test_000_Framework_Demo/` holds a small demo suite. It shows what the framework can do **without access to Agent or Admin**: it runs against two free, public practice applications, so anyone can try it.

| App | Used for | Plays the role of |
|---|---|---|
| [Restful-Booker Platform](https://automationintesting.online) (a demo B&B website) | Browser (UI) tests | **Agent:** a guest on the public site. **Admin:** the B&B owner in the admin portal. |
| [Restful-Booker API](https://restful-booker.herokuapp.com/apidoc/index.html) | API tests | A REST service with create, read, update and delete |

> These are shared public sites. Other people use them too, and they reset their data from time to time. The demo creates its own data with unique names and deletes it at the end of each test.

### What each demo shows

| File | Tests | What it shows |
|---|---|---|
| `test_001_Allure_Outcomes.py` | 6 | How each result looks in Allure. **Soft fail:** several checks fail, the test keeps going, and every failure is listed at the end. **Hard fail:** a login with a wrong password stops the test at once. **Skipped:** a fixed skip, a skip decided while the test runs, and a skip because the test it depends on failed. **Broken:** the test stops on an unexpected error (a page element that doesn't exist), shown yellow instead of red. |
| `test_002_Agent_Admin_Multi_Window.py` | 3 | Two browser windows open in one test, one agent and one admin. The agent sends an enquiry, and the admin finds it and checks every field. One test shows both windows' screenshots on every check; another fails on purpose to show both windows' screenshots on a failure. |
| `test_003_API_CRUD.py` | 1 | POST, GET, PUT and DELETE on a booking, with a GET after each change to confirm it was saved (and a 404 after the delete). Passwords and tokens are hidden in the report. |

### One-time setup

The demo runs in the `test` environment (`config/environments/test.py`). Fill in the four `DEMO_*` lines in your `.env.test` file (see [Credentials](#-credentials-envtest--envuat--envprod)). The values are the public demo logins published for each site: the admin login in the [Restful-Booker Platform project](https://github.com/mwinteringham/restful-booker-platform), and the API login in the [Restful-Booker API documentation](https://restful-booker.herokuapp.com/apidoc/index.html).
```
DEMO_BNB_ADMIN_USER=
DEMO_BNB_ADMIN_PASS=
DEMO_BOOKER_API_USER=
DEMO_BOOKER_API_PASS=
```
The demo does **not** need the Agent/Admin logins.

### Run the demo
```bash
# The whole demo (about 1-2 minutes)
pytest test/test_000_Framework_Demo --env=test

# One file
pytest test/test_000_Framework_Demo/test_003_API_CRUD.py --env=test

# Then open the report
allure serve reports/allure-results
```

`--env=test` is the default, so it can be left out. Under any other environment (`uat`, `prod`), the demo tests are skipped with a message saying so.

### Expected result

**Some demo tests fail or break on purpose.** A normal demo run shows this in the Allure report:

| Result | Count | Which tests |
|---|---|---|
| Passed | 3 | Agent/admin enquiry check, both-windows screenshots, API CRUD |
| Failed (on purpose) | 3 | Soft fail, hard fail, both-windows failure |
| Broken (on purpose) | 1 | Broken: unexpected error |
| Skipped (on purpose) | 3 | The three skip examples |

pytest's own summary counts the broken test as a failure, so the terminal shows `4 failed, 3 passed, 3 skipped`.

Anything else (for example the API test failing) usually means one of the public sites is down or slow. Run it again later.

The demo tests carry the `demo` marker only. They are **not** selected by `-m ui`, so the Agent/Admin runs never include them.

### Demo in CI (GitHub Actions)

The workflow `.github/workflows/demo-tests.yml` ("Demo Tests") runs the demo on every push and pull request to `main`, on weekday mornings, and on request. It then builds the Allure report and publishes it to GitHub Pages.

- **Expected failures don't turn the run red.** The job only fails if pytest itself has a problem, such as a broken import or no tests found.
- **Repository secrets needed:** `DEMO_BNB_ADMIN_USER`, `DEMO_BNB_ADMIN_PASS`, `DEMO_BOOKER_API_USER`, `DEMO_BOOKER_API_PASS`.
- **GitHub Pages:** in **Settings → Pages**, set Source to **GitHub Actions**. The report is published at `https://<owner>.github.io/<repo>/`.
- The Agent/Admin suite is run by `azure-pipelines.yml`, not by GitHub Actions.

### Where the demo code lives

| Path | What it is |
|---|---|
| `test/test_000_Framework_Demo/` | The demo tests, plus a `conftest.py` with the demo agent and admin logins |
| `pages/demo_bnb_home_page.py`, `pages/demo_bnb_admin_page.py` | Page Objects for the B&B site |
| `data_constructor/demo_apps/` | Test data (variants `DemoContactEnquiry`, `DemoBookingCreate`, `DemoBookingUpdate`) |
| `config/environments/test.py` | The `test` environment: demo URLs and logins (logins read from `.env.test`) |

---

## 🌍 Environment Management

An *environment* is the copy of Agent/Admin the tests run against. Choose one by adding `--env=<name>` to the command. Available: `test` (default; currently the [Framework Demo](#-framework-demo-public-practice-apps) apps), `uat` and `prod`. Each needs its own [credentials](#-credentials-envtest--envuat--envprod) file. Be careful with `prod`, which is the live system.

```bash
# default (uses BaseConfig.DEFAULT_ENV = "test")
pytest -q

# explicit environment
pytest -q --env=test
pytest -q --env=uat
pytest -q --env=prod

# combine with parallel and markers
pytest -q --env=uat -n 4 -m smoke
```

---

## 📊 Allure Reporting

After a run, the results can be turned into a web page showing every step, screenshots of failures and timings. This needs Java and the Allure CLI (see [Prerequisites](#-prerequisites)).

**Simplest way to see the report:** run the tests, then run this command. It opens the report in your browser.
```bash
allure serve reports/allure-results
```
Results are saved automatically to `reports/allure-results` on every run; you don't need to add any option. The sections below are alternatives.

### Run with Allure data collection
```bash
pytest --alluredir=allure-results
```

### Generate a static report
```bash
allure generate -o reports/allure-report --clean
allure open reports/allure-report
```

### Live-serve the report
```bash
allure serve reports/allure-results
```

### What you get in the report
- 🟢 / 🟡 / 🔴 Test status with duration
- 🪜 Step-by-step Allure steps for every UI action
- 📸 Screenshots auto-attached on validation/test failures
- 📝 Final execution report (logs, soft errors, hard errors)
- 🌍 Environment properties (env name, browser, headless)

### Allure status colors

| Status    | Color      | Trigger                                                                       |
|-----------|------------|-------------------------------------------------------------------------------|
| `passed`  | 🟢 Green   | Test completed successfully                                                   |
| `failed`  | 🔴 Red     | Assertion failure (test logic failed, e.g., validation mismatch)              |
| `broken`  | 🟡 Yellow  | Test could not complete due to application error, exception, or interruption  |
| `skipped` | ⚪ Grey    | Test was intentionally skipped or not executed                                |

---

## ✔️ Validation Strategy

The framework distinguishes between **soft** and **hard** validations:

- **Soft validations** — collect multiple UI failures during a test and report them all at the end. The test continues running after each soft failure, so you see every mismatch in a single run. Reported as `failed` (🔴) in Allure.
- **Hard validations** — stop the test immediately on a critical error. Use these when continuing would be meaningless (e.g., login failed, page never loaded).

To see both in a report, run `test/test_000_Framework_Demo/test_001_Allure_Outcomes.py` (see [Framework Demo](#-framework-demo-public-practice-apps)).

> **Tip:** If Allure shows everything as yellow (`broken`) instead of red (`failed`), your hard failures are raising generic exceptions. Raise a **custom assertion-based exception** so Allure classifies them as `failed` (🔴) rather than `broken` (🟡).

---

## 🧹 Code Quality (Ruff)

Static checks use [Ruff](https://docs.astral.sh/ruff/); rules live in `pyproject.toml`, the version is pinned in `requirements-dev.txt`.

```bash
pip install -r requirements-dev.txt   # runtime deps + ruff + pre-commit
ruff check .                          # run the checks
pre-commit install                    # optional: run ruff automatically before every commit
```

- CI runs `ruff check .` as a separate `lint` job on every push/PR.
- Today's rules catch real bugs (undefined names, unused variables, syntax errors). Rules with an existing backlog (`F401`, `F811`, `F541`, `E722`) are listed under `ignore` in `pyproject.toml`; remove an entry once its backlog is fixed.

---

## 🧹 Cleanup Commands

### macOS / Linux
```bash
rm -rf reports/* && rm -rf artifacts/*
```

### Windows (cmd)
```cmd
rmdir /s /q reports & rmdir /s /q artifacts
```

### Cross-platform (Python)
```bash
python -c "import shutil; [shutil.rmtree(d, ignore_errors=True) for d in ('reports','artifacts')]"
```

---

## 🧰 Troubleshooting

| Problem | Fix |
|---|---|
| `playwright: command not found` | Activate your venv, then `pip install playwright && playwright install` |
| `allure: command not found` | Install Allure CLI (see [Prerequisites](#-prerequisites)) |
| Browser opens then closes instantly | Check Terminal output |
| Test passes locally, fails in CI | Likely timing — increase `BaseConfig.DEFAULT_TIMEOUT` or wait for explicit element states |
| `ImportError: cannot import name ...` | Confirm folder structure & `__init__.py` files exist in every package |
| Allure shows everything as yellow | See [Validation Strategy](#-validation-strategy) — switch hard failures to a custom exception for red |

---

## 🤝 Contributing

1. Branch from `main`: `git checkout -b feature/<short-name>`
2. Add Page Objects under `pages/` — keep selectors at the top, actions below
3. Place tests under `test/<area>/<file>.py`
4. Run `pytest -q --env=test` locally before pushing
5. Open a PR with the Allure report attached (or screenshots of failures)

### Coding standards
- 4-space indentation
- Type hints on public methods
- Descriptive method names (`open_new_vessel_visit_form`, not `click_btn_3`)
- One Page Object per logical UI page or section
- Locators in `UPPER_SNAKE_CASE`

---

## 📜 License

Internal ©Wärtsilä project — all rights reserved.

---

For questions, improvements, or framework support, please reach out via your usual channels.

## 👤 Author

Maintained by **[Kalpak Kannaujia](mailto:workwithkalpak@gmail.com)**.

Email: [workwithkalpak@gmail.com](mailto:workwithkalpak@gmail.com)

Happy testing! 🚀