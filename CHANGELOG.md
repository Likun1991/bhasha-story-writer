# Changes

## 0.4.0 (2026-12-24)
- All 22 official languages of India. New: Sanskrit, Konkani, Sindhi, and as first drafts Dogri, Kashmiri, Manipuri, Santali and Bodo.
- New status "draft": the skill, the chat instructions and `check_script.py` warn that a native speaker must correct the script first.
- `check_script.py` reads Meetei Mayek and Ol Chiki letters and sentence marks.

## 0.3.0 (2026-12-24)
- Six more languages: Kannada, Assamese, Urdu, Nepali, Maithili, Bhojpuri. Not checked by native speakers yet; there is no free dictionary for the last two.
- Works in ChatGPT and Codex as well as Claude: `plugin.json`, `.agents/plugins/marketplace.json`, `AGENTS.md`, and the folder `chat/` with one file to upload in the browser.
- `check_script.py` reads Urdu sentence marks and points at Bengali র in Assamese. `get_data.py` can take only the first part of a very big file.

## 0.2.0 (2026-12-24)
- Five more languages: Marathi, Telugu, Gujarati, Punjabi, Malayalam. Not checked by native speakers yet.
- `get_data.py` waits and tries again when the Wikimedia server is busy, and counts real spellings faster.

## 0.1.0 (2026-12-24)
- First version: Hindi, English, Bengali, Odia, Tamil. No language checked by native speakers yet.
- Story rules, one tale in five languages, skill for AI agents, tools for data, lookup, checking and adding languages.
