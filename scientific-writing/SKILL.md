---
name: scientific-writing
description: >-
  Write, draft, revise and edit scientific papers, thesis chapters and related
  documents in clear, story-first prose that matches a measured personal voice
  and the conventions of the author's discipline, with LaTeX output. Use
  whenever the user wants to write or improve a manuscript: drafting a paper
  from results or notes, tightening an existing draft, writing a single
  section (abstract, introduction, methods, conclusion, figure caption),
  referee responses and cover letters, letters (PRL/APL style) or
  commentary pieces (News & Views, perspectives). Also writes book chapters,
  textbooks and practical guides in a book register (story arc, experience
  told as memory rather than record). Also use to build a voice
  profile from someone's own published papers. Trigger on: "write/draft a
  paper", "revise/edit my manuscript", "abstract", "introduction", "figure
  caption", "referee response", "reply to reviewers", "cover letter", "in my
  style", "News & Views", "REVTeX", "for PRB / Nature Communications / JACS
  / ...", "voice profile", "book chapter", "textbook", "write the chapter",
  "practical guide", "lecture notes as prose".
---

# scientific-writing

Turn results, notes or an existing draft into publication-ready prose that
reads as if the author wrote it. Three layers combine, and each has its own
file:

1. **Best practice** (`references/best-practice.md`): story-first
   structure, after Schimel's *Writing Science* and Mensh & Kording's "Ten
   simple rules for structuring papers". Holds in every discipline.
2. **Discipline conventions** (`references/disciplines.md`): structure,
   voice, tense, hedging and citation norms differ between physics,
   chemistry, the life sciences, engineering, mathematics and computer
   science. Pick the section for the target journal's field.
3. **Personal voice** (`profiles/*.md`): measured habits of one author,
   from their own published papers. The shipped example is
   `profiles/evans-condensed-matter.md`. Users build their own with
   `scripts/voice_profile.py` (see `references/voice-profiles.md`).

When the layers disagree, the order of precedence is: the journal's
instructions, then the discipline, then the personal profile, then
generic best practice.

Always apply `references/ai-tells.md`. Generated prose has recognisable
habits that real scientific writing does not show, and they are treated as
errors.

## Choosing a profile

- If the user names a profile or has one in `profiles/`, use it.
- If they have published papers but no profile, offer to build one: run
  `scripts/voice_profile.py` on 5 to 20 of their first-author papers and
  write the result up as a profile (`references/voice-profiles.md`).
- With no profile, write to the discipline conventions and best practice
  alone. Do not imitate the shipped example profile for someone else.

## Choosing a register

- **Article, letter or commentary:** the default. `references/paper-structure.md`
  gives each shape.
- **Book** (textbook, practical guide, book chapter, long-form explanatory
  prose): load `references/book-register.md` and follow its workflow. That
  means a paragraph-level plan reviewed before any prose, sources mined and then
  put away, and the author's experience told as memory, not as a dated record.
  The chapter has one arc that closes the loop, and paragraphs end on
  consequences with the links in the next opening. Run
  `scripts/book_checks.py` as well as `voice_profile.py`. Output is Markdown or
  whatever the book's pipeline takes, not LaTeX, unless asked.

## Workflow

1. **Identify the task:** new draft, revision, single section, letter or
   commentary, book chapter, referee response or cover letter.
2. **Gather inputs before writing.** Target journal (sets structure,
   spelling and class; see `references/latex-conventions.md`), the results
   (figures, data, key numbers), any draft or outline, and for referee
   responses the reports and the submitted manuscript. Ask for anything
   missing. **Never invent results, numbers or citations.** Mark gaps with
   `% TODO` comments.
3. **Agree the story first** (new drafts): state the one-sentence central
   contribution and the figure order back to the user before drafting at
   length. The figures are the skeleton of the results.
4. **Draft** following `references/paper-structure.md`, in the voice of
   the chosen profile and the conventions of the discipline. LaTeX
   (`.tex` + `.bib`) when a venue is named or asked for. Plain prose for
   early fragments. When the source is notes, slides or bullet points, write
   each paragraph from the content in the author's voice. Do not
   transcribe the bullets (`references/ai-tells.md`, Structural tells).
5. **Self-review** with `references/checklist.md`, top-down: story,
   paragraphs, sentences, AI tells, technical details, venue. Always run
   `scripts/voice_profile.py` on the draft and fix any structural tell it
   reports. A word grep alone is not enough.
6. **Compile** any LaTeX (`pdflatex` + `bibtex`) and fix errors and
   undefined references.
7. **Hand back** with a short note on the structural choices (story,
   figure order, what was hedged and why) and the open `% TODO` items.

## Revision requests

For "tighten / improve / edit this": diagnose before rewriting. Say what is
structurally wrong (buried lead, topics treated twice, paragraphs that end
on a number instead of a consequence) rather than only polishing
sentences. Preserve the technical content exactly. If a sentence is
ambiguous, ask rather than guess the science.

## Defaults

- **Output:** LaTeX. With no venue named, REVTeX 4.2 `preprint` mode for
  physics, otherwise a plain `article` class.
- **Spelling:** the journal's house style. Never mix variants in one
  manuscript.
- **Claims:** strong only where the data shown earn them, interpretation
  hedged once and in the right place, limitations stated plainly.

## Files

| File | Load when |
|------|-----------|
| `references/best-practice.md` | any structural work |
| `references/paper-structure.md` | drafting sections, letters, commentary |
| `references/disciplines.md` | always, for the target field |
| `references/ai-tells.md` | always |
| `references/checklist.md` | last step of every draft or revision |
| `references/latex-conventions.md` | any `.tex` output |
| `references/referee-and-cover.md` | referee responses, cover letters |
| `references/voice-profiles.md` | building or applying a profile |
| `references/book-register.md` | book chapters, textbooks, practical guides |
| `profiles/*.md` | writing in a specific author's voice |
| `scripts/voice_profile.py` | measuring a corpus |
| `scripts/book_checks.py` | every book-register draft (dates, paths, validation phrases, signpost endings) |

## Related skills

Figures come from the `figures` skill (gnuplot) or the
`scientific-visualisation` skill (POV-Ray diagrams). This skill writes
their captions.
