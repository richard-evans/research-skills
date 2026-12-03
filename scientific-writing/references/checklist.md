# Revision checklist: run on every draft before handing back

Work top-down and fix story problems before sentence problems.

## Story

- [ ] The central contribution fits in one sentence, and it appears
      (reworded) in the title, the abstract, the last paragraph of the
      introduction and the first sentence of the conclusion.
- [ ] The abstract makes all five moves (context, gap, approach, result,
      implication) and ends on the implication.
- [ ] The conclusion returns to the breadth of the introduction's opening.
- [ ] The last paragraph of the introduction gives away the ending.
- [ ] *Book:* the chapter has one arc, and its last paragraph returns to
      its opening.
- [ ] Each section is a small story, not a catalogue or a chronicle.
- [ ] Each topic is handled once. Only the central contribution recurs.

## Paragraphs

- [ ] The first sentence of each paragraph states its topic and the last
      carries its point. Reading only first and last sentences still
      tells the story.
- [ ] Every paragraph ends with a consequence, not a bare number or a
      signpost to the next paragraph. The links sit in the openings.
- [ ] Sentences link through old-before-new information, not connectors.

## Voice (`voice.md`)

- [ ] The author's experience reads as memory. No dates, paths, run IDs
      or audit phrases in running text, and no exact numbers that are not
      the point.
- [ ] No anecdote carries more than one or two concrete details.
- [ ] Notes or prompts are quoted only where the wording is the point.
- [ ] Captions, tables, methods and boxes carry the precision that the
      running text gave up.
- [ ] Nothing was invented to make a story read better.

## Sentences

- [ ] The news sits at the end of the sentence.
- [ ] Claims calibrated in both directions: strong words only where the
      data earn them, hedges only on interpretation, no double hedges.
- [ ] Concrete subjects and verbs, no stacks of nominalisations.
- [ ] Voice matches the profile and discipline ("we" against passive, or
      "I" in a book; sentence length and spread; connector rate).

## AI tells (`ai-tells.md`)

- [ ] Run the grep in `ai-tells.md` and fix or justify every hit.
- [ ] No more than one sentence in five opens with a connector.
- [ ] Read the last sentence of every paragraph alone. Each names a
      quantity, mechanism, prediction or limitation.
- [ ] No aphorisms, triplets, drum-roll colons, colon lists, mapping
      summaries, slogans, instructions to the reader or reveals
      (`ai-tells.md`, Structural tells).
- [ ] Paragraphs do not all share one shape. Sentence lengths spread like
      the profile's (standard deviation, share of 30+ word sentences,
      flat stretches), not merely around the right mean.
- [ ] Required: run `scripts/voice_profile.py` on the draft and compare
      with the profile (`ai-tells.md`, Measure before handing back). Fix
      every imperative sentence, every colon-introduced list, every
      "Each X has a Y" summary and any rate more than twice the profile's.
- [ ] Required: run `scripts/prose_checks.py` on the draft. Fix every
      signpost ending, audit phrase, path and stray date, and read the
      list of last sentences on its own. Together they should tell the
      argument.
- [ ] If the draft was built from notes, slides or bullet points, reread
      each paragraph that came from a list. It should not still be a list
      with commas.

## Technical details

- [ ] Every symbol defined at first use in a "where" clause.
- [ ] Every figure introduced, described, explained and tied to a
      consequence. Captions self-contained, opening with a noun phrase.
- [ ] Units spaced and upright. Fitted values carry uncertainties.
      Statistics reported in full where the field requires it.
- [ ] All references and cross-references resolve. Figures, tables and
      equations numbered in order of citation.

## Venue

- [ ] Spelling consistent and correct for the journal (grep
      behaviour/behavior, modelling/modeling, centre/center, -ise/-ize).
- [ ] Section order, abstract format and reference style match the
      journal and `disciplines.md`.
- [ ] The form's switches are right (`forms.md`): "we" or "I", where the
      ending goes, where precision lives, output format.
- [ ] Within the journal's length, figure and abstract limits.
- [ ] Compiles cleanly with no undefined references.
- [ ] A straight read-through finds no join that jolts.
