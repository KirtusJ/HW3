# Chassis and choreography evidence

From the project root run `bash tests/visual/verify.sh .` with the checkout and Humboldt 0.6 on PATH. Uses Bash, GNU make, sha256sum, Python 3.9+ and svgpathtools. These are external QA tools. No test runs inside the movie. The validator compares each CSS channel at its expanded knots using integer cross-products, checks the shared grip motion, then evaluates representative fixed poses. The full earlier score is ../reference/ride01.wh.

The geometry script measures the two generated SVG calipers, two cable ends and the chain path. It tracks one design point on each toe at one-millisecond intervals including nominal stroke widths. This is not a full collision test. Depth compares two independently interpolated scale sequences after correcting for octave resets. Grip means the wing attachment, hinge the corresponding point of the glasses, and bill the drawn highlight endpoint at (1613,304).

Smoothness numbers are absolute cyclic second differences of positions at 720 sample instants, one per 1/60 second. Coordinates use the 1920 × 1080 design frame including the camera movement. Angular numbers use degrees. These compare authored motion, not rendering latency or perceived smoothness.

The chassis author also tested the compiler and animation authored by other agents. This is an internal cross-review under the same commission, not independent external certification.
