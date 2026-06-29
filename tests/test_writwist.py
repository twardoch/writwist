# this_file: tests/test_writwist.py
"""Smoke tests for the writwist package.

These tests verify that the package is importable, exposes a valid version
string, and that the CLI entry point is callable — without requiring any of
the optional heavy dependencies (aksharamukha, fasttext, etc.).
"""

from __future__ import annotations

import sys
from importlib import import_module


def test_package_importable() -> None:
    """writwist is importable as a top-level package."""
    mod = import_module("writwist")
    assert mod is not None, "writwist package must be importable"


def test_version_is_non_empty_string() -> None:
    """__version__ is a non-empty string."""
    import writwist

    assert isinstance(writwist.__version__, str), "__version__ must be a str"
    assert len(writwist.__version__) > 0, "__version__ must not be empty"


def test_version_looks_like_semver() -> None:
    """__version__ contains at least one dot (e.g. '0.1.0' or '2.7.5')."""
    import writwist

    assert "." in writwist.__version__, (
        f"__version__ '{writwist.__version__}' does not look like a version number"
    )


def test_cli_entrypoint_importable() -> None:
    """The CLI entry-point function ``cli`` is importable and callable."""
    from writwist.__main__ import cli

    assert callable(cli), "writwist.__main__.cli must be callable"


def test_cli_version_flag(capsys: object) -> None:
    """``writwist --version`` prints a version line and exits 0."""
    import writwist
    from writwist.__main__ import cli

    sys.argv = ["writwist", "--version"]
    try:
        cli()
    except SystemExit as exc:
        assert exc.code == 0, "--version must exit with code 0"

    captured = capsys.readouterr()  # type: ignore[attr-defined]
    assert writwist.__version__ in captured.out, (
        "--version output must contain the version string"
    )
