"""One-shot runner for a NEW dataset drop.

Put the new files in place (same layout as the original challenge):
    ../documents/                  new PDFs (+ any txt/csv)
    ../master_ledger_2025.csv      new ledger
    ../submission_template.json    the answer template

Then:  .venv/bin/python run_all.py [--fresh]

  --fresh    wipe derived artifacts AND the LLM cache first (default keeps the
             cache: unchanged prompts replay free; new documents produce new
             prompts anyway, so keeping it is safe)

Steps: s0 extract (docling+OCR) -> s1 registry -> s2 dossiers -> s3 categorize
-> s4_agent (Pangolin-style execute_code agent) -> submission.json.
Manual extras kept on disk: s5_score.py (dev set), s6 verify pair,
s4_compute.py (deterministic fallback).
"""
import _env  # noqa: F401
import pathlib
import shutil
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent
PY = sys.executable
TIMES = []


def run(script, *args):
    print(f"\n===== {script} =====", flush=True)
    t0 = time.time()
    r = subprocess.run([PY, str(HERE / script), *args], cwd=HERE)
    dur = time.time() - t0
    TIMES.append((script, dur))
    print(f"===== {script} done in {dur:.0f}s", flush=True)
    if r.returncode != 0:
        sys.exit(f"{script} failed (rc={r.returncode})")


def main():
    fresh = "--fresh" in sys.argv

    for f in ("documents", "master_ledger_2025.csv", "submission_template.json"):
        assert (ROOT / f).exists(), f"missing input: {ROOT / f}"

    # clean derived artifacts so stale scenarios/docs can never leak into a new run
    for d in ("data/txt", "data/dossiers", "data/categories"):
        shutil.rmtree(HERE / d, ignore_errors=True)
    for f in ("data/registry.json", "data/trace.json"):
        (HERE / f).unlink(missing_ok=True)
    if fresh:
        shutil.rmtree(HERE / "cache", ignore_errors=True)

    run("s0_extract.py")
    run("s1_registry.py")
    run("s2_dossiers.py")
    run("s3_categorize.py")
    run("s4_agent.py")  # Pangolin-style execute_code agent = final stage
    print(f"\nsubmission written: {ROOT / 'submission.json'}")
    print("\n===== stage timings =====")
    for script, dur in TIMES:
        print(f"  {script:<20} {dur:7.0f}s")
    print(f"  {'TOTAL':<20} {sum(d for _, d in TIMES):7.0f}s")
    usage = HERE / "data" / "llm_usage.jsonl"
    if usage.exists():
        import json
        tot = {}
        for ln in usage.read_text().splitlines():
            u = json.loads(ln)
            t = tot.setdefault(u.get("stage", "?"), [0, 0, 0, 0.0])
            t[0] += 1; t[1] += u.get("in", 0); t[2] += u.get("out", 0)
            t[3] += u.get("cost_usd") or 0
        print("===== LLM usage (calls / in-tokens / out-tokens / API-equivalent $) =====")
        gi = go = gc = 0
        for stage, (n, i, o, c) in sorted(tot.items()):
            gi += i; go += o; gc += c
            print(f"  {stage:<20} {n:5d} / {i:>11,} / {o:>9,} / ${c:8.2f}")
        print(f"  {'TOTAL':<20}       / {gi:>11,} / {go:>9,} / ${gc:8.2f}")
    print("manual extras: s5_score.py (dev set), s6_verify_agents.py + s6_verify_diff.py,"
          " s4_compute.py (deterministic fallback)")


if __name__ == "__main__":
    main()
