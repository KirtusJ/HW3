# Web Humboldt 0.3

**Slipstream · Harbour Run**  
A pelican, a pair of mirrored shades and twelve seconds on the waterfront.

[![Slipstream cycling along the boardwalk, with a flock of three terns and distant sailboats](Slipstream.svg)](Slipstream.svg)

[Player](index.html) · [Source reader](source.html) · [Choreography](src/Ride.wh) · [Controls](docs/Transport.md) · [Two reviews](REVIEW.md)

## Open in Chrome

Download the repository and open **index.html** from the extracted directory. Keep the adjacent files for **View source**. GitHub's file preview displays the code. The player runs locally without installation, a server, a network connection or JavaScript.

Click the picture or the yellow button to pause. Click anywhere on the timeline or hold and drag it in either direction. The animation follows the thumb and resumes its previous playback state on release. Use the magnifier for a 2.1× close-up, then press it again to see the bike. The camera stays where you set it.

Watch the gold hinge as the glasses come up. Two feathers close over it, while the palm stays behind. Railings, lamps and deck seams pass through the lenses. Three terns flap at different rates. The little race offshore is on its own clock.

## Make a portable copy

The build uses [Humboldt 0.6](https://github.com/KirtusJ/Humboldt), Bash, GNU Make and GNU coreutils on Linux. The frame exporter also uses GNU xargs. Make the launcher executable if your archive format dropped its permissions.

```sh
./wh offline > Harbour.html
./wh bundle Harbour
```

The first command puts the film and all 30 source listings in **one file**. The second creates a new folder with the player, HTML source reader and local raw files. Both freeze the listed inputs before compiling the drawing and code view. For a rebuild in this repository, use the following commands.

```sh
./wh build index.html
./wh source > source.html
d=$(./wh studio)
./wh svg "$d/full.wh" "$d/stage.svg" 8700 > Slipstream.svg
```

## Animate something else

The [lighthouse study](examples/beacon.wh) uses the same player compiler on two boats and a sweep of light. It finds a six-second joint period from three- and six-second tracks. The player embeds the original score behind a **View score** link.

```sh
./wh page examples/beacon.wh examples/beacon.svg > boats.html
./wh sample examples/beacon.wh 750 examples/beacon.svg > crest.svg
WH_JOBS=4 ./wh frames examples/beacon.wh examples/beacon.svg poses 60 360
```

[![A lighthouse and two boats](examples/beacon.svg)](examples/beacon.html)

## How it works

The programs in [src](src) draw SVG and solve the rider's leg positions. Web Humboldt parses motion instructions, binds tracks to scene elements and lowers cubic curves with a 146-byte WebAssembly module executed at build time. The transport compiler turns Chrome's range position into a common playback offset. Chrome interpolates and paints the generated CSS and SVG. No movie, canvas, JavaScript loader or browser-side Wasm engine participates in playback.

The [score contract](docs/Score.md) covers binding, precision and trusted scene inputs. [Worker notes](docs/Workers.md) describe concurrency, benchmarks and publication limits. Target current desktop Chrome first. Browser checks used a managed preview. The offline checks use extracted files and cover the contents of the package. They do not demonstrate file-URL permissions on every computer.

## Test

```sh
./wh check
bash tests/workers
bash tests/pack
python3 -B tests/offline/challenge.py . Harbour.html
python3 tests/publication.py
bash tests/visual/verify.sh .
```

Host tests use Python 3.10+ and the geometry test needs svgpathtools. The optional `WH_NATIVE=1 ./wh check` also runs raw Wasm modules with a compatible Node executable. This is a conformance test only. The release was exercised with Node 24.24.

Kirtus Justus created Adversarial Claim Review and commissioned this project. Codex and the contributing agents developed and tested this edition.
