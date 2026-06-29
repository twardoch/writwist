# this_file: src/writwist/__main__.py
"""Command-line interface for writwist.

Entry point: ``writwist <text> [--from <lang>] [--to <lang>]``

Full CLI is planned for v1.0.  The current stub prints the version and
exits with a descriptive message so the package is at least functional
as an installed command.
"""

from __future__ import annotations

import sys

from writwist import __version__


def cli() -> None:
    """Run the writwist command-line interface.

    Parses ``--version`` / ``-V`` flags immediately; all other invocations
    print a "coming soon" notice until the transliteration API is wired up.

    Returns:
        None — exits via ``sys.exit`` when ``--version`` is requested.
    """
    args = sys.argv[1:]
    if args and args[0] in ("--version", "-V"):
        print(f"writwist {__version__}")
        sys.exit(0)

    if args:
        print(
            "writwist: transliteration CLI is planned for v1.0.\n"
            f"  Version: {__version__}\n"
            "  Install the full engine with: pip install writwist[full]",
            file=sys.stderr,
        )
        sys.exit(1)

    # No arguments — show brief help
    print(
        f"writwist {__version__} — intelligent transliteration metapackage\n"
        "Usage: writwist <text> [--from <lang>] [--to <lang>]\n"
        "Full CLI coming in v1.0.  Install engines: pip install writwist[full]"
    )


if __name__ == "__main__":  # pragma: no cover
    cli()
