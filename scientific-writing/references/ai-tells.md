# AI tells: habits of generated prose

Generated text has a small set of habits that published scientific writing
rarely shows. Measured across 95 condensed-matter physics papers and a thesis (about
450 000 words, `scripts/voice_profile.py`), the vocabulary below appears
at well under one use per 10 000 words, and most of it not at all. Treat
every item as an error to fix, not a style preference.

## Inflated vocabulary

Never: delve, crucial, pivotal, landscape, realm, leverage, harness,
underscore, showcase, highlight (as a verb for what results do), intricate,
nuanced, seamless, holistic, multifaceted, tapestry, testament, foster,
bolster, navigate (figurative), "shed light on", "plays a key/crucial/pivotal
role", "paves the way", "opens new avenues", "a growing body of", "in recent
years" (give the year and cite). Use the plain verb: increases, reduces,
determines, sets, limits, causes.

## Endings that restate importance

A paragraph never ends with a sentence that only says the paragraph
mattered ("This highlights the importance of...", "These results
demonstrate the power of..."). The last sentence states a consequence: a
quantity, a mechanism, a prediction or a limitation.

## Stock rhetorical shapes

- No "not only X but also Y", no "rather than X, Y" or "it is not X, it is
  Y" reveals. Real papers use "rather than" about once per 10 000 words.
  State the claim positively. If the contrast matters, give it its own
  sentence opening with *However*.
- No colon as a drum-roll ("The result: a 30 % reduction").
- No rhetorical questions outside commentary pieces.
- No reflexive triplets ("accurate, efficient and scalable"). A list of
  three is fine when there are three things.
- No aphorisms: balanced, quotable one-liners built to be memorable
  (chiasmus, "X is what makes Y possible"). State the finding with its
  number attached.

## Structural tells

These are shapes rather than words, so a vocabulary grep misses them. They
are the most common reason a draft that passes every word check still
reads as generated. Rates are per 1000 words, measured with
`scripts/voice_profile.py` on 95 published physics papers.

- **A colon introducing a list of parallel phrases** ("Each failure has a
  defence: ask for criticism, review every change to a test, check every
  reference, and work in a sandbox"). Published rate 0.2. Write the items
  as sentences with their reasons, or keep only the ones that matter.
- **Mapping summaries**: "Each X has a Y", "Every problem comes with a
  fix". They tidy a messy reality into a symmetric table. Published rate
  0.01.
- **Instructions to the reader**: sentences that open with a command
  ("Use...", "Never upload...", "Be careful..."). Published rate 0.1 to 0.2 %
  of sentences. Papers state what is done or what is true ("Version control
  should be in place from the start", "We check every reference"), they do
  not give orders. This holds for web pages and reports written in the
  author's voice too, unless the user asks for a how-to.
- **Slogans as rules**: "one rule: never trust an unchecked number", "one
  tool, one task, one rule". These come from slides and talks. In prose
  they become plain claims with a reason.
- **Set-up plus list**: a short framing sentence ("Agents fail in
  predictable ways.") followed by a sentence that is only a list. Merge
  the framing into the content, or give each item its own sentence.
- **The same closing formula everywhere**: "Together these results
  provide/suggest/show... and are a step towards...". Repeated at the end
  of several sections or pages, it shows that the endings were generated
  from a template. Each ending names its own consequence, and "Together"
  does not open a sentence.
- **Lists of three or four parallel clauses** with the same grammatical
  shape ("they agree..., they can make..., they invent..., and they
  can..."). Vary the construction or split the sentences, even when the
  items are real.

- **Signpost or stub endings**: a paragraph that closes by naming the
  next topic ("Colour needs the same care.", "None of it is limited to
  graphs.", "This matters most where…"). The paragraph ends on its own
  consequence, and the link moves into the next paragraph's opening
  (`craft.md`, Flow).
- **Record instead of memory**: dates, file names, run IDs, exact counts
  and audit phrases ("my own estimate, November 2026", "as recorded in my
  notes") in running text that retells what the author did. Generated
  prose built from logs or transcripts carries them over faithfully, and
  the result reads as a chronicle (`voice.md`, Memory, not record).

**Converting notes, slides, logs or bullets into prose is where these appear.**
A slide's grid of "problem: one-line fix" items survives transcription as
a colon list or a mapping summary. When the source is notes or slides,
take the content and write the paragraph from scratch in the author's
voice. Do not translate the bullets one by one.

## Punctuation

- **No em-dashes**, in any form ("—", LaTeX "---", or a spaced " -- " or
  " – "). Measured rate in published physics: below 0.1 per 1000 words. Use round brackets or a new sentence.
- **Semicolons are rare** in prose, roughly one every 1800 words
  once journal metadata and citation lists are excluded. Split into two
  sentences by default.
- No inline enumerations "(i)...; (ii)...; (iii)..." unless the field
  uses them (some chemistry and engineering journals do). Prefer "We
  first..., then..., Finally...".
- No bold for emphasis, no bulleted lists inside results or discussion,
  no run-in "Key findings:" headings. Papers argue in paragraphs.

## Openers

Most sentences in real papers (86 to 91 % in the measured corpus) have no
opening connector at all. They link to the previous sentence through old
information at the start. A draft where more than one sentence in five
opens with a connector reads as generated. Never open with: Crucially,
Strikingly, Intriguingly, Ultimately, Overall, Collectively, Taken
together, Together these. Indeed, Notably, Importantly, Remarkably and Interestingly are
rare (a few per 50 000 words), so use at most one in a whole paper.

## Tone

- Tools and models do not "happily", "naturally" or "tirelessly" do
  things. No "game changer", "step change", "exactly", "obvious".
- No contractions (zero in the corpus), no "actually", "really",
  "pretty", "a lot", "huge", no second-person "you", no exclamation
  marks, no "simply" as an intensifier.
- Hedges sit where the uncertainty is, once. "May potentially" and "could
  possibly" are double hedges.

## Vague magnitude

"Various", "numerous", "a variety of" and "a wide range of" are replaced by
the actual items. Abstract nouns as subjects become concrete subjects.
"Significant" depends on the field: in the life and social sciences it
means statistically significant and must carry the test. In physics it is
commonly used for "large" (see `disciplines.md` and the profile), but a
number is still better.

## Uniform rhythm

Generated paragraphs all share one shape (topic sentence, three points,
wrap-up) and sentences cluster around one length. The usual failure is a
narrow band: nearly every sentence lands between 15 and 28 words, the long
tail is missing, and neighbours come out within a few words of each other.
The fix is the distribution, not a target length. In the author's papers
(complete sentences only, see the profile) the standard deviation is about
10 words, one sentence in ten is 12 words or fewer, one in four is 30 or
more and one in twelve is 40 or more, and neighbouring sentences differ by
about 9 words.

- Let length follow content. A result with its cause and consequence can
  run to 40 words in one linear sentence. A definition or a flat result
  can take eight.
- Short sentences are not a problem in themselves, and neither are two in
  a row. What marks generated prose is the absence of spread, not any one
  length.
- Do not manufacture variety with fragments or one-line dramatic beats.
  Lengthen the sentences that are carrying an argument instead, by
  keeping the cause or condition in the same sentence rather than
  splitting it off.

## Measure before handing back

Run `scripts/voice_profile.py` on the draft and compare the "Structures
that mark generated prose" section, the sentence-length distribution and
the colon rate with the author's profile, or with the field baseline when
there is no profile. For sentence length, compare the spread rather than
the mean: a standard deviation below about 8 words, fewer than half the
profile's share of sentences of 30 words or more, or more than a quarter
of sentences in flat stretches means the draft is too uniform. A
paragraph-length passage of the author's own prose has about one sentence
in five in a flat stretch. Any structural rate more than twice the profile's, or any
imperative sentence in prose, must be fixed. The script prints rates, so
for a short draft a single instance shows up clearly.

Run `scripts/prose_checks.py` as well. It flags signpost endings, audit
phrases and record detail, and lists the last sentence of every paragraph
for a read-through.

## Grep before handing back

```
delve|crucial|pivotal|landscape|realm|leverag|harness|underscore|showcase|
highlight|intricate|nuanced|seamless|holistic|multifaceted|tapestry|
testament|foster|bolster|shed light|key role|paves? the way|new avenues|
growing body|in recent years|not only|rather than|—|---| -- | – |;|n't|
actually|really|simply|naturally|exactly|obvious|step change|\byou\b|!|
: [a-z][^.]*,|\b(Each|Every) \w+ (has|have) a|\bone \w+, one \w+|
(^|\. )(Use|Start|Check|Ask|Never|Always|Keep|Avoid|Make|Be|Run|Try) 
```

Fix every hit or justify it.
