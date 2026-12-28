# Web Humboldt

**Write a motion score. Compile it in Humboldt. Open the result anywhere a modern browser runs.**

[![Slipstream — a cycling pelican lifts mirrored shades on a sunset boardwalk](Slipstream.svg)](Slipstream.svg)

### Slipstream · The Boardwalk

Watch the gold hinge. A feather passes in front of the sunglasses while the palm stays behind. As the glasses rotate, the reflected horizon rolls the other way. The boards, rail supports and lamps advance on separate clocks. The rider keeps pedalling through the handoff.

[Animated 4K SVG](Slipstream.svg) · [Standalone HTML player](index.html) · [Hand and lens score](src/Lens.wh) · [Ride score](src/Ride.wh)

Download the HTML and open it locally for pause, restart, cinema view and credits. GitHub's preview may show only a still frame. Use the raw or downloaded SVG for animation. The film needs no network connection.

## What runs where

Web Humboldt 0.2 is an experimental animation compiler. The drawing programs generate SVG layers. A leg solver computes joint positions, the motion compiler links tracks and the WebAssembly kernel evaluates curved intervals. The compiler then emits synchronized CSS timelines and fixed SVG poses from those same curves.

The 146-byte WebAssembly module runs **at build time** in a small, deliberately limited evaluator written in Humboldt. It also runs directly in a standard WebAssembly engine. The browser handles interpolation between generated samples, painting and native HTML controls. No JavaScript is required at any stage. There is no browser-side Wasm loader.

## Run it

Use [Humboldt 0.6](https://github.com/KirtusJ/Humboldt) on PATH, Bash and GNU Make. The reference build runs on Linux x86-64. Set HUMBOLDT to a specific executable if needed.

```sh
./wh build ride.html
./wh check
```

Or start small with a pair of boats following one clock.

```sh
./wh page examples/beacon.wh examples/beacon.svg > boats.html
./wh sample examples/beacon.wh 750 examples/beacon.svg > crest.svg
./wh compile examples/beacon.wh --single > boats.css
```

[![A coastal light and two sailboats at dusk](examples/beacon.svg)](examples/beacon.wh)

```text
smooth boat 3000 300 331
 key 0   0  0  0 1000 1000 1000
 key 250 4 -8 25 1000 1000 1000
 key 500 0  0  0 1000 1000 1000
 key 750 -4 7 -20 1000 1000 1000
 key 1000 0 0  0 1000 1000 1000
follow tender boat
```

The second boat shares the first boat's pose and pivot. One compiled set of keyframes drives both. The same mechanism links the two sides of the pelican's grip around a moving object.

## Inside the build

- [Web.hn](src/Web.hn) parses the score, lowers curves, resolves shared timelines and checks target bindings.
- [wasm.txt](src/wasm.txt) emits an import-free integer kernel and executes its instruction subset. [Conformance.hn](src/Conformance.hn) builds the independent runtime test.
- [depth.txt](src/depth.txt) generates repeated perspective motion. [Pedal.hn](src/Pedal.hn) solves the legs from a shared crank angle.
- [Build.mk](Build.mk) schedules independent artwork, controls, kernel and score work. Each invocation has private intermediates. One same-directory rename publishes the finished page.
- [tests/check](tests/check) exercises malformed scores, scene binding, failed builds, concurrent writers, fixed poses and repeatability.

Use `WH_JOBS=1 ./wh build serial.html` for a serial build. The default worker bound is four. `./wh studio` prints the path of an isolated directory with the complete score, module, scene, first pose, styles and page. The caller owns that directory.

## Scope

Use trusted, self-contained SVG source. The scanner checks the generated dialect and common binding mistakes. It is neither a general XML processor nor an HTML sanitizer. The player uses modern SVG and CSS transforms. The animation is authored ahead of time. Arbitrary input-driven simulation is outside this release.

Humboldt, Emperor, Canary, Lattice and Adversarial Claim Review were created by Kirtus Justus. Web Humboldt and Slipstream were developed with Codex for the pelican hackathon series. The repository name retains the original spelling **HumboltW3**.

## Reference and replay

[Score language and WebAssembly design](docs/Score.md) · [Two constructive reviews](REVIEW.md)

Export a 24 fps fixed-pose sequence from the small example with `./wh frames examples/beacon.wh examples/beacon.svg new-folder 24 72`. To run the independent WebAssembly conformance test on Node 24.24, use `WH_NATIVE=1 ./wh check`. Node executes the generated binaries directly. The extra benchmark scripts are host-side QA and never ship inside the film.
