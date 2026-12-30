# Wren 0.2 · Adversarial claim review

**Disposition — accept for an experimental Tailorbird HTTP runner.** Under a deliberately stalled reader, another request on the same listener completed during the pause on every measured 0.2 comparison boot. All large transfers in the three-way comparison resumed with exact contents. A persistently stalled transfer is deliberately cut short. New connections sometimes waited seconds, even though the existing writers could yield.

29 December 2026 · ACR Core by Kirtus Justus · focused G1, G5 and G6 · builder-run review. No independent certification.

## G1 · What would disprove the claim?

A write that waits for the peer to drain its TCP window would still hold up the listener. Advancing the application before accepting the previous chunk could corrupt a response. Counting parallel client jobs without inspecting their bodies could hide dropped events. The initial 4 MiB pipe test demonstrated why a slow client alone is insufficient evidence. Host and virtual network buffers absorbed the body without a recorded pause. The comparison therefore requires an observed guest pause, a same-port peer response before release, a guest resume and an independent decoded byte check.

## G5 · Three-way comparison

The same Pulse source served a 16 MiB numbered response on each build. Curl wrote into a pipe with a reader held for 4.5 seconds. A separate curl requested /who?tap on the same listener about 2.5 seconds after the transfer began. The table records that peer’s total time in milliseconds. Each column is a fresh boot. The rows use separate VMs and were not randomized. Some workloads overlapped on the host.

| Writer | Run 1 | Run 2 | Run 3 | Median |
|---|---:|---:|---:|---:|
| 0.1 server with the new app | 4,901.016 | 4,870.535 | 4,763.630 | 4,870.535 |
| 0.2 with just TRY_SEND switched back to SEND | 2,715.374 | 2,441.961 | 2,684.010 | 2,684.010 |
| 0.2 as shipped | 11.716 | 7.627 | 10.126 | 10.126 |

All nine transfers passed the 1,024-block oracle. Each 16 KiB block encodes its index and zero padding. The shipped writer recorded a partial acceptance, then pause, peer handling, resume and drain in each run. The host peer completed before the pipe reopened. Ordinary SEND can park the caller until NET releases it. The one-line change brought back the delay even with the new scheduler, which supports queue admission as a material cause. It does not separate every other change or measure general throughput. The earlier exploratory pair of 4.562232 s and 0.007037 s is preserved separately and excluded from the table.

See evidence/pairs for timings, per-boot hashes and serial logs, evidence/ablation.diff for the one-line control, and checks/blocks.txt for the oracle. The controls are rebuildable from the full kit. Large decoded payloads were checked at run time and omitted from the archive.

## Sustained concurrency and limits

| Guest workload | Observed result |
|---|---|
| Up to 12 parallel streams, reuse enabled, about 154 s | 1,200 HTTP 200 responses, 7,200 ordered events, 84 guest connection IDs, up to 16 responses per ID |
| Up to 12 parallel streams, Connection close, about 32 s | 240 HTTP 200 responses, 1,440 ordered events, 240 guest IDs |
| Two held 16 MiB readers plus eight streams and five short requests | Both bodies exact, 48 ordered events, all five peers handled between both pauses and first resume. Slowest peer 1.026 s |
| An 11 s reader hold | Guest expired the write after roughly 6 s without progress. Curl reported incomplete transfer, exit 18, with 4,230,226 body bytes. Twelve new streams and a subsequent request succeeded |
| A 4 MiB response followed by /who on one socket | All 256 blocks correct, second request observed on the same connection |
| Legacy tests and application swap | 21/21 live checks, 228 split positions, Tally guest returned 10 bytes and 3 words and retained one submission |

| First-byte latency in ms | p50 | p95 | p99 | Worst |
|---|---:|---:|---:|---:|
| Reuse enabled | 5.175 | 20.983 | 45.446 | 1,040.754 |
| Fresh connection per stream | 10.614 | 39.864 | 1,864.295 | 3,116.872 |

The guest logged a peak of 12 occupied slots. Occupancy can include idle persistent sockets. Each stream emits six events with a 250 ms delay per event, so the median total of 1.519 seconds in the reuse run includes deliberate pacing. Percentiles use nearest rank and curl transfer timings. The replay wrapper also ran 24 streams on a separate boot. Its worst first byte reached 1.876 seconds. The 1,200-stream and churn trials used curl directly with the same parallel options, adding Connection close for churn. The raw bodies, timing records and Humboldt oracles are included. Body and timing records are checked as separate collections.

The results support sustained service at the tested depth. They give no guarantee about a 13th client when every slot is busy. The long tail under connection churn remains unresolved. The measurements cannot assign that delay to the listener, guest TCP, QEMU forwarding or host scheduling. Next measure handshake, accept and first write separately on an otherwise idle host.

## Who does the networking?

QEMU 10.0.13 uses restricted user networking and loopback forwarding to the guest virtio adapter. Tailorbird NET owns TCP, packet handling and its 128 KiB per-connection transmit ring. The new Humboldt TRY_SEND service operation retains the ordinary ownership and accounting checks. It returns zero on exhausted credit without installing a waiting writer. Ordinary SEND remains available. A separate NET change lets a pure TCP window increase trigger transmission of queued data. That change applies to other NET users too. Its effect was not independently timed.

Canary provides a checked 52-byte header scanner and an 81-byte credit routine called inside NET using the actual queue occupancy, offered byte count and pause flag. The credit function passed 1,310,730 comparisons spanning every occupancy from 0 through 131,072, both pause states and five lengths. The scanner passed 9,841 short prefixes. Termination checks cover the 102 functions in this reduced Hall build. These checks do not prove protocol correctness or fairness.

Humboldt runs the scheduler, parses HTTP, calls the app and retains a frame plus its unsent offset. A turn offers at most 8 KiB. At 32 KiB queued, an attempted write receives zero. A paused sender retries after 3 ms and resumes at or below 8 KiB queued. A slot stages at most 72 KiB including framing. The TX log counts bytes accepted by NET. TCP acknowledgments and client receipt are separate observations. The staged-frame limit excludes application allocations, intermediate copies, guest TCP buffers and host queues.

## G6 · Release boundary

**Nonblocking refers to waiting for transmit credit.** Service IPC is synchronous, applications cooperate, and a slow callback can delay the listener. The progress deadline is checked on scheduler turns. It cannot preempt a callback. A trickle of progress can keep renewing it. An expired stream can already have sent a successful HTTP header. Clients must check completion. Polling costs, long-duration memory behavior, physical networking, loss recovery and saturation above 12 slots remain unmeasured.

This is a private experimental derivative of Tailorbird OS 2.0.0. Stock images lack the new service and shared functions. The original kernel is unchanged. The derivative pins its own checked Hall and retains the 0.1 omission of optional Macaw kernels. The repeated ISO build matched SHA-256 e212b6ddca29b2a697bf09b61d2d73b8d281c6c3855f54bace53735d5c9c0cd6. Pulse and Counter compiled to 4,992 and 4,288 bytes of Humboldt bytecode. The boot image is 101,732,352 bytes.

All added runtime, application and executable test sources are Canary or Humboldt. Lattice, host command orchestration, existing compilers, firmware, QEMU, curl and packaging utilities are external infrastructure. The launcher never serves HTTP. Wren uses native callbacks, with a 4 KiB upload cap, 8 KiB header cap, five-second request or idle window and limited chunked support. It has no Python ASGI adapter, WebSockets, TLS, worker management or graceful shutdown. No performance comparison with Uvicorn was run.

The full and framework archives contain the review evidence and Lattice locks. B6 begins the new contract from the saved B5 history. B7–B9 preserve admission, the first image and early failures. B10–B13 capture comparisons, mixed load, sustained service and churn. B14 binds this disposition. See README.md for replication and baseline/ACR-v1.md for source revisions and prior limitations.
