# Catweb Builder and File.rbx

This is a reusable `catweb-builder` skill for modifying, creating or debugging Roblox Catweb pages. There is a Python helper for file.rbx text format supplied with the original Catweb Export.

Credits to file.rbx owner for Text Encoder/Decoder which you can find on https://catweb.dev/file.rbx.

## All Included files

| File | What it does |
| --- | --- |
| `SKILL.md` | Tells AI Agent Catweb's general instructions, workflow, JSON, scripting rules, guidance and requirements for validation.|
| `agents/openai.yaml` | For ChatGPT configs. |
| `scripts/file_rbx_codec.py` | Text encoder to prevent text from tagging. From file.rbx |
| `references/codec-table.json` | Extracted decoder character to tokens from file.rbx script. |
| `references/file-rbx-native-script.json` | Native original untouched script from file.rbx catweb.. |
| `references/catweb-catalog.json` | All variants and possible styling, UI, attributes and more from catweb. Last updated: 18 Dec 2026. |
| `references/source-export.json` | Native original untouched script fetched from Cloudflar CDN Sourcing. |
| `references/format-notes.md` | Codec caveats, integration notes, and the optional CloudflarDomains design recipe. |

Helper, reference files are included and listed above. Extract before running commands below.

## Run the helper locally

Keep package's `scripts` as well as `reference` dir's together. Run commands from the package root, or replace script path with absolute path. Not relative.

Encode your UTF-8 text (via file.rbx):

```bash
python3 scripts/file_rbx_codec.py encode input.txt -o encoded.txt
```

Decode numeric text (via file.rbx):

```bash
python3 scripts/file_rbx_codec.py decode encoded.txt -o decoded.txt
```

Encode JSON with support for Unicode values:

```bash
python3 scripts/file_rbx_codec.py encode page.json --json -o page-encoded.txt
```

Decode and check that the result is valid JSON:

```bash
python3 scripts/file_rbx_codec.py decode page-encoded.txt --json -o page-decoded.json
```

Use `-` as the input or output path for standard input or output. Invalid inputs will produce error messages and exit with code 2.

JSON encoding parses the input and serialises the compact ASCII into JSON. These unicode values are then represented by JSON escapes. Parsed values are preserved with original formatting. Duplicate object keys will not be preserved. Decoding with the `--json` flag validates the JSON and writes the decoded text without reformatting it.

