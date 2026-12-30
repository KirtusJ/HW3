#!/bin/sh
# Run the actual launcher and the loopback clients in the same network namespace.
set -eu
cd "$(dirname "$0")"
out=${1:-test-run}
mkdir "$out"
export OPEN_BROWSER=0
sh play.sh >"$out/launch.log" 2>&1 &
pid=$!
trap 'kill "$pid" 2>/dev/null || true; wait "$pid" || true' EXIT
for i in $(seq 1 90); do
  if grep -q 'is ready at' "$out/launch.log"; then break; fi
  kill -0 "$pid" 2>/dev/null || break
  sleep 1
done
cat "$out/launch.log"
grep -q 'is ready at' "$out/launch.log"
python3 -Bu tests/network.py "$out" --day >"$out/network.log"
cat "$out/network.log"
python3 -Bu tests/transport.py >"$out/transport.log"
cat "$out/transport.log"
if [ "${BROWSER_TEST:-0}" = 1 ]; then
  python3 -Bu tests/browser.py "$out/screens" >"$out/browser.log"
  cat "$out/browser.log"
fi
echo "PASS. Test files in $out"
