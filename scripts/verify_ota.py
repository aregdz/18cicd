import hashlib
import json
from pathlib import Path

manifest = json.loads(Path("dist/manifest.json").read_text(encoding="utf-8"))
blob = Path("dist/robot-firmware.bin").read_bytes()
assert manifest["target"] == "robot-simulator-v1"
assert len(blob) == manifest["size"]
assert hashlib.sha256(blob).hexdigest() == manifest["sha256"]
print("OTA VERIFY PASS: firmware manifest and SHA256 verified")
