#!/bin/sh
# Compile both languages in one common module for checking and linking.
set -eu
cd "$(dirname "$0")"
root=$PWD
export LC_ALL=C
mkdir stage
cp -R base stage/os
cat src/router.txt src/ferry.txt src/passenger.txt src/scanner.txt >stage/os/hall/robin.txt
cp kernel.canary server.list stage/os/
cd stage/os
patch -p1 < "$root/server.patch"
mkdir -p new
cp "$root/firewall.txt" new/robin-rule.txt
sh hall/make.sh "$root/tools/canary" "$root/tools/humboldt" "$PWD/hall.humboldt" > ../functions.txt
sh kernel/check.sh "$root/tools/canary" hall.humboldt.canary > ../contracts.txt
"$root/tools/humboldt" run build.txt server.list =hall-sum --read . --allow programs --allow log --steps 1000000000 >../pin
od -An -tx1 ../pin

