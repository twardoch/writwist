# Writwist: Intelligent Transliteration Metapackage

**Writwist** is a Python metapackage for transliterating text between writing systems.
It bundles language detection, [Aksharamukha](https://aksharamukha.appspot.com/)-based
script conversion, and HarfBuzz text shaping so you don't have to wire up multiple
libraries yourself.

> **Status:** Pre-release (v0.1.x). Core transliteration API planned for v1.0.

```bash
pip install writwist           # lightweight core
pip install writwist[full]     # all engines
```

______________________________________________________________________

## What it does

- **Language identification** — automatic script/language detection via fastText or lumi-language-id
- **Script conversion** — 100+ scripts via Aksharamukha (Indic, Semitic, European, romanisation schemes)
- **Orthographic rules** — vowel sounds, consonant clusters, and language conventions respected
- **Text shaping** — HarfBuzz ensures correct glyph positioning for Indic and Arabic scripts

## Who it is for

- **Developers** adding transliteration to apps, CMS, search engines, or data pipelines
- **Linguists and researchers** working with multilingual corpora
- **Content creators** making text accessible across linguistic communities

______________________________________________________________________

## Installation

```bash
pip install writwist           # langcodes + yaplon (no heavy deps)
pip install writwist[full]     # + aksharamukha, fasttext-langdetect, uharfbuzz
```

### Optional extras

| Extra             | Packages added                            |
| ----------------- | ----------------------------------------- |
| `detection`       | `fasttext-langdetect`, `lumi-language-id` |
| `transliteration` | `aksharamukha`, `lxml`                    |
| `shaping`         | `uharfbuzz`                               |
| `full`            | all three above                           |

______________________________________________________________________

## CLI (planned for v1.0)

```bash
# Hindi Latin → Devanagari
writwist "meraa naam jules hai" --from hi-Latn --to hi-Deva
# → मेरा नाम जूल्स है

# Auto-detect source
writwist "Hello world" --to Tamil
# → ஹலோ வர்ல்ட்

# Version
writwist --version
```

## Python API (planned for v1.0)

```python
# Full API requires: pip install writwist[full]
from writwist import transliterate, detect_language  # noqa: F401

text = "namaste duniya"
lang = detect_language(text)                 # "hi-Latn"
result = transliterate(text, to="hi-Deva")  # "नमस्ते दुनिया"
```

______________________________________________________________________

## Development

```bash
git clone https://github.com/twardoch/writwist.git
cd writwist
uv run --with pytest pytest tests/ -v   # run tests (no heavy deps needed)
```

### Running tests

```bash
uv run --with pytest pytest tests/ -v
```

All tests pass without the optional heavy dependencies.

### Linting

```bash
uvx ruff check src tests
uvx ruff format src tests
```

______________________________________________________________________

## Architecture

```
writwist/
├── src/writwist/
│   ├── __init__.py    # version + __all__
│   └── __main__.py    # CLI stub (--version flag)
├── tests/
│   └── test_writwist.py
├── docs/              # Jekyll site (Just the Docs)
├── pyproject.toml     # hatchling + hatch-vcs
└── requirements.txt   # legacy (superseded by pyproject.toml extras)
```

### Dependencies

| Package               | Role                                     | License    |
| --------------------- | ---------------------------------------- | ---------- |
| `langcodes`           | BCP 47 language tag parsing              | MIT        |
| `yaplon`              | Data format utilities                    | MIT        |
| `aksharamukha`        | Script conversion engine (100+ scripts)  | AGPL-3.0   |
| `fasttext-langdetect` | Fast language identification (176 langs) | MIT        |
| `lumi-language-id`    | Alternative language detector            | MIT        |
| `uharfbuzz`           | HarfBuzz text shaping bindings           | Apache-2.0 |
| `lxml`                | XML/HTML processing for Aksharamukha     | BSD        |

______________________________________________________________________

## License

Apache License 2.0. See [LICENSE](LICENSE).
Dependencies use their own licenses (see table above).

______________________________________________________________________

*Author: Adam Twardoch ([adam+github@twardoch.com](mailto:adam+github@twardoch.com))*
*Docs: [twardoch.github.io/writwist](https://twardoch.github.io/writwist/)*
*Source: [github.com/twardoch/writwist](https://github.com/twardoch/writwist/)*
