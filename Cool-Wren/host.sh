#!/bin/sh
set -eu
h=os/hall.humboldt
for t in invariants limits compare scanner day; do
 "$h" run tests/$t.txt --allow functions --steps 1000000000
done
sed '/^fn main() {/,$d' wren/server.txt >out/reader.txt
sed -n '/^data LAMP_PAGE/,$p' os/programs/harbour.txt >>out/reader.txt
cat tests/reader.txt >>out/reader.txt
"$h" run out/reader.txt --allow time --allow functions --steps 1000000000
