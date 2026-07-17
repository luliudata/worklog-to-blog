# worklog-to-blog# worklog-to-blog

Turn your work logs, notes, screenshots, slides, and talks into safe, publishable professional posts.

> Turn your work logs, notes, slides, and half-written ideas into safe, publishable writing — without leaking anything you shouldn't.

A coding-agent skill that reads your raw professional material (worklogs, meeting notes, debugging sessions, slide decks, campaign drafts, retrospectives) and helps you turn it into blog posts, LinkedIn posts, Rednote / 小红书 posts, and X threads — while flagging anything confidential before it goes out.

Local-first. No backend. No database. No auto-publishing. You stay in control.

---

## Why this exists

Most useful professional thinking never becomes public. It stays buried in work logs, meeting notes, screenshots, slides, debugging notes, campaign drafts, retrospectives, and half-written ideas.

`worklog-to-blog` helps turn that raw material into safe, publishable writing. It is not a generic AI content generator. It works best when you already have real work, real decisions, and real lessons, but need help finding the narrative.

There is also an **outside-view use case**. Feed it your work logs, notes, talks, or project drafts, and ask it what patterns it sees. What do you keep caring about? What problems do you repeatedly solve? What makes your perspective different? Which ideas are worth developing into posts?

Sometimes the most useful output is not the post itself. It is seeing your own work reflected back clearly enough that you finally understand what you were trying to say.

---

## Quick start

### 1. Install

```bash
gh repo clone luliudata/worklog-to-blog ~/.claude/skills/worklog-to-blog
```

(Or `git clone https://github.com/luliudata/worklog-to-blog.git ~/.claude/skills/worklog-to-blog`.)

### 2. Go

In Claude Code (or any coding agent that supports skills):

```
/worklog-to-blog <paste content, point to files, or describe a topic>
```

On first run, the skill creates `~/.worklog-to-blog/` with your config and output folders. That's it.

---

## Example commands

The default is the full pipeline. Everything else is a natural-language override.

```
# Full pipeline (redaction → reflection → ideas → all enabled outputs)
/worklog-to-blog ~/notes/week-28.md

# Outside view only — no drafts
/worklog-to-blog reflect on ~/notes/week-28.md

# Skip reflection, one specific output
/worklog-to-blog ~/notes/week-28.md — LinkedIn only, angle: "why retries were swallowing errors"

# Pick formats for this run (overrides config.yaml)
/worklog-to-blog ~/notes/week-28.md — blog + X thread only

# Regenerate one format from an existing pack
/worklog-to-blog regenerate the X thread from ~/.worklog-to-blog/content_packs/<pack>/

# Multi-source
/worklog-to-blog synthesise from ~/notes/week-27.md ~/notes/week-28.md

# Conversational, no files written
/worklog-to-blog what's the strongest angle in ~/notes/week-28.md?

# Voice / audience override
/worklog-to-blog ~/notes/talk.md — audience: data scientists, cut platform jargon
```

Personal side project with no employer content? Add `— skip redaction` (not recommended for anything work-related).

---

## How it works

```
/worklog-to-blog <your content>
        |
        v
  Coding agent reads the source material
        |
        v
  Creates a REDACTION REPORT flagging confidential/private details
        |
        v
  Creates a REFLECTION REPORT (outside view):
  themes, patterns, strongest ideas, what feels original, what could become a post
        |
        v
  Suggests several blog/content angles
        |
        v
  Generates the content pack you asked for:
    - Jekyll blog post
    - LinkedIn post
    - Rednote / 小红书 post
    - X thread
        |
        v
  Files saved locally in ~/.worklog-to-blog/content_packs/
  Ready to edit and publish. Nothing published automatically.
```

---

## What you can do with it

- **Turn a worklog into a blog post.** Feed a week of engineering notes; get a draft essay.
- **Get the outside view.** Ask it to reflect on themes and patterns across your notes before writing anything.
- **Multi-channel content pack.** Generate a blog post + LinkedIn + Rednote + X thread from one source, each tuned to its format.
- **Safety pass.** Even if you already have a draft, run it through the skill to get a redaction report before publishing.
- **Career reflection.** Feed a year of retros and journals; ask what you keep caring about.
- **Marketing narrative.** Turn campaign notes and launch retros into case studies without exposing internal details.

---

## Output formats

| Format         | Length          | Tone                             | Best for                          |
| -------------- | --------------- | -------------------------------- | --------------------------------- |
| Jekyll blog    | 800–1400 words  | Reflective, structured           | Personal site / long-form         |
| LinkedIn       | ~1300 chars     | Punchy, one insight              | Professional network              |
| Rednote / 小红书 | Short, scannable | Warm, emoji-light, hook-driven  | Chinese-language creator platform |
| X thread       | 8–12 posts      | Hook + payoff, one idea per post | Tech Twitter / distribution       |

See [`docs/output-formats.md`](docs/output-formats.md) for details.

---

## Make it yours

Everything lives in `~/.worklog-to-blog/config.yaml`. Edit it to change author voice, audience, industry, output toggles, Jekyll settings, redaction rules, and style preferences. See [`docs/make-it-yours.md`](docs/make-it-yours.md).

---

## Privacy & redaction

The skill runs **redaction first, generation second**. Before drafting anything for publication, it produces a `redaction-report.md` that flags:

- Company / client / colleague names
- Internal project names
- Private URLs, AWS account IDs, credentials, tokens
- Sensitive metrics and unreleased work
- Internal architecture details
- Confidential incidents and customer/employee details

When in doubt, it generalises: "a UK financial services company", "a model deployment pipeline", "a customer". You review the report, adjust, then generate polished outputs.

Full checklist: [`docs/redaction-checklist.md`](docs/redaction-checklist.md).

---

## Under the hood

```
~/.claude/skills/worklog-to-blog/       # the skill (this repo)
  SKILL.md                              # instructions for the coding agent
  PROMPT.md                             # the main content-generation prompt
  config/config.example.yaml            # seed config
  templates/                            # output templates
  scripts/
    bootstrap.py                        # first-run setup (auto; optional to run manually)
    collect_sources.py                  # concatenate .md/.txt/.html into one file
    create_jekyll_post.py               # write _posts/YYYY-MM-DD-slug.md
    slugify.py
    utils.py

~/.worklog-to-blog/                     # your data (created on first run)
  config.yaml
  drafts/
  reflection_reports/
  content_packs/
```

The agent does all the writing. There is no separate LLM API call, no server, no database. The scripts are dumb helpers only.

**Optional dependencies:** none required. For basic PDF text extraction, install `pypdf` (`pip install pypdf`) — v0 does not include PDF extraction yet.

---

## Roadmap

- Screenshot & image OCR (v0.2)
- Slide-deck parsing (`.pptx`, `.key`)
- PDF text extraction built-in
- Formal Claude Code plugin manifest for one-command install across all projects
- Optional publishing helpers (Jekyll push, LinkedIn draft, Rednote export)
- More output formats: newsletter, Substack, dev.to
- Multi-language: better Chinese / bilingual output
- Voice-cloning your writing style from a corpus of your own past posts

---

## Requirements

- A coding agent that supports skills (Claude Code, Cursor, Copilot Chat with file tools, Aider, Gemini CLI)
- Python 3.10+ (only if you run the helper scripts directly)

---

## License

MIT. Built by Lu Liu.
