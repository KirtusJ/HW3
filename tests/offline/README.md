# Offline release checks

Run these commands from the checkout root with LF line endings, Python 3.10 or later, Bash, GNU sed and Humboldt 0.6. The tests do not need a server or JavaScript engine.

```sh
./wh offline > /tmp/Slipstream-offline.html
python3 -B tests/offline/check.py . /tmp/Slipstream-offline.html
python3 -B tests/offline/challenge.py . /tmp/Slipstream-offline.html
bash tests/offline/clock-test index.html /tmp/Slipstream-offline.html
```

The first check compares the decoded code listings in the public source page and single-file edition with every regular file directly in src, plus wh and Build.mk. It also checks control types, range limits, duplicate IDs, fragment references, raw source links and indicators of active or remote content. The second check asks the checker to reject 25 in-memory changes while accepting escaped code that looks like markup.

ClockProof.hn reads only the first stylesheet of the 12-second film. It extracts the 33 style choices, verifies every centisecond sum from 0 through 1,200, and checks for the final 11,999 ms clamp. The shell test changes the weight, selector, coverage, radix and clamp in temporary copies. A changed serialization may require changing the fixtures.

These checks are specific to the trusted generator’s release format. They do not sanitize arbitrary HTML, execute a browser or establish physical frame delivery. In Chrome, also open the standalone file directly. Pause after a few seconds, click and drag the timeline in both directions, check the first and last positions, and switch cinema mode while paused. A keyboard focus change alone should leave the film at its current time. Open View source, select Lens.wh, then return to the same pose.
