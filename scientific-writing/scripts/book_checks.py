#!/usr/bin/env python3
"""Checks for the book register (references/book-register.md) on a Markdown or plain-text chapter.

Reads only the running text: YAML front matter, headings, figure lines (captions), fenced code, HTML comments
and ':::' boxes are skipped. Reports, per paragraph:

  * dates, years, file paths, code spans and long or precise numbers ("memory, not record");
  * validation and audit phrases;
  * endings that look like signposts or stubs;
and, with --endings, the last sentence of every paragraph for a read-through.

Usage:
    python3 book_checks.py chapter.md [--endings] [--prose-out prose.txt] [--keep-boxes]

--prose-out writes the running text alone, ready for voice_profile.py.
The exit status is always 0. The report is a list to read, not a gate.
"""
import argparse
import re
import sys

MONTHS = r"(January|February|March|April|May|June|July|August|September|October|November|December)"
RECORD = [
    ("calendar date", re.compile(rf"\b\d{{1,2}} {MONTHS}\b|\b{MONTHS} \d{{4}}\b|\b{MONTHS} \d{{1,2}}\b")),
    ("year", re.compile(r"(?<![@\w])(19|20)\d\d\b")),
    ("file path or name", re.compile(r"(~/|\.\./|\b\w+/\w+/|\b[\w-]+\.(py|gpl|gp|dat|txt|csv|json|pptx|pdf|png|sh|tex|md|log)\b)")),
    ("code span", re.compile(r"`[^`]+`")),
    ("precise number", re.compile(r"\b\d+\.\d+\b|\b\d{3,}\b|\b\d+ ?%")),
    ("run or commit ID", re.compile(r"\b[0-9a-f]{7,40}\b|\bp\d{2}\b|\bjob \d+")),
]
VALIDATION = re.compile(
    r"my own estimate|one person's|as (recorded|noted) in|recorded in my|my notes|in my words|"
    r"the (project|session) (file|log|notes)|according to the (log|transcript)|on record|as the log shows",
    re.I)
SIGNPOST_END = re.compile(
    r"(needs? the same (care|division)|comes? next|is the subject of the next|turn(s)? (now )?to|"
    r"the next section|is covered (next|below)|matters most where|the most striking change|"
    r"is not limited to|none of (this|it) is limited|this brings us|which leads to the)", re.I)
SENT_END = re.compile(r'[.!?]["”’)]?\s+(?=["“(]?[A-Z0-9])')


def running_text(src, keep_boxes=False):
    """Return the paragraphs of running text, in order."""
    lines = src.splitlines()
    if lines and lines[0].strip() == "---":                      # YAML front matter
        end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), 0)
        lines = lines[end + 1:]
    out, fence, box, comment = [], False, 0, False
    for ln in lines:
        s = ln.strip()
        if s.startswith("```"):
            fence = not fence
            out.append("")
            continue
        if fence:
            continue
        if s.startswith("<!--"):
            comment = "-->" not in s
            continue
        if comment:
            comment = "-->" not in s
            continue
        if s.startswith(":::"):
            if s == ":::":
                box = max(box - 1, 0)
            else:
                box += 1
            out.append("")
            continue
        if box and not keep_boxes:
            continue
        if s.startswith("#") or s.startswith("![") or s.startswith("|"):
            out.append("")
            continue
        out.append(ln)
    paras = [" ".join(p.split()) for p in "\n".join(out).split("\n\n")]
    return [p for p in paras if len(p.split()) >= 8]


def clean(p):
    """Strip Markdown that is not prose (citations, spans, emphasis) before analysis."""
    p = re.sub(r"\[@[^\]]+\]", "", p)
    p = re.sub(r"\[([^\]]*)\]\{\.[^}]+\}", "", p)                 # author queries
    p = re.sub(r"\*\*?([^*]+)\*\*?", r"\1", p)
    return p


XREF = re.compile(r"\b(Figure|Fig\.|Table|Chapter|Section|Box|Equation|Eq\.|Appendix)s? [\dA-Z]+(\.\d+)?[a-z]?\b")


def strip_xrefs(p):
    """Cross-references to figures, chapters and so on are not 'record' detail."""
    return XREF.sub("", p)


def sentences(p):
    """Split at a full stop, question or exclamation mark (optionally closed by a quote or bracket)
    followed by a capital or a digit. Abbreviations such as "e.g." are rare in book prose."""
    out, start = [], 0
    p = p.strip()
    for m in SENT_END.finditer(p):
        out.append(p[start:m.end()].strip())
        start = m.end()
    out.append(p[start:].strip())
    return [s for s in out if s]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--endings", action="store_true", help="print the last sentence of every paragraph")
    ap.add_argument("--prose-out", help="write the running text to this file (for voice_profile.py)")
    ap.add_argument("--keep-boxes", action="store_true", help="include ':::' boxes in the running text")
    a = ap.parse_args()

    paras = running_text(open(a.file, encoding="utf-8").read(), a.keep_boxes)
    if a.prose_out:
        with open(a.prose_out, "w", encoding="utf-8") as f:
            f.write("\n\n".join(clean(p) for p in paras) + "\n")

    counts = {}
    print(f"{len(paras)} paragraphs of running text\n")
    for i, raw in enumerate(paras, 1):
        p = clean(raw)
        hits = []
        q = strip_xrefs(p)
        for name, rx in RECORD:
            for m in rx.finditer(raw if name == "code span" else q):
                if name == "precise number" and re.fullmatch(r"(19|20)\d\d", m.group(0)):
                    continue                                   # already reported as a year
                hits.append((name, m.group(0)))
        for m in VALIDATION.finditer(p):
            hits.append(("validation phrase", m.group(0)))
        sents = sentences(p)
        last = sents[-1] if sents else ""
        if SIGNPOST_END.search(last) or (len(last.split()) <= 7 and len(sents) > 2):
            hits.append(("signpost or stub ending", last))
        for name, text in hits:
            counts[name] = counts.get(name, 0) + 1
            print(f"¶{i:<3} {name:24s} {text}")
    print("\nSummary:", ", ".join(f"{k} {v}" for k, v in sorted(counts.items())) or "nothing flagged")
    print("Figure numbers, chapter numbers and numbers that are the point of a sentence are fine. Judge each hit.")

    if a.endings:
        print("\nLast sentence of each paragraph (each should be a consequence):")
        for i, raw in enumerate(paras, 1):
            s = sentences(clean(raw))
            print(f"¶{i:<3} {s[-1] if s else ''}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
