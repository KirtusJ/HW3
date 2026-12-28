# Two constructive reviews • Boardwalk edition

Kirtus Justus commissioned separate Adversarial Claim Reviews for the pelican and Web Humboldt. Both used Core 1.0 with Mathematics, Science, Engineering, Cryptography, Statistics and Quality Assurance. This was a continuation of the earlier Lattice workspace. The timing was five minutes of preparation and twenty minutes of building, testing and refinement.

Codex coordinated specialist agents for the scene, bike and compiler. Builders cross-reviewed work they did not author. A separate viewer received the film and an open critique brief without the earlier verdicts. A separate technical reviewer probed the compiler. They shared the execution environment. These are internal reviews, with no claim of independent external certification.

## P · Can the bird actually hold the glasses?

**SUPPORTED_IN_SCOPE** for the animated illustration. The test was whether the foreground grasp stays with the moving hinge, lets go while the shades remain, and rejoins them before the loop. A pretty still or a frame that fades in would fail.

### What changed

- The old wrist lay behind the entire frame. Two front feathers now close over the hinge while the palm stays behind. The rear side keeps steering. A fresh viewer caught merged fingers at 5.5 seconds, so the far grip gained separate edges and highlights.
- The old eyelid compressed the iris into stripes. Two covers now travel across the stationary pupil. The observer rechecked the 1.32, 3.9 and 11.232 second closures.
- The boardwalk passes through two lens apertures. A moving horizon counters the rotation of the glasses. The rail posts and lamps use different repeating depth intervals, and a separate glint passes over the glass. There is one sun in the sky. The pier is a graphic interpretation of the view ahead, not a ray-traced reconstruction.
- A rear rim caliper now sits on the seatstay. Separate cable housings run back from the bars. The far crank and foot pass behind the wheels. The near foot clears the front tire at the tested toe point. The sprockets share a 2:1 ratio with the wheel and crank rates.
- A moving palm grazed the beak during the pullback. We reduced the headland elements and checked the same phases again. At 24 fps, a wheel rotating 720 degrees per second turns one full 30-degree spoke pattern between frames. Amber reflectors now show direction even when the repeated fine spokes alias.

### Measured checks

The motion verifier sampled every integer millisecond over the two grip windows, 0–4776 and 10740–11999 ms inclusive. All 6037 angle comparisons matched. This establishes shared authored rotation in those windows. It does not measure pressure or three-dimensional contact. The brake pad centers were 173.908 and 173.934 units from their hubs on nominal 174-unit tracks. Cable endpoints were within 0.6 units of their barrel axes. The 80 illustrated chain pitches missed the path length by under 0.001 drawing unit.

We compared the old and new scores at 720 equally spaced phases over 12 seconds. At each point the cyclic second difference is the magnitude of the next position minus twice the current position plus the previous position. Smaller peaks indicate less abrupt displacement at that sampling rate.

| Point in the 1920 × 1080 design space | Previous peak | New peak |
|---|---:|---:|
| Camera anchor | 2.215 | 0.612 |
| Grasp | 9.020 | 2.810 |
| Gold hinge | 6.005 | 2.798 |
| Bill | 4.185 | 1.213 |

The first smoothing pass actually increased the bill's RMS second difference. Tiny angular changes amplified at the end of the beak. Replacing the torso rotation with a vertical tuck brought the bill RMS from the previous 0.690 down to 0.291 units per frame squared. These measurements characterize authored motion at 60 Hz. They do not imply a browser frame-rate guarantee.

The two independently repeated depth scales differed by at most 0.117% after wrap adjustment on a 1500-sample millisecond grid. The final tap remains subtle. Browser checks used local Chrome, desktop and embedded phone, landscape and UHD viewports. The owner-only site service reported successful publication. **UNRESOLVED** for signed-in hosted playback, because automatic browser review denied access to the sign-in redirect. No private session was exercised.

## W · Does Web Humboldt own motion and handle simultaneous jobs?

**SUPPORTED_IN_SCOPE** for ahead-of-time animation, smaller CSS on the previous workload, and bounded concurrent builds. **REFUTED_IN_SCOPE** for the stronger claim that the new compiler also compiled the same score faster in this timing run.

### What runs

The score compiler computes poses, curve subdivisions, synchronized followers and perspective progression. A tiny Wasm function evaluates Hermite samples. Humboldt emits its binary and executes its restricted integer instruction set. The native conformance test exercises the same cubic body with a larger start function. A deliberate wrong comparison must trap. A standard browser receives HTML, SVG and CSS only. There is no JavaScript, embedded movie or runtime Wasm interpreter in the player.

We tested three sets of 1001 phases, including signed and extreme legal endpoints. The reference expands a different polynomial form. Both paths share the author and some fixtures. Untested inputs and all possible modules are outside the finding.

### Counterexamples and corrections

| Challenge | Outcome |
|---|---|
| Comments, data attributes and quoted descriptions masquerading as targets | Earlier text scanner accepted false matches. The new scanner tracks tags, quotes and comments. |
| HTML reserved IDs, including alternate case on the attribute name | Page mode rejects collisions, including IDs outside the animated target set. |
| Flat output from a 10001-unit slide could not be parsed again | Fine coordinate bounds now represent the full ordinary coordinate range. |
| Changing the working directory broke relative executable paths | Resolve the relative path before entering the build directory. |
| SVG style injection after a self-closing root | Reject that input and cover times beyond the sample clock. |
| Concurrent builds could expose a partial page | Four clients attempted 18 publications from two valid sources and a broken one. Twelve succeeded and six failed. All 2101 observations in one run matched one of the two complete outputs. The last successful writer wins. |

### Size and timing

The frozen earlier input is in [tests/reference](tests/reference). The same input generated 122661 bytes of paired CSS in 0.1 and 48707 in 0.2, a 60.3% reduction. With gzip level 9 the figures were 8832 and 7036 bytes. The single set of names uses 24935 bytes and excludes player restart support.

The new, more detailed film is a separate workload. Its 35 principal tracks and one follower produce 109404 bytes of paired CSS. The whole player is 181853 bytes, 30827 with gzip level 9. The old player was 186322 bytes, 22633 with gzip. The compressed full film grew. More interpolation samples and the animated reflection cost real space.

One Linux x86-64 run during the UHD proof render, randomized within blocks, excluded one warm-up per case. Wall time includes process launch. These are descriptive results from a shared host.

| Operation | Trials | Median ms | Middle half ms |
|---|---:|---:|---:|
| Previous compiler, old score | 25 | 13.34 | 10.78–20.55 |
| Current compiler, old score | 25 | 31.03 | 16.80–37.93 |
| New film build, one job | 9 | 230.07 | 209.83–237.84 |
| Two jobs | 9 | 145.90 | 141.69–218.57 |
| Four jobs | 9 | 151.35 | 118.45–189.28 |
| Eight jobs | 9 | 138.71 | 126.28–205.39 |

All job counts yielded the same HTML SHA-256, `7c66a5c3e19a1c04989e070548ee4739b4d31f12a5e365204b94509c8461b980`. This detects differences against a known copy. It does not establish authorship or sign a release. The direct compiler and the parallel build answer different performance questions.

## Reproduce

```sh
./wh check
WH_NATIVE=1 ./wh check
python3 tests/publication.py
python3 tests/benchmark.py
bash tests/visual/verify.sh .
```

The first command uses the local Humboldt toolchain. Native verification was exercised with Node 24.24 running .wasm files directly. The Python programs only audit outputs and schedule measurements. The last command also needs svgpathtools. It checks 1927 pose uses including aliases and compares explicit and flattened samples. See [score and scene contract](docs/Score.md) and [visual checks](tests/visual/README.md).

Grounding included the [SVG rendering model](https://www.w3.org/TR/SVG2/render.html), [CSS transform order](https://www.w3.org/TR/css-transforms-2/), [animation names](https://www.w3.org/TR/css-animations-1/), [WebAssembly binary modules](https://webassembly.github.io/spec/core/binary/modules.html) and [parallel Make](https://www.gnu.org/software/make/manual/html_node/Parallel.html).
