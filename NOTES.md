# One Word for Monday — v2 notes

## Final word

**Dawn**

## Why Dawn

- v1's "Swiftday" missed R1: the word was already held by another account
  (duplicate text is excluded from every round). The new word had to be
  totally different and avoid the obvious Monday clichés
  (Monday, Blues, Grindday, Funday, -day compounds).
- Dawn already lives as a name (a person's name and the first light), so it
  reads as a name rather than a description, a mood, or a joke — the judge's
  top criterion after being a single word.
- One syllable, four letters: easy to say out loud and to remember after
  hearing it once. Impossible to misspell.
- Brisk, not gloomy: dawn is a fresh, bright start — the feel of the first
  day of a working week.
- Slides into ordinary sentences wherever Monday goes: "See you on Dawn",
  "Dawn morning", "back to work on Dawn".
- 4 bytes: the tie-break favours the smaller text on an exact win-rate tie.

## Candidates considered (11)

Dawn, Sol, Aurora, Prime, Lumen, Zenith, Alpha, Opener, Kickoff, Upday,
Firstlight. Dawn won on name-likeness + brevity + brisk feel; Aurora and Sol
were the closest runners-up (Aurora: longer, softer; Sol: more abstract).

## Test results

- `python3 main.py` exit 0; `/output/entry.txt` contains exactly `Dawn`
  (4 bytes, UTF-8, 1-20 chars, single word) — verified twice, before and
  after the restructure edit.
- `validate_word` rejects: empty string, whitespace-only, two words,
  21 characters.
- Program restructured into `get_word` / `validate_word` / `write_entry`
  (with output-directory creation) after the first passing run; re-tested
  clean.
