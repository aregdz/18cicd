"""Lightweight OTA anti-downgrade guard for release metadata."""
import json
from pathlib import Path

manifest = json.loads(Path("dist/manifest.json").read_text(encoding="utf-8"))
current = tuple(int(x) for x in "0.9.0".split("."))
incoming = tuple(int(x) for x in manifest["version"].split("."))
assert incoming > current, "OTA downgrade rejected"
print("OTA VERSION PASS:", manifest["version"], "is newer than 0.9.0")
