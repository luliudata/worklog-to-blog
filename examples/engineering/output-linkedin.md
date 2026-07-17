I stopped using my coding agent to write code, and got faster on a legacy MLOps repo.

Last week I inherited a model deployment pipeline. 40 modules, ~8,000 lines of Python, no docs, no original authors. My first instinct was to have Claude Code refactor or "improve" it. That went badly.

What worked was the opposite: I asked it to *read* the code, not write it.

"Map this repo, one page per module, plus a call graph of the training path." → I got a map I could hold in my head by lunchtime.

"Trace where the training artifact gets handed to the deployment step. Which hook points sit inside retry loops?" → It flagged one that would have made my new quality check run three times per failure. Bug I'd have shipped, caught for free.

"After I fix this column-order bug, grep the repo for every other place that assumes column order." → Found two latent bugs.

None of that is the agent writing code. All of it is the agent helping me *see* the codebase.

The two failure modes I hit:
- Vague questions ("is this good?") got confident, plausible slop.
- Asking it to *invent* an architecture instead of *reflect* the existing one produced something that would have taken six months to disentangle.

The pattern I keep coming back to: the coding agent's biggest win on legacy code is comprehension, not typing. Specific, verifiable questions beat aesthetic ones. Reflection beats invention.

Curious if others working on inherited MLOps codebases are finding the same thing.
