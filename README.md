<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Positioning Strategist Agent: Find the words only you can say, tested on your rivals' own pages. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Positioning Strategist: say what no rival can say

AI agent skill for Claude, ChatGPT and Gemini. Works in Claude Code, Codex, Cursor and GitHub Copilot too.

<h3>Find the words only you can say, tested on your rivals' own pages.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.1" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/positioning-strategist-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of swap_test.py: of three lines for an invented product two fit any rival. One holds six words no rival uses, and two things buyers say are on no rival's page." width="100%"></picture></p>

</div>

**Positioning Strategist Agent** is a free, open-source AI agent skill. It decides where a product stands before anyone writes a page. It starts in ten minutes with three lines tested against the rivals' own words. With deals it goes on to proof-led positioning: a win file of recent deals, trigger clusters that pick who to sell to first by rule, a proof ledger graded Measured, Seen or Said, one promise in the buyer's own unit, the search shelf phrase, how much to explain, a turn-away line, a Proof Card, a Reader Path and a pass or fail scorecard. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Weak proof never reaches the page</h3>

<img align="right" src="assets/row-1.svg" alt="Weak proof never reaches the page: a captured run" width="470">

A claim only heard on a call stays internal. Only measured or seen proof may be public.

<br clear="all">

<h3>The first buyer is chosen by rules</h3>

<img align="right" src="assets/row-2.svg" alt="The first buyer is chosen by rules: quoted from the worked example" width="470">

The lead group is picked from wins, speed to close and accounts you can list, not by whoever shouts loudest.

<br clear="all">

<h3>The promise must not fit a rival</h3>

<img align="right" src="assets/row-3.svg" alt="The promise must not fit a rival: quoted from the worked example" width="470">

It swaps in the old routine and a rival. If the promise still holds, it is too general to keep.

<br clear="all">

<h3>Say who to turn away</h3>

<img align="right" src="assets/row-4.svg" alt="Say who to turn away: quoted from the worked example" width="470">

The card ends with the buyers you should not chase, taken from the deals you lost.

<br clear="all">

**What it won't do:** homepage copy (use the [Homepage Messaging Strategist Agent](https://github.com/bhaweshtibrewal/homepage-messaging-strategist-agent)) or the channel plan (use the [Go-to-Market Strategist Agent](https://github.com/bhaweshtibrewal/go-to-market-strategist-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

The Positioning Strategist agent turns a product and its market into one written decision.

1. **Win file.** The last 12 wins and losses: trigger event, first question, old routine, who signed, days to close and loss reason.
2. **Trigger clusters.** Deals grouped by trigger and first question, and the lead cluster picked by written rules.
3. **Proof ledger.** Every claim graded Measured, Seen or Said. Public copy uses Measured and Seen only.
4. **Promise.** One outcome in the buyer's own unit that fails the swap test against a rival and the old routine.
5. **Search shelf.** The phrase buyers type or the budget line that pays, found in 3 or more sources.
6. **Explain depth.** Three yes or no questions that give Teach, Show or Prove.
7. **Turn-away line.** Who it is not for, drawn from lost and churned deals.
8. **Proof Card and Reader Path.** One card per cluster, a one-line statement and the story order a reader needs.
9. **Scorecard.** A pass or fail Proof Scorecard plus a checker script for the card.

It writes Markdown and JSON files in your project and a list of fields still unproven.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/positioning-strategist-agent
cd positioning-strategist-agent/skills/positioning-strategist-agent/scripts/sample-swap
python3 ../swap_test.py lines.txt rival-north.txt rival-harbour.txt --buyers buyers.txt | grep -vE "they too|^$"
cd "$(git rev-parse --show-toplevel)/examples"
python3 ../skills/positioning-strategist-agent/scripts/proof_card_check.py card-said.json
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/positioning-strategist-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add positioning-strategist -- npx -y bhaweshtibrewal-crew --only positioning-strategist-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

On first use in a project the skill sets itself up. It reads `.crew/profile.md` (shared by every crew member) and
`.crew/positioning-strategist-agent.md`, or detects what it can from your project and asks at most 5 short questions with suggested
defaults. It gathers recent deals, buyer words and any current pitch, then asks for the next stage's goal and where win and loss notes live. Skip any question, or say "reconfigure" later. No secrets are stored, only environment
variable names.

## How it works

1. The skill is one folder: `skills/positioning-strategist-agent/SKILL.md` plus 7 reference files and two scripts that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Never invent facts, numbers, customers or quotes. A field with no evidence says "Unproven" and names the proof that would
  settle it.
- Positioning is a choice with a cost. Every result names who it turns away.
- What a buyer only said is never a public claim. Public words need something measured or seen.
- You recommend and show the trade-off. The user decides. You do not publish.
- A position counts as tested only after real buyers met it in a real page, mail or talk. Until then it is a draft.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Position our product" or "we need a positioning statement."
- "Who should we sell to first?"
- "Every person in the company describes us differently."
- "What should we call this so buyers can find it?"
- "We sell to two very different groups. Is that one story or two?"
- "Write the story order for the deck and the site."
- "Check our current positioning before we rewrite anything."

## Example prompts

```text
Position our product. It is a text-link booking tool for loading docks at small cold stores.
Here are our last 12 wins and losses and five call transcripts: <paste>.

Cluster these deals by trigger and show the lead pick rule by rule.

Grade these claims Measured, Seen or Said and tell me which may go on the site: <paste>.

Write the Reader Path for our lead cluster at Show depth.

Check card/late-fines.json with the card checker and fix the findings.
```

</details>

<details>
<summary><b>What it does not do</b></summary>

## What the script does not do

`swap_test.py` compares words, not meaning. It works in languages that put spaces between words. Open ground is what your buyers talk
about and no rival does.

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

Positioning Strategist Agent is one folder in the open Agent Skills format (`skills/positioning-strategist-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install positioning-strategist-agent@bhaweshtibrewal` or copy `skills/positioning-strategist-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/positioning-strategist-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/positioning-strategist-agent
mkdir -p ~/.agents/skills && cp -R positioning-strategist-agent/skills/positioning-strategist-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. The Gemini app and the Claude API give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Positioning Strategist Agent?

Positioning Strategist Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It decides where a product stands before anyone writes a page. It starts in ten minutes with three lines tested against the rivals' own words. With deals it goes on to proof-led positioning: a win file of recent deals, trigger clusters that pick who to sell to first by rule, a proof ledger graded Measured, Seen or Said, one promise in the buyer's own unit, the search shelf phrase, how much to explain, a turn-away line, a Proof Card, a Reader Path and a pass or fail scorecard.

### Is Positioning Strategist Agent a Claude skill?

Yes. Positioning Strategist Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does Positioning Strategist Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Positioning Strategist Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/positioning-strategist-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Positioning Strategist Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Positioning Strategist Agent installed?

Run `npx skills add bhaweshtibrewal/positioning-strategist-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is Positioning Strategist Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install positioning-strategist-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/positioning-strategist-agent
/plugin install positioning-strategist-agent@positioning-strategist-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/positioning-strategist-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/positioning-strategist-agent
cp -R positioning-strategist-agent/skills/positioning-strategist-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/positioning-strategist-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/positioning-strategist-agent/SKILL.md          the workflow (Agent Skills format)
skills/positioning-strategist-agent/references/       Proof Card, shelf and depth, Reader Path and scorecard rules and a worked example
skills/positioning-strategist-agent/scripts/          proof_card_check.py (standard library only)
tests/                            tests for the script (python3 -I tests/run_all.py)
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/positioning-strategist-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/positioning-strategist-agent/issues/new?template=agent-got-it-wrong.yml&agent=Positioning%20Strategist%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/positioning-strategist-agent/edit/main/skills/positioning-strategist-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Positioning Strategist Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
