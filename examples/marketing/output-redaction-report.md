# Redaction Report

**Source:** `input-campaign-notes.md`
**Date:** 2026-07-11

---

## Potentially sensitive details found

- People:
  - "the CEO" — role, not name. Safe.
  - "a designer who used it to realise she'd been circling the same career decision for eight months" — anonymised beta customer story; safe to keep as long as no identifying detail (name, employer) is added.
- Companies / clients:
  - "Northlight" is fictional per the input header. If in a real case this were a real product name, generalise to "a note-taking app" or drop.
  - "Notion or Roam" — public competitor references. Safe.
- Internal projects / systems:
  - "reflection mode" — product feature name. If the real feature has a different internal codename, use only the public name.
- URLs / endpoints:
  - None.
- Account IDs / ARNs:
  - None.
- Credentials / tokens / secrets:
  - None.
- Private logs / stack traces:
  - None.
- Internal architecture details:
  - None disclosed.
- Sensitive metrics:
  - "Free-to-paid conversion 3.4× baseline" (beta) and "2.1× baseline" (4 weeks) — these are business-sensitive multipliers. In public writing, generalise to "materially better than our baseline" or "roughly 2× baseline" (rounded).
  - "Bounce rate went up ~5%, conversion among non-bouncers went up 15%" — same treatment. Round or generalise.
  - Podcast underperformance — describe the *lesson*, not the number.
- Confidential incidents:
  - None.
- Customer / employee details:
  - Beta customer anecdote — keep abstract, no identifying info.
- Unreleased work:
  - The pricing debate is internal-only and not resolved. Drop.
  - Segmentation logic ("free users active >3 months") is competitive. Drop or generalise to "our most engaged free users".

## Recommended replacements

| Original                                  | Replacement in polished output                    |
| ----------------------------------------- | ------------------------------------------------- |
| "Northlight v2.0"                         | "our note-taking app" / "the product"             |
| Specific conversion multiples (3.4×, 2.1×)| "roughly 2× baseline" or "materially above baseline" |
| "free users active >3 months"             | "our most engaged free users"                     |
| Internal pricing debate                   | Drop entirely                                     |
| Named competitors (Notion, Roam)          | Keep; public reference                            |

## Details safe to keep

- The core lesson: outside-view framing outperformed productivity framing.
- Demo GIF > long-form video.
- Customer story > founder story.
- "AI" on landing page trade-off (with rounded numbers).
- Podcast tour lesson: reach ≠ fit.

## Details to remove entirely before publishing

- The internal pricing debate.
- Any exact conversion multiplier or bounce percentage.
- The user-segmentation criteria.

## Overall safety notes

The material is a marketing retro. It's naturally full of business-sensitive metrics. After generalising the numbers and dropping the pricing debate, the *lessons* are all publishable — and the lessons are the interesting part. The strongest angle is meta: the campaign about a reflection feature is itself a lesson in reflection (outside-view framing beat feature-list framing).
