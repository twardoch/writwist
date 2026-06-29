# this_file: writwist/__init__.py
"""Writwist: intelligent transliteration metapackage.

Converts text between writing systems, handling language detection,
Aksharamukha-based script conversion, and text shaping for proper
display of Indic, Arabic, and Cyrillic scripts.
"""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

try:
    __version__: str = version("writwist")
except PackageNotFoundError:  # pragma: no cover
    __version__ = "0.1.0"

__all__: list[str] = ["__version__"]
