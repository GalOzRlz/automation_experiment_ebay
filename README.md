# 🛒 eBay Testing Proof of Concept

> End-to-end test automation powered by **async Playwright**, orchestrated with **UV**, and enriched with **Allure** reporting.

---

## 🚀 Tech Stack

| Layer | Tool |
|-------|------|
| Runner | `pytest` + `pytest-asyncio` |
| Browser | Playwright (async API) |
| Package Manager | [UV](https://docs.astral.sh/uv/) |
| Reporting | Allure |
| Parallel Execution | `pytest-xdist` |
| CI/CD | GitHub Actions |

---

## ⚡ Quick Start


### 0. Install a Browser
```bash
# macOS / Linux
uv run playwright install chromium
```


### 1. Install UV
```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2. Run Tests
```bash
uv run pytest
```

### 3. Run in Parallel
Distribute across all available CPU cores:
```bash
uv run pytest -n auto
```

### 4. Run in Headed Mode
```bash
export HEADED=1
uv run pytest
```

---

## 📊 Reporting

Allure reports are generated automatically. After a run, serve them with:

```bash
uv run allure serve allure-results
```

### 🎬 Auto-Captured Artifacts (Failed Tests Only - Via pytest hooks)

| Artifact | Source |
|----------|--------|
| 📸 Screenshots | `pytest` hooks |
| 🎥 Videos | Playwright trace |
| 📋 Traces | Playwright trace viewer |

---

Tests are **data-driven**: JSON payloads feed parameterized test cases that exercise POM objects against real eBay flows.

Main hurdles: Locale and Exchange:
While an effort was made to extract prices according to local currency and parse without symbols - this is not something that can be fixed without VPN / Dedicated VMs running these tests.

---

## 🔄 CI/CD

A GitHub Actions workflow is included for **automatic execution on every push/PR**.

```yaml
# .github/workflows/test.yml
# Runs on: ubuntu-latest
# Artifacts: Allure results + Playwright traces
```

---