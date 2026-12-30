#!/bin/sh
set -eu
mkdir -p out
bin/canary make app/cool_wren.txt app/lamps.txt -o out/Cool-Wren.canary
bin/canary check out/Cool-Wren.canary
bin/canary humboldt out/Cool-Wren.canary bin/humboldt -o out/cool-wren
chmod +x out/cool-wren
bin/humboldt make standalone/server.txt out/serial.hb
out/cool-wren run app/export.txt app/page.html --allow functions --output out/Cool-Wren.html
cmp out/Cool-Wren.html Cool-Wren.html
