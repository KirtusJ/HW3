# Offline builds and frame workers

For the linked player, keep the generated index, source viewer and source tree together. For a single file, redirect `./wh offline` to a fresh destination. Source generation reads the local checkout with Humboldt's explicit read capability. Neither result starts a server.

## Sample a score

```sh
d=$(./wh studio)
WH_JOBS=4 ./wh frames "$d/full.wh" "$d/stage.svg" poses 60 720
./wh sample "$d/full.wh" 3900 "$d/stage.svg" | cmp - poses/00234.svg
bash tests/workers
```

Choose an absent output directory. The standard limits are 1–240 fps, 1–14400 frames and 1–8 jobs. The rate is an integer. Each sample rounds its absolute frame time to the nearest millisecond, with exact ties rounding up. At 59 fps each chunk begins on the same global clock as a single sequential render.

1. [Web.hn](../src/Web.hn) loads [the common compiler](../src/webcore.txt). The exporter lowers the curves once with the emitted WebAssembly module. CSS restart pairs reuse channel masks and adjacent segments share a slope calculation.
2. [Frames.hn](../src/Frames.hn) partitions the request into half-open index ranges of at most 120 frames. [clock.txt](../src/clock.txt) defines their timing and filenames. A four-job export of 720 frames has six chunks. The job limit bounds simultaneous workers.
3. Each [Batch.hn](../src/Batch.hn) instance parses the flattened score once. It binds target insertion points to immutable slices of the scene and writes fixed poses into a private staging directory. The write capability is limited to that directory. Other outputs from the public compiler entry need no filesystem capability inside Humboldt.
4. Bash checks the directory entry count including hidden entries and requires each expected file to be a nonempty regular file with no symbolic link. The worker must still be trusted to write the correct contents. GNU mv publishes the complete series with a same-filesystem no-clobber rename. Competing builders targeting one HTML file may replace an earlier complete file. A directory arriving there is an error. This does not guarantee durability after power loss or defend against a hostile filesystem.

The page and SVG tools read each score once. They validate the same private scene copy they package. Keep inputs stable during reads. This is not a transaction spanning several input files. Shell redirection can truncate an existing file before a command starts, so use a fresh path for redirected exports.

## Trust boundary

Use generated SVG with a literal svg root and matching end tag. Use plain ID values with no character references. The scanner balances up to 256 open elements. Controllers reserve pause, reset, wide, credits, seek, zoom, desk, clock, source, transport, loupe, run, film and browse in page mode. Use ordinary nested groups with no competing inline styles for the animated layers. The scanner does not validate arbitrary XML, sanitize third-party markup or compute the complete CSS cascade.

## Measurements

The frame worker comparison used the [previous release](https://github.com/KirtusJ/HumboltW3/tree/cc21d2cedfe7c1eb565217ea7291023e087e5042) as both control and input. Both arms generated the same 720 SVGs at 60 fps with four jobs. Seven pairs ran on a shared Linux host, randomized within each pair after an excluded warm-up per arm. Wall time includes startup and file export. CPU time covers child processes. Reading and hashing the results occurred after timing.

| Metric in milliseconds | Previous workers | Chunked workers |
|---|---:|---:|
| Median wall | 1614.25 | 80.78 |
| Wall middle half | 1603.30–1699.73 | 74.94–101.35 |
| Median CPU | 5983.63 | 139.67 |

The ordered SVG bytes had identical SHA-256 digests. These observations describe the measured workload. They do not predict interactive Chrome frame rates or include rasterization and video encoding. For short exports, starting additional workers can cost more than the work they save.

The figures above came from the first worker implementation. The [release repeat](../REVIEW.md#worker-measurements) includes the final membership and path checks. The final launcher additionally checks the member count and excludes symlinks and non-regular outputs. It expects a trusted compiler.

Use `./wh bundle destination` to freeze just the named source files in a new directory and build a linked player there. Both outputs read the same copy. Do not edit inputs during the initial copy. This is a staging operation, without a filesystem-wide atomic snapshot.
