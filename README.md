# Bhasha Story Writer

Short story and video scripts written **naturally in each language**, not translated. Made for folk tales, Shorts, Reels and narration.

It is a set of small language guides, a skill for Claude and other AI agents, and a few tools to check a script. *Bhasha* means "language".

## Languages

| Language | Guide | Sample story | Checked by a native speaker |
|---|---|---|---|
| Hindi हिन्दी | [guide](languages/hi/guide.md) | [story](languages/hi/story.md) | not yet |
| English | [guide](languages/en/guide.md) | [story](languages/en/story.md) | not yet |
| Bengali বাংলা | [guide](languages/bn/guide.md) | [story](languages/bn/story.md) | not yet |
| Odia ଓଡ଼ିଆ | [guide](languages/or/guide.md) | [story](languages/or/story.md) | not yet |
| Tamil தமிழ் | [guide](languages/ta/guide.md) | [story](languages/ta/story.md) | not yet |

**These guides were written with AI help.** Words and proverbs were compared with free dictionaries and old books, but only a native speaker can say if a story sounds right. Please check before you publish a script. Want to help? See [CONTRIBUTING.md](CONTRIBUTING.md). Next languages: [LANGUAGES.md](LANGUAGES.md).

Each guide has: spoken words instead of bookish ones, respect words, common grammar mistakes, story openings, humour, proverbs with their source, endings, and spelling for a narrator voice.

All five stories are the same tale, a crow and a pot, so you can compare how each language tells it.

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
python tools/new_language.py mr Marathi मराठी              start a new language
python tools/validate.py                                   is every language folder complete?
```

Downloads: Odia about 70 MB, Bengali 40, Tamil 130, Hindi 170. For English only example sentences are used, because its dictionary is 3.4 GB.

## What it cannot do

- It cannot promise perfect writing. Small languages have small dictionaries.
- "Unknown word" is a hint, not a mistake. Spoken Tamil, for example, is rarely in dictionaries.
- It does not make voices or videos.

## Licence

Guides, stories and tools: [MIT](LICENSE). Downloaded data keeps its own licence: [DATA_LICENSES.md](DATA_LICENSES.md).
