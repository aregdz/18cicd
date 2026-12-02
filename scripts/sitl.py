"""Run robot trajectory simulation and save CI metrics and CSV."""
import csv
import json
from pathlib import Path

from robot.navigation import drive_square

data = drive_square()
result = {name: data[name] for name in ("sides", "duration", "distance", "return_error")}
result["passed"] = (
    result["sides"] == 4
    and 0.98 <= result["distance"] <= 1.02
    and result["return_error"] < 0.05
    and result["duration"] < 30
)
folder = Path("reports")
folder.mkdir(exist_ok=True)
(folder / "sitl-metrics.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
with (folder / "trajectory.csv").open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["time", "x", "y"])
    writer.writerows(data["points"])
print("SITL METRICS:", json.dumps(result))
assert result["passed"], "SITL quality gate failed"
print("SITL PASS: four sides and return to origin")
