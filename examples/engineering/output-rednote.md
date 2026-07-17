## 标题 / Title

我不再用 AI 帮我写代码了 —— 反而更快了 🧠

I stopped using Claude Code to write code — and got faster

## 正文 / Body

上周我接手了一个没人写文档、原作者全部离职的 MLOps 老代码库 🫠 40 个模块，8000 行 Python，README 都是过期的。

Last week I inherited a legacy MLOps repo. 40 modules, ~8k lines, no docs, no original authors.

一开始我让 Claude Code 帮我改代码。结果：一堆"看起来很对"但其实会引入 bug 的建议。差点直接 ship 出去 😅

At first I asked the agent to *write* code. It produced confident, plausible suggestions that would have shipped bugs.

后来我换了个用法：**只让它帮我"读"代码，不写代码**。

Then I flipped it: **use the agent to *read* the codebase, not write it.**

我问的问题变具体了：
- 这个 hook 点在不在 retry loop 里？
- 训练 artifact 是从哪里传到 deployment step 的？
- 帮我 grep 出所有 `.select('*')` 的地方

Specific, verifiable questions:
- Is this hook point inside a retry loop?
- Where does the training artifact hand off to deployment?
- Grep every place that assumes column order.

每一个问题它都能秒回，我能秒验证 ✅ 一周下来，我比在这个代码库工作了半年的同事还熟。

Every one of those was answerable and checkable in seconds. By end of week I knew the repo better than a teammate who'd been on it for six months.

**核心洞察 / Core insight:**
Coding agent 在陌生老代码上最大的价值不是"写代码"，而是"帮你看懂代码" 👀

The biggest leverage from a coding agent on legacy code is *comprehension*, not typing.

具体的、可验证的问题 > 模糊的、审美的问题 💡
反映已有结构 > 让它凭空发明新结构 🚫

Specific > vague. Reflect existing structure > invent new structure.

## 标签 / Tags

#AI编程 #ClaudeCode #MLOps #程序员日常 #AI工具 #代码阅读 #legacycode #devexperience #coding #副业和主业
