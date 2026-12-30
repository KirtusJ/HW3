# Cool Wren × Robin × Wren | Fresh adversarial claim review

29 December 2026 · Tailorbird OS 2.0.0 · Last Light

**Disposition.** Accept a live, integrated experiment. One headless Tailorbird guest served the lamp puzzle and ferry timetable through the same HTTP/1.1 listener. A move on the puzzle changed the ferry page and a stream already in progress. Ship this as a reproducible local demonstration. Keep production and stock OS deployment claims open.

### What changed

Cool Wren is the renamed Lamplighter framework. Wren remains the separate 0.1 server from the uploaded framework kit. Robin supplied its own reduced OS profile and its exact-width route matcher. The three original archives passed their manifests. Input hashes are in evidence/inputs.txt. The unavailable duplicate Wren-Tailorbird(2).zip was unnecessary. This test used the supplied Wren-Framework(1).zip, Robin(1).zip and the recovered original Wren.zip. No result is attributed to Wren 0.2.

QEMU 10.0.13 forwarded 127.0.0.1:18957 to guest port 8088 over virtio. Tailorbird’s card and NET services supplied network access and TCP. The guest reported 10.0.2.15 without an internet route. The guest rule permits the harbour program from 10.0.2.2 on port 8088. Wren’s Humboldt loop accepts and schedules clients and sends replies. Canary finds the header boundary. Robin’s Canary code matches and computes departures. Cool Wren’s Canary code chooses lamp actions and checks revisions. Humboldt also renders the lamp form and joins board state to the ferry page. Its role extends well beyond socket plumbing. The host ran the VM and clients. There was no host HTTP backend.

### Tests that could overturn the claim

| Rival explanation | Observation | Evidence in the ZIP |
|---|---|---|
| Two separate demos only appear integrated | A fresh connection numbered 1 served 16 responses. The first and last /who requests reported sequence 1 and 16. Between them, the solved board appeared on a ferry result at revision 2. The connection then closed at its configured limit. | live.txt, joint.log |
| The browser sees a disconnected preview | Chromium 151 at a 390-pixel viewport clicked lamps 1 and 4, followed the link, submitted 0907, saw the solved signal and 09:20, returned and reset. | browser.txt, chromium.log |
| The departure was hard-coded in Humboldt | On separate fresh boots, changing Robin’s period from 20 to 30 minutes changed the 09:07 answer from 09:20 to 09:30. Both path and query changed. The shared module and its approval pin changed. The complete compiled Humboldt harbour program stayed byte-identical. | normal.txt, changed.txt, release.sha256, control.sha256 |
| Numeric routing silently loses leading zeros | The live guest returned the expected time, wait and service day for all 1,440 arrival minutes, alternating path and query. Host checks exercised both forms for every minute. The guest distinguished /next/0907 from /next/0907? and rejected 2360 with 422. | minutes.csv, day.txt, host.txt, live.txt |
| Two clients can commit the same revision | Two clients released together on each of 25 ordered pairs of lamp buttons yielded one 303 and one 409 every time. The board advanced exactly once with a valid winner. The test cannot establish every scheduling order. | repeated.txt |
| A successful status hides truncated streams | Three groups of eight clients each read six events and a complete response. A separate stream observed revision 3 becoming 4 during a paired move, and the client consumed its final chunk. | repeated.txt, live.txt |
| Rebuilds depend on the shipped ISO | A separate build directory regenerated the checked Hall and the 101,732,352-byte ISO from the packaged inputs. The result matched byte for byte. | rebuild.txt, release.sha256 |

All named logs above are under evidence/. The control patch is tests/period.patch. The diagnostic image intentionally left the static 20-minute description unchanged. Only its calculated results were under test. The package ships the regular 20-minute image.

### The integration boundary

The earlier model identified 600 valid times whose leading zero would be lost by Cool Wren’s decimal convention. I kept Robin’s fixed-width matcher for times and retained Cool Wren’s canonical numeric captures for revisions. The Wren adapter preserves the raw target alongside path and query. Robin now returns a body or error code and calculates each departure once. It never sends a second HTTP header. Wren handles methods, redirects, OPTIONS, connection reuse and streaming. Its version string remains Wren/0.1. Inspect evidence/transport.patch for local changes. The two applications use explicit callback branches. Arbitrary third-party routes still need integration work.

The host replay also covered 9,841 header prefixes, 102 fixed-length splits, 126 chunked splits, 160 board actions and 12 boundary decisions. Those checks do not exercise TCP. The offline HTML contains 16 reachable boards and 80 checked destinations. Its separate browser test verified a win and reset. The original serial server was renamed and compiled separately. Only the integrated server was booted in this review.

### Limits and decision

- One guest, one process, one volatile board. Mutations commit in the callback before writing the response. A lost reply may still leave a committed move. Refresh /state before retrying. There is no durable transaction or per-user session.
- Eight cooperative slots, sixteen responses per connection and a five-second idle/read deadline. Socket writes can still delay other clients. Twenty-four streams are a bounded trial. There was no sustained benchmark, latency comparison or proof of fairness.
- The Wren reader supports bounded bodies, but these application routes accept empty bodies. No general URL decoding, TLS or public deployment was tested. No hardware NIC or LAN test ran.
- The private image uses Robin’s reduced profile and a custom shared Hall. Changing native routes still requires a rebuild and review of the assembled digest. The compiler, kernel and assembler were prebuilt inputs. The check accepted 74 Hall functions. Some internal helpers cannot be called directly through Humboldt’s host bridge. They are reached by compiled Canary functions.
- The workspace reset removed the original runtime. A restored local QEMU and OVMF pair enabled fresh boots. The first cross-session loopback attempt failed. Running the VM and client in the same execution session worked. A missing system Chromium executable was replaced with a working Chrome headless shell. All test guests were stopped.

Kirtus Justus’s ACR guided this single-builder review. Eight fresh Lattice locks trace inputs through the release. The packet passed source and internal consistency checks with zero warnings. No independent external receipt was matched. These are attributable test results, not third-party certification.
