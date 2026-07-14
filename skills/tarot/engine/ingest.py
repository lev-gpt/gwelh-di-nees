#!/usr/bin/env python3
"""Gwelh-di-nees ingest: scrape recent Claude Code session JSONLs into sessions.json.

Extracts, per session: human-typed messages (the emotional signal), the AI title,
and deterministic behavioral telemetry. Usage:

    python3 ingest.py [--n 20] [--out ../state/sessions.json]
"""
import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

PROJECTS_DIR = Path.home() / ".claude" / "projects"
SKIP_PREFIXES = ("<command-", "<local-command", "[Request interrupted")


def parse_ts(ts):
    try:
        return datetime.fromisoformat(ts.replace("Z", "+00:00"))
    except (ValueError, AttributeError):
        return None


def is_human_message(rec):
    if rec.get("type") != "user" or rec.get("isSidechain"):
        return False
    origin = rec.get("origin") or {}
    if origin.get("kind") == "human":
        return True
    # older records lack origin; accept plain-string user content that isn't tooling noise
    if "origin" not in rec and "toolUseResult" not in rec:
        content = (rec.get("message") or {}).get("content")
        return isinstance(content, str)
    return False


def extract_session(path):
    human_msgs, titles = [], []
    first_ts = last_ts = None
    tool_calls = tool_errors = away = interruptions = turns = out_tokens = 0
    cwd = git_branch = model = None

    with open(path, errors="replace") as f:
        for line in f:
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue
            ts = parse_ts(rec.get("timestamp"))
            if ts:
                first_ts = first_ts or ts
                last_ts = ts
            rtype = rec.get("type")
            if rtype == "ai-title" and rec.get("aiTitle"):
                titles.append(rec["aiTitle"])
            elif rtype == "system" and rec.get("subtype") == "away_summary":
                away += 1
            elif rtype == "assistant" and not rec.get("isSidechain"):
                turns += 1
                msg = rec.get("message") or {}
                model = msg.get("model") or model
                usage = msg.get("usage") or {}
                out_tokens += usage.get("output_tokens") or 0
            if rec.get("toolUseResult") is not None:
                tool_calls += 1
                tur = rec["toolUseResult"]
                if isinstance(tur, dict) and (tur.get("is_error") or tur.get("stderr")):
                    tool_errors += 1
            if is_human_message(rec):
                content = (rec.get("message") or {}).get("content")
                if isinstance(content, list):
                    content = " ".join(
                        p.get("text", "") for p in content if isinstance(p, dict) and p.get("type") == "text"
                    )
                if not isinstance(content, str):
                    continue
                text = content.strip()
                if not text or any(text.startswith(p) for p in SKIP_PREFIXES):
                    if text.startswith("[Request interrupted"):
                        interruptions += 1
                    continue
                cwd = rec.get("cwd") or cwd
                git_branch = rec.get("gitBranch") or git_branch
                human_msgs.append({
                    "t": rec.get("timestamp"),
                    "text": text[:600],
                })

    if len(human_msgs) < 2 or not first_ts:
        return None

    start_local = first_ts.astimezone()
    duration_min = (last_ts - first_ts).total_seconds() / 60 if last_ts else 0
    return {
        "session_id": path.stem,
        "project": path.parent.name,
        "cwd": cwd,
        "git_branch": git_branch,
        "title": titles[-1] if titles else None,
        "start": first_ts.isoformat(),
        "end": last_ts.isoformat() if last_ts else None,
        "telemetry": {
            "start_hour_local": start_local.hour,
            "weekday": start_local.weekday(),
            "late_night": start_local.hour >= 23 or start_local.hour < 5,
            "duration_min": round(duration_min, 1),
            "assistant_turns": turns,
            "human_msg_count": len(human_msgs),
            "tool_calls": tool_calls,
            "tool_errors": tool_errors,
            "error_rate": round(tool_errors / tool_calls, 3) if tool_calls else 0.0,
            "away_summaries": away,
            "interruptions": interruptions,
            "output_tokens": out_tokens,
        },
        "human_messages": human_msgs[:40],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=20, help="number of sessions (clamped 15-25)")
    ap.add_argument("--out", default=str(Path.home() / ".gwelh-di-nees" / "sessions.json"))
    args = ap.parse_args()
    n = max(15, min(25, args.n))

    candidates = sorted(
        (p for p in PROJECTS_DIR.glob("*/*.jsonl") if "memory" not in p.parts),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    sessions = []
    for path in candidates:
        if len(sessions) >= n:
            break
        try:
            s = extract_session(path)
        except OSError:
            continue
        if s:
            sessions.append(s)

    # window-level context for trajectory features
    sessions.sort(key=lambda s: s["start"])
    out = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "session_count": len(sessions),
        "window": {
            "from": sessions[0]["start"] if sessions else None,
            "to": sessions[-1]["end"] or sessions[-1]["start"] if sessions else None,
        },
        "sessions": sessions,
    }
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=1))
    print(f"wrote {out_path} — {len(sessions)} sessions, "
          f"{sum(s['telemetry']['human_msg_count'] for s in sessions)} human messages")


if __name__ == "__main__":
    main()
