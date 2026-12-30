#!/bin/sh
set -eu
export PORT=${PORT:-18957}
export BASE=http://127.0.0.1:$PORT
log=evidence/$1.log
shift
setsid sh boot.sh >"$log" 2>&1 &
pid=$!
trap 'kill -TERM -- -"$pid" 2>/dev/null || /bin/kill -TERM -- -"$pid" 2>/dev/null || true; wait "$pid" || true' EXIT
for i in $(seq 1 200); do
 if grep -q 'Wren ready' "$log"; then "$@"; exit 0; fi
 kill -0 "$pid" || break
 sleep .2
done
tail "$log"; exit 1
