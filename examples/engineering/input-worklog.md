# Worklog — week of 2026-07-06

_Anonymised sample. All names, systems, and metrics are fictional._

## Monday

Inherited the model deployment pipeline from the previous team. Nobody left on the team wrote it. Runs on a mix of Airflow, Step Functions, and a custom scheduler that someone built "for the batch retrain edge case". About 40 modules, ~8k lines of Python, no docs, one very stale README.

Tried to just read the code top-down. Gave up after an hour. It's the kind of repo where a class called `ModelBundle` shows up in six different files and does slightly different things in each.

Decided to try Claude Code on it instead. Told it: "map this repo for me — I want a one-page summary of every module and a call graph of the training-to-deployment path". Left it running while I made coffee.

Came back to a surprisingly good summary. It missed one thing: the custom scheduler is triggered from a Lambda, not from Airflow like the README claims. Would have wasted a day chasing that.

## Tuesday

Real work: I need to add a new step to the pipeline — a data quality check between training and deployment. Question is where to hook it in.

Used Claude Code to trace where the training artifact gets handed to the deployment step. Found three possible hook points. Asked it to give me a table of pros/cons for each. It correctly flagged that hook point #2 is inside a retry loop, which would run my quality check three times per failure. Would have shipped that bug.

Ended up going with hook point #1. Wrote the check, wrote a unit test, agent scaffolded a pytest fixture that mimics a real training artifact using tiny dummy data. That fixture is going to save me and future teammates a lot of time.

## Wednesday

Spent most of the day untangling a Terraform module for the same platform. Not really an agent-shaped problem — a lot of it was just clicking through the AWS console to understand what the previous team actually deployed vs what the code says.

One useful pattern: when I found a resource in the console that wasn't in Terraform, I pasted the ARN and configuration into Claude Code and asked "what would the Terraform for this look like?". Got a first draft I could sanity-check and import. Faster than writing it from memory.

## Thursday

Debugging session. A training job started failing on Tuesday, silently — no alert, just a stale model in the registry. Root cause: an upstream data pipeline changed the schema, adding a column, and our training code was doing `.select('*')` and then relying on column *order* downstream. Classic.

Wrote the fix. Then paused and asked Claude Code to grep the whole repo for other places that assume column order. Found four. Two were fine, two were latent bugs waiting to fire. Filed tickets for both.

This is the pattern I keep coming back to: the agent is not writing the important code. It's helping me *see* the repo. It's a very fast reading assistant.

## Friday

Retro time with myself. What I noticed this week:

- I trust the agent more for **reading** than for **writing**. Its writes need heavy review; its reads compress a repo down to something my brain can hold.
- The times I got the most value were when I asked a very specific, verifiable question ("does this hook point sit inside a retry loop?"), not a vague one ("is this code good?").
- The times I lost value were when I let it invent structure rather than reflect existing structure — e.g. asking it to "propose a new architecture" for the pipeline. That produced plausible-sounding slop.
- I'm faster now than a colleague who's been on this codebase for six months. Not because I'm better — because they haven't started using an agent to read code with.

Next week: I want to try asking the agent to build me a personal glossary of the codebase — every acronym, every internal-sounding term, defined from the code. That would have saved me two days on Monday.
