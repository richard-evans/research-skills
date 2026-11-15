# Book register: textbooks, practical guides and book chapters

Use this file when the task is a chapter of a single-author or edited book, a textbook, a practical guide, or
long-form explanatory writing such as lecture notes written as prose. It sits on top of `best-practice.md`,
the discipline conventions and the author's profile. `ai-tells.md` still applies in full.

A paper persuades a specialist who skims. A book chapter carries a general reader through an argument from
start to finish. The reader has chosen to read it, judges it by the quality of the argument and how well it fits
their own work, and never sees the footnotes of the author's working life. Most of the rules below follow from
that difference.

The method was developed on Chapter 10 of *Agentic AI for Scientists and Engineers* (November 2026). Its
second draft was accurate, metric-clean and passed every check in `ai-tells.md`, yet the author judged that it
"reads like an actual robot" and "a mechanical account of history" that "recalls oddly specific details". The
rules in sections 3 to 5 fix exactly those faults. They are not caught by the vocabulary or structure checks in
`ai-tells.md`, so they need their own.

## 1. What changes from the paper register

| | Paper | Book |
|---|---|---|
| Reader | specialist, skims, title-abstract-figures | general scientist or engineer, reads in order |
| Ending | given away in the abstract | the chapter has an arc and closes the loop to its opening |
| Author | "we" (or passive) | "I" for the author's own work and judgement; "we" only for author and reader together, rarely |
| Evidence | every claim cited or measured | the author's experience is told, not documented; literature still cited where it carries the point |
| Detail | exact numbers, dates of runs, versions | one concrete detail per anecdote; exact figures live in captions, tables and dated boxes |
| Reader address | none | the book's own rule (many books avoid "you" in running text and keep imperatives for exercises and how-to boxes) |
| Lists | rare | only inside boxes (key points, exercises, toolboxes) and appendices |

Everything in the author's profile about sentence rhythm, connector rate, punctuation and spelling still holds.

## 2. Workflow

1. **Plan the chapter to paragraph level and get it reviewed before writing prose.** Give the chapter's
   one-sentence point, its motivation (why this reader should care), its arc (section 3 here) and, for each
   paragraph, the point, the general idea of its opening sentence, the content, and the consequence it ends on.
   Write the link to the next paragraph as part of that paragraph's opening, not as a closing sentence.
2. **Mine the sources for substance, then put them away.** Transcripts, notes, logs and old drafts tell you what
   happened. Extract the events, the decisions, the surprises and the lessons. Do not carry their dates, file
   names, counts or exact wording into the prose (section 4).
3. **Draft whole paragraphs from the plan**, in the author's voice. Never transcribe the plan's bullets, and never
   build a paragraph by stringing the facts of a source together in order.
4. **Revise by rewriting, not patching.** When a paragraph reads as a chronicle, rewrite it from its point.
   Patching sentence by sentence keeps the chronicle's skeleton, which is the fault.
5. **Check** with `scripts/book_checks.py` and `scripts/voice_profile.py` (section 8), then read the chapter
   straight through once, as a reader would, and fix every join that jolts.

## 3. Story and arc

- **One arc per chapter.** Schimel's OCAR shape works for most chapters. The **Opening** is a hook the reader
  did not expect, such as a result, an image or a cost. The **Challenge** is the problem in the reader's own
  terms. The **Action** is the body of the chapter, and the **Resolution** is a worked example plus a short
  closing paragraph. ABDCE suits chapters that open on a scene.
- **Close the loop.** The last paragraph of the chapter returns to its opening (the same image, cost or
  question) and says what has changed. Readers remember the beginnings and ends of chapters.
- **Each section is a small story** (problem, what was done, what it means for the reader), not a catalogue of
  facts. If a section is a list of tips in prose, find the problem that ties them together and lead with it.
- **The roadmap is the arc, not a contents list.** One or two sentences give the thread ("from the tools to the
  standard and on to the judgement that remains"). Never "The chapter starts with…, then…, next…, followed by…".
- **SUCCES** (Schimel, after the Heaths) applies to every anecdote. Keep it simple, with one point. Let it be
  unexpected, so that something the reader would not guess is the reason to tell it. Make it concrete with one
  tangible detail, and credible because the author was there. Allow emotion: irritation, relief, unease and
  pleasure are legitimate and carry an argument further than a timeline. Above all, keep it a story, with a
  before, a turn and an after.

## 4. Memory, not record

The author's experience is told as a person remembers it.

- **No calendar dates in running text.** Write "a few weeks ago", "while finishing a paper", "late one evening",
  "an old report on the same method". Dated boxes for tool versions are the exception, because versions really
  do date.
- **No file names, paths, run IDs, commit hashes, job numbers or folder names** in running text. "Earlier
  versions are kept", not `archive-2026-11-11-pre-bluegold`.
- **No exact counts or measurements unless the number is the point.** "About three hundred kelvin too high", not
  "1712 K against 1388 K". "A handful of sentences", not "about a dozen sentences over ten days". Put precise
  values in captions and tables, where readers expect them.
- **One concrete detail per anecdote**, chosen because it carries the point. For a caption trap, the detail is
  that the render came from a colder run than any reader would assume. Not also the tilt angle, the time to leave
  the frame and the track length.
- **No validation or audit phrases.** Never "my own estimate, November 2026", "one person's measurements", "as
  recorded in my notes", "in my words to the agent", "the critique in the project file". The author owns the
  claim, and the reader judges it.
- **The author's own prompts and notes are quoted rarely, briefly, and only where the wording is the point**
  ("read like a robot", "more schematic and beautiful"). Clean their typos. Prefer reported speech ("I told the
  agent that the flow charts looked functional"). Never quote a prompt to prove an event happened.
- **Never invent.** Memory-like phrasing compresses and generalizes what happened. It does not add events,
  feelings or results that the sources do not support. If the author's feeling is unknown, describe the
  situation and let the reader infer it.

## 5. Flow: paragraphs and sentences

- **Old before new** (Gopen and Swan; Williams). Open each sentence with something the reader already holds and
  end with the new information. Most links between sentences then need no connector.
- **Stress position.** The important point goes at the end of the sentence and at the end of the paragraph.
- **Paragraphs end on a consequence**, such as what follows, what it costs, what changed or what the reader can
  now do. Never on a signpost to the next paragraph. Banned shapes include a short stub naming the next topic
  ("Colour needs the same care.", "Fitting needs the same division of labour.", "None of it is limited to
  graphs.", "The most striking change is in schematics.", "This matters most where…").
- **The link lives in the next paragraph's opening**, which picks up the old information: "Colour is the other
  place where a figure can fail its reader without anyone noticing."
- **Characters as subjects, actions as verbs.** "The agent redraws it" and "I chose the median" make clear who
  did what. Avoid "a redraw is produced" and "the median was selected as the statistic". The passive is still
  right for procedures nobody needs to own.
- **Classic style** (Pinker). Write as if pointing at something in the world that the reader can see once it is
  shown. Treat the reader as intelligent, and do not hedge on what the author knows from experience.
- **Vary the shape.** Not every paragraph is claim, three supports and a link. Some are three sentences long,
  some tell a story, and some turn on a single short sentence ("It did not."). Keep the profile's sentence
  numbers (for the shipped profile, a mean of about 21 words and a quarter of sentences of 12 words or fewer).
- **Short sentences carry turns and verdicts.** Use them where the argument pivots, not as decoration.

## 6. Precision where readers expect it

Running text is memory-like. Precision moves to the places built for it.

- **Figure captions** stay exact. They state what is plotted, the data source, the numbers, the fit forms and
  whether data are synthetic.
- **Toolbox or how-to boxes** keep commands, versions and dates.
- **Tables and appendices** carry measured comparisons.
- **References** are checked and cited where the literature carries the point. They are not a substitute for an
  argument.

## 7. Before and after (Chapter 10, drafts 2 and 3)

**Dates and audit trail**
- *Before:* "I met this myself on 3 November 2026, when the figures for a paper on an algorithm for long-range
  magnetic interactions looked, in my words to the agent, 'a bit messy compared with the original report
  figures' from a technical report of 2019."
- *After:* "I met this on a recent paper. Set beside the figures of an old report on the same method, my new
  ones looked messy, and I told the agent so in almost those words."

**Validation**
- *Before:* "…the same figure now takes one to two minutes of my time, depending on how complex it is (my own
  estimate, November 2026). … These are one person's measurements in one field…"
- *After:* "With an agent that knows my preferences, the same figure now takes a minute or two of my time."

**Forensic detail**
- *Before:* "The snapshot was taken at 30 K because at 300 K the thermal motion tilted the magnetic moments by
  about 35° and carried the feature of interest out of the frame within 30 ps."
- *After:* "At room temperature the magnetic structure wandered out of the picture, so the render came from a
  much colder run, and a caption drafted without that fact would have stated the wrong temperature with complete
  confidence."

**Stub link to a linked opening**
- *Before:* "…so facts of this kind are written down where the agent will read them. Colour needs the same care."
- *After:* "Facts of this kind have to be written down where the agent will find them." The next paragraph then
  opens: "Colour is the other place where a figure can fail its reader without anyone noticing."

**Chronicle to story**
- *Before:* "On 11 November, while redrafting the paper, I asked the agent to 'use the blue/gold theme for all the
  figures', to add bold Helvetica labels… When the last runs on 1024 nodes arrived on 13 November…"
- *After:* "The refinements came later, during an evening spent redrafting the paper, and each took a sentence.
  … One request, about the gap at the end of each axis, the agent misread, and my correction became the rule
  described earlier in this chapter. Only one change that evening touched the science."

**Closing the loop**
- *Added:* "Those decisions are what remain when the mechanical work goes, and they were always the part that
  mattered. Each figure in the gallery at the start of this chapter took minutes of my time, yet each still
  carries a judgement about what to show and whether it is true."

## 8. Checks before handing back

Run both scripts on the Markdown or text draft.

```
python3 scripts/book_checks.py chapter.md --prose-out /tmp/prose.txt
python3 scripts/voice_profile.py /tmp/prose.txt
```

`book_checks.py` reads only the running text. It skips headings, figure lines and captions, fenced code and
`:::` boxes, and it reports:

- dates, years, file paths, code spans and long or precise numbers in the running text;
- validation and audit phrases;
- paragraph endings that look like signposts or stubs;
- the last sentence of every paragraph, for a read-through.

Fix every date, path and validation phrase. For numbers, keep only those that are the point. Read the list of
last sentences on its own: each should be a consequence, and together they should tell the chapter's argument.

Then add these to the checklist (`checklist.md`):

- [ ] The chapter has one arc, and its last paragraph returns to its opening.
- [ ] Each section is a small story, not a catalogue or a chronicle.
- [ ] No anecdote carries more than one or two concrete details, and none carries a date.
- [ ] No paragraph ends on a signpost, and the links sit in the openings.
- [ ] The author's prompts are quoted only where the wording is the point.
- [ ] Captions and boxes carry the precision that the running text gave up.
- [ ] A straight read-through finds no join that jolts.
