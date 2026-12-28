# How a seek reaches the drawing

The player has two different quantities. The native range stores the last **cue**. The animated marker shows the **current play time**. The range cannot write its own value every frame in this design. Arrow keys edit the saved cue. A click or drag sets a new absolute position.

1. The [range thumb](../src/Player.hn) has an inline view timeline. The parent reads it with reversed endpoints. The picture, moving marker and digits share the result.
2. A direct CSS variable taken from this animation produced a computed delay of zero in Chrome. [transport.txt](../src/transport.txt) quantizes the phase to an integer and emits style queries that select ordinary numeric constants for each place. For the pelican, thirteen second values, ten tenths and ten hundredths cover 1,201 selectable positions.
3. At 4.01 seconds the selected constants sum to 4,010. The compiler supplies a negative 4,010 ms delay to the timelines. Individual periods still govern each wheel, wingbeat, wave and lamp. The final endpoint holds 11,999 ms because exactly 12,000 is the start of the next loop.
4. Entering an edit swaps each channel to its paired animation name. This clears accumulated elapsed time and holds the selected pose. Releasing the pointer restores the ordinary names with the chosen offset. Pause state survives. A native form reset clears the cue independently of the other controls.
5. Keyboard focus remembers the prior cue using a delayed registered property. Focus by itself leaves playback alone. An edit selects the alternate timelines. Arrow keys change the cue by 0.01 s, Page Up and Page Down take larger steps, Home and End select the bounds. Tab leaves the control. Returning to the original cue while editing also releases the edit state. The hold is bounded to one day of continuous keyboard focus.
6. The single-file source reader uses local fragment links. The linked edition opens an adjacent HTML file, since raw .wh files can download rather than display. The viewer escapes the original UTF-8 text and the checks compare the decoded files byte by byte.

For arbitrary scores, `wh page` takes the least common multiple of 10 ms and every target period from the controlled CSS stream. It divides by the greatest common divisor before multiplying and tests the bound first. A common loop exceeding 600,000 ms retains pause and restart only. A track of 51 ms gives a 510 ms navigation window. This makes all steps exact on the 10 ms grid without retiming any authored channel.

At narrow widths the pelican timeline gets its own row. An enlarged logical input is scaled back to the drawn width to reduce layout rounding. Physical pointer resolution still depends on track width. A 295-pixel rail cannot expose all 1,201 positions by whole-pixel clicks. The keyboard supplies finer steps. Reduced-motion users start paused.

## References

- [WHATWG range inputs](https://html.spec.whatwg.org/multipage/input.html#range-state-(type=range))
- [Chrome view timelines](https://developer.chrome.com/docs/css-ui/scroll-driven-animations)
- [Temani Afif's CSS range example](https://css-tip.com/css-variables-range-slider/) informed the use of the WebKit thumb as the timeline subject.
- [CSS animations and delays](https://www.w3.org/TR/css-animations-1/)
- [Rendering costs and animation](https://web.dev/articles/animations-guide)

The project targets Chrome's implementation. A different engine, an old WebView or an embedded preview that strips styles may behave differently.
