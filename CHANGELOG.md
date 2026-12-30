# Changelog

All notable changes to Positioning Strategist Agent are listed here. Versions follow semantic versioning.

## v0.4.0

- New: a way to work with no customers yet. Five talks stand in for deals, every line is marked as a guess and `scripts/proof_card_check.py --no-customers` checks it.
- The worked example promises what its 8-week log supports ("within eight weeks"), no longer "within the first week".
- Works for one person: the owner, the leadership team and sales are you.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `positioning-strategist-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
- Rebuilt the method as proof-led positioning: win file, trigger clusters, proof ledger, promise with a swap test, search shelf, explain depth, turn-away line, Proof Card, Reader Path and a pass or fail Proof Scorecard, with a new checker and tests.
