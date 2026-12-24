# Help a language sound right

You do not need to know programming. You need to speak the language at home.

## Check a language (30 minutes)

1. Read `languages/CODE/story.md` **aloud**. Mark every place where you would say it differently.
2. Read the guide. Is a word old-fashioned, rude, or from another region? Is a proverb wrong or explained wrongly?
3. Send your notes with a GitHub issue ("Language check"), or change the file, run `python tools/build_chat_files.py`, and open a pull request.

"Draft" means that nobody should publish in this language yet. When one native speaker has corrected both files, it becomes "not checked".

A language becomes "checked" when two native speakers have read both files and their corrections are in. Then set `"status": "checked"` in `language.json`, add the names they want to show to `checked_by`, and change the status line in the guide.

## Add a language

1. `python tools/new_language.py CODE Name OwnName`
2. Fill `language.json`: letters of the script, respect words, bookish words.
3. Write the guide and tell the crow story fresh. Do not translate.
4. `python tools/get_data.py CODE`, then `python tools/check_script.py CODE languages/CODE/story.md`
5. `python tools/build_chat_files.py`, then `python tools/validate.py`

## Rules

- A proverb needs a source.
- Never copy from modern dictionaries, grammar books, films or other channels.
- Say it when you are not sure.
- Regional speech is welcome. Name the region; if it is very different, make a new folder.
