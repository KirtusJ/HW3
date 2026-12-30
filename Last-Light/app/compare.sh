#!/bin/sh
# One disposable VM. Only IPv4 loopback on the host accepts clients.
set -eu
fw=${OVMF:-/usr/share/OVMF}
iso=${1:-$(dirname "$0")/Comparison.iso}
vars=$(mktemp)
trap 'rm -f "$vars"' EXIT
cp "$fw/OVMF_VARS_4M.fd" "$vars"
qemu-system-x86_64 -machine q35 -cpu max -accel tcg,thread=multi -smp 2 -m 256 -display none -vga std -serial stdio -monitor none -no-reboot \
 -drive "if=pflash,format=raw,readonly=on,file=$fw/OVMF_CODE_4M.fd" \
 -drive "if=pflash,format=raw,file=$vars" \
 -drive "if=none,format=raw,file=$iso,id=d0,snapshot=on" -device virtio-blk-pci,drive=d0,bootindex=0 \
 -netdev "user,id=net0,restrict=on,hostfwd=tcp:127.0.0.1:${PORT:-18088}-:8088,hostfwd=tcp:127.0.0.1:${PAIR_PORT:-18089}-:8089" -device virtio-net-pci,netdev=net0
