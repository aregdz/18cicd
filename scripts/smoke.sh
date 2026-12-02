#!/usr/bin/env bash
set -euo pipefail
version="${1:-v1}"
kubectl port-forward svc/robot-app 18081:80 >/tmp/robot-pf.log 2>&1 &
pid=$!
trap 'kill "$pid" 2>/dev/null || true' EXIT
for n in $(seq 1 40); do
  if curl -fsS --max-time 2 http://127.0.0.1:18081/health > /tmp/robot-health.json 2>/dev/null; then
    python3 - "$version" <<'PY'
import json,sys
with open("/tmp/robot-health.json") as f: value=json.load(f)
assert value["status"]=="ok",value
assert value["system"]=="autonomous-robot",value
assert value["version"]==sys.argv[1],value
print("SMOKE PASS:",value)
PY
    exit 0
  fi
  sleep 2
done
echo "SMOKE FAIL"
exit 1
