#!/bin/sh
set -eu
cd "$(dirname "$0")"
root=$PWD
if [ ! -f stage/pin ]; then sh prepare.sh; fi
echo 'b4c4f024968793ba3da8695021217b8558c804992e54f617521e82a18c1f633c  stage/os/hall.humboldt.canary' | sha256sum -c -
test "$(od -An -tx1 stage/pin|xargs)" = 'd1 21 30 90 b0 c3 81 85 c1 20 27 84 97 49 30 1c cc d8 b8 0f 16 3f 3a 52 06 0d 92 eb fe 02 73 48'
cat src/router.txt src/ferry.txt src/passenger.txt src/scanner.txt | cmp - stage/os/hall/robin.txt
sh assets.sh
cat src/wren.txt stage/assets.txt src/views.txt src/session.txt >stage/os/programs/robin.txt
cd stage/os
sed -i 's/^data APPROVED_HALL = .*/data APPROVED_HALL = d1 21 30 90 b0 c3 81 85 c1 20 27 84 97 49 30 1c cc d8 b8 0f 16 3f 3a 52 06 0d 92 eb fe 02 73 48/' build.txt
"$root/tools/humboldt" run build.txt server.list --read . --allow programs --allow log --memory 1800000000 --steps 1000000000000 --output "$root/stage/new.iso"
cd "$root"
mv stage/new.iso Last-Light.iso
sha256sum Last-Light.iso
