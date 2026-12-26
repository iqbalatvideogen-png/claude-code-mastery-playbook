# demo.tape - VHS recording template for a Claude Code tutorial segment.
# Records a REAL session: nothing here fakes output. Edit the placeholders in <>.
# Check syntax first:  vhs validate demo.tape
# Record:              vhs demo.tape
# Verify current Claude Code commands against the official docs before recording.

# ---------- outputs (16:9 master) ----------
Output out/demo-16x9.mp4
Output out/demo-16x9.gif

# ---------- terminal look ----------
Set Shell "bash"
Set FontFamily "JetBrains Mono"
Set FontSize 30
Set LineHeight 1.2
Set Width 1920
Set Height 1080
Set Padding 56
Set Theme "Catppuccin Mocha"
Set CursorBlink false
Set TypingSpeed 40ms
Set Framerate 30
Set PlaybackSpeed 1.0

# For a native 9:16 take, duplicate this file and change:
#   Output out/demo-9x16.mp4 / Set Width 1080 / Set Height 1920 / Set FontSize 27 / Set Padding 72

# Fail fast if tools are missing.
Require git
Require claude

# ---------- hidden setup: clean, neutral environment ----------
Hide
Type "export HISTFILE=/dev/null PS1='$ '"
Enter
Type "cd <path-to-demo-repo> && git status --short && clear"
Enter
Sleep 500ms
Show

# ---------- beat 1: show the problem (real command, real output) ----------
Type "<command that shows the problem, e.g. the failing test command>"
Sleep 600ms
Enter
Wait+Screen@60s /\$ $/
Sleep 2s

# ---------- beat 2: start Claude Code and give one clear prompt ----------
Type "claude"
Enter
# Wait until the interactive input is ready. Adjust the regex to text your version shows.
Wait+Screen@60s /<text visible when the input box is ready>/
Sleep 1s
Set TypingSpeed 25ms
Type "<your exact prompt: goal + constraint + how to verify>"
Sleep 800ms
Enter

# ---------- beat 3: let it work; wait for a visible completion signal ----------
# Model timing varies. Wait on screen text instead of guessing sleeps.
Wait+Screen@300s /<text that appears when the step finishes or asks for approval>/
Sleep 2s

# If your demo includes approving an edit, show the decision deliberately:
# Sleep 1.5s
# Type "<key the UI asks for>"
# Wait+Screen@300s /<text after approval completes>/

# ---------- beat 4: prove the result outside the agent ----------
# Exit the session using the method your version documents, then verify.
Ctrl+C
Sleep 500ms
Ctrl+C
Wait+Screen@30s /\$ $/
Set TypingSpeed 40ms
Type "<verification command, e.g. run the tests again>"
Enter
Wait+Screen@120s /\$ $/
Sleep 3s
