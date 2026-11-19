---
name: scientific-writing
description: >-
  Write, draft, revise and edit scientific prose in clear, story-first
  writing that matches a measured personal voice and the conventions of the
  author's discipline: papers, thesis chapters, letters (PRL/APL style),
  commentary (News & Views, perspectives), referee responses, cover letters,
  and book chapters, textbooks and practical guides. Experience is told as
  memory rather than record, paragraphs end on consequences, and drafts are
  audited for the habits of generated prose. LaTeX for papers, Markdown for
  books. Also builds a voice profile from someone's own published papers.
  Trigger on: "write/draft a paper", "revise/edit my manuscript",
  "abstract", "introduction", "figure caption", "referee response", "reply
  to reviewers", "cover letter", "in my style", "in my voice", "News &
  Views", "REVTeX", "for PRB / Nature Communications / JACS / ...", "voice
  profile", "book chapter", "textbook", "write the chapter", "practical
  guide", "lecture notes as prose".
---

# scientific-writing

Turn results, notes or an existing draft into prose that reads as if the
author wrote it. One way of writing covers every form, from a letter to a
book chapter, and it has three parts:

1. **Craft** (`references/craft.md`): story-first structure and flow.
   OCAR at every scale, old before new, the point at the end of the
   sentence and the consequence at the end of the paragraph, with the link
   to the next paragraph in its opening.
2. **Voice** (`references/voice.md` and `profiles/*.md`): a measured
   profile of the author's habits (sentence length, "we" against passive,
   connectors, hedging, spelling) and the judgement that no script
   measures (experience told as memory, not record; precision where
   readers expect it; claims owned and calibrated).
3. **Form and field** (`references/forms.md`, `references/disciplines.md`):
   the shape of each form and the few switches between them ("we" or "I",
   where the ending goes, where precision lives, output format), and the
   conventions of the target journal's field.

When these disagree, the order of precedence is: the journal's
instructions, then the discipline, then the profile, then the craft.

Always apply `references/ai-tells.md`. Generated prose has recognizable
habits that real scientific writing does not show, and they are treated as
errors.

## The voice

- The default profile is `profiles/evans-condensed-matter.md`. Use it
  unless the user names another or has their own in `profiles/`.
- If the user wants their own voice and has published papers, offer to
  build a profile: run `scripts/voice_profile.py` on 5 to 20 of their
  first-author papers and write it up (`references/voice.md`, Building a
  profile).
- The judgement rules in `references/voice.md` apply with every profile.

## Workflow

1. **Identify the form:** new paper, revision, single section, letter,
   commentary, book chapter, referee response or cover letter. Read its
   column in the table at the top of `references/forms.md`.
2. **Gather inputs before writing.** Target venue (sets structure,
   spelling and class; see `references/latex-conventions.md`), the results
   (figures, data, key numbers), any draft, outline, notes or logs, and
   for referee responses the reports and the submitted manuscript. Ask for
   anything missing. **Never invent results, numbers, citations or
   events.** Mark gaps with `% TODO` (LaTeX) or a visible query (Markdown).
3. **Agree the story first.** For a paper, state the one-sentence central
   contribution and the figure order back to the user. For a chapter or
   anything long and read in order, give a paragraph-level plan (point,
   opening, content, the consequence each paragraph ends on) and get it
   reviewed before writing prose.
4. **Mine the sources, then put them away.** Notes, logs, transcripts and
   slides give the events, decisions and lessons. Do not carry their
   dates, paths, counts or bullet structure into the prose
   (`references/voice.md`, Memory, not record).
5. **Draft** whole paragraphs following `references/forms.md`, in the
   profile's voice and the discipline's conventions. LaTeX (`.tex` +
   `.bib`) when a journal is named or asked for, Markdown for books, plain
   prose for early fragments.
6. **Self-review** with `references/checklist.md`, top-down: story,
   paragraphs, voice, sentences, AI tells, technical details, venue. Always
   run both scripts on the draft:

   ```
   python3 scripts/prose_checks.py draft.tex --endings --prose-out prose.txt
   python3 scripts/voice_profile.py prose.txt
   ```

   Fix every structural tell, signpost ending, audit phrase and stray
   path or date they report, and compare the rates with the profile. Read
   the list of paragraph endings on its own. A word grep alone is not
   enough.
7. **Compile** any LaTeX (`pdflatex` + `bibtex`) and fix errors and
   undefined references.
8. **Hand back** with a short note on the structural choices (story,
   figure order or arc, what was hedged and why) and the open TODO items.

## Revision requests

For "tighten / improve / edit this", diagnose before rewriting. Say what
is structurally wrong (buried lead, topics treated twice, paragraphs that
end on a number or a signpost instead of a consequence, a chronicle where
there should be a story) rather than only polishing sentences. A
paragraph that reads as a chronicle is rewritten from its point, not
patched. Preserve the technical content exactly. If a sentence is
ambiguous, ask rather than guess the science.

## Defaults

- **Output:** LaTeX for papers. With no venue named, REVTeX 4.2 `preprint`
  mode for physics, otherwise a plain `article` class. Markdown for book
  chapters unless the book's pipeline takes something else.
- **Spelling:** the journal's or publisher's house style, otherwise the
  profile's. Never mix variants in one piece.
- **Claims:** strong only where the data shown earn them, interpretation
  hedged once and in the right place, limitations stated plainly.

## Files

| File | Load when |
|------|-----------|
| `references/craft.md` | always |
| `references/voice.md` | always, and when building a profile |
| `profiles/*.md` | always (the default or the user's own) |
| `references/forms.md` | drafting any section or form |
| `references/disciplines.md` | always, for the target field |
| `references/ai-tells.md` | always |
| `references/checklist.md` | last step of every draft or revision |
| `references/latex-conventions.md` | any `.tex` output |
| `references/referee-and-cover.md` | referee responses, cover letters |
| `scripts/prose_checks.py` | every draft: record detail, audit phrases, signpost endings, paragraph endings |
| `scripts/voice_profile.py` | every draft, and measuring a corpus for a profile |

## Related skills

Figures come from the `figures` skill (gnuplot) or the
`scientific-visualisation` skill (POV-Ray diagrams). This skill writes
their captions.
