# Paper structure: section-by-section recipes

Skeletons for each part of a research paper, with the variants for letters
and commentary pieces. Combine with `best-practice.md` (story logic), the
field's section of `disciplines.md`, and the author's profile. Examples are
from computational physics. Swap in the field's own content and structure
where `disciplines.md` says it differs.

## Title

A declarative noun phrase naming the finding or the system, not the method
alone: "Temperature dependence of X in Y", "Quantitative simulation of...",
"The role of X in Y". No puns, no questions. Some fields (life sciences,
Nature-family journals) accept a full-sentence title stating the result.

## Abstract (five moves, one paragraph, 120 to 200 words)

1. **Context:** why anyone cares, in one or two sentences.
2. **Gap:** pivot on *However* or *but*: what is unknown or wrong.
3. **Approach:** "Here we..." (Nature-family), "We present..." or "In this
   work we..." (most others).
4. **Key result:** one or two findings, with the key number in letters.
5. **Implication:** the final sentence names what the result enables or
   changes.

No citations, no undefined acronyms, no equation numbers. Letters may
open with a definition instead of broad context ("X are composite
structures formed from...").

## Introduction (a funnel, 4 to 6 paragraphs)

1. **Broad motivation** with citations: the applications or questions that
   make the topic matter outside the subfield.
2. **Narrowing:** the specific problem, what is known, the approaches that
   have worked.
3. **Limitations:** each pivots on *However*: what current theory,
   simulation or experiment cannot do, and why that blocks progress.
4. **Gap:** stated explicitly ("The relative importance of A and B in C
   remains an open question").
5. **"In this work we..."**: a mini-abstract. Approach, the main finding
   stated outright, its significance. Give away the ending.

## Methods (or Model)

- Order: physical model or system, governing equations (displayed, each
  symbol defined in a trailing "where" clause, parameter values with units
  and sources), algorithm or protocol, parameters (sizes, steps, times),
  software and versions with citations.
- Enough detail to reproduce. Cite standard methods rather than
  re-deriving them.
- Placement and voice depend on the field (`disciplines.md`). Write it to
  stand alone either way.

## Results

- Descriptive subsection headings that name the finding or the quantity.
- Open each subsection with a signpost and a purpose: "We first consider
  the effect of A on B", "We now apply...", "Finally we consider...".
- Per-figure paragraph rhythm: **setup** (what was computed or measured
  and how), **pointer** ("...is shown in Fig. 3"), **observation** (what
  the data show), **explanation** ("This is due to..."), **consequence**
  (what follows from it).
- Short derivations can sit in the text when they carry the argument.
  Long ones go to methods or an appendix.
- Compare with analytical limits, other methods or experiment wherever
  possible, and state agreement quantitatively ("less than 3 % error over
  the whole temperature range").

## Discussion and conclusion

Opens "In conclusion, we have..." (articles) or "In summary, we have..."
(letters) with a two- or three-sentence recap of what was done and found.
Then:

1. **Implications:** what the results enable or change.
2. **Limitations,** stated plainly: what the model or experiment does not
   capture.
3. **Future work,** specifically.
4. Optionally, **speculation**, flagged as such and kept apart from the
   demonstrated results.
5. A final sentence that returns to the breadth of the opening.

## Figure captions

Open with a noun phrase ("Plot of...", "Schematic of...", "Simulated...",
"Measured..."), then complete sentences saying what the data show and the
takeaway. Self-contained: define symbols, give parameters, explain line
styles. A reader who only sees the figures should follow the argument.

## Every figure in the text

Each figure is introduced, described, explained and tied to a consequence.
Never cite a figure without saying what to see in it.

## Letters (PRL, APL, Rapid Communications, short communications)

The same story compressed to about four pages.

- No headings, or run-in italic headings (*Introduction.*, *Model.*,
  *Results.*, *Conclusions.*), depending on the journal.
- Introduction in two or three paragraphs: phenomenon and why it matters,
  the sharp gap, then "In this Letter we..." with the key quantitative
  result.
- The model comes immediately. Results follow in narrative order with the
  main result flagged once ("The essential result is that...").
- "In summary, we have..." with the key numbers, then implications.
- Details that would break the flow go to supplementary material, cited
  inline.

## Commentary (News & Views, perspectives)

Magazine register for broad journals. No displayed equations, no section
headings, about eight references.

1. **Hook** at full breadth: a historical discovery or a familiar
   phenomenon, then the specific challenge.
2. **The news:** "Writing in [journal], [authors] now report that..." What
   they did, how, and why it matters.
3. **Background** for an intelligent non-specialist, by analogy.
4. **How it works:** the mechanism, step by step, in the present tense,
   with reference to their figure.
5. **Open questions:** rhetorical questions are allowed here, with clearly
   hedged speculation.
6. **Outlook:** concrete challenges, and a closing sentence that returns
   to the opening hook.

Commentary is the only register where "exciting", rhetorical questions and
praise for the authors' work ("cleverly exploit") belong.

## Acknowledgements

Named people for specific help, then funders with grant numbers, then
computing resources.

## References

Cite generously in the motivation, precisely in technical claims. Cite the
original work for a specific result, not a review. Cite software and data.
