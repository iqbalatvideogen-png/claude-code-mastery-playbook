# Claude Code Curriculum

A modular course map. Each module lists the learning outcome, the demo that proves it, and the concept visual. Feature names and commands below were correct when this file was written; verify each one against the official docs and the installed CLI before scripting (see SKILL.md, Research sources). Replace anything that has been renamed.

Module length: 5-12 minutes. Each module has exactly one "you can now..." outcome.

## Track A: Fundamentals (L0-L1)

| # | Module | Outcome | Demo | Concept visual |
| --- | --- | --- | --- | --- |
| A1 | What an agentic CLI is | Explain the loop: read, plan, act with tools, check | Ask it to explain a small repo | Loop diagram (`bytebytego-system-design-style`) |
| A2 | Install and first session | Install, sign in, start in a repo | Fresh machine or container install | Checklist card |
| A3 | Asking well | Give goal, context, constraints, done-criteria | Same task, vague vs specific prompt | Side-by-side split |
| A4 | Approving and undoing | Review a diff, approve, reject, rewind/undo | Accept one edit, reject one, roll back | Timeline of checkpoints |
| A5 | Permission modes | Choose the right mode for a task | Same task in two modes | Mode ladder (risk vs speed) |
| A6 | Slash commands tour | Use the built-in commands you need weekly | `/help` walk-through | Command card grid |

## Track B: Memory and context (L1-L2)

| # | Module | Outcome | Demo | Concept visual |
| --- | --- | --- | --- | --- |
| B1 | CLAUDE.md basics | Write a project memory file that changes behaviour | Before/after on the same task | File tree with memory layers |
| B2 | Memory scopes | Know user vs project vs local memory and imports | Show each file and its effect | Nested scope rings |
| B3 | Context as a budget | Read context usage, compact, clear, restart | Long session, inspect, compact | Stacked budget bar (`3blue1brown-style`) |
| B4 | Splitting work | Keep tasks small, hand off with notes | Plan file + fresh session | Relay baton diagram |

## Track C: Tools and integrations (L2)

| # | Module | Outcome | Demo | Concept visual |
| --- | --- | --- | --- | --- |
| C1 | Built-in tools | Recognise read, edit, search, shell, web tool calls in the UI | Narrate a session's tool calls | Tool palette icons |
| C2 | Settings and permissions files | Allow/deny rules per project | Add a deny rule, watch it block | Rule funnel |
| C3 | MCP fundamentals | Add, list, use and remove an MCP server | One local server end to end | Client-server isometric |
| C4 | MCP trust and scope | Decide which servers to trust and where to scope them | Inspect a server's tools before use | Trust boundary diagram |

## Track D: Extending (L2-L3)

| # | Module | Outcome | Demo | Concept visual |
| --- | --- | --- | --- | --- |
| D1 | Custom slash commands | Package a prompt as a command | Create, run, share via repo | Template-to-command flow |
| D2 | Skills | Write a skill folder with SKILL.md that loads on demand | Skill triggers on the right request only | Progressive disclosure layers |
| D3 | Hooks | Run code on lifecycle events | Formatter after edits, block a risky command | Event lane timeline |
| D4 | Output styles and statusline | Tune how the CLI talks and what it shows | Switch a style, add a statusline | Before/after UI |
| D5 | Plugins | Install, inspect and remove a plugin bundle | Read plugin contents before enabling | Bundle exploded view |

## Track E: Orchestration (L3)

| # | Module | Outcome | Demo | Concept visual |
| --- | --- | --- | --- | --- |
| E1 | Subagents | Define a focused subagent and delegate to it | Parallel research, merged summary | Fan-out / fan-in |
| E2 | Background tasks | Run long commands without blocking the session | Dev server or test watcher in background | Two-lane timeline |
| E3 | Headless and scripting | Non-interactive runs with structured output | Script that summarises a diff | Pipe diagram |
| E4 | CI integration | Review pull requests in CI | Run on a sample PR | CI pipeline isometric |
| E5 | Agent SDK (optional) | Know when to build your own agent | Minimal SDK example | Layer cake: CLI vs SDK |

## Track F: Real-world projects (all levels)

| # | Project | Shows | Parts |
| --- | --- | --- | --- |
| F1 | CLI tool from empty folder | Planning, tests first, iteration | 3 |
| F2 | Legacy repo onboarding | Exploration, CLAUDE.md drafting, safe refactor | 2 |
| F3 | Bug hunt with a failing test | Reproduce, bisect, fix, regression test | 1 |
| F4 | Team rollout | Shared settings, hooks, review policy | 2 |
| F5 | Docs site refresh | Bulk edits with review, link checking | 1 |

## Sequencing rules

1. Never teach a module before its prerequisites: A4 before A5; B1 before D2; C3 before C4; D3 before F4.
2. Every third video is a project (Track F) that reuses the last two features taught.
3. Shorts are cut from modules: one shortcut, one command, one setting, each 30-45 s.
4. A "What changed" video lists only features you have recorded working on the stated version.

## Assessment ideas (for courses)

- End-of-module task: "Make Claude Code do X in your own repo; post the diff."
- Checklists per track (e.g. Track B: a CLAUDE.md under 150 lines with build, test and style commands).
