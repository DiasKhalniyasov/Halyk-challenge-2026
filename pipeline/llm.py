"""LLM call wrapper with disk cache keyed by prompt hash.

Backend selection (env, loaded from pipeline/.env):
  OPENAI_API_KEY set  -> OpenAI API, model PIPELINE_MODEL (default gpt-5.6-terra)
  else                -> `claude -p` headless fallback (Claude Code auth)
Callers pass only the prompt; per-call model override optional.
"""
import _env  # noqa: F401  (loads pipeline/.env)
import hashlib
import json
import os
import pathlib
import subprocess

CACHE = pathlib.Path(__file__).parent / "cache"
CACHE.mkdir(exist_ok=True)

OPENAI_KEY = os.environ.get("OPENAI_API_KEY")
DEFAULT_MODEL = os.environ.get("PIPELINE_MODEL") or ("gpt-5.6-terra" if OPENAI_KEY else "opus")

_openai_client = None


def _call_openai(prompt: str, model: str) -> str:
    global _openai_client
    if _openai_client is None:
        from openai import OpenAI
        _openai_client = OpenAI(timeout=1200)
    r = _openai_client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )
    if getattr(r, "usage", None):
        _log_usage(model, r.usage.prompt_tokens, r.usage.completion_tokens)
    return r.choices[0].message.content or ""


def _log_usage(model: str, in_tok: int, out_tok: int, cost_usd=None):
    import sys
    stage = pathlib.Path(getattr(sys.modules.get("__main__"), "__file__", "?") or "?").stem
    rec = {"stage": stage, "model": model, "in": in_tok, "out": out_tok}
    if cost_usd is not None:
        rec["cost_usd"] = cost_usd
    with open(CACHE.parent / "data" / "llm_usage.jsonl", "a") as f:
        f.write(json.dumps(rec) + "\n")


_anthropic_client = None


def _call_anthropic(prompt: str, model: str) -> str:
    """Anthropic API (key-billed), for claude-* model ids."""
    global _anthropic_client
    if _anthropic_client is None:
        import anthropic
        _anthropic_client = anthropic.Anthropic(timeout=1200)
    r = _anthropic_client.messages.create(
        model=model, max_tokens=16000,
        messages=[{"role": "user", "content": prompt}],
    )
    u = r.usage
    _log_usage(model, u.input_tokens + (getattr(u, "cache_read_input_tokens", 0) or 0),
               u.output_tokens)
    return "".join(b.text for b in r.content if b.type == "text")


def _call_pi(prompt: str, model: str) -> str:
    """One-shot completion via headless pi (subscription OAuth, no API key)."""
    out = subprocess.run(
        ["pi", "--mode", "json", "--no-session", "--model", model.removeprefix("pi/"),
         "--tools", "read", prompt],
        capture_output=True, text=True, timeout=1200,
    )
    text, in_t, out_t, cost = "", 0, 0, 0.0
    for line in out.stdout.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if ev.get("type") == "message_end" and ev.get("message", {}).get("role") == "assistant":
            parts = ev["message"].get("content", [])
            text = parts if isinstance(parts, str) else \
                "".join(p.get("text", "") for p in parts if isinstance(p, dict))
            u = ev["message"].get("usage") or {}
            in_t += (u.get("input", 0) or 0) + (u.get("cacheRead", 0) or 0) + (u.get("cacheWrite", 0) or 0)
            out_t += u.get("output", 0) or 0
            cost += (u.get("cost") or {}).get("total", 0) or 0
    _log_usage(model, in_t, out_t, round(cost, 6))
    return text


def _call_claude(prompt: str, model: str) -> str:
    out = subprocess.run(
        ["claude", "-p", "--output-format", "json", "--model", model,
         "--strict-mcp-config", "--mcp-config", "{\"mcpServers\":{}}"],
        input=prompt, capture_output=True, text=True, timeout=1200,
    )
    envelope = json.loads(out.stdout)
    u = envelope.get("usage") or {}
    _log_usage(model,
               u.get("input_tokens", 0) + u.get("cache_read_input_tokens", 0)
               + u.get("cache_creation_input_tokens", 0),
               u.get("output_tokens", 0), envelope.get("total_cost_usd"))
    return envelope["result"]


def llm(prompt: str, model: str | None = None, expect_json: bool = True, retries: int = 2):
    model = model or DEFAULT_MODEL
    key = hashlib.sha256(f"{model}\n{prompt}".encode()).hexdigest()[:24]
    cached = CACHE / f"{key}.json"
    if cached.exists():
        return json.loads(cached.read_text())["parsed"]

    anthropic_key = os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("CLAUDE_API_KEY")
    # any provider-qualified id (pi/anthropic/x or anthropic/x) -> pi CLI
    backend = _call_pi if "/" in model \
        else _call_anthropic if anthropic_key and model.startswith("claude") \
        else _call_openai if OPENAI_KEY and not model.startswith(("opus", "sonnet")) \
        else _call_claude
    last_err = None
    for attempt in range(retries + 1):
        p = prompt if attempt == 0 else (
            prompt + f"\n\nPREVIOUS ATTEMPT FAILED TO PARSE AS JSON ({last_err}). "
            "Return ONLY valid JSON, no markdown fences, no prose."
        )
        try:
            text = backend(p, model)
        except Exception as e:  # network/API errors are retriable
            last_err = f"{type(e).__name__}: {e}"
            continue
        if not (text or "").strip():
            last_err = "empty response"
            continue
        if not expect_json:
            parsed = text
        else:
            t = text.strip()
            if t.startswith("```"):
                t = t.split("\n", 1)[1].rsplit("```", 1)[0]
            if "{" in t and "[" not in t[:t.index("{")]:
                t = t[t.index("{"):t.rindex("}") + 1] if not t.lstrip().startswith("[") else t
            elif "[" in t:
                t = t[t.index("["):t.rindex("]") + 1]
            try:
                parsed = json.loads(t)
            except json.JSONDecodeError as e:
                last_err = str(e)
                continue
        cached.write_text(json.dumps({"prompt_head": prompt[:200], "model": model,
                                      "parsed": parsed}, ensure_ascii=False))
        return parsed
    raise RuntimeError(f"LLM call failed after {retries + 1} attempts ({model}): {last_err}")
