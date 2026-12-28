# Motion scores · 0.3

A score is plain text. Each instruction starts with an operation and the SVG id of its target. Whitespace separates fields. A # at the start of a token introduces a line comment. Use one track per element and nest groups to combine independent movements.

## Instructions

| Source | Effect |
|---|---|
| `turn id ms ox oy angle` | Rotate a layer, including a full revolution |
| `slide id ms ox oy dx dy` | Linear displacement in drawing units |
| `dash id ms ox oy delta` | Offset a dashed stroke. The pivot fields are unused |
| `track id ms ox oy` | Piecewise-linear poses with whole-unit translation |
| `fine id ms ox oy` | As above, with translation in hundredths of a unit |
| `smooth id ms ox oy` | Fit and sample shape-preserving cubics |
| `smoothfine id ms ox oy` | Curve fitting with hundredth-unit translation |
| `key t x y angle sx sy alpha` | One pose for the preceding keyed instruction |
| `follow id earlier-id` | Share the original timeline and pivot. Forward references fail |
| `depth id ms ox oy octaves` | Scale projected forms by powers of two around a vanishing point |

The period is 50–600000 milliseconds. Pivots use whole SVG viewBox units with x right and y down. Angles are signed tenths of a degree. A positive 900 means one clockwise quarter turn. Scales run from 0 to 8000 and opacity from 0 to 1000. A value of 1000 means the original scale or full opacity. Key times are thousandths of the period, strictly increasing from 0 to 1000. For instance, t=250 on a 12000 ms timeline is three seconds.

Target names begin with a lowercase ASCII letter and contain lowercase letters, digits and hyphens. Limit names to 48 characters and each score to 256 named layers including followers. Inputs are decimal integers. Translation is bounded by ±1000000 drawing units. Sample times run from 0 to 86400000 ms and wrap independently by track.

## Holding an object

```text
smooth wrist 2000 120 80
 key 0    0 0 0    1000 1000 1000
 key 500  0 0 -330 1000 1000 1000
 key 1000 0 0 0    1000 1000 1000
follow fingers wrist
```

Draw the wrist first, the object second and the fingers last. The follower references one earlier motion, so the front and rear layers share a pivot. Place them under parents with matching transforms. A follower uses its principal's local space, with no automatic conversion between different parent spaces. In the film, the carrier and the wrist agree during the lift. The carrier holds position as the wrist leaves.

## Perspective and clocks

```text
depth deck-run 750 0 0 1
depth lamp-run 1500 0 0 2
```

The boardwalk is drawn around a local origin at the vanishing point. Successive plank groups double in size. Successive lamps quadruple. Eight samples per octave approximate exponential expansion. The first layer doubles in 750 ms and the second quadruples in twice that time. Each endpoint maps onto repeated artwork. Include enough copies beyond the mask to hide the reset. Integer rounding makes this an approximation. One to three octaves are supported.

## Outputs

```sh
./wh page examples/beacon.wh examples/beacon.svg > lab.html
./wh svg examples/beacon.wh examples/beacon.svg 750 > animated.svg
./wh compile examples/beacon.wh --single > motion.css
./wh flat examples/beacon.wh > linear.wh
./wh sample linear.wh 750 examples/beacon.svg > pose.svg
./wh frames examples/beacon.wh examples/beacon.svg new-folder 24 72
```

The default CSS target includes a second set of names for restart. A checked input with id reset before a sibling main selects those alternate names. The inherited CSS property `--play` accepts paused or running. Use `--single` for an embedding that does not need the reset toggle. The standalone SVG uses one timeline set. Its optional last number sets the cover time for reduced motion.

Flat output exposes expanded linear keys. Recompiling it preserves the sampled poses. It can express a turn as an angle channel and thus need not reproduce the original CSS spelling. Fixed SVG poses truncate each interpolated delta to integer channel precision. Browser subpixel output can differ from a fixed pose.

The frame exporter accepts 1–240 fps and 1–14400 frames. Give it a new directory. It freezes the scene and expanded score, compiles once to Humboldt bytecode and schedules private workers. The first pose is 00000.svg at zero. Each time is independently rounded to the nearest millisecond. Only a complete series is renamed into place. Frame export needs GNU xargs and GNU mv in addition to the normal build tools.

## Scene contract

Use trusted inline SVG beginning with an svg root, explicit closing root tag and quoted attributes. The scanner handles quoted decoys, spaces around equals, comments and double or single quotes. It rejects ambiguous targets and conflicting animation attributes. The page builder reserves pause, reset, wide, credits, seek, zoom, desk, clock, source, transport, loupe, run, film and browse. Encoded IDs are rejected. The root must be a complete SVG, with no unrelated second root. The SVG-only and pose modes do not need those HTML controls.

Supply bare target groups without existing transforms, opacity, inline styles or other ownership of the animated properties. Keep authored transforms on parent or child groups. Use local references only for portable exports. No sanitization, isolation of hostile documents, arbitrary XML or complete CSS cascade analysis is provided.

## Build internals

The compiler expands the user score and emits CSS or a fixed pose. A minmod slope limiter damps reversals and plateaus. Closed scalar endpoints use wrapped neighbors. The build opens a small WebAssembly binary generated by Humboldt. Its cubic function takes five signed 64-bit inputs, with normalized time u in thousandths, endpoint values a and b, and segment tangents m and n. With v = 1000 − u the value is the following expression divided by 10⁹, truncated toward zero.

```text
a v² (1000 + 2u) + b u² (1000 + 2v) + m u v² − n u² v
```

The emitted function factors the expression differently from the reference checks. The interpreter accepts exactly this compiled module, uses a small integer stack and evaluates only the cubic body. It does not offer a general Wasm runtime. A native engine can execute the module's start check and the separate 3003-case conformance module. The build needs no Wasm runtime installation. The direct compile, sample and flat commands construct the same module in memory.

The output approximates each curve by adaptive linear segments. This preserves exact authored keys, without promising continuous velocity at every generated knot. Constant channels move into the base selector. The emitter removes collinear property values by integer cross multiplication. It preserves separately timed properties in the same keyframe block.

Humboldt owns authoring, timing arithmetic and the emitted animation program. Browser-native CSS handles playback and HTML controls. There is no animation loop, physics code or WebAssembly bootstrap script in the page.
