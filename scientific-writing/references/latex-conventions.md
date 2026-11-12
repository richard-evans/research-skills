# LaTeX conventions

Drafts are handed back as a compilable `.tex` + `.bib` pair. Figures come
from the `figures` skill as PDF (86 mm single-column width by default).

## Document class by venue

| Venue | Class | Notes |
|-------|-------|-------|
| APS (PRB, PRL, PRApplied…) | `\documentclass[aps,prb,twocolumn,superscriptaddress]{revtex4-2}` | swap `prb` for the target journal; `\bibliographystyle` not needed (BibTeX style `apsrev4-2`) |
| IOP (JPCM, J. Phys. D, Nanotechnology…) | `\documentclass[12pt]{iopart}` | `\begin{abstract}` goes before `\maketitle` in iopart; numeric citations via `iopart-num` |
| Nature-family (Sci. Rep., Nat. Commun.) | `\documentclass{article}` + `naturemag` bibliography style | single column, Methods after Discussion, no section numbers in Sci. Rep. |
| Draft/unknown venue | `\documentclass[aps,prb,preprint]{revtex4-2}` (default) | single-column preprint mode for comfortable review |

If the target journal supplies a template (checked on the journal site),
use it verbatim rather than approximating.

## Preamble defaults

```latex
\usepackage{graphicx}
\usepackage{amsmath}
\usepackage{bm}        % bold math for vectors: \bm{S}_i
\usepackage[colorlinks,linkcolor=blue,citecolor=blue,urlcolor=blue]{hyperref}
```

Add nothing speculative — packages only when used.

## Mathematics

- Vectors bold via `\bm`: `\bm{S}_i`, `\bm{H}_{\mathrm{eff}}`.
- Roman subscripts for labels: `T_{\mathrm{c}}`, `M_{\mathrm{s}}`,
  `K_{\mathrm{eff}}`; italic for running indices (`J_{ij}`).
- Displayed equations numbered, part of the sentence (comma/full stop
  inside the display), every symbol defined in the trailing "where" clause.
- Refer to equations as `Eq.~(\ref{eq:x})` (APS), `equation~(\ref{eq:x})`
  (IOP), `Eq.~\ref{eq:x}` (Nature-family). Always `~` before refs.
- Units upright with thin space: `6~nm`, `300~K`,
  `$1.76 \times 10^{11}$~T$^{-1}$s$^{-1}$` (or `siunitx` if already in the
  author's template).

## Figures

```latex
\begin{figure}
  \centering
  \includegraphics[width=\columnwidth]{fig1.pdf}
  \caption{Plot of the … . The data show … .}
  \label{fig:demag}
\end{figure}
```

Refer as `Fig.~\ref{fig:demag}` ("Figure" spelled out at sentence start).
Label prefixes: `fig:`, `eq:`, `tab:`, `sec:`.

## Bibliography

- BibTeX, one `.bib` per manuscript. Keys `AuthorYYYYjournal`
  (`Smith2014prb`).
- Styles: `apsrev4-2` (APS), `iopart-num` (IOP), `naturemag`
  (Nature-family).
- DOIs in every entry; journal abbreviations per venue norms.
- Cite with `\cite{}` — REVTeX/IOP render numeric brackets, Sci. Rep.
  superscripts; never hand-format citation numbers.

## Manuscript hygiene

- One sentence per source line (eases diffing and review).
- `%` comments to flag TODOs and open questions for the user:
  `% TODO: confirm damping value with experiment`.
- Must compile cleanly with `pdflatex` + `bibtex` before handing back; fix
  all warnings about undefined references.
