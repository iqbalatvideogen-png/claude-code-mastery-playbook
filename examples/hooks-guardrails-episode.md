# Worked example: "Hooks as guardrails" (Field Manual, L2)

## User request

> I run a small channel about AI coding. Make me a 10-minute video showing how Claude Code hooks can auto-format files and stop dangerous shell commands. 16:9 plus a Short. I'll record my own voice.

## Questions the skill asks (one batch)

1. Which OS and terminal will you record on, and do you have VHS or asciinema installed?
2. Which Claude Code version is installed (`claude --version`)?
3. Demo repo: a throwaway TypeScript or Python repo is suggested. Which do you prefer?
4. Should the Short be cut from the long video (default) or scripted separately?

Assumed answers: Linux, asciinema + agg available, Python repo, Short cut from the long video.

## Research ledger excerpt (`research/ledger.md`)

| Claim | Evidence | Source | Date | Confidence | Status |
| --- | --- | --- | --- | --- | --- |
| Hooks run user-defined shell commands at lifecycle events | Hooks reference page | official docs URL (fill in) | recording day | high | verify on recording day |
| A pre-tool hook can block a tool call | Hooks reference + own recording take02 | docs + `scenes/recordings/take02.cast` | recording day | high | confirmed on version X |
| Event names used in the script | Hooks reference | docs | recording day | high | must match installed version |

(Event names and config keys are copied from the docs on the day, not from memory.)

## Outline (problem -> demo -> mechanism -> pitfalls -> recap)

| Beat | Time | Content | Visual |
| --- | --- | --- | --- |
| [B01] | 0:00-0:25 | Problem: an agent edit leaves files unformatted; a hypothetical `rm -rf build/ ../` typo is shown as text only, never run | Real terminal: messy diff; typed command shown in a red-outlined illustration card labelled "illustration" |
| [B02] | 0:25-1:10 | What a hook is, in one sentence; where config lives | `bytebytego-system-design-style`: lifecycle lane with event nodes |
| [B03] | 1:10-3:30 | Demo 1: add a format-after-edit hook; ask for an edit; show formatted result | asciinema take01, punch-in on the hook config (cols 0-70, rows 4-16) for 2.5 s |
| [B04] | 3:30-6:00 | Demo 2: a pre-tool hook script that rejects commands matching a deny pattern; ask the agent to clean the build folder; watch the block message | take02, punch-in on the block message, hold 3 s |
| [B05] | 6:00-7:30 | Mechanism: input JSON to the hook, exit code decides, message returned to the agent | Lane diagram with a packet travelling; JSON keys typeset from the docs |
| [B06] | 7:30-8:50 | Pitfalls: slow hooks stall every edit (show a 3 s sleep hook and the lag, labelled), regex too broad blocks safe commands | take03 real lag, timer overlay |
| [B07] | 8:50-9:40 | Recap: three short beats, each one file path or command on screen, version badge in a corner | Recap shots (not one bullet card) |

## Recording plan

- Machine prep from `references/recording-pipeline.md` §0; user `demo`, repo `hooks-demo`.
- Font 30 px, 96x28, theme dark `#0E1116` / `#E6EDF3`.
- Takes: take01 (format hook), take02 (block), take03 (slow hook). Keep all raw casts.
- Cleaning: `cast_tools.py scan` -> `redact --replace-home '~'` -> `trim-idle --max-gap 1.2`. Section 4:10-4:40 sped 2x with an on-screen "2x" tag.

## Style routing for this episode

- Terminal shots: `deterministic-canvas-engine` composite with eased punch-ins (`camera-direction-cinematics`).
- Lifecycle diagram: `bytebytego-system-design-style` in the series' palette.
- Short (45 s): `kinetic-typography-style` hook line "Make the agent unable to run this command" + take02 punch-in at 9:16, native crop of 60 columns.

## Gates recorded in `brief.md`

| Gate | Artefact shown |
| --- | --- |
| Outline | `story/outline.md` |
| Script | `script/script.md` |
| Demo spec | `scenes/demo-spec.md` |
| Take approval | 30 s excerpt of take02 |
| Voice sample | 25 s of creator recording, `voice/sample.wav` |
| Style sample | 15 s: punch-in + lifecycle diagram |
