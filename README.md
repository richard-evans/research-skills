# Agent skills for scientific research

Skills for AI coding agents (Claude Code and other tools that read the
`SKILL.md` format) that help with everyday research tasks: writing papers,
making publication figures and drawing scientific diagrams.

| Skill | What it does | Needs |
|---|---|---|
| [`scientific-writing`](scientific-writing/) | Drafts and revises papers, letters, commentary, referee responses, cover letters and book chapters in one voice. Story-first structure, field conventions, a personal voice profile measured from published papers (swap in your own), and an audit for the habits of generated prose. | Python 3, `pdftotext` (poppler) for profiles, LaTeX for `.tex` output |
| [`book-writing`](book-writing/) | Writes non-fiction books with the author: a one-page beat plan, an interview for the author's stories and opinions, a one-pass draft from the author's own words, and separate edit passes. Learns the book's voice from the author's tracked edits. | Python 3 and `lxml` for the tracked-changes script |
| [`figures`](figures/) | Publication-quality 2D figures with gnuplot: journal and presentation styles, perceptual colour schemes, worked examples (hysteresis, M(T) with fit, time series, 3D surface). | gnuplot 6, `pdftoppm` |
| [`scientific-visualisation`](scientific-visualisation/) | Atoms, crystal structures, vector fields and small concept icons rendered with POV-Ray, with transparent backgrounds for papers and slides. | POV-Ray 3.7 |

## Install

Copy (or symlink) a skill folder into your agent's skills directory. For
Claude Code:

```bash
git clone https://github.com/richard-evans/research-skills.git ~/src/research-skills
ln -s ~/src/research-skills/scientific-writing ~/.claude/skills/scientific-writing
```

The agent picks up a skill automatically when a request matches its
description ("make a figure of this hysteresis loop", "tighten this
abstract").

## Your own writing voice

`scientific-writing` writes by default in the voice of the skill's author,
measured from their first-author papers. To write in yours, run

```bash
python3 scientific-writing/scripts/voice_profile.py my-papers/*.pdf --label me > me.md
```

and ask the agent to turn the report into a profile
(`scientific-writing/references/voice.md`). The script reports
rates only, never text from the papers.

## Licence

MIT, see [LICENSE](LICENSE). Copyright (c) 2026 Richard F L Evans.
