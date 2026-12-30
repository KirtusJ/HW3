# Last Light | Robin × Wren live review

**Disposition — supported for a local demo.** Both projects served the same application together on Tailorbird. I would keep Wren as the single HTTP server and Robin as the Canary routing and timetable library. I would investigate reconnect delays before promising predictable latency.

## G1 | What would count

This focused review used Kirtus Justus's Adversarial Claim Review. The decisive test required an actual boot and complete responses over TCP. A compiled image, a host parser check or a 200 header alone would leave that claim unresolved. I also required demonstrable connection reuse, progress by another client, separate passenger state and a usable sign-in flow. The review was performed by the builder. It has no external certification.

## G5 | What ran

The original comparison image booted with a serial Robin server on guest port 8088 and the same timetable behind Wren on 8089. QEMU forwarded host loopback 18088 and 18089 through virtio to the guest at 10.0.2.15. All 1,440 arrival minutes returned identical complete bodies. Both returned 405 on the two POST cases with different bodies. Robin accepted the HTTP/1.0 request. Wren replied 505. A second client received bytes before the first finished its headers on Wren. Standalone Robin waited. See evidence/original.txt, paired-boot.log and original/day.csv.

The release image starts one server on 8089. The raw target reaches Robin, preserving the difference between /next/0907 and /next/0907?. The Canary code chooses the route, validates the time and computes the departure. Humboldt manages Wren's eight cooperative slots, HTTP parsing, forms, application state, views and sends. Canary also scans the header terminator. Wren emits the only HTTP header. This removes the discarded response header and duplicate schedule calculation from the earlier adapter. Humboldt does substantial application work in this version. Tailorbird's NET service implements TCP. Neither application implements the TCP stack.

The host runs QEMU and clients. All user data here is fictional. The guest serves HTML, CSS and inline vector art over loopback without a host application server. The recorded demo uses a visible pointer overlay from the capture client. The site itself ships no JavaScript.

### Native and live checks

| Check | Observed result | Evidence under evidence/ |
|---|---|---|
| Compiled route and timetable checks | All 10,000 four-digit values across three input forms. 1,440 valid and 8,560 invalid. | routes.log |
| Login guest minute sweep | All 1,440 complete authenticated pages matched an independent stepping schedule. | beta/day.csv |
| Eight concurrent clients | 2,048 complete GETs plus 16 login/logout POSTs over 136 connections. | beta/eight.csv |
| Keep-alive | Matched host TCP port and guest ID, increasing sequence, close at response 16 and reconnect. Observed idle close in 5.008 host seconds. | beta/controls.csv and beta/ui.txt |
| Progress and framing | A second passenger signed in, fetched a page and signed out while one request remained incomplete. Fragmented GET followed by pipelined HEAD and GET returned in order on one socket. | beta/results.txt and beta/ui.txt |
| Session separation | Eight overlapping sessions kept eight different bookmarks across two demo names. Two isolated Chromium contexts exercised saving, replacement, removal, reload and logout. | beta/ui.txt and launcher/browser.log |
| Rebuild | A fresh source extraction produced the same SHA-256 for the full ISO. The rebuilt guest also completed paced traffic. | release-image.log, rebuild.log and repeat/ |

### The adverse finding

Each minute-long run used eight clients and 240 GETs apiece, including 15 checks of the saved trip per client, plus login, save and logout. Each used 128 TCP connections. All timings include the host client, any connection setup, QEMU, guest scheduling and the complete body read. Median and nearest-rank p95 are in milliseconds.

| Start pattern | GETs | Median | p95 | Maximum | Over 200 ms |
|---|---:|---:|---:|---:|---:|
| Synchronized | 1,920 | 18.64 | 48.09 | 1,079.18 | 23 |
| Synchronized rebuild | 1,920 | 20.05 | 51.32 | 1,078.37 | 16 |
| Staggered | 1,920 | 5.99 | 11.82 | 125.73 | 0 |
| Staggered rebuild | 1,920 | 5.73 | 9.28 | 100.12 | 0 |

I selected 200 ms after observing the synchronized runs. All 39 slow GETs were the first request of a new connection. That is 39 of 240 fresh-connection GETs and zero of 3,600 reused-connection GETs. Offsetting each client by 31.25 ms preserved the planned rate of four pages per second per client. It also spreads the page work, so this comparison cannot isolate connection setup. The runs were sequential, with other host work and no packet capture. The cause could involve the host, forwarding, guest networking or scheduling. See the per-request CSVs in steady/, repeat/, staggered/ and offset-repeat/.

## G6 | Limits and decision

- Keep the login local. The two public demo names share a fixed PIN. Sessions use guest-generated opaque cookies, a 32-slot in-memory table and a 30-minute absolute lifetime. The timed expiry was inspected in source, not observed for 30 minutes. Logout and reconnect behavior were tested. No durable identity, real booking, TLS or production authentication claim.
- Eight cooperative slots do not guarantee progress under a blocked send. The observed second-client result concerns incomplete input. Long-lived slow readers, higher concurrency, real NICs, WAN operation and unattended uptime remain open.
- The strongest next test is to measure acceptance time and first-byte time separately for synchronized and staggered clients while varying the reuse cap. Avoid choosing a larger cap on the basis of this single experiment.
- The image uses an experimental headless Tailorbird profile and the supplied prebuilt kernel. The tested server is derived from the saved Wren 0.1 release, with a local patch. No Wren 0.2 claim. The initial browser launcher lacked its executable. Chromium Headless Shell 156.0.8078.79 completed the browser checks after restoration. Linux QEMU 10.0.13, TCG, OVMF, two vCPUs and 256 MiB guest memory were used.

### Provenance

The original Robin and Wren-Tailorbird archives are identified by digest in evidence/inputs.txt. Robin's Tailorbird base is 527688880029b5d07e3036964cb22f53e8920180. The toolchain uses Canary 40454ed08d8c0da3f647e7894f0ff05c27acad36, Humboldt 32e42db79d6a222f8ee434e8cf417022855d6b6c and Lattice 712071097c1ab8155fb35a4e12cdd62ff571bb07. The running image digest is f0165f95f256af7f160993f8f8a89964a8d714a94b6411f6fe871a7c892d1348.

Lattice preserved the initial criteria, side-by-side trial, login prototype, first styled guest, integrated build, replication, timing control and release review. Run python3 -B tests/verify.py in the extracted folder to verify the native packets and cited file bytes. Lattice establishes consistency of the recorded material. The tests establish behavior within the conditions above.
