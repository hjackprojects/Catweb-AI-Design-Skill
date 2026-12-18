# Catweb Builder and File.rbx

This is a reusable `catweb-builder` skill for modifying, creating or debugging Roblox Catweb pages. There is a Python helper for file.rbx text format supplied with the original Catweb Export.

Credits to file.rbx owner for Text Encoder/Decoder which you can find on https://catweb.dev/file.rbx.

## Command Guide

Catweb Commands will be shown like this, $catwebbuild <command> [config] <user_input>

All Commands:

```$catwebbuild encodetext [file/output] hello world```
**DEFAULT: output**

This command uses file.rbx text encoder to encode UTF-8 Text to Numbers,

```$catwebbuild decodetext [file/output] 0310320```
**DEFAULT: output**

This is a reversal command to encodetext, decodes the numbers from file.rbx text decoder into text, example: 0310320 -> hello world.

```$catwebbuild build [encodetxt/defaulttxt] Create a landing page```
**DEFAULT: defaulttxt**

Catweb builds creates a JSON file on the fly based on your specifications, the configurations are: **Encodetxt** and **Defaulttxt**, Encodetxt encodes all text generated into file.rbx numbers, and injects a file.rbx text encoder/decoder and decodes the text on runtime. To prevent filters.

_PLEASE CHECK YOUR OWN TEXT, SIMPLE FILTERING RULES ARE IN PLACE TO PREVENT SWEARS, OR TEXT THAT VIOLATES ToS, IF YOU ARE SCARED, PLEASE USE DEFAULTTXT CONFIG._

DefaultTxt does not use file.rbx encoded, instead, it adds the text directly to JSON, which may be filtered by Roblox's stupid AI Moderation.

```$catwebbuild plan [skipquestioning/none] Plan a landing page```
**DEFAULT: none**

This is like build, however, your AI plans your specified page first and asks you questions to plan before creating your page. You can ofcourse ask the AI to skip the questioning and plan by itself but entering no config.

```$catwebbuild validatejson [none] {...}```
**DEFAULT: none**

Validates supplied catweb JSON and explains the findings. No configs for this one.

```$catwebbuild fix [none] {...}```
**DEFAULT: none**

It will inspect your JSON, find the problems and errors within your code, validate your JSON, and reply with a file and will explain problems.

```$catwebbuild convert [none] <!DOCTYPE HTML><html><head><title>hi</title></head></html>```
**DEFAULT: none**

Converts HTML, CSS, JS into scripts, you can compile only a page. Some JS functions are not allowed, and your AI might ask you to replace or remove them. There are no configs for this command.

```$catwebbuild help```
_hi i need help_

Literally shows you what I just wrote down, but nevermind I just don't exist do I, and you need your AI to tell for you. okay. I get it.. >:(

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

