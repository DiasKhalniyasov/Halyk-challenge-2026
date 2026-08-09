"""Load pipeline/.env into os.environ (KEY=value lines; existing env wins)."""
import os
import pathlib

_p = pathlib.Path(__file__).parent / ".env"
if _p.exists():
    for line in _p.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))

# Anthropic SDK and pi both read ANTHROPIC_API_KEY; .env stores CLAUDE_API_KEY
if os.environ.get("CLAUDE_API_KEY") and not os.environ.get("ANTHROPIC_API_KEY"):
    os.environ["ANTHROPIC_API_KEY"] = os.environ["CLAUDE_API_KEY"]
