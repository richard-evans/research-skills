# Voice profiles: measuring and matching an author

A profile records how one author writes, as measured rates rather than
impressions. Rules distilled from many papers generalise better than
imitation of a few, and a profile holds no text from the papers, so it can
be shared without redistributing them.

## Building a profile

1. Collect 5 to 20 papers where the person was the lead writer (usually
   first-author papers). Co-authored papers mix voices. Theses follow
   their own conventions, so measure them separately.
2. Run the script (needs `pdftotext` from poppler for PDFs):

   ```bash
   python3 scripts/voice_profile.py papers/*.pdf --label "first-author" > first.md
   python3 scripts/voice_profile.py field/*.pdf  --label "field baseline" > field.md
   ```

   A baseline of recent papers from the target journal or the author's
   group shows which habits are personal and which belong to the field.
3. Read both reports and write `profiles/<name>-<field>.md`, using
   `profiles/evans-condensed-matter.md` as the template:
   - a table of the key numbers (sentence length and spread, share of
     short sentences, "we" against passive, punctuation, top openers, the
     words the author overuses relative to the baseline)
   - rules in plain language that follow from the numbers ("passive for
     procedures, 'we' for findings", "However always takes a comma")
   - connectors grouped by measured frequency (workhorse, regular,
     occasional, almost never)
   - spelling variant, by venue if it changes
   - registers the author writes in (article, letter, commentary)
4. Do not paste sentences from the papers into the profile. Describe
   patterns with short skeletons ("To determine X, we...").

The numbers are heuristic. Equations, captions and references are
stripped by simple rules, and the passive count is an approximation, so
compare rates between corpora rather than treating them as exact.

## Applying a profile

- Target the measured rates, not the extremes. If the author opens 14 %
  of sentences with a connector, a draft at 30 % is wrong even if every
  connector is on the list.
- Use the author's workhorse connectors at roughly their measured rates.
  Treat anything in "almost never" as banned for that author.
- Match the voice split ("we" against passive) by section: methods take
  more passive, introduction and conclusions more "we".
- After drafting, run the script on the draft and compare it with the
  profile. Large differences in sentence length, connector rate or the
  "we"/passive balance are the first things to fix.
- The discipline and journal conventions still win where they conflict
  with the profile (`disciplines.md`).
