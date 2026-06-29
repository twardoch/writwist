# this_file: src/writwist/__init__.py
"""Writwist: intelligent transliteration metapackage.

Converts text between writing systems, handling language detection,
Aksharamukha-based script conversion, and text shaping for proper
display of Indic, Arabic, and Cyrillic scripts.

Typical usage::

    from writwist import __version__
    print(__version__)

Full transliteration API (requires ``writwist[full]``)::

    # Not yet implemented — planned for v1.0
    # from writwist import transliterate, detect_language
"""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

try:
    __version__: str = version("writwist")
except PackageNotFoundError:  # pragma: no cover
    # Package is not installed (e.g. running directly from source tree)
    __version__ = "0.0.0"

__all__: list[str] = ["__version__"]
