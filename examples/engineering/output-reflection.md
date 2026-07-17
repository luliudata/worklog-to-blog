# Reflection Report

**Source:** `input-worklog.md`
**Date:** 2026-07-11

---

## What this material is really about

Not "how I used a coding agent this week". The real through-line is: **a coding agent is a fast *reading* assistant for legacy code, not a fast writing assistant.** The most useful moments were when the author asked the agent to compress a 40-module repo into something a human brain could hold, or to verify a specific factual claim about the code. The least useful moments were when it was asked to invent structure.

## Repeated themes

- Reading > writing, when using an agent on unfamiliar code.
- Specific verifiable questions beat vague ones.
- The agent's biggest win is *reflecting existing structure*, not proposing new structure.
- Small quality-of-life fixtures (dummy artifacts, personal glossaries) compound over time.
- Legacy code + no docs + no original authors is a modern MLOps norm, not an exception.

## Strongest technical/professional lessons

1. **Trust the agent for reading, review it hard for writing.** Reads compress a repo; writes still need human judgement.
2. **Ask verifiable questions.** "Is this hook point inside a retry loop?" is answerable and checkable. "Is this code good?" is not.
3. **Use the agent to grep for latent bugs of the same shape.** After fixing one column-order bug, ask it to find all similar patterns.
4. **Don't ask it to invent an architecture.** That's the failure mode people mistake for a feature.

## What feels most personal or original

The framing of the agent as a **reading assistant** is the interesting angle. Most public writing about coding agents is about them writing code. The observation that a large legacy MLOps repo is exactly the terrain where agents give the most leverage — because the bottleneck is comprehension, not typing — is a sharper claim than the usual "AI helps you code faster".

Also personal: the honest note that the author is "faster than a colleague who's been on this codebase for six months, not because I'm better, but because they haven't started using an agent". That's the kind of line that only comes from real experience.

## What feels generic

- The Terraform anecdote is fine but not distinctive; many people have this experience.
- "Silently failing training job" is a common story; the specific column-order lesson is the useful bit.
- The Friday retro framing is a useful device but the individual bullets could be tightened.

## What must be redacted or generalised

Per the redaction report: drop any specific internal class name, blur the timeline, keep the technology stack (Airflow / Step Functions / Lambda / Terraform is generic enough).

## Possible post angles

1. **"The coding agent as a reading assistant"** — the argument that an agent's highest-leverage use in legacy MLOps is comprehension, not code generation.
2. **"How to ask an agent a good question about your codebase"** — specific > vague, verifiable > aesthetic, reflect > invent.
3. **"The bugs an agent finds when you already know what to look for"** — the column-order grep story, generalised.
4. **"Being faster on legacy code than someone who's been there for months"** — the honest, slightly uncomfortable observation about leverage.
5. **"A weekly worklog of using a coding agent on a real MLOps repo"** — narrative format, less argumentative.

## Recommended next post

**"The coding agent as a reading assistant"**

Why: it's the sharpest, most original claim in the material, it's supported by 3–4 concrete moments in the worklog, and it disagrees just enough with the mainstream framing to be worth reading. It also naturally opens the door to a follow-up post about how to ask good questions.

## Suggested title options

- The coding agent as a reading assistant
- I stopped using Claude Code to write code, and got faster
- Reading a legacy MLOps repo with a coding agent
- The best use of a coding agent is not writing code
- Specific questions, not vague ones: how I actually use Claude Code on legacy code
