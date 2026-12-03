#!/usr/bin/env python3
"""Measure the writing habits of a set of papers and print a voice profile.

Point it at your own published papers (PDF or plain text) and it reports the
numbers that the scientific-writing skill uses to match a personal voice:
the distribution of sentence lengths, first-person use, passive rate, punctuation habits, the
connectors that open sentences, hedging, spelling variant, and how often the
words that mark machine-generated prose appear.

Usage:
    python3 voice_profile.py PAPER [PAPER ...] [--label NAME] > profile.md

PDFs are converted with `pdftotext` (poppler). Reference lists, captions and
other non-prose lines are stripped heuristically, so treat the numbers as
rates for comparison rather than exact counts.

Only aggregate statistics are printed, never passages of text, so the output
can be shared without redistributing the papers themselves.
"""
import argparse
import re
import statistics
import subprocess
import sys
from collections import Counter
from pathlib import Path

# ---------------------------------------------------------------- text prep

ABBREV = r"(?:et al|Fig|Figs|Eq|Eqs|Ref|Refs|Sec|Secs|e\.g|i\.e|cf|vs|approx|ca|Dr|Prof|No|Vol|pp|Phys|Rev|Lett|Appl|J|Mater|Sci|Nat|Commun)"
SENT_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z(])")
ABBREV_END = re.compile(r"\b" + ABBREV + r"\.$")
WORD = re.compile(r"[A-Za-z][A-Za-z'-]*")


def load_text(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        out = subprocess.run(["pdftotext", "-q", "-enc", "UTF-8", str(path), "-"],
                             capture_output=True, text=True)
        return out.stdout
    return path.read_text(errors="ignore")


def prose(text: str) -> str:
    """Strip references, captions, headers and equation debris; join lines."""
    # cut at the last references/bibliography heading in the final 40 % of the text
    cut = None
    for m in re.finditer(r"^\s*(References|REFERENCES|Bibliography|BIBLIOGRAPHY)\s*$", text, re.M):
        if m.start() > 0.6 * len(text):
            cut = m.start()
    if cut:
        text = text[:cut]
    keep = []
    for line in text.splitlines():
        s = line.strip()
        letters = sum(c.isalpha() for c in s)
        if len(s) < 25 or letters < 0.6 * len(s):
            keep.append("")            # equations, page furniture, short headings
            continue
        if re.match(r"^(FIG|Fig(ure)?|TABLE|Table)\.?\s*\d", s):
            keep.append("")            # caption openings
            continue
        keep.append(s)
    text = "\n".join(keep)
    text = re.sub(r"-\n(?=[a-z])", "", text)      # de-hyphenate line breaks
    text = re.sub(r"\n(?!\n)", " ", text)         # join wrapped lines
    text = re.sub(r"\[\d+(?:[,–-]\s*\d+)*\]", "", text)   # numeric citations
    return re.sub(r"[ \t]+", " ", text)


def sentences(text: str):
    out = []
    for para in text.split("\n"):
        merged = []
        for piece in SENT_SPLIT.split(para.strip()):
            if merged and ABBREV_END.search(merged[-1]):
                merged[-1] += " " + piece      # "et al. Smith" is not a break
            else:
                merged.append(piece)
        for s in merged:
            n = len(WORD.findall(s))
            if 4 <= n <= 120:
                out.append(s.strip())
    return out

# PDF extraction leaves fragments (reference entries, headers, sentences cut
# at display equations) that look like very short or very long sentences. The
# length distribution is measured on complete sentences only: capital first,
# terminal full stop, no citation or page furniture.
FURNITURE = re.compile(r"Phys\.|Lett\.|Rev\.|J\. |@|http|Downloaded|Publishing|licensed|"
                       r"VOLUME|\bet al\b|\d{4}\)|, \d+,|IEEE")


def complete(s: str) -> bool:
    s = s.strip()
    return bool(re.match(r"[A-Z(]", s) and re.search(r"[.?!]\)?$", s)
                and not FURNITURE.search(s) and not s.isupper()
                and not re.match(r"^[A-Z][a-z]*,? [A-Z]\.", s))


def length_runs(texts):
    """Word counts of complete sentences, one list per paragraph. An
    incomplete piece ends the list, so neighbours are true neighbours."""
    runs = []
    for t in texts:
        for para in t.split("\n"):
            cur = []
            for s in sentences(para):
                if complete(s):
                    cur.append(len(WORD.findall(s)))
                else:
                    if cur:
                        runs.append(cur)
                    cur = []
            if cur:
                runs.append(cur)
    return runs


BANDS = [(1, 12, "12 or fewer"), (13, 19, "13 to 19"), (20, 29, "20 to 29"),
         (30, 39, "30 to 39"), (40, 999, "40 or more")]


def distribution(texts):
    runs = length_runs(texts)
    lens = sorted(x for r in runs for x in r)
    n = len(lens)
    if n < 2:
        return {"n": n}
    pc = lambda q: lens[int(q * (n - 1))]
    diffs = [abs(a - b) for r in runs for a, b in zip(r, r[1:])]
    # sentences inside a flat stretch: 4 or more neighbours within 8 words of each other
    flat = 0
    for r in runs:
        i = 0
        while i < len(r):
            j = i
            while j + 1 < len(r) and max(r[i:j + 2]) - min(r[i:j + 2]) <= 8:
                j += 1
            if j - i + 1 >= 4:
                flat += j - i + 1
                i = j + 1
            else:
                i += 1
    return {
        "n": n, "mean": statistics.mean(lens), "median": statistics.median(lens),
        "sd": statistics.pstdev(lens), "p10": pc(0.1), "p90": pc(0.9),
        "bands": [(lab, sum(a <= x <= b for x in lens) / n) for a, b, lab in BANDS],
        "adj_median": statistics.median(diffs) if diffs else 0,
        "adj_close": sum(d <= 5 for d in diffs) / max(len(diffs), 1),
        "adj_far": sum(d >= 15 for d in diffs) / max(len(diffs), 1),
        "flat": flat / n,
    }

# ---------------------------------------------------------------- word lists

CONNECTORS = [
    "However", "In addition", "Additionally", "Furthermore", "Moreover", "Thus",
    "Therefore", "Hence", "Consequently", "As a result", "In contrast",
    "Conversely", "In particular", "Specifically", "Finally", "First", "Firstly",
    "Secondly", "We first", "We now", "We note that", "Note that", "As expected",
    "As shown", "Here", "In this work", "In this paper", "To ", "For example",
    "For instance", "Similarly", "Likewise", "Nevertheless", "Nonetheless",
    "Although", "While", "Whereas", "Since", "Because", "Essentially",
    "Importantly", "Notably", "Interestingly", "Remarkably", "Surprisingly",
    "Crucially", "Strikingly", "Indeed", "Overall", "Ultimately", "Collectively",
    "Taken together", "In summary", "In conclusion", "Having", "It is important",
    "It is worth", "Let us", "Clearly", "Of course", "Instead", "Alternatively",
]

MID_CONNECTORS = ["and so", "which", "leading to", "due to", "arising from",
                  "such that", "allowing", "resulting in", "giving", "where"]

HEDGES = ["may", "might", "could", "likely", "unlikely", "suggests", "suggest",
          "appears", "appear", "seems", "possibly", "probably", "presumably",
          "expected", "approximately", "tend to", "in principle"]

AI_TELLS = ["delve", "crucial", "pivotal", "landscape", "realm", "leverage",
            "harness", "underscore", "showcase", "intricate", "nuanced", "seamless",
            "comprehensive", "holistic", "multifaceted", "tapestry", "testament",
            "foster", "bolster", "navigate", "shed light", "plays a key role",
            "plays a crucial role", "paves the way", "opens new avenues",
            "a growing body", "in recent years", "not only", "rather than",
            "significantly", "various", "numerous", "a wide range of", "highlight"]

# sentence-initial base-form verbs: instructions to the reader ("Use...",
# "Never upload..."). "Note that" is excluded, since it is common in papers.
IMPERATIVES = ["Use", "Start", "Check", "Ask", "Never", "Always", "Keep", "Avoid",
               "Make", "Be", "Read", "Run", "Write", "Try", "Remember", "Consider",
               "Give", "Put", "Take", "Let", "Do", "Don't", "Review", "Work", "Think"]

# structures that mark generated prose (see references/ai-tells.md)
STRUCTURES = {
    "colon introducing a list": r":\s+[a-z][^.:]*,[^.:]*(?:,|\band\b|\bor\b)",
    "'Each/Every X has a Y' summary": r"\b(?:Each|Every) \w+ (?:has|have|comes with|needs) (?:a|an|its|their)\b",
    "'one X, one Y' slogan": r"\bone \w+(?: \w+)?, one \w+",
    "'not X but Y' / 'rather than' contrast": r"\bnot \w+(?: \w+)? but\b|\brather than\b",
}

SPELLING = {
    "-ize": r"\b\w+iz(?:e|es|ed|ing|ation|ations)\b",
    "-ise": r"\b\w+is(?:e|es|ed|ing|ation|ations)\b",
    "behaviour": r"\bbehaviours?\b", "behavior": r"\bbehaviors?\b",
    "modelling": r"\bmodell(?:ing|ed)\b", "modeling": r"\bmodel(?:ing|ed)\b",
    "centre": r"\bcentres?\b", "center": r"\bcenters?\b",
    "colour": r"\bcolours?\b", "color": r"\bcolors?\b",
}
# words ending -ise that are not spelling variants
ISE_FALSE = {"precise", "otherwise", "noise", "rise", "raise", "arise", "arises",
             "arising", "promise", "expertise", "exercise", "concise", "wise",
             "likewise", "paradise", "advise", "surprise", "surprising",
             "surprisingly", "comprise", "comprises", "comprising", "premise",
             "devise", "revise", "revised", "cruise", "praise", "poise", "raised",
             "rises", "arisen", "risen", "noises", "precisely", "exercises",
             "advertise", "compromise", "enterprise", "disguise", "franchise",
             "despise", "chemise", "supervise", "supervised", "televised",
             "improvise", "incise", "excise", "mise", "rising", "raising", "noise"}

# ---------------------------------------------------------------- measure


def profile(texts):
    sents = [s for t in texts for s in sentences(t)]
    words = [w for s in sents for w in WORD.findall(s)]
    nw = len(words)
    k = 1000.0 / max(nw, 1)
    lower = " ".join(sents).lower()
    full = " ".join(sents)

    def rate(pattern, flags=re.I):
        return len(re.findall(pattern, full, flags)) * k

    openers = Counter()
    for s in sents:
        for c in CONNECTORS:
            if s.startswith(c):
                openers[c.strip()] += 1
                break
    no_opener = 1 - sum(openers.values()) / max(len(sents), 1)

    first_bigrams = Counter(" ".join(WORD.findall(s)[:2]) for s in sents)
    imperative = sum(1 for s in sents if (WORD.findall(s) or [""])[0] in IMPERATIVES)
    structures = {name: len(re.findall(pat, full)) * k for name, pat in STRUCTURES.items()}

    spell = {}
    for name, pat in SPELLING.items():
        hits = re.findall(pat, lower)
        if name == "-ise":
            hits = [h for h in hits if h not in ISE_FALSE]
        spell[name] = len(hits)

    return {
        "words": nw, "sentences": len(sents),
        "dist": distribution(texts),
        "we": rate(r"\b(we|our|us)\b"),
        "I": rate(r"\bI\b", 0),
        "passive": rate(r"\b(is|are|was|were|been|be|being)\s+(\w+ly\s+)?\w+ed\b"),
        "semicolon": full.count(";") * k,
        "colon": full.count(":") * k,
        "emdash": (full.count("—") + full.count("---")) * k,
        "endash_aside": full.count(" – ") * k + full.count(" -- ") * k,
        "paren": full.count("(") * k,
        "question": full.count("?") * k,
        "contractions": rate(r"\b\w+(n't|'re|'ll|'ve)\b"),
        "openers": openers, "no_opener": no_opener,
        "mid": {m: rate(r"\b" + m + r"\b") for m in MID_CONNECTORS},
        "hedges": {h: rate(r"\b" + h + r"\b") for h in HEDGES},
        "tells": {t: rate(r"\b" + t) for t in AI_TELLS},
        "spelling": spell,
        "first_bigrams": first_bigrams,
        "imperative": imperative / max(len(sents), 1),
        "structures": structures,
    }


def report(p, label, n_docs):
    f = lambda x: f"{x:.2f}"
    L = [f"# Voice profile: {label}", "",
         f"{n_docs} documents, {p['words']:,} words of prose, {p['sentences']:,} sentences. "
         "Rates are per 1000 words unless stated.", "",
         "## Sentence length (complete sentences only)", ""]
    d = p["dist"]
    if d["n"] < 2:
        L += ["- too few complete sentences to measure"]
    else:
        L += [f"- {d['n']} sentences: mean {d['mean']:.1f} words, median {d['median']:.0f}, "
              f"standard deviation {d['sd']:.1f}, 10th to 90th percentile {d['p10']} to {d['p90']}",
              "- Share of sentences by length: " +
              ", ".join(f"{lab} {100 * v:.0f} %" for lab, v in d["bands"]),
              f"- Neighbouring sentences: median difference {d['adj_median']:.0f} "
              f"word{'' if d['adj_median'] == 1 else 's'}; "
              f"{100 * d['adj_close']:.0f} % of pairs within 5 words, {100 * d['adj_far']:.0f} % "
              "differ by 15 or more",
              f"- Sentences in flat stretches (4 or more neighbours within 8 words "
              f"of each other): {100 * d['flat']:.0f} %"]
    L += ["", "## Openers", "",
         f"- Sentences with no opening connector: {100 * p['no_opener']:.0f} %", "",
         "## Voice and punctuation (per 1000 words)", "",
         f"- we/our/us {f(p['we'])}, I {f(p['I'])}, passive constructions {f(p['passive'])}",
         f"- semicolons {f(p['semicolon'])}, colons {f(p['colon'])}, em-dashes {f(p['emdash'])}, "
         f"spaced en-dash asides {f(p['endash_aside'])}",
         f"- parentheses {f(p['paren'])}, question marks {f(p['question'])}, contractions {f(p['contractions'])}", "",
         "## Structures that mark generated prose (per 1000 words)", "",
         f"- sentences opening with an instruction (imperative): {100 * p['imperative']:.1f} % of sentences"]
    L += [f"- {n}: {f(v)}" for n, v in p["structures"].items()]
    L += ["",
         "## Sentence openers (count, per 1000 words)", ""]
    for c, n in p["openers"].most_common():
        L.append(f"- {c}: {n} ({n * 1000 / p['words']:.2f})")
    L += ["", "## Mid-sentence links (per 1000 words)", ""]
    L += [f"- {m}: {f(v)}" for m, v in sorted(p["mid"].items(), key=lambda x: -x[1])]
    L += ["", "## Hedges (per 1000 words)", ""]
    L += [f"- {h}: {f(v)}" for h, v in sorted(p["hedges"].items(), key=lambda x: -x[1]) if v > 0]
    L += ["", "## Words that mark generated prose (per 1000 words)", ""]
    L += [f"- {t}: {f(v)}" for t, v in sorted(p["tells"].items(), key=lambda x: -x[1])]
    L += ["", "## Spelling variant counts", ""]
    L += [f"- {k}: {v}" for k, v in p["spelling"].items()]
    L += ["", "## Most common two-word sentence openings", ""]
    L += [f"- {b}: {n}" for b, n in p["first_bigrams"].most_common(30)]
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("papers", nargs="+", type=Path)
    ap.add_argument("--label", default="corpus")
    a = ap.parse_args()
    texts = [prose(load_text(p)) for p in a.papers]
    sys.stdout.write(report(profile(texts), a.label, len(texts)))


if __name__ == "__main__":
    main()
