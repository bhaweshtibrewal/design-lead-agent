# Changelog

All notable changes to Design Lead are listed here. Versions follow semantic versioning.

## v0.6.3

Fixes in `scripts/contrast.py`. Each one has a test that failed before:

- With see-through text `--suggest` could offer the background its own failing colour as the repair. It now offers only a colour for the text.
- A name that stands twice with two colours was checked with the last one only. The pair is now named as not checked.
- A second colour on the same line was dropped without a word. The line is now named as not read.
- Lines of a `--pairs` file that are no pair were dropped without a word. They are now named and the run does not pass.
- A short form of a typed flag such as `--req` lost against the saved answer. What you type wins again.

## v0.6.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.6.1

- The page has a new title: "Design Lead: one design system that works in light and dark". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.6.0

- Fixed: a dark theme that changed only the page colour got no dark rows at all, so black text on a black page passed. Dark
  now inherits what it does not set and says so in the row.
- Fixed: see-through text such as `rgba(0,0,0,.3)` was read as solid black and passed. It is laid on its surface first.
- Fixed: `hsl()`, `oklch()` and other colours were left out without a word. hsl, oklch, oklab, `light-dark()` and bare channels
  are read. Anything else is listed under NOT CHECKED and the run ends with exit 2. If you relied on an earlier "0 below the
  threshold", run it again.
- Fixed: `:root:not(.dark)` was taken for the dark theme.
- New: `--suggest` prints the nearest colour of the same hue that passes on every surface. `--pairs` checks only the pairs you use.
- New: names with link, label, heading or placeholder count as text. `--x-foreground` and `--on-x` are checked on `--x`.
- New: `assets/starter-tokens.css`, a first design system in light and dark that passes the check.
- Changed: a founder without a designer is the default. `SKILL.md` is shorter and gives a first result before it asks.

## v0.5.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.4.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.3.0

- Added `references/reference-brands.md`: using other brands as reference without copying them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `design-lead-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
