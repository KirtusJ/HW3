# Wren 0.2 · Final four-minute review

29 December 2026 · Kirtus Justus’s ACR · focused builder review

**Keep the nonblocking writer. Investigate connection setup next.** Wren completed the tested workload with correct event bodies. Uvicorn delivered more predictable first-byte latency on this host. The evidence narrows the delay to connection establishment in the reproduced outliers. It cannot identify the cause of the original 3.116872-second sample with certainty.

## Correcting the headline

The worst observation was connection ID 4 in the opening group of twelve. All seven observations over one second came from that group. The remaining 228 topped out at 61.274 ms. The original VM had already handled traffic. “Opening” means the launch of this client batch, independent of VM boot. A single sustained-churn maximum obscured that distinction.

## Comparison

First-byte latency in milliseconds, nearest-rank percentiles. Each row used 240 HTTP/1.1 connections, 12 at a time, with Connection close. Each response carried six ordered events spaced by 250 ms. Timings include setup. The original and repeat runs used the same released ISO. Both new runs returned 240 successful responses and passed the same Humboldt body validator for 1,440 events each.

| Run | Median | p95 | p99 | Maximum | Maximum after first 12 |
|---|---:|---:|---:|---:|---:|
| Wren original | 10.614 | 39.864 | 1,864.295 | 3,116.872 | 61.274 |
| Wren replay | 9.077 | 29.848 | 1,448.992 | 1,859.543 | 72.984 |
| Uvicorn 0.52.1 | 4.172 | 8.315 | 10.321 | 13.294 | 13.294 |

Wren ran in Tailorbird OS on QEMU TCG with virtio and user-mode port forwarding. Uvicorn ran directly on Linux loopback, one asyncio worker with h11, no access log and lifespan disabled. The comparison measures these two complete paths. The virtualization and forwarding overhead is unquantified. Each replay ran once, sequentially. Uvicorn’s minimal external ASGI example assigns one ID per request, valid here because each request closes its connection. The clients used the same curl options and body checks. There is no inference here about relative server CPU cost, maximum throughput or slow-reader parity.

## Two different pre-HTTP delays

1. **Main replay.** Nine opening clients spent approximately 1.022 seconds connecting to the host forward. For the slowest client, round 6, curl recorded 1.859543 seconds to first byte, including 1.022403 seconds to connect. Its first SYN appeared on the virtual network 1.855149 seconds after the batch’s first SYN. From that round’s SYN to its first HTTP reply took 4.087 ms, including 3.118 ms from GET to reply. Across all 240 connections the largest guest-side GET-to-header interval was 27.007 ms. The delay for this group accumulated mainly before guest TCP saw the connection.
2. **Separate launch-spacing test.** Three sets of twelve near-simultaneous curl processes alternated with three sets started about 50 ms apart. Three of 36 burst requests exceeded one second, all in the first burst. Their host connects were under 0.3 ms, yet the virtual adapter saw roughly 1.035–1.036 seconds between SYN and SYN-ACK. Once the GET arrived the header followed in 4.584–6.819 ms. All 36 spaced requests finished first-byte delivery within 24.569 ms. All 72 bodies passed. The burst always ran first. Boot timing, client process scheduling and trial order confound the spacing result. It is a diagnostic clue, not a demonstrated fix.

The clocks report durations at different boundaries. The SYN offset is relative to the first virtual SYN, not a per-client stopwatch. Subtracting that offset from curl’s elapsed time would give spurious precision. The QEMU trace records the virtual adapter boundary. It cannot distinguish QEMU scheduling, host queues, guest handling, lost frames or retransmission timers by itself. The original run lacks connect times and a packet trace. Its exact cause remains open.

## Disposition and next test

The shipped 0.2 credit policy remains worthwhile. In the earlier three-run reader-hold comparison the concurrent peer medians were 10.126 ms with TRY_SEND and 2,684.010 ms when only the call reverted to SEND. Canary computes admission against the transmit queue. Humboldt retains the unsent prefix offset, yields to other sockets and retries after a zero grant. This protects peers while a writer lacks credit. It does not make the synchronous service call or application callback preemptible. A six-second lack of progress can truncate a stream, and each listener has twelve slots.

[Uvicorn’s documented flow control](https://uvicorn.dev/server-behavior/) suspends ASGI sends while the transport drains below a low watermark. Wren uses explicit credit and polling. Wren still lacks Python ASGI compatibility, WebSocket support, TLS and graceful shutdown. Keep it experimental. No Wren source or image was changed in this review. Python was used outside Wren for Uvicorn and offline measurement only.

Next, on a fully ready guest, randomize burst and spaced starts across repeated boots. Record host forwarding acceptance, guest SYN receipt, SYN-ACK generation, Wren accept and first write with a common request identifier. Compare an alternate virtual network backend before tuning the writer or increasing slot count.

## Evidence guide

The accompanying archive contains the original timings, two fresh timing tables, both virtual-network traces for this synthetic workload, event bodies, summaries and the Lattice review. One preliminary attempt had an output-folder collision and curl write errors. It was discarded in full and repeated using a separate directory. No partial events from that attempt entered the comparison.

Run these from the evidence directory. The body checks use the Humboldt executable from the Wren 0.2 kit. The offline Python scripts use only the standard library. The optional external comparator requires Uvicorn 0.52.1.

```sh
python3 summary.py
python3 timing.py guest.pcap
python3 timing.py starts.pcap
bin/humboldt run events.txt =240 --read wren
bin/humboldt run events.txt =240 --read uvicorn
```

The guest trace table uses round numbers from the query. For starts.pcap, round numbers repeat per group. Sort by the last column to recover time order. The first seven curl columns are filename or original URL index, status, first-byte seconds, total seconds, decoded bytes, connection ID and exit code. New tables append connect and client queue seconds. Original rows are in completion order. Use the connection ID to select the opening group. For a new live comparison, use launch-probe.txt in a fresh full kit and comparator.py separately. See replay.md for commands.
