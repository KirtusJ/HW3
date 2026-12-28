# Two constructive reviews · Harbour Run

[Previous edition and review](https://github.com/KirtusJ/HumboltW3/blob/cc21d2cedfe7c1eb565217ea7291023e087e5042/REVIEW.md)

Kirtus Justus commissioned the work and created Adversarial Claim Review. We continued the same Lattice database. Both reviews used Core 1.0 with Mathematics, Science, Engineering, Statistics, Cryptography and Quality Assurance. We recorded the brief, faithful cases, challenge maps, counterexamples, changes, checks and release findings separately. The AI agents shared one environment. The compiler author challenged the drawing, the artist challenged the workers, and a separate controls contributor tested the integrated player. This is internal cross-review. No outside certification is claimed.

## Film · Who controls the view?

**SUPPORTED_IN_SCOPE** for static initial framing, voluntary zoom, continuous flapping, light scenery and functioning click and drag in the Chrome preview. **UNRESOLVED** for a guarantee of smooth frame delivery on the reporting machine.

The former flock faded completely between 4.92 and 7.50 seconds. Three pairs of mirrored wings now complete 15, 16 and 20 wingbeats in the twelve-second loop. Three little boats rock on separate local clocks. We shortened the water tile and batched its 86 marks into two paths. The film keeps the earlier brake calipers, two cable runs, grip and changing pier reflection.

- The new camera is stationary. All 720 design-size renders had three separate wing silhouettes in the sky region. Forced end displacements of five moving layers gave the same image as the start. An intentional eight-unit error in the water and boat positions changed 7,503 and 6,665 pixels respectively.
- Our first manual close-up still lost the second tern at 490 of 12,000 sampled millisecond positions. Moving the 2.1× anchor to 85% across and 7% down retained all three path control hulls at every sampled time. The smallest top and right clearances were 9.045 and 20.716 drawing units. The close-up intentionally crops the wheels.
- The film has 42 principal tracks and seven followers. Tests checked 2,096 pose uses, 6,037 held-grip comparisons, nominal brake placement, chain geometry and the clock seam. These are checks of an illustration, without physical force or full collision modelling.

### Four-second lag

The user reported a recurring slowdown. Two candidate causes coincided there. The whole old scene was enlarging and a water tile was wrapping. We crossed the old and new artwork with both cameras. At each centre we measured 31 neighbouring 60 Hz poses in four matched rounds using an independent 1920 × 1080 librsvg/Cairo renderer. The table gives median draw-thread CPU milliseconds. The samples are correlated and the machine was shared.

| Centre | Earlier film | Earlier art fixed | New art with old zoom | New film |
|---|---:|---:|---:|---:|
| 2 s | 113.44 | 82.10 | 123.14 | 83.80 |
| 4 s | 279.00 | 88.66 | 278.14 | 87.54 |
| 8 s | 279.22 | 86.08 | 274.03 | 82.72 |

At four seconds the new film took less CPU in all 124 matched comparisons against the former film. With both cameras fixed the median paired difference was just 1.28 ms. The proportion of image pixels changing by at least 12 luma levels fell from 16.65% to 6.47%. The camera swap accounts for most of this particular rendering cost. The evidence for a special water-wrap defect is weak.

Two separate Chrome observations crossed the lift with the lead wing and progress marker moving. Readings included 3.987 → 4.020 s and 3.977 → 4.010 s. Inspection intervals varied and sometimes skipped several nominal frames. Reading layout cannot measure the frames presented to a display. We did not identify the exact cause of the user's lag in Chrome.

## Web Humboldt · Can the viewer edit real motion locally?

**SUPPORTED_IN_SCOPE** for generated seek and linked source in the tested Chrome preview, self-contained file contents, and faster, equivalent batch generation in the sampled workload. **UNRESOLVED** for direct file-scheme browser execution here. Managed Chrome rejected file URLs, so browser QA used an isolated static preview. No service, JavaScript, embedded video, browser Wasm loader or server is required by the generated player. No hosted deployment was requested for this edition.

- A direct animated variable produced a zero CSS delay even at six seconds. A font-relative alternative wrapped early at the end. The chosen [transport](docs/Transport.md) uses a native range and generated time constants. The marker and the drawing share a clock. The compiler also supplies a seek bar for the six-second lighthouse example.
- In the first keyboard build, Tab could rewind a paused film without any edit. A revised hold still reused a stale cue after blur. Explicitly cancelling the transition outside keyboard editing fixed both tested sequences. In the generic example, an animation shorthand overrode the edited marker name, so the lighthouse reset while its bar lagged. Giving the alternate name priority restored agreement.
- The first 320-pixel layout could change 8.62 to 8.63 s on entering cinema mode. A separate full-width track and larger logical thumb space fixed the three failing cues. Desktop mouse and keyboard checks also covered 390, 800 and 3840 CSS-pixel widths in preview frames. Physical touchscreen behaviour remains untested.
- All 1,201 centisecond selections decoded to their intended nominal offsets. The final selection holds the last millisecond. The two source readers reproduce 30 UTF-8 source files each. We challenged the checks with 25 markup changes, five timing changes per player, thirteen combinations of score periods and a deliberately escaped source comment.
- The previous compiler allowed ambiguous encoded IDs and made separate reads of inputs. The revised binding pass validates the exact scene it uses. Worker publication rejects missing entries, extras, directories and symbolic links. A substitute runner writing arbitrary nonempty bytes under correct names still passes structural checks. Use a trusted toolchain and trusted SVG. This is a constrained binding dialect, with no claim of general XML parsing or sanitization.

### Worker measurements

Seven matched pairs in randomized block order, one warm-up excluded per arm, four jobs, 720 files at 60 Hz, same frozen 0.2 input, all ordered SVG bytes matching. An early implementation measured 1,614.25 → 80.78 ms median wall time. A fresh repeat on the release with additional checks measured 2,642.95 → 153.67 ms. Release middle halves were 2,579.04–2,688.49 and 140.26–164.51 ms. Child CPU medians were 6,559.42 and 173.77 ms. These timings exclude image conversion, encoding and browser presentation.

The separate planner review covered 217 partitions and 240,240 integer timestamps. A 14,400-file export at 239 Hz matched an independent angle check. Five four-client races each left one complete sequence. Checksums support byte comparisons, without authenticating the author.

### Repeat

Use [the build instructions](README.md), [offline controls](tests/offline/README.md), [geometry checks](tests/visual/README.md) and [worker notes](docs/Workers.md). The Lattice export contains the working records and auxiliary controls. The [transport references](docs/Transport.md) informed the design. Standards describe semantics and supplied no performance numbers. We did not conduct a formal correction or retraction search.
