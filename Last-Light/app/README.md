# Last Light | Harbour to Pine Isle

A fictional ferry service running inside a headless Tailorbird OS 2.0 guest. Robin handles route matching and the timetable in Canary. Wren 0.1 with local changes serves HTTP/1.1 in Humboldt and uses a Canary scanner. The guest renders every page. There is no host web server or client-side application script.

## Play

Use x86-64 Linux with QEMU system x86-64, its user-network backend and the OVMF 4 MiB UEFI firmware pair. Tested with QEMU 10.0.13 under TCG. From the extracted folder run

```sh
sh play.sh
```

The launcher checks the release image, starts a disposable 256 MiB virtual machine and tries to open [Last Light](http://127.0.0.1:18089/) in the local desktop browser. Wait for the ready message before opening that address manually. Stop with Ctrl+C. Do not install this experimental image on hardware.

- Sign in as **mira** or **kai** with the public demo PIN **0620**. Use these fictional credentials only. This service runs over plain loopback HTTP.
- Try 09:07 for the 09:20 departure. Choose After hours to see tomorrow's 06:00 ferry and save it. Reload, replace it, remove it or sign out. A saved trip is a session bookmark. No booking or payment occurs.
- Open a private window to try the other passenger. Tabs in the same browser context share the sign-in cookie. Sessions expire after 30 minutes or end on logout, and restarting the guest clears all state.
- Watch the footer as you use the site. TCP is the guest's connection number and Request is the position on that connection. A browser can open several sockets. Wren caps reuse at 16 responses and has a five-second idle deadline.

Set OVMF to the directory containing OVMF_CODE_4M.fd and OVMF_VARS_4M.fd if needed. PORT overrides the host port. OPEN_BROWSER=0 disables browser launch. For direct guest serial output, use `sh boot.sh` instead. The guest's no-internet message is expected. The host forward is restricted to IPv4 loopback.

## Run the checks

From the same directory with no prior guest on the test port, choose a fresh output folder for each run.

```sh
sha256sum --quiet -c SHA256SUMS
python3 -B tests/verify.py
ROUNDS=256 sh check-live.sh results
BROWSER_TEST=1 sh check-live.sh browser-results
```

The verifier needs Python 3.11+ and an executable temporary location. The bundled Lattice CLI subset targets Linux x86-64. Browser checks also require Playwright for Python and Chromium. Set CHROMIUM to an alternate executable. Shell, Python and browser tools operate the build, evidence and tests. Application execution uses Canary and Humboldt.

To repeat a minute-long run with the guest already started, use `python3 -B tests/steady.py paced`. Use `python3 -B tests/staggered.py staggered` for the timing control. The scripts use only synthetic data on loopback. Output includes connection and request counters, guest status, body size and elapsed host time. The test clients check complete responses.

## Separate comparison image

`sh compare.sh` boots the previous side-by-side experiment. Standalone Robin uses host 18088. Robin through Wren uses 18089. Run `python3 tests/live.py paired --day` from a second terminal. That earlier image intentionally serves the original public timetable with no login. Stop it before launching the main app. Comparison.iso is retained as the original reference binary. The build instructions below target Last-Light.iso.

## Rebuild the login image

Use Linux x86-64 with AVX2, standard shell tools, patch, cmp, sha256sum and memory headroom for the 1.8 GB image-builder limit. From a fresh extraction run

```sh
sh build.sh
stage/os/hall.humboldt run tests/routes.txt --allow functions --steps 100000000 --memory 120000000
sha256sum Last-Light.iso
```

The same source rebuilt to `f0165f95f256af7f160993f8f8a89964a8d714a94b6411f6fe871a7c892d1348`. The build uses the supplied kernel and OS subset, compiles the shared Canary module and checks both its file digest and the assembled hall digest. A changed Canary module needs a new reviewed pin. The stage directory caches the hall. Use a fresh extraction to repeat the full build.

## Source map

| File | Purpose |
|---|---|
| src/router.txt, src/ferry.txt, src/passenger.txt | Robin literal and numeric routes, sailing calculation and passenger actions |
| src/scanner.txt, src/wren.txt | Canary header boundary scanner and Humboldt HTTP loop |
| src/wren.patch | Changes against the saved Wren 0.1 server |
| src/session.txt, src/views.txt | Demo sign-in, per-session bookmark, response rendering |
| pages/, src/pack.txt | Original vector scenery, styles and HTML packed at build time |
| server.patch, server.list, firewall.txt | Headless guest profile, services and the 8089 input rule |
| lattice/, tests/verify.py | Sequential decisions, packets, receipts and archived evidence replay |
| evidence/, screens/ | Client logs, guest serial output, CSV traces and screenshots |

Read Last-Light-ACR.md for results, provenance and limits. Upstream acknowledgments are in notices/, base/ and tools/lattice/LICENSE.
