# Recording Pipeline: Authentic Terminal Demos

Goal: real sessions, legible on a phone, free of secrets, framed with motivated zooms.

## 0. Prepare the machine (every session)

1. Use a dedicated OS user or container named `demo` so paths read `/home/demo/...`.
2. Fresh demo repo: `git init`, a neutral author (`git config user.name "Demo"`, `user.email demo@example.com`).
3. Empty shell history for the session: start the shell with `HISTFILE=/dev/null`.
4. Set a short prompt: `PS1='$ '` (bash) or `PROMPT='%~ $ '` (zsh).
5. Load no real `.env`. If a key is needed, export it before recording in another window; never `cat` or `echo` it.
6. Disable notifications and clocks that leak personal info.
7. Terminal: 28-32 px font for 16:9, blink off, block cursor, theme set (see SKILL.md Legibility numbers).
8. Note `claude --version` in `research/ledger.md`.

## 1. VHS (scripted, repeatable)

Install: see the charmbracelet/vhs README (package managers or Go). It also needs `ttyd` and `ffmpeg`.

```bash
vhs validate templates/demo.tape   # syntax check without recording
vhs templates/demo.tape            # records; output paths come from the Output lines
```

Rules:
- Put setup behind `Hide` / `Show` so viewers see only the meaningful part.
- For interactive Claude Code sessions, prefer `Wait+Screen@<timeout> /regex/` over guessing `Sleep` durations. Pick a regex for text that appears when the step is done (for example the input prompt returning).
- VHS runs real commands. The output is authentic, but a model's wording differs per run: record several takes and choose one; never edit its text.
- Use `Set TypingSpeed 40ms` for commands and 25ms for long prompts; pause `Sleep 600ms` before `Enter` so viewers can read.

## 2. asciinema + agg (real interactive session)

```bash
asciinema rec scenes/recordings/take01.cast --idle-time-limit 2 --cols 96 --rows 28
# ... do the session, exit to stop ...
python3 scripts/cast_tools.py scan scenes/recordings/take01.cast
python3 scripts/cast_tools.py redact scenes/recordings/take01.cast -o scenes/recordings/take01.clean.cast \
  --extra '/home/[a-z]+' --replace-home '~'
python3 scripts/cast_tools.py trim-idle scenes/recordings/take01.clean.cast -o scenes/recordings/take01.trim.cast --max-gap 1.2
agg --font-size 30 --font-family "JetBrains Mono" --theme monokai \
  scenes/recordings/take01.trim.cast scenes/recordings/take01.gif
ffmpeg -i scenes/recordings/take01.gif -movflags +faststart -pix_fmt yuv420p \
  -vf "fps=30,scale=trunc(iw/2)*2:trunc(ih/2)*2:flags=neighbor" -crf 18 scenes/recordings/take01.mp4
```

Notes:
- asciinema 2.x writes asciicast v2 (absolute times); 3.x writes v3 (relative intervals). `cast_tools.py` reads and writes both.
- agg flags differ between versions; run `agg --help` and adapt. If agg is unavailable, play the cast in a terminal and capture with OBS.
- `speed` subcommand: `cast_tools.py speed in.cast -o out.cast --factor 2 --from 12 --to 40` speeds a section; label it "2x" on screen.

## 3. OBS (IDE, browser, mixed windows)

- Canvas 1920x1080, 30 or 60 fps, CQP/CRF ~18, MKV container (remux to MP4 after).
- One scene per layout: terminal full, IDE + terminal split, browser.
- Use display capture only on a clean desktop, or window capture for the terminal.
- Secrets: add a blur filter source over known risky regions before recording; still review the take at 1 fps.

## 4. Zoom and pan on terminal regions

Compute the region in pixels from terminal cells:
- `cell_w = font_px * 0.6` (typical monospace advance), `cell_h = font_px * line_height` (1.2 by default).
- Region from column c0..c1 and row r0..r1: `x = pad + c0*cell_w`, `y = pad + r0*cell_h`, `w = (c1-c0)*cell_w`, `h = (r1-r0)*cell_h`.
- Zoom factor `z = min(1920/w, 1080/h, 2.2)` for 16:9.

Animated punch-in with FFmpeg `zoompan` (ease-in-out over 0.6 s starting at 4.0 s, centred on (cx, cy) in source pixels):

```bash
ffmpeg -i take01.mp4 -vf "zoompan=z='1+(Z-1)*(0.5-0.5*cos(PI*min(1,max(0,(in_time-4.0)/0.6))))':\
x='max(0,min(iw-iw/zoom,CX-iw/zoom/2))':y='max(0,min(ih-ih/zoom,CY-ih/zoom/2))':d=1:s=1920x1080:fps=30" \
  -c:v libx264 -crf 18 -pix_fmt yuv420p take01-zoom.mp4
```

Replace `Z`, `CX`, `CY` with numbers. For several zooms, prefer compositing the recording in `deterministic-canvas-engine` (draw the video frame scaled by an eased camera, plus a highlight box in `#F5C542`), which keeps zooms in the shot list and renders both aspects.

9:16 from a 16:9 recording: crop a 60-column window around the active line, scale to 1080 wide, place it at y 360-1100, captions under it at y 1200-1600.

## 5. Redaction review

1. `cast_tools.py scan` on every cast (exit code 1 if matches).
2. For video: extract 1 fps frames (`ffmpeg -i take.mp4 -vf fps=1 review/frames/%04d.png`) and look through them.
3. Patterns to check by eye: keys, tokens, emails, hostnames, IPs, customer names, private repo names, browser tabs, notification popups.
4. A leaked live key must be revoked, not only blurred.

## 6. File layout in the project

```
scenes/recordings/take01.cast        raw (never published)
scenes/recordings/take01.clean.cast  redacted
scenes/recordings/take01.mp4         rendered
scenes/recordings/README.md          version, date, take notes, speed changes
```
