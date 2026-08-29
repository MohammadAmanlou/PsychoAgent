"""Lightweight secret scanner for the public research repository."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", ".pytest_cache"}
PATTERNS = {
    "Google-style API key": re.compile(r"AIza[0-9A-Za-z_-]{20,}"),
    "Groq-style API key": re.compile(r"gsk_[0-9A-Za-z_-]{20,}"),
    "GitHub classic token": re.compile(r"ghp_[0-9A-Za-z]{20,}"),
    "OpenAI-style secret": re.compile(r"sk-[0-9A-Za-z_-]{20,}"),
}
TEXT_EXT = {".py", ".md", ".txt", ".json", ".jsonl", ".csv", ".yml", ".yaml", ".toml", ".ipynb", ".env", ".cff"}

hits = []
for path in ROOT.rglob("*"):
    if not path.is_file() or any(part in SKIP_DIRS for part in path.parts):
        continue
    if path.suffix.lower() not in TEXT_EXT and path.name not in {"Makefile", ".gitignore"}:
        continue
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        continue
    for label, pattern in PATTERNS.items():
        if pattern.search(text):
            hits.append((label, path.relative_to(ROOT)))

if hits:
    print("Potential secrets detected:")
    for label, path in hits:
        print(f"- {label}: {path}")
    sys.exit(1)
print("Secret scan passed: no matching credential patterns found.")
