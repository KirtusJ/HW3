#!/bin/sh
set -eu
sh compose.sh
cd os
../bin/humboldt run build.txt server.list --read . --allow programs --allow log --memory 1800000000 --steps 1000000000000 --output ../vm/Cool-Wren.iso
