---
layout: default
title: Home
nav_order: 1
---

# Writwist

**Intelligent transliteration metapackage for Python.**

Writwist converts text between writing systems by bundling language detection,
[Aksharamukha](https://aksharamukha.appspot.com/)-based script conversion, and
HarfBuzz text shaping for correct display of Indic, Arabic, and Cyrillic scripts.

```bash
pip install writwist          # core
pip install writwist[full]    # all engines (aksharamukha, fasttext, uharfbuzz)
```

> **Status:** Pre-release (v0.1.x). Core transliteration API is planned for v1.0.

______________________________________________________________________

## Supported script pairs

Writwist delegates to Aksharamukha, which covers 100+ scripts including:

| Family          | Scripts                                                             |
| --------------- | ------------------------------------------------------------------- |
| Indic (Brahmic) | Devanagari, Bengali, Tamil, Telugu, Kannada, Malayalam, Gujarati, … |
| Semitic         | Arabic, Hebrew, Syriac                                              |
| European        | Latin (all variants), Cyrillic, Greek, Armenian, Georgian           |
| East Asian      | IPA, romanisation schemes (Hepburn, Pinyin, …)                      |

______________________________________________________________________

## Installation

```bash
pip install writwist           # lightweight core + langcodes
pip install writwist[full]     # adds aksharamukha, fasttext-langdetect, uharfbuzz
```

### Extras breakdown

| Extra             | What it adds                                                      |
| ----------------- | ----------------------------------------------------------------- |
| `detection`       | `fasttext-langdetect`, `lumi-language-id` — automatic language ID |
| `transliteration` | `aksharamukha`, `lxml` — script conversion engine                 |
| `shaping`         | `uharfbuzz` — text shaping for Indic/Arabic rendering             |
| `full`            | all three extras above                                            |

______________________________________________________________________

## CLI usage (planned for v1.0)

```bash
# Latin Hindi → Devanagari
writwist "meraa naam jules hai" --from hi-Latn --to hi-Deva
# → मेरा नाम जूल्स है

# Auto-detect source script
writwist "Hello world" --to Tamil
# → ஹலோ வர்ல்ட்

# Show version
writwist --version
```

______________________________________________________________________

## Python API (planned for v1.0)

```python
from writwist import transliterate, detect_language  # noqa: F401 (not yet available)

text = "namaste duniya"
lang = detect_language(text)          # "hi-Latn"
result = transliterate(text, to="hi-Deva")  # "नमस्ते दुनिया"
```

______________________________________________________________________

## Language detection accuracy

Auto-detection relies on [fastText](https://fasttext.cc/) (176 languages) and
[lumi-language-id](https://github.com/kbatsuren/lumi-language-id). Short strings
(\<10 chars) may mis-detect — supply explicit `--from` tags when accuracy matters.

______________________________________________________________________

## Text shaping

Complex scripts (Devanagari, Arabic, Tamil) require *shaping*: adjacent glyphs
influence each other's rendered form. Writwist uses
[uharfbuzz](https://github.com/harfbuzz/uharfbuzz) (Python bindings for HarfBuzz)
to produce correctly shaped output for rendering pipelines.

______________________________________________________________________

## License

Apache License 2.0. Dependencies carry their own licenses (Aksharamukha: AGPL-3.0,
langcodes: MIT, fasttext-langdetect: MIT, uharfbuzz: Apache-2.0).

______________________________________________________________________

*Author: [Adam Twardoch](https://github.com/twardoch)*
