# Wren 0.2

A small HTTP/1.1 server for Tailorbird OS 2.0.0. Two native apps share the server source. Pulse streams events and numbered blocks on guest port 8000. Counter keeps state on 8001. The launcher forwards both to host loopback. This experiment runs separately from the Web Humboldt player at the repository root.

**Start here** · [Server](src/wren.txt) · [Canary credit and scanner](src/wren-canary.txt) · [NET service](overlay/programs/net.txt) · [Release review](Wren-02-ACR.md) · [Latency investigation](review/Wren-02-Final-ACR.md)

Humboldt retains one frame per connection and yields on a zero-byte grant. Canary grants up to 8 KiB per turn inside NET. A paused sender resumes at 8 KiB queued or below, with a 32 KiB high watermark. Each listener has 12 slots. IPC remains synchronous. A stalled transfer can end incomplete after six seconds without progress. This is a native callback interface with no Python ASGI adapter.

## Build from source

Use an x86-64 Linux machine with AVX2, Git, shell tools and several GiB of available RAM. Run from this folder in a fresh checkout. Use only a disposable VM on loopback. The image changes the shared Hall, startup and network service and omits optional Macaw kernels. Keep it off physical disks.

The commands pin the three upstream repositories, build Canary with Humboldt, and apply the overlay only to the local OS copy. Use a fresh shell for the build.

```sh
set -eu
mkdir -p deps bin
git clone https://github.com/KirtusJ/Humboldt.git deps/Humboldt
git -C deps/Humboldt checkout --detach 32e42db79d6a222f8ee434e8cf417022855d6b6c
git clone https://github.com/KirtusJ/Canary.git deps/Canary
git -C deps/Canary checkout --detach 40454ed08d8c0da3f647e7894f0ff05c27acad36
git clone https://github.com/KirtusJ/Tailorbird-OS.git os
git -C os checkout --detach c93619dda8752b6dc73356e0621f72eb861a9380
cp deps/Humboldt/humboldt bin/humboldt
chmod +x bin/humboldt
sh deps/Canary/tools/dev/build.sh "$PWD/bin/humboldt" "$PWD/deps/Humboldt" "$PWD/bin/canary"
export LC_ALL=C
cp -R overlay/. os/
sh os/kernel/make.sh "$PWD/bin/canary" "$PWD/os/kernel.canary" > kernel-check.log
bin/canary make native/hall/*.txt native/engine/*.txt native/lamp/loops.txt native/lamp/rows.txt -o bin/hall-wren.canary
sh os/kernel/check.sh "$PWD/bin/canary" "$PWD/bin/hall-wren.canary" > hall-check.log
bin/canary humboldt bin/hall-wren.canary bin/humboldt --needs avx2 -o bin/hall.humboldt
chmod +x bin/hall.humboldt
cp bin/hall.humboldt os/
bin/humboldt run prepare.txt =guest --read . --write .
bin/hall.humboldt run checks/credit.txt --allow functions
bin/hall.humboldt run checks/scanner.txt --allow functions
bin/hall.humboldt run lib/reader.txt --allow functions --allow time --allow log
bin/humboldt run os/build.txt os/wren.list --read os --allow programs --allow log --memory 840000000 --steps 1000000000000 --output Wren.iso
sha256sum Wren.iso
```

Expected Wren.iso SHA-256 is `e212b6ddca29b2a697bf09b61d2d73b8d281c6c3855f54bace53735d5c9c0cd6`. The checked-in native/hall/wren.txt mirrors src/wren-canary.txt. If modifying the native functions, review the resulting module before changing the Hall pin in overlay/build.txt.

## Boot and playtest

Install QEMU x86-64 with user networking, OVMF and curl. The launcher accepts the firmware pair as optional literal arguments prefixed with =. It uses snapshot drives, restricted user networking and loopback ports 18800 and 18801.

```sh
bin/humboldt run launch.txt --allow commands --allow log
```

After both ready lines appear in wren-serial.log, use a second terminal in this folder. Run the live suite before any other requests on a fresh boot.

```sh
bin/humboldt run checks/live.txt --allow commands
curl -N http://127.0.0.1:18800/pulse
curl -X POST http://127.0.0.1:18801/advance
mkdir streams
bin/humboldt run checks/soak.txt =1200 --allow commands > run.tsv
bin/humboldt run checks/events.txt =1200 --read streams
bin/humboldt run checks/timings.txt run.tsv =1200
```

To test backpressure, hold a reader while requesting another response. Check the serial log for a peer event between pause and resume on the held connection. A run without a pause is inconclusive.

```sh
curl -q -fsS --max-time 45 http://127.0.0.1:18800/river | (sleep 4.5 && cat > river.bin) &
job=$!
sleep 2.5
curl -q -fsS -w 'peer %{http_code} %{time_total}\n' 'http://127.0.0.1:18800/who?tap'
wait "$job"
bin/humboldt run checks/blocks.txt river.bin
grep -aE 'Wren (pause|peer|resume|drained|expired)' wren-serial.log
```

## Evidence and scope

The [release trials](evidence/) include 1,200 streaming responses, 240 fresh connections and three writer controls. The [follow-up](review/summary.txt) separated the opening burst from later connections. All seven original delays above a second occurred among the first twelve clients. The later 228 peaked at 61.274 ms. The Uvicorn comparator ran directly on Linux while Wren used virtual networking. Python in review/ is for external measurement only.

The reviews describe the original test archives. This source edition includes timing tables, guest timing extracts, logs, tests and Lattice history. Generated binaries, full packet captures, individual response files and the OS image are omitted. [Replay instructions](review/replay.md) explain how to generate fresh samples. Upstream notices live in overlay/ and native/. See the [original review](baseline/ACR-v1.md) for source revisions.

```sh
lattice --db review.sqlite import baseline/Wren-02-Review-Lattice.json
lattice --db review.sqlite verify
lattice --db review.sqlite diagnostics
```
