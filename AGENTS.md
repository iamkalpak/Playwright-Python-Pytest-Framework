# AGENTS.md

Playwright + Python + pytest UI/API automation for the Wärtsilä POTL apps (**PCS** = agent portal, **PMIS** = admin/port-authority portal), with Allure reporting. See `README.md` for setup.

## Commands

```bash
pip install -r requirements.txt && playwright install chromium

pytest -q test/<area>/<file>.py::<test_name> -s     # single test (preferred while developing)
pytest test/ -m ui -n 2 --dist=loadgroup            # what CI runs
ruff check .                                        # lint (rules in pyproject.toml; CI runs it too). Dev tools: pip install -r requirements-dev.txt
pytest -q --env=test                                # env: test | uat | prod (config/environments/*.py)
```

- `pytest.ini` already adds `--alluredir=reports/allure-results --clean-alluredir`, `--strict-markers` and `--strict-config`. Register any new marker in `pytest.ini`.
- Behaviour is driven by env vars read in `config/base.py` (`HEADLESS`, `BROWSER`, `BROWSER_CHANNEL`, `TEST_ENV`, ...). Add new settings there, not as literals.
- Tests run against live test/UAT systems; there is no unit-test layer or mock server.

## Layout

| Path | Purpose |
|---|---|
| `conftest.py` | Fixtures: `bot`, `runtime_data_store`, `settings`, personas `pcs_agent` / `pmis_admin`, cached-login logic |
| `services/orchestrator.py` | `BasePage` (wrapped Playwright actions) and `TestOrchestrator` (`bot`: contexts, validations, Allure, API helpers) |
| `services/runtime_store.py` | `RuntimeDataStore`: per-module JSON in `artifacts/state/` |
| `pages/` | Page Objects; shared locators in `pages/locators.py` |
| `data_constructor/` | Test-data factory (Builder + Strategy pairs) |
| `config/` | `base.py` (env-var settings), `environments/<env>.py` (URLs, personas) |
| `test/test_NNN_<Area>/` | Tests, one folder per feature area |

## Conventions

### Tests
- Signature takes fixtures only: `def test_x(bot, runtime_data_store, pcs_agent, pmis_admin)`. `bot` and namespace binding are autouse.
- Decorate with `@allure.title("Scenario NN | Test NN | ...")`, `@allure.tag(...)`, and markers (`smoke`, `ui`, ...). Wrap logical phases in `with allure.step("PCS | ..."):` / `"PMIS | ..."`.
- Assert through the orchestrator: `bot.validate_equals / validate_not_equals / validate_is_in / validate_not_is_in(actual=..., expected=..., action="...")`. Failures are collected as soft errors and attach a screenshot; `finalize_soft_assertions()` fails the test at teardown. Prefer these over bare `assert`.
- Multi-test flows chain with `@pytest.mark.dependency(name=..., depends=[...])`. A chain shares state through `runtime_data_store`, so **every test in a chain must carry the same `@pytest.mark.xdist_group(name="<chain>")`**; otherwise `-n` with `--dist=loadgroup` splits them across workers and they break.
- Data is passed between tests with `runtime_data_store.read("<test_name>")`; the namespace is the producing test's name.

### Page Objects
- Subclass `BasePage` from `services/orchestrator.py`. `BasePage.__init__` takes `(page, bot)`; feature pages such as `Vessel_VisitPage` / `AHMPlannerPage` are built as `Page(persona_page, runtime_data_store, bot)`.
- Use the `BasePage` wrappers (`click`, `fill`, `is_visible`, ...) rather than raw `page.locator(...)`: they add Allure steps, highlighting and logging. Pass a human-readable description as the last argument.
- Locators are `UPPER_SNAKE_CASE` class attributes at the top of the class (XPath/CSS strings); shared ones live in `GlobalLocators`.
- Action methods that continue a flow return `self`.

### Test data
- Use `get_variant("<Name>", ...)` from `data_constructor/data_factory.py`. To add a variant: write a Builder + Strategy under the relevant `data_constructor/` subfolder, import them in `data_factory.py`, register the Builder in `SECTION_BUILDERS` and the variant in `VARIANTS`.
- Use Faker/`services/utils/fake_value_generator.py` for synthetic values; keep results deterministic in CI.

### Config, credentials, artifacts
- **Never commit credentials.** They live in per-environment untracked files `.env.test` / `.env.uat` / `.env.prod` (template: `.env.example`), selected by `--env`; `ConfigManager.get_config` loads the matching file via `load_env_file`. Real env vars / CI secrets override them. In `config/environments/*.py` read them with `get_env("NAME")` (fails fast if unset/empty) or `get_env("NAME", required=False)` for optional personas. Never add literal usernames/passwords as defaults, and add any new variable to `.env.example`.
- Cached logins (`artifacts/state/auth/`) are reused for `LOGIN_STATE_TTL_MINUTES`; they contain session tokens and must never be uploaded or committed.
- `reports/` and `artifacts/` are generated and gitignored; do not commit them.

### Style
- 4-space indent, type hints on public methods, descriptive names (`open_new_vessel_visit_form`, not `click_btn_3`), one Page Object per UI page/section.

## Pull requests
Use `.github/PULL_REQUEST_TEMPLATE.md`. Branch from `main`; run the affected tests with `--env=test` before pushing.

## Known quirks
- No `__init__.py` in most packages; `conftest.py` inserts the repo root into `sys.path`. Run pytest from the repo root.
- `test/test_004_AHM_Planner.py/` is a directory (the `.py` is part of its name).
- `.github/PULL_REQUEST_TEMPLATE.md` and the README mention `dev`/`staging` environments, but only `test`, `uat` and `prod` exist in `config/environments/`. `test` (`config/environments/test.py`) now holds the framework demo apps (`BNB_APP`, `BOOKER_API`; credentials `DEMO_*` in `.env.test`), and the demo skips itself under any other `--env`. It no longer defines `PCS_APP` / `PMIS_APP`, so the `pcs_agent` / `pmis_admin` fixtures and `test/test_001_Vessel_Visit` do not work with `--env=test`.
- GitHub Actions (`.github/workflows/demo-tests.yml`) runs only the framework demo (`test/test_000_Framework_Demo`, `-m demo`); `azure-pipelines.yml` runs the POTL suite (`-m ui`).
