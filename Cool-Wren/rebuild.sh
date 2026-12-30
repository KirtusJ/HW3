#!/bin/sh
# Rebuild in a separate empty output directory and compare the shipped image.
set -eu
r=$PWD
mkdir "$1"
cp -R os bin wren app robin tests *.sh "$1/"
cd "$1"
mkdir vm
sh native.sh
cmp os/hall.humboldt.canary "$r/os/hall.humboldt.canary"
cmp out/hall.bin "$r/out/hall.bin"
sh image.sh
cmp vm/Cool-Wren.iso "$r/vm/Cool-Wren.iso"
sha256sum vm/Cool-Wren.iso
