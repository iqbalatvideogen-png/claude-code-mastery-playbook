# Claude Code Mastery Playbook

> Niche system for Claude Code tutorials: real terminal demos, recordings, MCP/skills/hooks/subagents curriculum.

Part of the **[AI Video Production Skills](https://github.com/iqbalatvideogen-png/AI-Video-Production-Skills)** library (Niche playbooks). Version 1.3.1.

Niche playbook for YouTube channels, courses and Shorts that teach Claude Code (Anthropic's agentic coding CLI). Plans the channel, curriculum and series, then produces authentic tutorials: real terminal recordings with asciinema + agg, VHS tape files or OBS, zoom/pan punch-ins on terminal regions, legible fonts for 1080p and 9:16, secret and path redaction, and a problem → live demo → mechanism → pitfalls → recap script. Covers CLAUDE.md and memory, context management, tools and permissions, MCP servers, skills, hooks, subagents, background tasks, plugins and real-world projects. Use when the user says "Claude Code tutorial", "teach Claude Code", "Claude Code course", "record a terminal demo", "VHS tape", "asciinema video", "AI coding channel", "show MCP / hooks / subagents in a video". Composes sibling skills for research, script, voice, styles and render.

## Install

Claude Code (personal skills folder):

```bash
git clone https://github.com/iqbalatvideogen-png/claude-code-mastery-playbook.git ~/.claude/skills/claude-code-mastery-playbook
```

Project-only install: clone into `<your-project>/.claude/skills/claude-code-mastery-playbook` instead.

Claude.ai / Claude Desktop: download this repo as a ZIP and upload it under Settings → Capabilities → Skills.

Check: start Claude Code and ask *"What skills do you have for video?"*. `claude-code-mastery-playbook` should be listed.

## Use

Just describe what you want; Claude loads the skill when the request matches. You can also name it:

```text
Use the claude-code-mastery-playbook skill to ...
```

For the full idea-to-video pipeline, also install `video-explainer`, which routes between all skills in the library.

## What's inside

```text
SKILL.md
VERSION
examples/
  hooks-guardrails-episode.md
references/
  curriculum.md
  recording-pipeline.md
scripts/
  cast_tools.py
templates/
  demo-spec.md
  demo.tape
  series-plan.md
```

## Requirements

See the *Inputs* and *Workflow* sections of [SKILL.md](SKILL.md). Typical tools: Python 3.10+, Node 18+, FFmpeg, Playwright (Chromium) for code-rendered styles. Narration uses your own recorded voice or ElevenLabs (API key in the `ELEVENLABS_API_KEY` environment variable, never in chat).

## Credits

Original skill. Technique research drew on the MIT-licensed [DoorlessAI explainer-video](https://github.com/doorlessai/explainer-video) and [stickman-video-director](https://github.com/doorlessai/stickman-video-director) projects; no code or text was copied from them.

## License

MIT. See [LICENSE](LICENSE).
