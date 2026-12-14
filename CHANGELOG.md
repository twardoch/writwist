# Changelog

All notable changes to **writwist** are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

______________________________________________________________________

## [Unreleased]

### Added

- `pyproject.toml` with hatchling + hatch-vcs build system (migrated from `setup.py`)
- `src/writwist/` layout for modern Python packaging
- `writwist/__main__.py` — minimal CLI stub with `--version` flag
- `tests/` — smoke-test suite covering import, version string, and CLI entry point
- `docs/` — Jekyll site (Just the Docs theme) with script-pair table, install guide,
  CLI/API reference, and extras breakdown
- Optional dependency extras: `detection`, `transliteration`, `shaping`, `full`
- Type annotations and docstrings throughout `__init__.py` and `__main__.py`
- `ruff` and `mypy` configuration in `pyproject.toml`

### Changed

- Heavy runtime deps (`aksharamukha`, `fasttext-langdetect`, `uharfbuzz`, `lxml`)
  moved to optional extras; core install is now lightweight
- `writwist/__init__.py` updated to derive `__version__` from package metadata
  instead of a hard-coded string

### Removed

- `setup.py` superseded by `pyproject.toml` (file retained for reference during
  transition; will be removed in v1.0)
- `VERSION.txt` superseded by hatch-vcs dynamic versioning

______________________________________________________________________

## [0.1.0] — 2025-07-28

### Added

- Initial package skeleton: `writwist/__init__.py` with `__version__ = "0.1.0"`
- `setup.py` with dependency declarations
- `requirements.txt` listing runtime dependencies
- `README.md` describing planned transliteration features
- `LICENSE` (Apache-2.0)
- `build.sh`, `dist.sh`, `install.sh`, `publish.sh` helper scripts
