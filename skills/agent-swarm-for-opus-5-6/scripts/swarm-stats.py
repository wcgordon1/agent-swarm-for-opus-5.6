#!/usr/bin/env python3
"""Who is working, who is idle, and how many tokens the swarm has burned.

usage: swarm-stats.py [--project DIR] [--session ID] [--all]

Reads Claude Code's own logs on this computer (~/.claude/projects) and sends nothing anywhere.
The log format is not a public interface, so a new version of Claude Code can break this script.
Dollars are Opus 5.6 API list prices of 2026-12-24. A paid plan is not billed this way.
"""
import argparse, datetime, glob, json, os, re, sys, time
from concurrent.futures import ThreadPoolExecutor

PRICE = {"input": 4.0, "write_5m": 5.0, "write_1h": 8.0, "read": 0.20, "output": 20.0}  # dollars per million tokens
IDLE_AFTER = 120  # seconds without a log line, and no tool running


def when(text):
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00")).timestamp()


def read(path):
    """One log: its last sign of life, tools still running, and tokens counted once for each reply."""
    replies, running, last, spoke, builds = {}, set(), 0.0, False, False
    with open(path, errors="replace") as log:
        for line in log:
            if '"timestamp"' not in line:
                continue
            try:
                entry = json.loads(line)
                stamp = when(entry["timestamp"])
            except (ValueError, KeyError, TypeError):
                continue
            kind, message = entry.get("type"), entry.get("message")
            if kind not in ("assistant", "user") or not isinstance(message, dict):
                continue
            last = max(last, stamp)
            parts = message.get("content")
            parts = [p for p in parts if isinstance(p, dict)] if isinstance(parts, list) else []
            if kind == "assistant":
                used = message.get("usage") or {}
                split = used.get("cache_creation") or {}
                written, hour = used.get("cache_creation_input_tokens") or 0, split.get("ephemeral_1h_input_tokens") or 0
                replies[message.get("id")] = (stamp, {
                    "input": used.get("input_tokens") or 0, "write_5m": max(0, written - hour), "write_1h": hour,
                    "read": used.get("cache_read_input_tokens") or 0, "output": used.get("output_tokens") or 0})
                tools = {p.get("id"): p.get("name") for p in parts if p.get("type") == "tool_use"}
                builds = builds or any("commit" in str((p.get("input") or {}).get("command")) for p in parts if p.get("name") == "Bash")
                running |= {key for key, name in tools.items() if name != "SubagentHandback"}
                spoke = set(tools.values()) <= {"SubagentHandback"}  # Its last words, or its final report.
            else:
                running -= {p.get("tool_use_id") for p in parts if p.get("type") == "tool_result"}
                spoke = spoke and bool(parts) and all(p.get("type") == "tool_result" for p in parts)
    return {"last": last, "running": bool(running), "spoke": spoke, "builds": builds, "replies": list(replies.values())}


def total(logs, since=0):
    out = dict.fromkeys(PRICE, 0)
    for log in logs:
        for stamp, used in log["replies"]:
            if stamp >= since:
                for key in out:
                    out[key] += used[key]
    return out


def short(n):
    return f"{n / 1e9:.2f}B" if n >= 1e9 else f"{n / 1e6:.1f}M" if n >= 1e6 else f"{n / 1e3:.0f}K"


def main():
    ask = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ask.add_argument("--project", default=os.getcwd(), help="project folder (default: here)")
    ask.add_argument("--session", help="conversation id (default: the newest)")
    ask.add_argument("--all", action="store_true", help="also list read-only agents that finished more than an hour ago")
    opts = ask.parse_args()

    base = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude")
    folder = os.path.join(base, "projects", re.sub(r"[^A-Za-z0-9]", "-", os.path.realpath(opts.project)))
    mains = glob.glob(os.path.join(glob.escape(folder), (opts.session or "*") + ".jsonl"))
    if not mains:
        sys.exit(f"No Claude Code logs for this project in {folder}")
    main_log = max(mains, key=os.path.getmtime)

    paths = glob.glob(os.path.join(glob.escape(main_log[:-6]), "subagents", "agent-*.jsonl"))
    with ThreadPoolExecutor(4) as pool:  # The wait is for the disk, not the processor.
        first, *rest = pool.map(read, [main_log, *paths])
    logs = [dict(first, name="(architect)")]
    for path, log in zip(paths, rest):
        try:
            with open(path[:-6] + ".meta.json") as file:
                name = json.load(file).get("description") or "?"
        except (OSError, ValueError):
            name = os.path.basename(path)[6:14]
        logs.append(dict(log, name=name))

    now, busy, hidden, rows = time.time(), 0, 0, []
    for log in logs:
        quiet = now - log["last"]
        idle = log["spoke"] and quiet > IDLE_AFTER
        silent = not idle and quiet > 1800
        busy += not idle and not silent
        if quiet > 3600 and not log["builds"] and not opts.all:  # An idle builder always shows.
            hidden += 1
            continue
        state = f"IDLE {quiet / 60:.0f} min" if idle else f"silent {quiet / 60:.0f} min" if silent else "working"
        rows.append((not idle, -quiet, state, short(total([log])["output"]), log["name"]))
    print(f"{'state':<16}{'output':>8}  agent")
    for _, _, state, output, name in sorted(rows):
        print(f"{state:<16}{output:>8}  {name}")
    if hidden:
        print(f"({hidden} read-only agents finished over an hour ago, --all shows them)")

    print(f"\n{busy} working, {len(logs) - busy} idle or finished")
    for label, since in (("last hour", now - 3600), ("whole run", 0)):
        used = total(logs, since)
        dollars = sum(used[key] * PRICE[key] for key in PRICE) / 1e6
        print(f"{label}: {short(sum(used.values()))} tokens, {short(used['output'])} of them output, ${dollars:,.0f} at API list price")


if __name__ == "__main__":
    main()
