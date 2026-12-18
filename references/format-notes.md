# Evidence and limits

This package rebuilds a general skill from the user's supplied all-items export and CloudflarDomains summary. It is not a verbatim recovery of the November skill. The export contains 24 distinct class strings (including specialized button variants), 12 event IDs, and 100 action IDs. Templates may be unfilled; do not invent values or assume every field is mandatory from one export.

## File.rbx table and framing

The script initializes `o!chars` by concatenating three strings, splitting on a literal space, inserting a space as entry 1, and changing entry 6 to `%%`. Its numeric sequence lists positive integers without digit zero through 499. Only the first 220 codes have matching character tokens; the final defined code is 264 (newline).

The helper preserves raw tokens in codec-table.json and uses these logical interpretations: raw `\{` -> `{`, raw `\}` -> `}`, raw `%%` -> `%`. These interpretations follow the apparent Catweb interpolation/replacement escaping intent; confirm them in Catweb before claiming exact runtime equivalence. A raw backslash remains a backslash. No general backslash unescaping is applied. The table includes two `!!` placeholder tokens; decoding their codes yields the literal pair, while canonical encoding of two exclamation marks uses the single `!` code twice. Therefore not every valid payload is canonical and re-encoding a decoded payload need not preserve its exact bytes.

The original native encoder uses form feed U+000C and vertical tab U+000B as internal sentinels, strips them from input, and eventually deletes unsupported characters. The helper intentionally rejects unsupported characters rather than emulating these lossy operations. It encodes in one pass and decodes strict zero-delimited tokens, avoiding cascaded string substitutions. No live runtime equivalence test has been performed.

Examples based on the extracted table:

| Text | Encoded text |
| --- | --- |
| `A` | `0310` |
| `AB` | `0310320` |
| single space | `010` |
| `%` | `060` |
| `{}` | `0160180` |
| empty string | empty string |

Raw text supports only this table, including Latin letters, digits, punctuation, selected extended Latin characters, and newline. Emoji, most non-Latin scripts, tabs, and carriage returns are unsupported. JSON mode parses JSON and serializes with `ensure_ascii=True`, so unsupported Unicode characters survive as JSON escapes. Use the decoded JSON as JSON to recover those characters.

Neither the export nor a `.rbx` address establishes a binary file header, network retrieval protocol, or generic Roblox Studio codec. Do not invent one.

## Native integration cautions

The source labels functions `e` and `d` in lowercase, despite comments mentioning uppercase. Both use a `data` parameter. They rely on initialization in a website-loaded event. The code includes inconsistent variable-reference spelling, including `{o!nums}` in a destination slot; preserve provenance and identify uncertainty before changing it. One short Wait conditional does not guarantee initialization completion.

The raw export includes duplicate IDs between UI objects and blocks, and its File.rbx script omits some fields found on other examples. Keep raw provenance unchanged and generate collision-free IDs and complete fields for the actual target page. No Catweb import test was performed here.

## Historical CloudflarDomains recipe

Apply only when requested: warm dark #14110f background, orange #f6821f accent, rounded panels, Gotham Regular/Medium, no gradients or heavy bold text. Use top-only translucent ellipses for light. Increase panel transparency downward: nav 0.86, search 0.89, cards 0.94; stroke transparency 0.55, 0.62, 0.78. Add rounded white top sheens at 0.92, 0.94, 0.965 transparency. Avoid bottom glows.

Layout: pill navigation, restrained headline/subtitle, search pill, three sample domain cards. Approximate pixel sizes: headline 34, price 28, brand/subtitle 15, buttons/body 13–14. Sample domains and prices are placeholders. Search/checkout require actual native actions before being described as functional.

Animate a full-screen cover fading out while sections tween from offset positions with staggered Wait actions; finally hide the cover. Include a static fallback. Optional top-glow breathing and card hover tweens must be separate from required behavior. `Outline Color` and `Outline Transparency` were found in prior documentation but remain unconfirmed in practice. Tween timing and the final page's actual import remain unverified.

Prior community documentation was identified as Mailo037/catweb-docs, files game/UIGPT.md, game/JSONScript.md, game/CatDocs.md, and tools/validate.js. Those files were not fetched or independently verified for this reconstruction. Fetch primary documentation if a new unsupported feature is needed.

DataStoring was mentioned in prior work, but no full API contract was supplied here. Ask for actual documentation or an existing working integration before generating persistence calls; do not invent methods.
