---
name: claude-code-mastery-playbook
description: "Niche playbook for YouTube channels, courses and Shorts that teach Claude Code (Anthropic's agentic coding CLI). Plans the channel, curriculum and series, then produces authentic tutorials: real terminal recordings with asciinema + agg, VHS tape files or OBS, zoom/pan punch-ins on terminal regions, legible fonts for 1080p and 9:16, secret and path redaction, and a problem → live demo → mechanism → pitfalls → recap script. Covers CLAUDE.md and memory, context management, tools and permissions, MCP servers, skills, hooks, subagents, background tasks, plugins and real-world projects. Use when the user says \"Claude Code tutorial\", \"teach Claude Code\", \"Claude Code course\", \"record a terminal demo\", \"VHS tape\", \"asciinema video\", \"AI coding channel\", \"show MCP / hooks / subagents in a video\". Composes sibling skills for research, script, voice, styles and render."
---

# Claude Code Mastery Playbook

A niche system for teaching Claude Code on video. It decides what to teach and in what order, how to record real sessions that viewers can trust, and which sibling skills turn the recording into a finished film. It does not re-implement animation styles; it routes to them.

## When to use

- Planning a channel, playlist or paid course about Claude Code or agentic coding workflows.
- Producing one tutorial, feature explainer, "build X with Claude Code" project video or a Short tip.
- Recording, cleaning, redacting and framing terminal demos for 16:9 and 9:16.

## When not to use

- A launch film for your own CLI or repo: use `apple-keynote-product-style`.
- Explaining how LLMs or transformers work inside: use `neural-network-explainer-style` (and `computer-vision-education-playbook` for vision models).
- A generic software-architecture explainer with no Claude Code demo: use `bytebytego-system-design-style`.
- Any subject outside this niche: use `ultimate-explainer-playbook`.

## Inputs

Ask once, in one batched message, for whatever is missing:

1. Goal: channel plan, series plan, or a single video (topic).
2. Audience level: L0 never used a terminal, L1 new to Claude Code, L2 daily user, L3 power user / team lead.
3. Format: long video (8-20 min), Short (30-60 s), course module (5-12 min each).
4. Recording setup: OS, terminal app, whether `vhs`, `asciinema`, `agg`, OBS are installed; plan tier and model access (affects which features can be shown).
5. Demo project: a real repo the creator owns, or a throwaway repo to create for the demo.
6. Voice choice per house policy (own voice or ElevenLabs expressive v3 or newer with detailed emotion tags) and aspect(s).

## Workflow

1. **Position** (channel plans only). Pick an archetype and audience ladder from the Method. Hand off to `channel-niche-strategy` for cadence and identity. Gate: user approves positioning; record in `brief.md` `## Decisions`.
2. **Curriculum and series.** Fill `templates/series-plan.md` using the curriculum in `references/curriculum.md`. Gate: user approves the series list and order.
3. **Verify the feature surface.** Before every script, run `claude --version`, open `/help`, read the changelog and the official docs page for the feature (see Research sources). Write each claim into `research/ledger.md` with the doc URL, the CLI version and the date. Hand off claims that matter to `source-verification`. Gate: research direction approved.
4. **Outline and script.** Use the niche structure below. Hand off narration polish to `retention-scriptwriting`. Gate: script approved.
5. **Demo design.** Write a demo spec: repo state, exact prompts, expected visible outcomes, failure you will show, reset commands. Dry-run it once off camera. Gate: user approves the demo spec (a script approval is not a demo approval).
6. **Record for real.** Choose VHS, asciinema + agg, or OBS (table below). Record at final font size. Keep every take; never edit output text. Gate: user approves one clean take (20-40 s excerpt shown first).
7. **Clean and redact.** Run `scripts/cast_tools.py redact` and `trim-idle` on casts; blur regions in video captures. Review frame by frame where secrets could appear. No gate if nothing changed meaning; otherwise show the diff.
8. **Voice.** `voiceover-direction` produces a 20-30 s sample. Gate: voice sample approved.
9. **Visual layer and sample.** Route concept segments with the style table. Produce one 10-20 s representative sample: a terminal punch-in plus one concept diagram. Gate: style + sample approved.
10. **Shot plan.** `storyboard-shot-planning` writes `storyboard/shots.json`; mark every terminal shot with `source: recording`, its file and in/out times. Gate: first full scene approved.
11. **Assemble and QA.** `sound-design-mix` (keystroke beds at low gain, no fake beeps), `video-assembly-render` for both aspects, `video-quality-review` plus the checklist here, then `youtube-publishing-kit` with the CLI version in the description.

## Method

### Channel positioning (pick one, or one primary + one secondary)

| Archetype | Promise | Typical format | Tone |
| --- | --- | --- | --- |
| The Workshop | "Watch me build real things with Claude Code" | 15-30 min project builds, unscripted-feeling but planned | Calm, candid about failures |
| The Field Manual | "One feature, fully understood, in 8 minutes" | Feature deep dives + 45 s tips | Precise, structured |
| The Team Lead | "Roll Claude Code out safely to a team" | Workflows, governance, CI, cost, security | Sober, evidence-first |

Audience ladder: L0 terminal basics and install; L1 first sessions, prompts, permissions, CLAUDE.md; L2 context management, custom commands, MCP, skills, hooks; L3 subagents, headless and CI use, plugins, team settings, large-codebase strategy. Label every video with its level in the title card and description.

Content pillars: (1) Fundamentals, (2) Configuration and memory, (3) Extending (MCP, skills, hooks, plugins), (4) Orchestration (subagents, background work, headless), (5) Real projects, (6) What changed (release breakdowns).

### Series ideas (evergreen)

1. "Your first 10 minutes": install, login, first prompt, approving an edit, undoing it.
2. "CLAUDE.md that actually helps": before/after on the same task with and without project memory.
3. "Context is a budget": watching context fill, compacting, clearing, and splitting work.
4. "Permission modes explained": the same task in each mode and what it asks you.
5. "Plan first, then build": using plan mode on a refactor.
6. "Connect a tool with MCP": add one MCP server, use it, remove it, discuss trust.
7. "Write your first skill": a repeatable task packaged as a skill, tested on two repos.
8. "Hooks as guardrails": a formatter on edit and a block on a dangerous command.
9. "Subagents for parallel research": fan out three questions, merge results.
10. "Headless mode in CI": a non-interactive run that reviews a pull request.
11. "Plugins: install, inspect, uninstall": read what a plugin adds before trusting it.
12. "Build a CLI from an empty folder" (Workshop project, 3 parts).
13. "Legacy rescue": onboarding Claude Code to an unfamiliar 50k-line repo.
14. Short tips: one keyboard shortcut, one slash command, one setting per Short.

Timely ideas: watch the official changelog and release notes; each new version becomes a "What changed" candidate only after you have used the feature on camera. Score candidates with `topic-discovery` (demand, novelty, demo-ability). A feature you cannot demo yet becomes a note in the next roundup, not a video.

### Research sources

| Source | Good for |
| --- | --- |
| Official docs (code.claude.com/docs, docs.claude.com) | Feature behaviour, settings names, file locations, supported platforms |
| Changelog in the anthropics/claude-code GitHub repo, `/release-notes` in the CLI | What changed and in which version |
| `claude --help`, `/help`, `/config` in the installed CLI | Ground truth for the version you record |
| Anthropic engineering blog and announcement posts | Recommended practices, intent behind features |
| GitHub issues in the official repo | Known bugs and workarounds (cite as "reported", not as fact) |
| MCP specification site and official server repos | MCP concepts, transport types, server setup |

Features, command names, shortcuts and defaults change quickly. Treat everything in this skill as a starting map, not as current fact. Re-verify against the docs and the installed version on recording day, and put the CLI version on screen and in the description.

### Recording tool choice

| Tool | Use when | Output | Notes |
| --- | --- | --- | --- |
| VHS (charmbracelet/vhs) `.tape` | Repeatable shell sequences, Shorts, intros | GIF/MP4/WebM at exact size | Runs real commands. For Claude Code's interactive UI use `Wait+Screen` on visible text and generous `Sleep`; model output timing varies. See `templates/demo.tape`. |
| asciinema + agg | Real interactive sessions you want to trim and redact as text | `.cast` -> GIF via agg -> MP4 via FFmpeg | Text-based, so redaction is exact. `scripts/cast_tools.py` trims idle, speeds up, redacts. |
| OBS screen capture | IDE + terminal side by side, browser, desktop app | MP4/MKV | Record a 1920x1080 canvas; crop the terminal in post. Blur secrets with masks. |

Details and commands: `references/recording-pipeline.md`.

### Legibility numbers

- 16:9 master (1920x1080): terminal font 28-32 px, 90-100 columns x 26-30 rows, padding 48-64 px. Minimum glyph cap height on screen 18 px.
- 9:16 master (1080x1920): either record natively at 58-62 columns x 44-50 rows with 26-28 px font, or record 16:9 and punch in on a 60-column region (scale 1.6-1.8x). Keep text inside y 140-1700.
- Theme: high-contrast dark (background around `#0E1116`, foreground `#E6EDF3`) or a light theme for daytime tutorials (`#FAFAF7` / `#1F2328`). Accent highlight box `#F5C542` at 3 px, radius 8 px.
- Punch-in: ease-in-out 0.5-0.7 s, hold at least 2.0 s after the text appears, max zoom 2.2x, never zoom while text is still scrolling.
- Cursor: block cursor, blink off in recordings (blink causes flicker in GIFs).

### Script structure for this niche

| Section | Length (long / Short) | What happens |
| --- | --- | --- |
| Problem | 20-40 s / 3-5 s | A concrete pain in a real repo, shown not described |
| Live demo | 40-50 % / 60 % | The real session, punch-ins on the decisive lines |
| Mechanism | 15-25 % / 15 % | What happened under the hood, using a diagram (see routing) |
| Pitfalls | 10-15 % / 10 % | A real failure or limit, shown on screen, and how to avoid it |
| Recap | 20-30 s / 5 s | One exact command or file path on screen per beat, at most one support line, CLI version in a corner; up to three beats |

### Openers, acts and pacing in this niche

Every film follows docs/ART-DIRECTION.md: the idea is on screen within 3.5 s (never a title card or greeting first), 4-6 acts each with its own camera position and light, a one-sentence visual brief per beat ("The viewer sees [object] do [action] in [place], revealing [idea]"), one main phrase or number per beat, a focus change every 3.5-5 s (Shorts 1-2 s), and burned-in captions in their own band (16:9 y 860-988; 9:16 y 1500-1700). Terminal and UI shots may carry more text because they depict a UI, but punch in so the one line that matters fills at least 40 % of the frame width.

| Opener | Claude Code example (hypothetical) | Build in |
| --- | --- | --- |
| Divergence | Same task, two terminals side by side: one without a CLAUDE.md drifts, one with it finishes | recording + split screen in `deterministic-canvas-engine` |
| Result first (cold open) | The finished, passing test run, then "Twelve minutes ago this repo had no tests" | recording |
| Myth redaction | "Agents need step-by-step prompts", struck through; "Agents need context" stamped above | `kinetic-typography-style` |

- Acts: Problem (act 1-2), Live demo (act 3), Mechanism (act 4, a diagram with a different light and camera from the terminal), Pitfalls (act 5), Recap (act 6).
- Cursor zoom on the decisive line within 1 s of it appearing; hold 0.8-1.2 s before scrolling on.

### Style routing

| Video segment | Primary sibling | Combine with |
| --- | --- | --- |
| Terminal demo framing, punch-ins, callouts | `deterministic-canvas-engine` (composite recording + highlight boxes) | `camera-direction-cinematics` for motivated zooms |
| How the agent loop, tools, MCP or subagents connect | `bytebytego-system-design-style` | `whiteboard-sketch-style` for a friendlier L0/L1 look |
| Context window, tokens, compaction | `3blue1brown-style` (bars, budgets) | `visual-capitalist-data-style` for cost or usage charts |
| Hooks and lifecycle events | `bytebytego-system-design-style` timeline lane | `kinetic-typography-style` for event names |
| Short tips | `kinetic-typography-style` | recording punch-in |
| Host-led commentary channel | `stickman-talking-host-style` | `stickman-minimal-style` for asides |
| Release roundup | `kinetic-typography-style` + recordings | `apple-keynote-product-style` only for a channel intro, never for fake product shots |

### Accuracy and ethics rules

1. Every terminal frame comes from a real recording of the stated version. No mocked or retyped model output, no composited "ideal" answers. If you re-create a UI for a diagram, label it "illustration".
2. Show at least one failure, retry or wrong turn per long video when it happened. Do not cut so aggressively that success looks guaranteed.
3. Speed changes are disclosed with an on-screen tag ("4x", "time skipped 2 min").
4. Redact API keys, tokens, `.env` contents, emails, internal hostnames, customer data and full home paths. Prefer a demo user and a demo repo so there is nothing to redact.
5. Never demo bypassing permission prompts or safety settings as a recommended practice; if you explain a permissive mode, show the risk and the safer default.
6. Do not imply endorsement by Anthropic. Do not use Anthropic logos beyond nominative mention.
7. Prices, plan limits and model names change: quote them with the date and source or leave them out.

## Quality checklist

- [ ] Idea on screen within 3.5 s with one of the openers above; 4-6 acts with their own camera and light; every beat has a visual brief and passes the two-second no-text test; captions clear of focal objects.
- [ ] CLI version and recording date are on screen once and in the description.
- [ ] Every feature claim has a ledger row with an official URL checked within 7 days of publish.
- [ ] All terminal shots come from files in `scenes/recordings/`; none are hand-typed mockups.
- [ ] `cast_tools.py scan` reports zero secret matches; video captures reviewed at 1 fps for secrets.
- [ ] Smallest terminal text is readable on a phone (cap height >= 18 px in the final frame).
- [ ] Punch-ins hold >= 2 s on settled text; no zoom during scrolling.
- [ ] Sped-up or skipped sections are labelled.
- [ ] One pitfall or failure is shown and explained.
- [ ] 9:16 version keeps the decisive line inside y 140-1700.
- [ ] Recap shows the exact command, file path or setting name.

## Common mistakes

- Recording at a small font and zooming later: text turns soft. Record at final size.
- Narrating features from memory; a renamed command makes the whole video stale.
- Demo repos with real company code, tokens in shell history or a personal email in git config.
- Cutting every pause so the agent looks instant; viewers then distrust their own experience.
- Long unbroken scroll of model output with no punch-in or summary.

## Troubleshooting

| Problem | Fix |
| --- | --- |
| VHS tape stalls waiting for Claude | Replace fixed `Sleep` with `Wait+Screen@120s /pattern/`; keep prompts deterministic; or record with asciinema instead. |
| GIF banding or huge files | Render MP4 from the cast via agg -> FFmpeg (`-pix_fmt yuv420p -crf 18`); avoid gradients in the theme. |
| Unicode box characters misaligned in agg | Pass a font with full box-drawing coverage (`--font-family "JetBrains Mono"`), match terminal cols/rows to the cast header. |
| Text too small in 9:16 | Re-record natively at ~60 columns, or punch in on a 60-column window at 1.7x. |
| A secret appears in one frame | Re-run `cast_tools.py redact`; for video, mask the region for the whole shot, not just the frame. |
| Feature behaves differently than the docs | Record what happens, cite the version, and file or link the issue; do not re-shoot until it "looks right". |

## Works with

- Upstream: `video-explainer`, `channel-niche-strategy`, `topic-discovery`, `deep-topic-research`, `source-verification`.
- Story and voice: `story-architecture`, `retention-scriptwriting`, `voiceover-direction`.
- Visuals: `bytebytego-system-design-style`, `3blue1brown-style`, `whiteboard-sketch-style`, `kinetic-typography-style`, `stickman-talking-host-style`, `deterministic-canvas-engine`, `camera-direction-cinematics`, `storyboard-shot-planning`.
- Finish: `sound-design-mix`, `video-assembly-render`, `video-quality-review`, `youtube-publishing-kit`.
- Files here: `references/curriculum.md`, `references/recording-pipeline.md`, `templates/demo.tape`, `templates/series-plan.md`, `templates/demo-spec.md`, `scripts/cast_tools.py`, `examples/hooks-guardrails-episode.md`.
