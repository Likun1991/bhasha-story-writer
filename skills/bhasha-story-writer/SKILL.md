---
name: bhasha-story-writer
description: Writes short story and video scripts natively in many languages (Hindi, English, Bengali, Odia, Tamil, Marathi, Telugu, Gujarati, Punjabi, Malayalam, Kannada, Assamese, Urdu, Nepali, Maithili, Bhojpuri, Sanskrit, Konkani, Sindhi, Dogri, Kashmiri, Manipuri, Santali, Bodo) with natural spoken style, right respect words, local jokes, sourced proverbs and strong endings. Use when asked for a story, folk tale, Short or Reel script, narration or dialogue in one of these languages, for the same story in several languages, to check or fix such a script, or to add a language.
---

# Bhasha Story Writer

Files are two folders up from this one, at the root of the repo.

1. Read `core/story-rules.md`.
2. Read `languages/CODE/guide.md` for **each** language you write in, and look at its `story.md` for the tone. Codes: hi, en, bn, or, ta, mr, te, gu, pa, ml, kn, as, ur, ne, mai, bho, sa, kok, sd, doi, ks, mni, sat, brx.
3. Ask only what you cannot guess: audience (for Bengali: India or Bangladesh), length, and who speaks. Take sensible defaults otherwise.
4. Write in the language directly. For several languages, agree on the scenes first, then write each one fresh: jokes and proverbs change, the scenes stay.
5. Save the script and run `python tools/check_script.py CODE FILE --seconds 60`. Fix what is real. Unknown words: `python tools/lookup.py CODE WORD`. If you cannot run code, check the script against sections 1 to 3 of the guide yourself, count the words, and say that no tool checked it.
6. Give the script, its length, and **what you are not sure of**. If the guide's status is "not checked", say that a native speaker must read the script before it is published. **Dogri, Kashmiri, Manipuri, Santali and Bodo are FIRST DRAFTS:** put "DRAFT: a native speaker must correct this" above every script in them, offer the same story in a stronger language, and never call it finished. Maithili and Bhojpuri are uncertain too: there is no free dictionary for them.

Rules:
- Use a proverb only from the guide's table, or with a source you can name. Never invent one.
- One respect level for each pair of characters.
- Old tales are free to retell in new words. Never copy modern books, films or other channels.
- No guide for the language? Say so. You can still write, but call it a draft, or offer to add the language with `tools/new_language.py`.
- When the user corrects a word, offer to add the correction to that language's guide.
