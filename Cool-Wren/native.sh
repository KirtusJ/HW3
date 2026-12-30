#!/bin/sh
set -eu
root=$PWD
h=$root/bin/humboldt
c=$root/bin/canary
mkdir -p out
"$h" run app/register.txt app/routes app/actions.txt --output out/lamps.txt
cmp out/lamps.txt app/lamps.txt
{
 "$h" run robin/pack.txt =home_wire =html robin/home.html
 "$h" run robin/pack.txt =boat_wire =html robin/boat.html
 cat robin/router.txt robin/ferry.txt robin/response.txt robin/view.txt robin/body.txt
} >out/robin.txt
cp out/robin.txt os/hall/robin.txt
cp wren/wren-canary.txt os/hall/wren.txt
cp app/cool_wren.txt os/hall/zz_cool_wren.txt
cp out/lamps.txt os/hall/zzz_lamps.txt
sh os/hall/make.sh "$c" "$h" "$root/os/hall.humboldt" >out/functions.txt
sh os/kernel/check.sh "$c" "$root/os/hall.humboldt.canary" >out/checked.txt
(cd os; "$h" run build.txt server.list =hall-sum --read . --allow programs --allow log --memory 200000000 --output ../out/hall.bin)
od -An -v -tx1 out/hall.bin |xargs
