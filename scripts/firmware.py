"""Create small versioned OTA payload for the simulated robot."""
import hashlib
import json
from pathlib import Path

from robot.navigation import drive_square

folder = Path("dist")
folder.mkdir(exist_ok=True)
data = json.dumps({"target": "robot-simulator-v1", "trajectory": "square", "side_m": 0.25}, sort_keys=True).encode()
(folder / "robot-firmware.bin").write_bytes(data)
digest = hashlib.sha256(data).hexdigest()
manifest = {"target": "robot-simulator-v1", "version": "1.0.0", "sha256": digest, "size": len(data)}
(folder / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
assert drive_square()["return_error"] < 0.02
print(f"OTA PACKAGE PASS: size={len(data)} sha256={digest}")
