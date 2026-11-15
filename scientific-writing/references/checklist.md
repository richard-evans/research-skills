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
- [ ] Each topic is handled once. Only the central contribution recurs.

## Paragraphs

- [ ] The first sentence of each paragraph states its topic and the last
      carries its point. Reading only first and last sentences still
      tells the story.
- [ ] Every results paragraph ends with a consequence, not a bare number.
- [ ] Sentences link through old-before-new information, not connectors.

## Sentences

- [ ] The news sits at the end of the sentence.
- [ ] Claims calibrated in both directions: strong words only where the
      data earn them, hedges only on interpretation, no double hedges.
- [ ] Concrete subjects and verbs, no stacks of nominalisations.
- [ ] Voice matches the profile and discipline ("we" against passive,
      sentence length and spread, connector rate).

## AI tells (`ai-tells.md`)

- [ ] Run the grep in `ai-tells.md` and fix or justify every hit.
- [ ] No more than one sentence in five opens with a connector.
- [ ] Read the last sentence of every paragraph alone. Each names a
      quantity, mechanism, prediction or limitation.
- [ ] No aphorisms, triplets, drum-roll colons, colon lists, mapping
      summaries, slogans, instructions to the reader or reveals
      (`ai-tells.md`, Structural tells).
- [ ] Paragraphs do not all share one shape. Sentence lengths vary.
- [ ] Required: run `scripts/voice_profile.py` on the draft and compare
      with the profile (`ai-tells.md`, Measure before handing back). Fix
      every imperative sentence, every colon-introduced list, every
      "Each X has a Y" summary and any rate more than twice the profile's.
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
- [ ] Register matches the piece: article, letter, commentary or book. For a
      book, also run the book checklist in `book-register.md` section 8 and
      `scripts/book_checks.py`.
- [ ] Within the journal's length, figure and abstract limits.
- [ ] Compiles cleanly with no undefined references.
