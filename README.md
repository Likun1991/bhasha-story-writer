# Bhasha Story Writer

Short story and video scripts written **naturally in each language**, not translated. Made for folk tales, Shorts, Reels and narration.

It is a set of small language guides, a skill that works in **Claude and ChatGPT**, and a few tools to check a script. *Bhasha* means "language".

## Languages

| Language | Guide | Sample story | Checked by a native speaker |
|---|---|---|---|
| Hindi हिन्दी | [guide](languages/hi/guide.md) | [story](languages/hi/story.md) | not yet |
| English | [guide](languages/en/guide.md) | [story](languages/en/story.md) | not yet |
| Bengali বাংলা | [guide](languages/bn/guide.md) | [story](languages/bn/story.md) | not yet |
| Odia ଓଡ଼ିଆ | [guide](languages/or/guide.md) | [story](languages/or/story.md) | not yet |
| Tamil தமிழ் | [guide](languages/ta/guide.md) | [story](languages/ta/story.md) | not yet |
| Marathi मराठी | [guide](languages/mr/guide.md) | [story](languages/mr/story.md) | not yet |
| Telugu తెలుగు | [guide](languages/te/guide.md) | [story](languages/te/story.md) | not yet |
| Gujarati ગુજરાતી | [guide](languages/gu/guide.md) | [story](languages/gu/story.md) | not yet |
| Punjabi ਪੰਜਾਬੀ | [guide](languages/pa/guide.md) | [story](languages/pa/story.md) | not yet |
| Malayalam മലയാളം | [guide](languages/ml/guide.md) | [story](languages/ml/story.md) | not yet |
| Kannada ಕನ್ನಡ | [guide](languages/kn/guide.md) | [story](languages/kn/story.md) | not yet |
| Assamese অসমীয়া | [guide](languages/as/guide.md) | [story](languages/as/story.md) | not yet |
| Urdu اردو | [guide](languages/ur/guide.md) | [story](languages/ur/story.md) | not yet |
| Nepali नेपाली | [guide](languages/ne/guide.md) | [story](languages/ne/story.md) | not yet |
| Maithili मैथिली | [guide](languages/mai/guide.md) | [story](languages/mai/story.md) | not yet |
| Bhojpuri भोजपुरी | [guide](languages/bho/guide.md) | [story](languages/bho/story.md) | not yet |
| Sanskrit संस्कृतम् | [guide](languages/sa/guide.md) | [story](languages/sa/story.md) | not yet |
| Konkani कोंकणी | [guide](languages/kok/guide.md) | [story](languages/kok/story.md) | not yet |
| Sindhi سنڌي | [guide](languages/sd/guide.md) | [story](languages/sd/story.md) | not yet |
| Dogri डोगरी | [guide](languages/doi/guide.md) | [story](languages/doi/story.md) | **first draft** |
| Kashmiri کٲشُر | [guide](languages/ks/guide.md) | [story](languages/ks/story.md) | **first draft** |
| Manipuri ꯃꯤꯇꯩꯂꯣꯟ | [guide](languages/mni/guide.md) | [story](languages/mni/story.md) | **first draft** |
| Santali ᱥᱟᱱᱛᱟᱲᱤ | [guide](languages/sat/guide.md) | [story](languages/sat/story.md) | **first draft** |
| Bodo बर' | [guide](languages/brx/guide.md) | [story](languages/brx/story.md) | **first draft** |

These are all 22 official languages of India, plus English and Bhojpuri.

**First draft** means: do not publish a script in this language until a native speaker has corrected it. There was too little free writing to check with.

**These guides were written with AI help.** Words and proverbs were compared with free dictionaries and old books, but only a native speaker can say if a story sounds right. Maithili and Bhojpuri are the least certain, because there is no free dictionary for them. Please check before you publish a script. Want to help? See [CONTRIBUTING.md](CONTRIBUTING.md). Next languages: [LANGUAGES.md](LANGUAGES.md).

Each guide has: spoken words instead of bookish ones, respect words, common grammar mistakes, story openings, humour, proverbs with their source, endings, and spelling for a narrator voice.

All twenty-four stories are the same tale, a crow and a pot, so you can compare how each language tells it.

## Use it in the browser (ChatGPT or Claude, no programming)

Upload one file, [bhasha-guides.md](chat/bhasha-guides.md), to a ChatGPT or Claude project and paste a short instruction. The steps are in [chat/README.md](chat/README.md).

## Use it with ChatGPT and Codex

With the Codex command line tool:

```
codex plugin marketplace add Likun1991/bhasha-story-writer
codex plugin add bhasha-story-writer@bhasha
```

Then ask: *"Use bhasha-story-writer to write a 60-second folk tale about a clever goat in Odia and Hindi."* Name the skill in your question, because Codex picks skills by name.

Or open this repo's folder in Codex: it reads [AGENTS.md](AGENTS.md) by itself.

## Use it with Claude Code

In Claude Code:

```
/plugin marketplace add Likun1991/bhasha-story-writer
/plugin install bhasha-story-writer@bhasha
```

From a folder on your computer: `claude --plugin-dir PATH/TO/bhasha-story-writer`

Then ask: *"Write a 60-second folk tale about a clever goat in Odia and Hindi."*

## Tools

Python 3.9 or newer. Nothing to install.

```
python tools/get_data.py or                                free word data for Odia, into data/ (not part of the repo)
python tools/lookup.py or ମାଠିଆ                            is this a real word?
python tools/lookup.py hi --english pot                    find a word by its English meaning
python tools/check_script.py or script.txt --seconds 60    length, long sentences, mixed respect, bookish words, unknown words
python tools/new_language.py tcy Tulu ತುಳು                     start a new language
python tools/validate.py                                   is every language folder complete?
python tools/build_chat_files.py                           make the files in chat/ again after a change
```

Downloads in MB: Bengali 40, Odia 70, Punjabi 75, Gujarati 90, Malayalam 95, Marathi 100, Tamil 130, Hindi 170, Telugu 205, Kannada 110, Assamese 160, Urdu 125, Nepali 80, Maithili 15, Bhojpuri 20, Sanskrit 300, Konkani 15, Sindhi 70, Kashmiri 20, Manipuri 10, Santali 35. For Dogri and Bodo there is no free word data. For English only example sentences are used, because its dictionary is 3.4 GB.

## What it cannot do

- It cannot promise perfect writing. Small languages have small dictionaries.
- "Unknown word" is a hint, not a mistake. Spoken Tamil, for example, is rarely in dictionaries.
- It does not make voices or videos.

## Licence

Guides, stories and tools: [MIT](LICENSE). Downloaded data keeps its own licence: [DATA_LICENSES.md](DATA_LICENSES.md).
