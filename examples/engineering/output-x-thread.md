<!-- X thread — engineering example. 10 posts. -->

**1/** I stopped using my coding agent to write code this week.

I got faster.

Here's what I did instead, on a 40-module legacy MLOps repo I just inherited:

**2/** Setup: model deployment pipeline. ~8k lines of Python. Airflow + Step Functions + a custom scheduler someone built years ago. Stale README. Nobody left on the team wrote it.

My first instinct was "have the agent refactor it". That went badly.

**3/** The refactoring suggestions were the worst kind: confident, plausible, and subtly wrong. The kind another engineer would spend 20 minutes disproving.

Also: when I asked it to "propose a new architecture", I got something that would have taken 6 months to disentangle.

**4/** So I flipped the usage.

Instead of asking it to *write* code, I asked it to *read* code for me.

**5/** First prompt: "Map this repo. One page per module. Give me a call graph of the training-to-deployment path."

Came back to a map I could hold in my head. It missed one thing (a Lambda trigger the README lied about) but that miss was easy to catch.

**6/** Next: "Trace where the training artifact gets handed to the deployment step. List every hook point with pros and cons."

It found three. It correctly flagged that hook point #2 sat inside a retry loop — which would have made my new check run 3× per failure.

Bug I'd have shipped. Caught for free.

**7/** Later: fixed a silent training failure. Root cause was `.select('*')` upstream + column order assumption downstream.

Once I knew the shape, I asked the agent: "grep the repo for every other place that assumes column order."

Found 4. Two were latent bugs.

**8/** The pattern:

- Vague, aesthetic questions ("is this good?") → confident slop.
- Specific, verifiable questions ("is this in a retry loop?") → useful, checkable answers.
- Reflect existing structure → high leverage.
- Invent new structure → dangerous.

**9/** The uncomfortable observation: by end of week I knew this codebase better than a teammate who'd been on it for six months.

Not because I'm better. Because they hadn't started using an agent to read code with.

**10/** The mainstream framing of coding agents is "they write code faster".

The real leverage, at least on legacy code, is different: **they help you hold a repo in your head long enough to make good decisions in it.**

That's a different job. And I think it's the job they're best at right now.
