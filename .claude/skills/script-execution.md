---
name: script-execution
description: Execute scripts and tests from correct module directory using make or poetry run
---

# Script and Test Execution

## Key Rules

**Always execute from the module's root directory:**

```bash
# Prefer make commands when available
cd coverage_check/engine
make unitary_test
make integration_test
make pre_commit

# Or use poetry run directly
cd coverage_check/engine
poetry run pytest tests/
poetry run python scripts/sync_datasets.py
```

**Default:** If unsure or working with `src/` code at repo root → assume **engine**

## Why This Matters

- Each module (engine/api) is an independent Poetry project
- Poetry manages correct virtual environment and loads `.env` automatically
- Tests and scripts expect to run from their module root

## Common Commands

**Tests (prefer make):**
```bash
cd coverage_check/engine
make unitary_test          # Unit tests
make integration_test      # Integration tests
make system_test          # System tests
make pre_commit           # Run pre-commit hooks
```

**Tests (direct poetry run):**
```bash
cd coverage_check/engine
poetry run pytest                    # All tests
poetry run pytest tests/test_foo.py  # Specific file
poetry run pytest -v                 # Verbose
poetry run pytest -x                 # Stop on first failure
```

**Scripts:**
```bash
cd coverage_check/engine
poetry run python scripts/datasets/sync_datasets.py --target-module coverage_check/engine
```

## Quick Reference

| Symptom | Likely Cause |
|---------|--------------|
| `ModuleNotFoundError` | Wrong directory or missing `poetry run` |
| Env vars not loaded | Not in module root or no `.env` file |
| Import errors | Not using `poetry run` |

**Decision tree:** Need to run code? → Identify module (engine/api) → `cd` to module → `poetry run <command>`