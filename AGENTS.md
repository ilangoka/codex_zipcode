# Repository Guidelines

## Project Structure & Module Organization
- `src/`: core Python packages and modules.
- `scripts/`: developer CLIs and utilities (e.g., `scripts/zip_distance.py`).
- `tests/`: pytest suites mirroring `src/` layout.
- `assets/`: small fixtures or static data.
- `.github/workflows/`: CI jobs; keep fast and deterministic.

## Build, Test, and Development Commands
- Create venv
  - Windows: `python -m venv .venv && .\.venv\Scripts\activate`
  - macOS/Linux: `python3 -m venv .venv && source .venv/bin/activate`
- Install deps: `pip install -r requirements.txt -r requirements-dev.txt`
- Run ZIP script: `python scripts/zip_distance.py 94109 10001 -u mi`
- Tests: `pytest -q`; Coverage: `pytest --cov=src -q`
- Lint/format: `ruff check .` and `black .`

## Coding Style & Naming Conventions
- 4-space indentation; line length 88.
- Type hints for public APIs; Google-style docstrings.
- Naming: modules `snake_case.py`; functions/vars `snake_case`; classes `PascalCase`.
- Keep functions small and pure when possible.

## Testing Guidelines
- Use `pytest`; place tests under `tests/` as `test_*.py`.
- Aim for ≥90% coverage on changed code; include edge/error paths.
- Use fixtures/monkeypatch for isolation; avoid network calls in tests.

## Commit & Pull Request Guidelines
- Conventional Commits (`feat:`, `fix:`, `docs:`); imperative, ≤72-char subject.
- PRs include clear description, linked issues (e.g., `Fixes #123`), and screenshots/logs when helpful.
- Before opening: run format, lint, tests; update docs for user-visible changes.

## Security & Configuration Tips
- Do not commit secrets; prefer `.env.local` and OS keychain.
- Pin dependencies; review CI/tooling changes.
