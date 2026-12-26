#!/usr/bin/env python3
"""cast_tools.py - inspect, redact, trim and re-time asciinema recordings (asciicast v2 and v3).

Subcommands
  info       print header, duration, event count
  scan       report likely secrets (exit 1 if any found)
  redact     replace secrets and optional extra regexes in output events
  trim-idle  cap every pause between events at --max-gap seconds
  speed      multiply speed by --factor inside [--from, --to] (seconds, original timeline)
  demo       write a small synthetic cast for testing

Only the standard library is used. Output text is never invented: redaction replaces
matched characters with a same-purpose placeholder such as [REDACTED-KEY].
"""
import argparse
import json
import re
import sys

SECRET_PATTERNS = [
    ("anthropic-key", r"sk-ant-[A-Za-z0-9_\-]{8,}"),
    ("openai-style-key", r"\bsk-(?!ant-)[A-Za-z0-9_\-]{20,}"),
    ("github-token", r"\b(?:ghp|gho|ghu|ghs|ghr|github_pat)_[A-Za-z0-9_]{20,}"),
    ("aws-access-key", r"\bAKIA[0-9A-Z]{16}\b"),
    ("google-api-key", r"\bAIza[0-9A-Za-z_\-]{35}\b"),
    ("slack-token", r"\bxox[abprs]-[A-Za-z0-9\-]{10,}"),
    ("bearer-token", r"(?i)bearer\s+[A-Za-z0-9\-_.=]{20,}"),
    ("private-key-block", r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    ("env-assignment", r"(?i)\b[A-Z0-9_]*(?:API_KEY|SECRET|TOKEN|PASSWORD)[A-Z0-9_]*\s*=\s*\S+"),
    ("email", r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b"),
]
SAFE_EMAILS = {"demo@example.com", "noreply@anthropic.com"}


def load_cast(path):
    """Return (header, events) with events as [abs_time, code, data]."""
    with open(path, "r", encoding="utf-8") as fh:
        lines = [ln for ln in fh.read().splitlines() if ln.strip()]
    if not lines:
        raise SystemExit(f"{path}: empty file")
    header = json.loads(lines[0])
    version = header.get("version", 2)
    events, t = [], 0.0
    for ln in lines[1:]:
        if ln.lstrip().startswith("#"):
            continue
        ev = json.loads(ln)
        if version >= 3:
            t += float(ev[0])
            events.append([t, ev[1], ev[2]])
        else:
            events.append([float(ev[0]), ev[1], ev[2]])
    return header, events


def save_cast(path, header, events):
    version = header.get("version", 2)
    out = [json.dumps(header)]
    prev = 0.0
    for t, code, data in events:
        if version >= 3:
            out.append(json.dumps([round(t - prev, 6), code, data]))
            prev = t
        else:
            out.append(json.dumps([round(t, 6), code, data]))
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")


def compile_patterns(extra):
    pats = [(name, re.compile(p)) for name, p in SECRET_PATTERNS]
    for i, p in enumerate(extra or []):
        pats.append((f"extra-{i + 1}", re.compile(p)))
    return pats


def find_matches(events, pats):
    hits = []
    # Join output so secrets split across events are still caught (positions are approximate).
    for idx, (t, code, data) in enumerate(events):
        if code not in ("o", "i"):
            continue
        for name, rx in pats:
            for m in rx.finditer(data):
                if name == "email" and m.group(0).lower() in SAFE_EMAILS:
                    continue
                hits.append((idx, t, name, m.group(0)))
    return hits


def cmd_info(a):
    header, events = load_cast(a.cast)
    dur = events[-1][0] if events else 0.0
    print(json.dumps({"version": header.get("version"), "term": header.get("term") or
                      {k: header.get(k) for k in ("width", "height")},
                      "events": len(events), "duration_s": round(dur, 3)}, indent=2))
    return 0


def cmd_scan(a):
    _, events = load_cast(a.cast)
    hits = find_matches(events, compile_patterns(a.extra))
    for idx, t, name, text in hits:
        shown = text if len(text) <= 12 else text[:6] + "..." + text[-3:]
        print(f"event {idx:5d}  t={t:8.2f}s  {name:18s} {shown}")
    print(f"{len(hits)} potential secret(s) found", file=sys.stderr)
    return 1 if hits else 0


def cmd_redact(a):
    header, events = load_cast(a.cast)
    pats = compile_patterns(a.extra)
    count = 0
    for ev in events:
        if ev[1] not in ("o", "i"):
            continue
        data = ev[2]
        if a.replace_home:
            data, n = re.subn(r"/(?:home|Users)/[^/\s\x1b]+", a.replace_home, data)
            count += n
        for name, rx in pats:
            def repl(m, name=name):
                if name == "email" and m.group(0).lower() in SAFE_EMAILS:
                    return m.group(0)
                return f"[REDACTED-{name.upper()}]"
            data, n = rx.subn(repl, data)
            count += n
        ev[2] = data
    save_cast(a.output, header, events)
    print(f"redacted {count} match(es) -> {a.output}")
    return 0


def cmd_trim_idle(a):
    header, events = load_cast(a.cast)
    out, prev_orig, prev_new = [], 0.0, 0.0
    for t, code, data in events:
        gap = min(t - prev_orig, a.max_gap)
        prev_new += max(gap, 0.0)
        prev_orig = t
        out.append([prev_new, code, data])
    header["idle_time_limit"] = a.max_gap
    save_cast(a.output, header, out)
    print(f"duration {events[-1][0]:.2f}s -> {out[-1][0]:.2f}s -> {a.output}")
    return 0


def cmd_speed(a):
    if a.factor <= 0:
        raise SystemExit("--factor must be > 0")
    header, events = load_cast(a.cast)
    end = a.to if a.to is not None else float("inf")
    out, prev_orig, prev_new = [], 0.0, 0.0
    for t, code, data in events:
        gap = t - prev_orig
        mid = (prev_orig + t) / 2
        if a.start <= mid <= end:
            gap /= a.factor
        prev_new += gap
        prev_orig = t
        out.append([prev_new, code, data])
    save_cast(a.output, header, out)
    print(f"duration {events[-1][0]:.2f}s -> {out[-1][0]:.2f}s (label this section '{a.factor:g}x' on screen)")
    return 0


def cmd_demo(a):
    header = {"version": 2, "width": 96, "height": 28, "timestamp": 0,
              "env": {"SHELL": "/bin/bash", "TERM": "xterm-256color"}}
    events = [
        [0.4, "o", "$ "], [1.2, "o", "export ANTHROPIC_API_KEY=sk-ant-api03-EXAMPLEnotARealKey123456\r\n"],
        [1.3, "o", "$ "], [6.8, "o", "cd /home/alice/projects/demo\r\n"], [7.0, "o", "$ "],
        [9.5, "o", "git log -1 --format=%ae\r\nalice.smith@company.example\r\n"], [9.6, "o", "$ "],
        [15.0, "o", "npm test\r\n"], [16.0, "o", "1 failing\r\n"], [16.1, "o", "$ "],
    ]
    save_cast(a.output, header, events)
    print(f"wrote synthetic cast -> {a.output}")
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("info", help="print cast summary"); s.add_argument("cast"); s.set_defaults(fn=cmd_info)
    s = sub.add_parser("scan", help="report likely secrets; exit 1 if any")
    s.add_argument("cast"); s.add_argument("--extra", action="append", help="extra regex (repeatable)")
    s.set_defaults(fn=cmd_scan)
    s = sub.add_parser("redact", help="replace secrets in output/input events")
    s.add_argument("cast"); s.add_argument("-o", "--output", required=True)
    s.add_argument("--extra", action="append", help="extra regex to redact (repeatable)")
    s.add_argument("--replace-home", default=None, help="replace /home/<user> and /Users/<user> with this text, e.g. '~'")
    s.set_defaults(fn=cmd_redact)
    s = sub.add_parser("trim-idle", help="cap pauses")
    s.add_argument("cast"); s.add_argument("-o", "--output", required=True)
    s.add_argument("--max-gap", type=float, default=1.5); s.set_defaults(fn=cmd_trim_idle)
    s = sub.add_parser("speed", help="speed up a section")
    s.add_argument("cast"); s.add_argument("-o", "--output", required=True)
    s.add_argument("--factor", type=float, required=True)
    s.add_argument("--from", dest="start", type=float, default=0.0)
    s.add_argument("--to", type=float, default=None); s.set_defaults(fn=cmd_speed)
    s = sub.add_parser("demo", help="write a synthetic test cast")
    s.add_argument("-o", "--output", required=True); s.set_defaults(fn=cmd_demo)

    a = p.parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
