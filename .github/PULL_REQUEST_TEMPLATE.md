# 🚀 Pull Request

## 📋 Summary
<!-- One or two sentences: what does this PR do and why? -->


## 🔗 Related Issue / Ticket
<!-- Link Jira/GitHub/Azure tickets. Use "Closes #123" to auto-close on merge. -->
- Closes:
- Related:


## 🎯 Type of Change
<!-- Tick all that apply with [x] -->
- [ ] 🆕 New test(s)
- [ ] 🧱 New Page Object
- [ ] 🛠️ Framework enhancement (orchestrator / fixtures / utilities)
- [ ] 🐛 Bug fix
- [ ] ⚙️ Configuration / environment change
- [ ] 📦 Dependency update
- [ ] 📝 Documentation
- [ ] 🔥 Refactor (no behavior change)
- [ ] 🚨 Breaking change


## 🧪 Scope of Testing

### Application(s) affected
- [ ] PCS
- [ ] PMIS
- [ ] Multi-app scenario
- [ ] Framework only (no app interaction)

### Environment(s) tested
- [ ] `test`
- [ ] `dev`
- [ ] `staging`
- [ ] `prod` (read-only verification only)

### Browser(s) tested
- [ ] Chromium / Chrome
- [ ] Firefox
- [ ] WebKit
- [ ] Headless
- [ ] Headed


## 🔍 What Changed
<!-- Bullet the concrete files/areas touched. Be specific. -->
-
-
-


## 🧾 How to Verify Locally

```bash
# Example — adjust to your change
pytest -q test/<area>/<file>.py::<test_name> -s --env=test --alluredir=allure-results
allure serve allure-results