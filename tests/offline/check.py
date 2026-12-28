"""Independent checks of trusted release markup. No page is executed."""

import re
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


# A deliberately narrow vocabulary for the current generator.
TAGS = set("""
    html head body meta title style header main footer h1 h2 h3 form
    input button div label span i section aside a article nav details summary p
    code pre ol ul li b strong small em kbd br hr menu dl dt dd figure figcaption
    table tr td th thead tbody svg g defs desc use circle ellipse line path
    clippath stop lineargradient pattern polygon polyline rect symbol radialgradient
""".split())
BLOCKED = set("""
    src srcset formaction action poster ping http-equiv background
    srcdoc manifest data
""".split())


class Page(HTMLParser):
    def __init__(self, data, raw=()):
        super().__init__(convert_charrefs=True)
        self.raw = raw
        self.ids = Counter()
        self.refs = []
        self.links = []
        self.nodes = {}
        self.source = {}
        self.pre = None
        self.style = False
        self.feed(data)
        self.close()
        require(not self.pre and not self.style, "unterminated block")
        require(max(self.ids.values(), default=1) == 1, "duplicate id")
        missing = set(self.refs) - self.ids.keys()
        require(not missing, f"broken references {missing}")

    def resource(self, ref):
        require(ref.startswith("#") and len(ref) > 1, "nonlocal resource " + ref[:120])
        self.refs.append(ref[1:])

    def check_css(self, text):
        # Escapes and comments are unnecessary in the generated stylesheets.
        unexpected = r"@import|javascript:|data:|https?:|image-set\s*\(|/\*|\\"
        require(not re.search(unexpected, text, re.I), "unexpected CSS syntax")
        for ref in re.findall(r"url\s*\(([^)]*)\)", text, re.I):
            self.resource(ref.strip().strip("\"'"))

    def handle_starttag(self, tag, attrs):
        require(tag in TAGS, "unexpected element " + tag)
        require(not self.pre, "markup inside source")
        a = dict(attrs)
        require(len(a) == len(attrs), "duplicate attribute")
        if tag == "style":
            self.style = True
        if tag == "pre" and "data-path" in a:
            path = a["data-path"]
            require(path and path not in self.source, "duplicate source")
            self.pre = path
            self.source[path] = []
        if tag == "form":
            require("action" not in a, "form submission")
        if tag == "button":
            require(a.get("type") in ("reset", "button"), "implicit submit")
        if tag == "input":
            require(a.get("type") in ("checkbox", "range", "radio"), "unexpected input type")
        for key, value in attrs:
            k = key.split(":")[-1]
            require(not k.startswith("on") and k not in BLOCKED, "active attribute " + k)
            if k == "id":
                require(value, "empty id")
                self.ids[value] += 1
                self.nodes[value] = (tag, a)
            if k == "href":
                require(value, "empty href")
                if tag == "a":
                    self.links.append(value)
                    if value in ("source.html", "index.html") or value in self.raw:
                        continue
                self.resource(value)
            if k in ("for", "aria-labelledby", "aria-describedby", "aria-controls"):
                self.refs.extend(value.split())
            if k in ("style", "fill", "stroke", "clip-path", "filter", "mask"):
                self.check_css(value)

    def handle_endtag(self, tag):
        if tag == "pre":
            self.pre = None
        if tag == "style":
            self.style = False

    def handle_data(self, data):
        if self.pre:
            self.source[self.pre].append(data)
        if self.style:
            self.check_css(data)

    def check_book(self, expected, embedded):
        diff = self.source.keys() ^ expected.keys()
        require(not diff, f"source inventory differs {diff}")
        for name, data in self.source.items():
            require("".join(data).encode() == expected[name], "source mismatch " + name)
        if embedded:
            local = "source" in self.nodes and all(r.startswith("#") for r in self.links)
            require(local, "standalone dependency")

    def check_film(self, target):
        require(target in self.links, "source link missing")
        controls = {"seek": "range", "pause": "checkbox", "wide": "checkbox",
                    "zoom": "checkbox", "reset": "reset"}
        for name, kind in controls.items():
            tag, attrs = self.nodes.get(name, (None, {}))
            expected_tag = "button" if kind == "reset" else "input"
            require(tag == expected_tag and attrs.get("type") == kind, "bad control " + name)
        a = self.nodes["seek"][1]
        bounds = tuple(a.get(k) for k in ("min", "max", "step", "value"))
        require(bounds == ("0", "12", "0.01", "0"), "wrong rail")
        require("disabled" not in a and a.get("aria-label"), "inactive rail")
        require(self.links.count(target) == 1, "ambiguous source link")


def inventory(root):
    paths = [root / "wh", root / "Build.mk", *(root / "src").iterdir()]
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in paths if p.is_file()}


def inspect(root, portable):
    files = inventory(root)
    index = Page((root / "index.html").read_text(encoding="utf-8"))
    source = Page((root / "source.html").read_text(encoding="utf-8"), files)
    single = Page(portable.read_text(encoding="utf-8"))
    index.check_film("source.html")
    source.check_book(files, False)
    links = Counter(x for x in source.links if not x.startswith("#"))
    require(links == Counter(["index.html", *files]), "raw links")
    single.check_film("#source")
    single.check_book(files, True)
    print("Source files", len(files), "total bytes", sum(map(len, files.values())), "matched twice")
    for key, p in zip(("index", "source", "single"), (index, source, single)):
        print(key, len(p.ids), "unique IDs", len(p.refs), "local references", len(p.links), "links")
    print("Both transports present. No scripts, active hooks or outside resources detected.")


if __name__ == "__main__":
    inspect(Path(sys.argv[1]), Path(sys.argv[2]))
