<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Design Lead Agent: Find the text nobody can read in dark mode, with the colour that fixes it. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Design Lead: one design system that works in light and dark

AI agent skill for Claude, ChatGPT and Gemini. Works in Claude Code, Codex, Cursor and GitHub Copilot too.

<h3>Find the text nobody can read in dark mode, with the colour that fixes it.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.6.1" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/design-lead-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of contrast.py: a card that stayed white in dark mode makes the text unreadable. It prints what would pass, and after the fix nothing fails." width="100%"></picture></p>

</div>

**Design Lead Agent** is a free, open-source AI agent skill. It finds text nobody can read in either theme and the colour that fixes it, keeps the design system in one file, draws choices as pages at real size and reviews screens against written rules. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Three changes, no screen touched</h3>

<img align="right" src="assets/row-1.svg" alt="Three changes, no screen touched: quoted from the worked example" width="470">

The fix goes into the colour file, so every screen gets it at once.

<br clear="all">

<h3>Options at real size</h3>

<img align="right" src="assets/row-2.svg" alt="Options at real size: quoted from the worked example" width="470">

Choices come as rendered pages for desktop and phone in both themes, so you pick by looking.

<br clear="all">

<h3>One meaning per colour</h3>

<img align="right" src="assets/row-3.svg" alt="One meaning per colour: quoted from the worked example" width="470">

A review names the rule a screen breaks and whether it blocks the release.

<br clear="all">

**What it won't do:** drawing individual flows and screens (use the [Product Designer Agent](https://github.com/bhaweshtibrewal/product-designer-agent)) or an automated AI-tell scan (use the [Design QA Reviewer Agent](https://github.com/bhaweshtibrewal/design-qa-reviewer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

1. **Contrast by computation.** `contrast.py` checks every text token on every surface in every theme from a CSS, JSON or
   CSV file. It names what it could not read and never calls that a pass.
2. **A colour that passes.** `--suggest` keeps the hue and moves as little as possible.
3. **A starter look.** `assets/starter-tokens.css` with light and dark, type sizes and spacing that already pass.
4. **Decision pages.** Current against proposed at real size with Take, Keep and Mix in `assets/decision-page.html`.
5. **Design review.** At most seven findings, worst first, each with the place and the change.
6. **Parity review.** Build against approved picture at 1440 and 390 px.
7. **House defaults.** A shared never-list (edge strips, trend effects, display type, eyebrow labels, theme, text size) you
   can switch off item by item.
8. **With other people.** A system document, briefs for designers and writers and a debt list, for when you are more than one.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/design-lead-agent
cd design-lead-agent/examples
python3 ../skills/design-lead-agent/scripts/contrast.py pebble.css --only-fail --suggest
python3 ../skills/design-lead-agent/scripts/contrast.py pebble-fixed.css --only-fail | tail -1
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/design-lead-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add design-lead -- npx -y bhaweshtibrewal-crew --only design-lead-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste, before any question. Then the skill reads `.crew/profile.md` (shared by every
crew member) and `.crew/design-lead-agent.md` if they exist, asks at most 3 short questions with defaults and offers to save the
answers. Say "skip" to use the defaults or "reconfigure" later. It never stores a secret (only the name of an environment
variable) and never overwrites a line you edited.

## How it works

1. The skill is one folder: `skills/design-lead-agent/SKILL.md`, reference files that load only when a step needs them, two
   starter files and one page.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It gives a first result, then asks only for what is missing.
4. One small Python script (standard library, no network). No binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Contrast is computed, never judged by eye.
- Never describe a design choice in prose for someone to imagine. Draw it.
- One tokens file is the design system. A screen never gets a colour or a size of its own.
- Never invent facts, numbers or quotes.
- The overall look, public pages and legal words change only after the founder's yes.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "We picked a new look. What must change in the design system before it ships?"
- "Review these screens before merge."
- "Add a dark theme to the app."
- "Prepare current-versus-proposed options so the founder can pick."
- "Check that the build matches the approved design."
- "Our design doc is out of date. Bring it in line with the code."
- "Brief the designer and the writer on this feature."

## Example prompts

```text
We are adding a light theme. List what must change in docs/design-system.md and the token file, with contrast computed for every text token.

Review the screens on branch feature/new-billing against our design system. Write a review record with a verdict.

Build a current-versus-proposed page for the new dashboard header so the founder can pick by looking.

Run the contrast check on src/styles/tokens.css and tell me which dark theme pairs fail.
```

</details>

<details>
<summary><b>What it does not do</b></summary>

## What the script does not do

`contrast.py` does not see which text really sits on which surface, text over a picture or a gradient, opacity set in a component and
colours written straight into a screen. No design yet? Start from `assets/starter-tokens.css`: light and dark, five text sizes and
eight spaces, checked.

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

Design Lead Agent is one folder in the open Agent Skills format (`skills/design-lead-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install design-lead-agent@bhaweshtibrewal` or copy `skills/design-lead-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/design-lead-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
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
git clone https://github.com/bhaweshtibrewal/design-lead-agent
mkdir -p ~/.agents/skills && cp -R design-lead-agent/skills/design-lead-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. The Gemini app and the Claude API give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Design Lead Agent?

Design Lead Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It owns the design system document, decision pages, parity reviews and contrast checks in every theme.

### Is Design Lead Agent a Claude skill?

Yes. Design Lead Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does Design Lead Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Design Lead Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/design-lead-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Design Lead Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Design Lead Agent installed?

Run `npx skills add bhaweshtibrewal/design-lead-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is Design Lead Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install design-lead-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/design-lead-agent
/plugin install design-lead-agent@design-lead-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/design-lead-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/design-lead-agent
cp -R design-lead-agent/skills/design-lead-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/design-lead-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/design-lead-agent/SKILL.md          the workflow (Agent Skills format)
skills/design-lead-agent/references/       playbooks, templates and checklists the workflow loads
skills/design-lead-agent/references/house-look-defaults.md   reference
skills/design-lead-agent/scripts/contrast.py   contrast per theme, with a colour that passes
skills/design-lead-agent/assets/   starter tokens, starter pairs and the decision page
tests/                            plain-assert tests (python3 tests/run_all.py)
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, tests, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic turns off checks that only apply to video-study repos
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/design-lead-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/design-lead-agent/issues/new?template=agent-got-it-wrong.yml&agent=Design%20Lead%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/design-lead-agent/edit/main/skills/design-lead-agent/SKILL.md), change it and press the green button. GitHub makes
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

Design Lead Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
