#!/usr/bin/env bash
set -euo pipefail
check=$(cd "$(dirname "$0")" && pwd)
root=$(cd "${1:-.}" && pwd)
folder=$(mktemp -d)
trap 'rm -rf -- "$folder"' EXIT
cd "$folder"
mkdir probe
film=$(TMPDIR="$folder" "$root/wh" studio)
cp "$film"/{full.wh,stage.svg,motion.css,motion.wasm,pedal.wh,index.html} probe/
"$root/wh" compile probe/full.wh --single > probe/single.css
"$root/wh" flat probe/full.wh >probe/full.flat
(cd "$root"; sha256sum wh Build.mk src/{Web.hn,webcore.txt,transport.txt,Source.hn,Player.hn,Page.hn,Screen.hn,Batch.hn,clock.txt,wasm.txt,Ride.wh,Lens.wh,Cycle.hn,Rider.hn,eyewear.txt,Pedal.hn})
sha256sum probe/{index.html,full.wh,full.flat,single.css,motion.css,stage.svg}
python3 "$check/compare.py" "$root"
python3 "$check/check_bike.py" probe
python3 "$check/depth.py"
python3 "$check/smooth.py"
