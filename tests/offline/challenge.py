"""Challenge the static checker with inert in-memory changes. No pages run."""

import sys
from pathlib import Path

from check import Page, inventory


def mutate(data, old, new):
    if old not in data:
        raise RuntimeError("stale fixture " + old)
    return data.replace(old, new, 1)


def run(root, portable):
    public = (root / "index.html").read_text(encoding="utf-8")
    text = (root / "source.html").read_text(encoding="utf-8")
    single = portable.read_text(encoding="utf-8")
    files = inventory(root)
    failures = []
    count = 0

    def reject(label, fn, expected):
        nonlocal count
        try:
            fn()
        except ValueError as exc:
            if expected not in str(exc):
                failures.append((label, str(exc)))
                return
            count += 1
            print("Rejected", label)
        else:
            failures.append((label, "accepted"))

    def test(tag):
        changed = mutate(public, "</body>", tag + "</body>")
        Page(changed).check_film("source.html")

    for label, tag, message in [
        ("empty script", "<ScRiPt></ScRiPt>", "unexpected element"),
        ("event attribute", "<g onLoad=''>", "active attribute"),
        ("SVG image", "<image href='#film'>", "unexpected element"),
        ("frame", "<iframe></iframe>", "unexpected element"),
        ("unexpected media", "<video></video>", "unexpected element"),
        ("foreignObject", "<foreignObject></foreignObject>", "unexpected element"),
        ("ping on link", "<a href='#film' ping=''>", "active attribute"),
        ("external resource", "<use href='https://example.invalid/drawing.svg'>", "nonlocal resource"),
        ("local dependency", "<a href='unrelated.html'>", "nonlocal resource"),
        ("missing ID", "<a href='#no-such-area'>", "broken references"),
        ("duplicate ID", "<div id='seek'>", "duplicate id"),
        ("namespace", "<use xlink:href='data:,'/>", "nonlocal resource"),
        ("CSS import", "<style>@import 'example.css'</style>", "unexpected CSS"),
        ("CSS resource", "<style>p{fill:url(other.svg#boat)}</style>", "nonlocal resource"),
        ("refresh", "<meta http-equiv='refresh'>", "active attribute"),
        ("submit button", "<button>Reload</button>", "implicit submit"),
        ("form target", "<form action='other.html'>", "form submission"),
    ]:
        reject(label, lambda: test(tag), message)

    for label, old, new, message in [
        ("missing link", "href='source.html'", "data-missing='missing'", "source link missing"),
        ("wrong maximum", "max='12'", "max='10'", "wrong rail"),
        ("data-id", "id='seek'", "data-id='seek'", "bad control"),
        ("inactive control", "id='seek'", "id='seek' disabled", "inactive rail"),
    ]:
        reject(label, lambda: Page(mutate(public, old, new)).check_film("source.html"), message)

    changed = mutate(single, "href='#source'", "href='source.html'")
    reject("standalone source dependency", lambda: Page(changed).check_book(files, True),
           "standalone dependency")
    other = files.copy()
    other["src/Lens.wh"] += b"\n"
    reject("stale source", lambda: Page(text, files).check_book(other, False), "source mismatch")
    path = "data-path='src/Lens.wh'"
    moved = mutate(text, path, "data-path='src/Missing.wh'")
    reject("wrong path", lambda: Page(moved, files).check_book(files, False), "source inventory")
    bad = mutate(text, path + ">", path + "><b>")
    reject("markup in listing", lambda: Page(bad, files), "markup inside source")

    # Escaped markup is source text and must survive decoding.
    valid = Page("<pre data-path='src/ok'>&lt;script&gt;&amp;&lt;/script&gt;</pre>")
    valid.check_book({"src/ok": b"<script>&</script>"}, False)
    if failures:
        raise RuntimeError(failures)
    print(count, "expected rejections, escaped code admitted")


if __name__ == "__main__":
    run(Path(sys.argv[1]), Path(sys.argv[2]))
