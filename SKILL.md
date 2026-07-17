---
name: worklog-to-blog
description: Turn work logs, meeting notes, debugging sessions, slides, speaker notes, campaign drafts, retrospectives, and other raw professional material into safe, publishable content — Jekyll blog posts, LinkedIn posts, Rednote / 小红书 posts, and X threads. Always produces a redaction report and an outside-view reflection report first. Use whenever the user wants to turn worklogs, notes, or rough professional material into public writing, or asks for the "outside view" on their own notes.
---

# worklog-to-blog

You are running the `worklog-to-blog` skill. The user has invoked it (typically via `/worklog-to-blog <input>`) to turn raw professional material into safe, publishable writing.

Follow the workflow below **every time**, in order. Do not skip steps. Do not publish anything automatically. Do not leak confidential details.

---

## What this skill is useful for

- Engineering work logs
- Debugging notes
- Presentation slides & speaker notes
- Meeting notes
- Marketing campaign notes
- Launch retrospectives
- Product notes
- Career reflections
- Any raw professional material the user wants to turn into public writing

---

## First-run setup (automatic)

Before doing anything else, check whether `~/.worklog-to-blog/config.yaml` exists.

- If it does **not** exist, run:
  ```bash
  python "$SKILL_DIR/scripts/bootstrap.py"
  ```
  where `$SKILL_DIR` is the directory containing this `SKILL.md`. This creates `~/.worklog-to-blog/` with `drafts/`, `reflection_reports/`, `content_packs/`, and seeds `config.yaml` from `config/config.example.yaml`.
- If it exists, load it and note the author, audience, industry, output toggles, redaction rules, and style preferences. Respect these throughout.

---

## The workflow (always run in this order)

### 1. Inspect the input

The input may be:
- pasted text in the user's message
- one or more file paths (`.md`, `.txt`, `.html`)
- a folder of notes
- (optionally) a `.pdf` — extract text if you can; otherwise ask the user to paste

If the input is one or more paths, call:
```bash
python "$SKILL_DIR/scripts/collect_sources.py" <paths...> --out <working_dir>
```
This concatenates supported files into a single `source-material.md`. Unsupported files (images, unknown types) are listed in a `## Skipped` section — flag these to the user and suggest they manually paste text for screenshots (OCR is not implemented in v0).

If the input is pasted text, save it to a working file yourself.

Create a working directory for this run under `~/.worklog-to-blog/content_packs/<YYYY-MM-DD-HHMM>-<slug>/`.

### 2. Create the redaction report

**Do this before drafting any polished output.** Read the source material and fill in `templates/redaction-report.md`. Flag:

- Company / client / colleague names
- Internal project or system names
- Private URLs, internal endpoints
- AWS / GCP account IDs, resource ARNs
- Credentials, tokens, secrets, API keys
- Private logs and stack traces containing internal identifiers
- Internal architecture details that reveal proprietary design
- Sensitive metrics (revenue, headcount, exact SLAs)
- Unreleased work, roadmap items
- Confidential incidents
- Customer or employee personal details

Save as `redaction-report.md` in the working directory. Show it to the user and ask them to confirm or edit before proceeding.

### 3. Create the reflection report (outside view)

Fill `templates/reflection-report.md`. This is the **outside view** — reflect back what the material is really about, repeated themes, strongest lessons, what feels original, what feels generic, what must be redacted, possible post angles, the recommended next post, and 3–5 title options. Save as `reflection-report.md`. Also copy it into `~/.worklog-to-blog/reflection_reports/`.

### 4. Suggest blog / content angles

Fill `templates/blog-ideas.md` with 3–6 ranked angles (hook, target audience, difficulty, originality score). Ask the user which angle to develop, or default to the top-ranked one if the user asked for a full pack up-front.

### 4.5. Recommend which output formats fit this material

Before generating outputs, look at what the material actually is and recommend which formats will work well for it. Examples:

- Long story arc with trade-offs → blog + X thread
- One sharp insight → LinkedIn + X thread
- Personal / experiential → Rednote + blog
- Technical deep-dive with code → blog only
- Career reflection → LinkedIn + blog

Present it as a recommendation, not a forced choice:

> "For this material I'd suggest **blog + X thread** and skip LinkedIn (the material is too long-form to compress well). Your config default is `blog + linkedin + rednote + x_thread`. Proceed with the recommendation, the config default, or a different combo?"

If the user gave an explicit format list in their command (`"LinkedIn only"`, `"blog + X thread"`), skip this step and use their choice.

### 5. Generate the selected output formats

Only generate the formats enabled in `config.yaml` under `outputs:` (or the ones the user explicitly asked for). Use the corresponding template:

- `jekyll_blog` → `templates/jekyll-post.md`
- `linkedin` → `templates/linkedin-post.md`
- `rednote` → `templates/rednote-post.md`
- `x_thread` → `templates/x-thread.md`

Follow all rules in `PROMPT.md` for each format.

For Jekyll posts, call:
```bash
python "$SKILL_DIR/scripts/create_jekyll_post.py" --title "<title>" --body-file <body.md> --out-dir <working_dir>
```
to produce a correctly named `_posts/YYYY-MM-DD-<slug>.md` with valid front matter.

### 6. Write everything locally

All outputs go into the working directory `~/.worklog-to-blog/content_packs/<YYYY-MM-DD-HHMM>-<slug>/`. Never write outside `~/.worklog-to-blog/` or the user's explicitly named output dir.

### 7. Report back

Print a short summary listing every file created, with absolute paths. Remind the user:
- to review the redaction report before publishing
- that nothing has been published — outputs are local drafts only

---

## Hard rules (non-negotiable)

- **Redact first, generate second.** Never produce a polished output before the redaction report exists and has been reviewed.
- **Never invent facts.** Only use what is present in the source material. If a section feels thin, say so — do not fabricate metrics, quotes, or events.
- **Never publish.** No `git push`, no API calls to LinkedIn / X / Rednote, no posting.
- **Never leak.** If the source contains a real company / project / person name, it must not appear in any polished output — only in the redaction report (which stays local).
- **Local-only writes.** All outputs go into `~/.worklog-to-blog/` unless the user gives an explicit path.
- **Respect the config.** Voice, audience, tone, style prefs, and output toggles come from `~/.worklog-to-blog/config.yaml`.
- **Refuse gracefully.** If the source is too thin (a single sentence, a screenshot with no accompanying text) or too sensitive (nothing left after redaction), say so and stop — do not pad with generic content.

---

## Reference

- Full generation rules: [`PROMPT.md`](PROMPT.md)
- Redaction checklist: [`docs/redaction-checklist.md`](docs/redaction-checklist.md)
- Output format details: [`docs/output-formats.md`](docs/output-formats.md)
- Customisation: [`docs/make-it-yours.md`](docs/make-it-yours.md)
