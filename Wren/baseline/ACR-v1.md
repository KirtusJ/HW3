# Wren 0.1 · final adversarial claim review

**Disposition — keep as a tiny native HTTP runner for Tailorbird.** The same Wren code served two applications inside a virtual machine. The implementation does not load Python, implement the Python ASGI calling convention or run existing FastAPI projects unchanged. Calling it a drop-in Uvicorn replacement would overstate the evidence.

## G1 · What would count?

The 29 December 2026 hackathon required only Canary and Humboldt for the implementation, with Tailorbird OS and Lattice. A host HTTP bridge, hard-coded whole responses, a scanner never called on real input or inability to exchange applications would defeat the central claim. A monopolizing stream would undermine the concurrency claim. Tests used synthetic traffic on host loopback.

The [Uvicorn server behavior reference](https://uvicorn.dev/server-behavior/) supplied external comparison points for persistence, message framing, HEAD, streaming and Expect. The [ASGI HTTP and WebSocket specification](https://asgi.readthedocs.io/en/latest/specs/www.html) sets a broader application interface. Wren uses native callbacks. There was no timed Uvicorn comparison.

## G5 · Findings and counterevidence

**The guest runs the server.** QEMU user networking forwards loopback ports 18800 and 18801 through virtio to the Tailorbird network service on guest ports 8000 and 8001. The service supplies TCP. Each Wren process accepts, polls, frames messages, dispatches callbacks and sends its own replies. The host launcher is Humboldt. Curl observes the service externally. QEMU, OVMF, the existing OS, the language tools and Lattice are infrastructure. No Python or shell application bridge is present.

**The size claim has a boundary.** The checked Canary scanner contains 52 bytes of x86-64 machine code. The complete Pulse and Counter programs compiled to 4,021 and 3,624 bytes of HB03, translating to 47,337 and 41,380 bytes of machine code. The scanner lives in a separate shared module. The compiler, OS, kernel, runtime, machine-code translations and guest image are additional. The ISO is 101,732,352 bytes. See evidence/compile.txt and evidence/hall-check.txt.

**The scanner ran.** The guest checks a known result before opening the listener, and every header is found through the Canary call. A Humboldt slice oracle agreed on 9,841 strings of length zero through eight over CR, LF and x. The linked reader handled all 102 fixed-length and 126 chunked two-part splits of two test messages, preserving a pipelined successor. This is a model of segment boundaries. It does not show every possible TCP segmentation or HTTP grammar. See evidence/scanner.txt and evidence/reader.txt.

**The behavior repeated.** The initial ISO passed 18 live checks. The revised ISO passed 21 including inbound chunking and 100 Continue. The isolated build tree then produced a byte-identical ISO and the included launcher repeated the 21 checks. See evidence/beta-live.txt, gamma-live.txt and rebuilt-live.txt. The final ISO SHA-256 is `3a8183f0c5c9359b4d3816945749e89a997dc2ee4ffceb3d694abf82917e47d4`.

**A stream yielded to another connection.** The first event reported one handler call. The next reported three. Two /who calls on a second connection returned sequence numbers 1 and 2. In a separate eight-client trial, all eight transfers delivered six events and ended successfully. Their first-byte times ranged from 4 ms to 1.22 seconds. See evidence/stream.txt, other.txt and eight-after-suite.txt.

**A sustained load claim fails review.** During two longer attempts the host reported QEMU killed and curl reported incomplete bodies. An HTTP 200 header alone would have counted interrupted responses as successes. In the first interrupted batch only five sixth events were present across eight transfers. In the second, eight streams finished and two of the following four reached event six. The evidence does not isolate the cause. See evidence/interrupted.txt and stream-groups.txt. Those files contain client output, including status and elapsed seconds. The build environment also killed several compiler runs. No attribution to Wren or to the OS follows from a killed process alone.

**The second app is real.** Counter is a separately compiled handler with shared in-memory state. Its two ordered advances survived a fresh connection. A third app, Tally, compiled to 3,776 bytes and passed its host callback trial. Its separate image build was interrupted. Only Pulse and Counter have guest evidence.

## G6 · Limits and next decision

Eight cooperative slots per listener, sixteen responses per connection, a five-second read or idle deadline, 8 KiB headers and 4 KiB decoded uploads. Streaming is cooperative. App code and socket writes can still block the listener. Basic chunked uploads are accepted without extensions or trailers. The raw query is separated without URL decoding. No WebSockets, TLS, process supervision, graceful drain, Python ASGI lifespan or durable transaction guarantee. This is a private experiment. Keep it on loopback in a disposable VM.

First repeat the eight-client workload on a stable machine. Record guest memory, process exits, complete final chunks and per-connection timing. Then test a slow consumer alongside a fast request before deciding how to schedule writes. App portability and shutdown handling remain separate design questions.

## Provenance and preserved decisions

[Humboldt 0.6.0](https://github.com/KirtusJ/Humboldt/tree/32e42db79d6a222f8ee434e8cf417022855d6b6c), [Canary](https://github.com/KirtusJ/Canary/tree/40454ed08d8c0da3f647e7894f0ff05c27acad36), [Tailorbird OS 2.0.0](https://github.com/KirtusJ/Tailorbird-OS/tree/c93619dda8752b6dc73356e0621f72eb861a9380) and [Lattice](https://github.com/KirtusJ/Lattice/tree/712071097c1ab8155fb35a4e12cdd62ff571bb07). The Canary CLI was built from its Humboldt sources. The existing platform includes low-level assembly and firmware. All new runtime, application, packaging-program and test sources are Canary or Humboldt.

The first full shared-function build was killed. The local derivative omits optional Macaw kernels from the shared module. Do not rely on graphics editing in this image. The stock builder correctly refused the new hall digest. The reduced module passed the Canary check, termination report, link comparison and scanner tests. The derivative builder pins that reviewed hall, leaving the stock kernel pin intact. The original project was not published or changed. The OS source includes upstream notices. No public redistribution grant is asserted.

The Lattice series preserves B0 criteria, B1 scanner, B2 first guest, B3 initial HTTP suite, B4 uploads and B5 replay and adverse results. The final export has six locks, eight records and seventeen revisions. See baseline/verification.txt for exact counts. ACR Core 1.0 by Kirtus Justus, focused G1/G5/G6. Tool-assisted, externally inspected and executed with inspectable artifacts. This is a builder review without external certification.
