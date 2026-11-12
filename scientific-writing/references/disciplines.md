# Discipline conventions

Scientific writing shares one logic (best-practice.md) but its surface
differs by field. Decide which section applies from the target journal,
not the topic. A materials paper in a chemistry journal follows chemistry
conventions. When a section here and the journal's author guide disagree,
the author guide wins.

The surest way to calibrate any field is to measure it: run
`scripts/voice_profile.py` on ten recent papers from the target journal and
compare the numbers with the draft (`voice-profiles.md`).

## Physics (condensed matter, applied, computational)

- **Structure:** introduction, theory or model, methods, results,
  discussion and conclusion. Results and discussion are usually merged.
  Letters (PRL, APL, Rapid Communications) have no or run-in headings and
  about 4 pages. Nature-family journals put Methods at the end.
- **Voice:** "we" for choices and findings, impersonal passive for
  standard procedures and textbook facts. Measured: about 5 "we/our" and
  12 passive constructions per 1000 words.
- **Sentences:** mean about 21 words, middle 80 % from 7 to 37.
- **Equations** are part of the prose ("is given by", "of the form"),
  punctuated, with every symbol defined in a trailing "where" clause.
- **Hedging** is light. "Expected", "likely" and "may" carry most of it.
- **"Significant"** is often used to mean "large" (0.6 to 1.5 per 1000
  words in the measured corpus). Prefer the number.
- **Citations:** numeric. APS uses US spelling, IOP and Nature accept UK
  with -ize (Oxford) spelling.
- **Tense:** present for what the paper shows and for established facts,
  past for what was done in a specific simulation or experiment.

## Chemistry and materials chemistry

- **Structure:** IMRaD or "Results and Discussion" combined, Experimental
  section at the end in many ACS and RSC journals. Supporting Information
  carries synthesis details and characterisation data.
- **Voice:** passive is more common in experimental sections ("The solution
  was stirred for 2 h"). "We" is accepted in introductions and
  discussion.
- **Experimental details** are exact and reproducible: amounts in mass and
  moles, purity, supplier where it matters, conditions, yields.
- **Nomenclature:** IUPAC names at first mention, compound numbers in
  bold (**1**, **2a**) after that.
- **Citations:** ACS uses numbered superscripts. Check each journal.
- **Graphical abstract / TOC graphic** is often required.

## Life sciences and medicine

- **Structure:** strict IMRaD. Many journals require structured abstracts
  (Background, Methods, Results, Conclusions) and reporting checklists
  (CONSORT, ARRIVE, PRISMA, STROBE).
- **Statistics:** "significant" means statistically significant and
  always carries the test, the statistic and the p-value or interval.
  Report n, effect sizes and confidence intervals. Never use
  "significant" loosely.
- **Tense:** past for methods and results ("Mice were treated...", "Expression
  increased..."), present for established knowledge and for what the
  figures show.
- **Voice:** passive in methods, "we" increasingly accepted elsewhere.
- **Hedging** is heavier and more formalised: "suggest", "is associated
  with", "may contribute to". Do not write causal verbs for correlational
  data.
- **Ethics, data availability and conflict statements** are mandatory.
- **Citations:** often author-year (Cell, eLife) or numbered (Nature,
  PLOS).

## Earth and environmental sciences

- **Structure:** IMRaD with a study-area or data section. Maps need scale,
  north arrow and coordinates.
- **Uncertainty:** report measurement and model uncertainty explicitly,
  and distinguish them.
- **Citations:** usually author-year (AGU, EGU journals). AGU asks for
  plain-language summaries and key points.

## Engineering

- **Structure:** problem statement, method or design, experimental or
  numerical validation, results, conclusions. Practical relevance comes
  early.
- **Comparison with the state of the art** is expected, often as a table
  of figures of merit.
- **Units and tolerances** are given precisely. Inline enumerations "(i)
  ... (ii) ..." of contributions are common and accepted.
- **Citations:** IEEE uses numbered brackets. Conference papers have hard
  page limits.

## Mathematics and theoretical computer science

- **Structure:** introduction with statement of main results, definitions,
  lemmas, theorems and proofs. The main theorem often appears in the
  introduction.
- **Voice:** "we" throughout, including "we have" for the reader and
  author together ("we obtain").
- **Precision** over flow: every term defined before use. Hedging is
  replaced by stated assumptions.
- Sentences around displayed mathematics are complete and punctuated.

## Computer science and machine learning

- **Structure:** introduction with an explicit list of contributions
  (bulleted lists are normal here), related work, method, experiments,
  results, limitations, conclusion.
- **Experiments:** datasets, baselines, metrics, seeds and compute are all
  stated. Ablations are expected.
- **Citations:** numbered or author-year depending on venue. Conference
  deadlines and page limits dominate.
- Code and data availability statements are expected.

## What changes, at a glance

| Feature | Physics | Chemistry | Life sci. | Engineering | Maths | CS/ML |
|---|---|---|---|---|---|---|
| "we" | common | moderate | moderate | moderate | always | common |
| Passive methods | moderate | heavy | heavy | moderate | rare | rare |
| "significant" | loose | loose | statistical only | loose | rare | statistical |
| Bulleted contributions | no | no | no | sometimes | no | yes |
| Methods position | after intro (Nature: end) | end | after intro | after intro | n/a | after related work |
| Hedging | light | light | heavy | light | none | moderate |
