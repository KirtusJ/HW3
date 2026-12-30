# Cool Wren × Robin × Wren
## Last Light on Tailorbird OS 2.0

Light the five harbour lanterns, catch a ferry to Pine Isle and return to the same board. One VM serves both pages on the same port. The standalone **Cool-Wren.html** is a separate offline edition of the puzzle. It contains no server, ferry or connection to the guest.

The repository stores the tested ISO in gzip format. The commands below unpack it once and verify its original release digest. Keep the extracted ISO for the replay and rebuild instructions.

### Play the live edition

Use Linux x86-64 with QEMU, virtio, user networking and a matching pair of OVMF 4M files. Run these commands from this directory.

```sh
sha256sum --quiet -c SHA256SUMS
[ -f vm/Cool-Wren.iso ] || gzip -dk vm/Cool-Wren.iso.gz
sha256sum --quiet -c evidence/release.sha256
sh boot.sh
```

If needed, set OVMF to the directory containing OVMF_CODE_4M.fd and OVMF_VARS_4M.fd. The default is /usr/share/OVMF. Set PORT to choose a different host port. The headless guest logs **Wren ready 8088 Canary OK**. Open [the harbour](http://127.0.0.1:18957/) in the host browser. Use a disposable VM only. The launcher binds IPv4 loopback and uses snapshots. Ctrl+C stops it. No state survives a reboot.

1. Open a second terminal and run `curl -N http://127.0.0.1:18957/pulse` to see six live board readings.
2. In the browser press **1**, then **4**. Each lamp flips its neighbours. Follow **Last Light ferry**.
3. Enter **0907**. Expect the **09:20** boat, a **13** minute wait, and **All lights on · Revision 2**. Return to the puzzle and reset. Try 2301 for the next morning’s boat.

### Who does what

| Source | Responsibility |
|---|---|
| wren/server.txt and wren/wren-canary.txt | Wren 0.1 with local changes. HTTP/1.1 framing, persistent sockets, scheduling and stream writes. See evidence/transport.patch. |
| robin/ | Exact four-digit matching, timetable arithmetic and body-only HTML generation in Canary. The original Robin socket service is absent. |
| app/cool_wren.txt, app/routes and app/actions.txt | Cool Wren registration, routing, revisions, actions, link generation and puzzle solver. |
| app/harbour.txt | Humboldt callbacks for the integrated application, including the shared ferry banner and live stream. |
| os/ | Custom reduced Tailorbird guest built from Robin's profile. This image boots straight to the service. |
| standalone/ | Renamed serial transport from the original Lamplighter project, kept separately for comparison. The guest uses Wren. |

GET /state returns JSON. POST /flip/0 and POST /flip/13 solve a fresh board. POST /reset/2 resets it. Flip IDs use ten times the revision plus a zero-based switch. Empty POST bodies only. If another client has changed the board, refresh after a 409. GET /ferry opens the timetable. GET /next/0907 and GET /next?at=0907 agree. GET /who reports the connection and sequence.

### Reproduce

Use a fresh copy of this directory for testing. The supplied Linux tools target x86-64. Running the linked Hall on the host requires AVX2. Shell scripts and Python clients handle building and testing. All new runtime application and server logic is Canary or Humboldt. HTML and CSS supply the views.

```sh
chmod +x bin/* os/hall.humboldt out/cool-wren
sh host.sh
printf 'GET /state 0\nPOST /flip/0 0\nPOST /flip/13 8227\n' | out/cool-wren serve tests/core.txt --allow functions
sh rebuild.sh ../cool-wren-rebuilt
```

The last command needs an unused path. It rebuilds the shared module from source, compares the checked module and the separately computed Hall digest, compiles the guest and compares the ISO. The compiler, assembler bytecode and kernel are inputs. To rebuild the solo command in a copy, first remove its previous outputs from out/ named Cool-Wren.canary, cool-wren, serial.hb, serial.hn and Cool-Wren.html, then run `sh standalone.sh`.

Stop the interactive guest before the following automated runs. Each starts a fresh VM and shuts it down afterwards. The client scripts use Python 3. The last two also require Python Playwright and a working Chromium executable selected by CHROMIUM.

```sh
sh session.sh replay-live python3 tests/live.py
sh session.sh replay-groups python3 tests/repeat.py
sh session.sh replay-day python3 tests/day_live.py
sh session.sh replay-browser python3 tests/play.py
python3 tests/offline.py
```

The live tests use the bundled image. Set PORT if another process occupies 18957. The day test rewrites evidence/minutes.csv. The terminal may print Terminated when the harness stops QEMU after a test.

Read [Cool-Wren-ACR.md](Cool-Wren-ACR.md) for limitations and controls. Open [the Lattice report](history/Review.html) offline. With the Lattice CLI, run `lattice --db history/Cool-Wren.json verify` and `lattice --db history/Cool-Wren.json check-packet --against history/release.packet.json`. Source histories retain their original filenames and labels where needed for attribution.
