---
layout: post
title: "The coding agent as a reading assistant"
date: 2026-07-11 09:00:00 +0000
categories: [AI, MLOps]
tags: [claude-code, mlops, legacy-code, developer-experience, writing]
description: "The highest-leverage use of a coding agent on a legacy MLOps repo isn't writing code — it's reading it."
---

I spent last week using a coding agent on a large legacy MLOps repo I'd just inherited. The thing I learned is not the thing I expected to learn.

## Context

The repo is a model deployment pipeline. About 40 modules, roughly 8,000 lines of Python, glued together with Airflow, Step Functions, and a custom scheduler someone built "for the batch retrain edge case". Nobody left on the team wrote it. The README is stale. My job is to add a data quality check to it without breaking anything.

I'd been telling myself I would just read the code top-down. I gave up after an hour. It's the kind of repo where a single class shows up in six places and does slightly different things in each. Every time I got somewhere interesting, I'd realise I'd forgotten what the file two levels up was for.

So I switched approach.

## What happened

I stopped asking the agent to write code and started asking it to *read* code for me.

The first prompt was: "Map this repo for me. Give me a one-page summary of every module, plus a call graph of the training-to-deployment path." I went to make coffee. When I came back I had a surprisingly good map. It missed one thing — the custom scheduler is triggered by a Lambda, not by Airflow like the README claims — but that miss was easy to catch because the summary was concrete enough to check.

Then, when I needed to add my quality check, I asked: "Trace where the training artifact gets handed to the deployment step, and list every possible hook point with pros and cons." It found three. It also correctly flagged that one of them sat inside a retry loop, which would have made my check run three times per failure. That would have been a bug I shipped.

Later in the week I fixed a silent training failure caused by an upstream schema change and a `.select('*')` downstream that assumed column order. Once I knew the shape of the bug, I asked the agent to grep the whole repo for other places that made the same assumption. It found four. Two were fine. Two were latent bugs waiting to fire.

None of that is the agent writing code. All of it is the agent helping me *see* the codebase.

## Trade-offs and what didn't work

When I asked vague questions — "is this code good?", "propose a better architecture" — I got confident-sounding slop. The plausible kind, the kind that would take another engineer twenty minutes to work out is wrong.

When I asked verifiable questions — "does this hook point sit inside a retry loop?", "list every function that calls `deploy_model()`", "what's the return type of this method actually used as, downstream?" — I got useful answers I could check in seconds.

The other failure mode was letting it *invent* structure instead of reflect it. Asking it to "propose a new architecture" for the pipeline produced something that sounded fine and would have taken us six months to disentangle. Asking it to describe the architecture that already exists produced something I could use to make a decision by Wednesday.

## Lessons

- **Reads > writes** on unfamiliar legacy code. The bottleneck is comprehension, not typing.
- **Specific, verifiable questions** beat vague, aesthetic ones. "Is this in a retry loop" is answerable. "Is this code good" is not.
- **Reflect existing structure**, don't invent new structure. The moment you ask for a proposal, you're outside the zone of leverage.
- **After fixing a bug, ask the agent to find its siblings.** Same shape, different files. Cheap grep, high hit rate.

## Closing

Most of the writing I see about coding agents is about them producing code. The most useful thing they've done for me this month is help me *hold a repo in my head* long enough to make good decisions in it. That's a different job. It's also, I suspect, the job they're best at right now.

Next thing I want to try: asking an agent to build me a personal glossary of a codebase — every acronym, every internal-sounding term, defined from the code itself. That would have saved me two days on Monday.
