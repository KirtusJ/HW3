#!/bin/sh
# Start a disposable guest. The browser connects directly to QEMU loopback.
set -eu
cd "$(dirname "$0")"
url="http://127.0.0.1:${PORT:-18089}/"
fw=${OVMF:-/usr/share/OVMF}
command -v qemu-system-x86_64 >/dev/null || { echo 'Install qemu-system-x86 and ovmf, then run sh play.sh again.' >&2; exit 1; }
for f in OVMF_VARS_4M.fd OVMF_CODE_4M.fd; do
  test -r "$fw/$f" || { echo "Missing $fw/$f. Set OVMF to the directory containing the 4M firmware pair." >&2; exit 1; }
done
echo 'f0165f95f256af7f160993f8f8a89964a8d714a94b6411f6fe871a7c892d1348  Last-Light.iso' | sha256sum -c -
log=$(mktemp)
vars=$(mktemp)
trap 'rm -f "$log" "$vars"' EXIT
cp "$fw/OVMF_VARS_4M.fd" "$vars"
qemu-system-x86_64 -machine q35 -cpu max -accel tcg,thread=multi -smp 2 -m 256 -display none -vga std -serial stdio -monitor none -no-reboot \
 -drive "if=pflash,format=raw,readonly=on,file=$fw/OVMF_CODE_4M.fd" \
 -drive "if=pflash,format=raw,file=$vars" \
 -drive "if=none,format=raw,file=Last-Light.iso,id=d0,snapshot=on" -device virtio-blk-pci,drive=d0,bootindex=0 \
 -netdev "user,id=net0,restrict=on,hostfwd=tcp:127.0.0.1:${PORT:-18089}-:8089" -device virtio-net-pci,netdev=net0 </dev/null >"$log" 2>&1 &
pid=$!
stop_vm() { kill "$pid" 2>/dev/null || true; wait "$pid" 2>/dev/null || true; rm -f "$log" "$vars"; }
trap stop_vm EXIT
trap 'exit 0' INT TERM HUP
echo 'Booting Last Light in Tailorbird OS…'
for i in $(seq 1 75); do
  if grep -q 'Wren ready 8089 Canary OK' "$log"; then
    echo "Last Light is ready at $url"
    echo 'Demo name mira or kai    PIN 0620    Ctrl+C stops the guest.'
    if [ "${OPEN_BROWSER:-1}" = 1 ] && command -v xdg-open >/dev/null && [ -n "${DISPLAY:-}${WAYLAND_DISPLAY:-}" ]; then xdg-open "$url" >/dev/null 2>&1 & fi
    wait "$pid" || { cat "$log" >&2; exit 1; }
    exit 0
  fi
  kill -0 "$pid" 2>/dev/null || break
  sleep 1
done
cat "$log" >&2
echo 'Guest did not reach the Wren listener.' >&2
exit 1
