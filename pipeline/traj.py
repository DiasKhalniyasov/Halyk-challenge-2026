#!/usr/bin/env python3
"""Readable digest of an s4 agent trajectory.

Usage: python3 traj.py P4 6.3        # newest trajectory for that cell
       python3 traj.py P4 6.3 -v     # include bootstrap + full tool outputs
       python3 traj.py               # list available cells (newest run first)
"""
import glob
import json
import sys

HERE = __file__.rsplit("/", 1)[0]
VERBOSE = "-v" in sys.argv
args = [a for a in sys.argv[1:] if a != "-v"]

if len(args) < 2:
    for f in sorted(glob.glob(f"{HERE}/data/trajectories/s4agent-*.jsonl"))[::-1][:40]:
        print(f.rsplit("/", 1)[-1])
    sys.exit(0)

sc, cl = args[0], args[1].replace(".", "")
files = sorted(glob.glob(f"{HERE}/data/trajectories/s4agent-{sc}-{cl}-*.jsonl"))
if not files:
    sys.exit(f"no trajectory for {sc} {cl}")
path = files[-1]
print(f"=== {path.rsplit('/', 1)[-1]} ===\n")

for line in open(path):
    e = json.loads(line)
    ev = e.get("ev", {})
    if e["event"] == "bootstrap" and VERBOSE:
        print(f"--- BOOTSTRAP ---\n{e['output'][:3000]}\n")
    elif e["event"] == "pi_stream" and ev.get("type") == "message_end":
        m = ev.get("message", {})
        if m.get("role") != "assistant":
            continue
        for b in m.get("content") or []:
            if not isinstance(b, dict):
                continue
            if b.get("type") == "thinking" and b.get("thinking", "").strip():
                print(f"[THINKING] {b['thinking'][:500]}\n")
            elif b.get("type") == "text" and b.get("text", "").strip():
                print(f"[ASSISTANT] {b['text'][:500]}\n")
            elif b.get("type") == "toolCall":
                a = json.dumps(b.get("arguments", b.get("input", {})), ensure_ascii=False)
                lim = 4000 if VERBOSE else 300
                print(f"[TOOL CALL {b.get('name', '?')}] {a[:lim]}\n")
    elif e["event"] == "pi_stream" and ev.get("type") == "tool_execution_end":
        r = json.dumps(ev.get("result") or ev.get("output") or "", ensure_ascii=False)
        lim = 4000 if VERBOSE else 400
        print(f"[TOOL RESULT] {r[:lim]}\n")
    elif e["event"] == "cell_done":
        print(f"=== VALIDATED ANSWER === {json.dumps(e['answer'], ensure_ascii=False)}")
