#!/usr/bin/env bash
# install.sh: Install writwist in editable mode
# writwist: Intelligent transliteration metapackage for converting text between writing systems

set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "=== Installing writwist (editable) ==="
uv pip install -e .
echo "=== Install complete ==="
