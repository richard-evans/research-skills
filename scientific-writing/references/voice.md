# Voice: how the author sounds on the page

A voice has two halves. The **measured half** is a profile: sentence
length, "we" against passive, connector rates, hedging and spelling,
recorded as numbers from the author's own papers (`profiles/*.md`). The
**judgement half** is how the author tells what they did and what they
know, which no script measures. It is set out in sections 2 to 4 below and
holds for every author and every form, from a letter to a book chapter.

The default profile is `profiles/evans-condensed-matter.md`. Anyone with
their own profile in `profiles/` uses theirs instead, and the judgement
rules stay the same.

## 1. The measured half: profiles

### Applying a profile

- Target the measured rates, not the extremes. If the author opens 14 %
  of sentences with a connector, a draft at 30 % is wrong even if every
  connector is on the list.
- Use the author's workhorse connectors at roughly their measured rates.
  Treat anything in "almost never" as banned for that author.
- Match the voice split ("we" against passive) by section. Methods take
  more passive, introduction and conclusions more "we". A book chapter
  uses "I" for the author's own work (`forms.md`).
- After drafting, run `scripts/voice_profile.py` on the draft and compare
  it with the profile. Large differences in the spread of sentence
  lengths, connector rate or the "we"/passive balance are the first
  things to fix. Match the distribution of sentence lengths, not only its
  mean (`ai-tells.md`, Uniform rhythm).
- The discipline and journal conventions still win where they conflict
  with the profile (`disciplines.md`).

### Building a profile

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
   `profiles/evans-condensed-matter.md` as the template. It needs a table
   of the key numbers, rules in plain language that follow from the
   numbers ("passive for procedures, 'we' for findings"), connectors
   grouped by measured frequency, the spelling variant by venue, and any
   habits particular to the forms the author writes in.
4. Do not paste sentences from the papers into the profile. Describe
   patterns with short skeletons ("To determine X, we...").

The numbers are heuristic. Equations, captions and references are
stripped by simple rules, and the passive count is an approximation, so
compare rates between corpora rather than treating them as exact.

## 2. Memory, not record

The author's own experience (a calculation that went wrong, a referee who
was right, a method that only worked at low temperature) is told as a
person remembers it. Notes, logs, transcripts and old drafts tell you what
happened. Mine them for the events, decisions, surprises and lessons, then
put them away.

- **No calendar dates, file names, paths, run IDs, commit hashes or job
  numbers** in running text. "While finishing a paper", "an old report on
  the same method", "earlier versions are kept". A methods section that
  must record a software version or a dataset DOI is the exception, and
  the version goes where readers look for it.
- **No exact counts or measurements unless the number is the point.**
  "About three hundred kelvin too high", not "1712 K against 1388 K", when
  the story is the size of the error rather than its value. In a results
  paragraph the number usually is the point, and it stays.
- **One concrete detail per anecdote**, chosen because it carries the
  point. A story with five precise details reads as a log.
- **No validation or audit phrases.** Never "my own estimate, November
  2026", "one person's measurements", "as recorded in my notes", "in my
  words to the agent". The author owns the claim, and the reader judges it.
- **Quote the author's own notes or prompts rarely**, briefly, and only
  where the wording is the point. Prefer reported speech. Never quote
  something to prove that an event happened.
- **Never invent.** Memory-like phrasing compresses and generalizes what
  happened. It does not add events, feelings or results that the sources
  do not support. If a feeling is unknown, describe the situation and let
  the reader infer it.

## 3. Precision where readers expect it

Running text argues, and precision sits in the places built for it.
Figure captions stay exact (what is plotted, data source, fit forms,
whether data are synthetic). Tables, appendices and supplementary material
carry measured comparisons. Methods carry parameters, versions and
protocols. In a book, how-to boxes carry commands and dated versions. When
a sentence in the running text is heavy with numbers that are not its
point, move them to the caption or table and keep the claim.

## 4. Claims and ownership

- **Characters as subjects, actions as verbs.** "We chose the median" and
  "the anisotropy increases" make clear who did what. Keep the passive for
  procedures nobody needs to own.
- **Classic style** (Pinker). Write as if pointing at something the reader
  can see once it is shown. Treat the reader as intelligent, and do not
  hedge what the author knows from experience or the data show.
- **Hedge interpretation, once, where the uncertainty is.** Strong words
  only where the data earn them. Limitations stated plainly, as a property
  of the model or the measurement.
- **Feeling is allowed where the form allows it.** In a book or a
  commentary, irritation, relief or surprise carries an argument further
  than a timeline. In an article, surprise at a result is stated as a
  finding ("contrary to expectation").

## 5. Before and after

From the rewrite of a book chapter whose second draft was accurate and
passed every check in `ai-tells.md`, yet "read like an actual robot" and
"a mechanical account of history". The same faults appear in introductions
and referee responses that retell how a project went.

**Dates and audit trail**
- *Before:* "I met this myself on 3 November 2026, when the figures for a
  paper on an algorithm for long-range magnetic interactions looked, in my
  words to the agent, 'a bit messy compared with the original report
  figures' from a technical report of 2019."
- *After:* "I met this on a recent paper. Set beside the figures of an old
  report on the same method, my new ones looked messy, and I told the
  agent so in almost those words."

**Validation**
- *Before:* "…the same figure now takes one to two minutes of my time,
  depending on how complex it is (my own estimate, November 2026). … These
  are one person's measurements in one field…"
- *After:* "With an agent that knows my preferences, the same figure now
  takes a minute or two of my time."

**Forensic detail**
- *Before:* "The snapshot was taken at 30 K because at 300 K the thermal
  motion tilted the magnetic moments by about 35° and carried the feature
  of interest out of the frame within 30 ps."
- *After:* "At room temperature the magnetic structure wandered out of the
  picture, so the render came from a much colder run, and a caption
  drafted without that fact would have stated the wrong temperature with
  complete confidence."

**Stub link to a linked opening**
- *Before:* "…so facts of this kind are written down where the agent will
  read them. Colour needs the same care."
- *After:* "Facts of this kind have to be written down where the agent
  will find them." The next paragraph then opens: "Colour is the other
  place where a figure can fail its reader without anyone noticing."

**Chronicle to story**
- *Before:* "On 11 November, while redrafting the paper, I asked the agent
  to 'use the blue/gold theme for all the figures', to add bold Helvetica
  labels… When the last runs on 1024 nodes arrived on 13 November…"
- *After:* "The refinements came later, during an evening spent redrafting
  the paper, and each took a sentence. … One request, about the gap at the
  end of each axis, the agent misread, and my correction became the rule
  described earlier in this chapter. Only one change that evening touched
  the science."

**Closing the loop**
- *Added:* "Those decisions are what remain when the mechanical work goes,
  and they were always the part that mattered. Each figure in the gallery
  at the start of this chapter took minutes of my time, yet each still
  carries a judgement about what to show and whether it is true."
