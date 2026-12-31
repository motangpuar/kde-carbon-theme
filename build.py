#!/usr/bin/python3
"""Build the Infidel Carbon theme for Plasma 6 into ./out (an XDG data tree)."""
import json, pathlib, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "out"
ID, VERSION = "infidel-carbon", "1.0.0"

# IBM Carbon v11 colour tokens
W, BLACK = "#ffffff", "#161616"
G = {10: "#f4f4f4", 20: "#e0e0e0", 30: "#c6c6c6", 40: "#a8a8a8", 50: "#8d8d8d",
     60: "#6f6f6f", 70: "#525252", 80: "#393939", 90: "#262626", 100: BLACK}
BLUE = {20: "#d0e2ff", 30: "#a6c8ff", 40: "#78a9ff", 60: "#0f62fe", 70: "#0043ce", 80: "#002d9c"}


def rgb(c):
    return ",".join(str(int(c[i:i + 2], 16)) for i in (1, 3, 5))


def write(path, text):
    p = OUT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)


# Paper: warm grey whites, for a page that never reaches pure white
PAPER, CASE, CASE2, HAIR, EDGE = "#fafaf9", "#ebebe9", "#e3e3e0", "#dcdcd9", "#c9c9c5"


# ---------------------------------------------------------------- colour schemes
LIGHT_FG = dict(Normal=BLACK, Inactive=G[70], Active=BLUE[70], Link=BLUE[70], Visited="#6929c4",
                Negative="#a2191f", Neutral="#684e00", Positive="#0e6027")
DARK_FG = dict(Normal=G[10], Inactive="#b8b8b8", Active=BLUE[40], Link=BLUE[40], Visited="#be95ff",
               Negative="#ff9ba0", Neutral="#f1c21b", Positive="#42be65")
SEL_FG = dict(Normal=W, Inactive="#edf5ff", Active=W, Link="#edf5ff", Visited="#f6f2ff",
              Negative="#fff1f1", Neutral="#fcf4d6", Positive="#defbe6")

SCHEMES = {
    "InfidelCarbonWhite": ("Infidel Carbon White", LIGHT_FG, {
        "Window": (G[10], "#e8e8e8"), "View": (W, G[10]), "Button": (G[20], G[30]),
        "Header": (W, G[10]), "Header][Inactive": (G[10], "#e8e8e8")},
        dict(activeBackground=W, activeForeground=BLACK, inactiveBackground=G[20], inactiveForeground=G[70])),
    "InfidelCarbonPaper": ("Infidel Carbon Paper", LIGHT_FG, {
        "Window": (CASE, CASE2), "View": (PAPER, "#f3f3f1"), "Button": (HAIR, EDGE),
        "Header": (CASE, CASE2), "Header][Inactive": (CASE2, HAIR), "Complementary": (PAPER, CASE), "Tooltip": (HAIR, CASE)},
        dict(activeBackground=CASE, activeForeground=BLACK, inactiveBackground=HAIR, inactiveForeground=G[70])),
    "InfidelCarbonGray100": ("Infidel Carbon Gray 100", DARK_FG, {
        "Window": (G[90], G[80]), "View": (BLACK, G[90]), "Button": (G[80], "#333333"),
        "Header": (G[90], G[80]), "Header][Inactive": (BLACK, G[90])},
        dict(activeBackground=G[80], activeForeground=W, inactiveBackground=G[90], inactiveForeground=G[30])),
}
# The shell: panel, popups, lock and login screen.
SHELL_LIGHT = ("Infidel Carbon Light Shell", LIGHT_FG, {
    "Window": (W, G[10]), "View": (G[10], "#e8e8e8"), "Button": (G[20], G[30]),
    "Header": (W, G[10]), "Header][Inactive": (W, G[10])}, SCHEMES["InfidelCarbonWhite"][3])
SHELL_PAPER = ("Infidel Carbon Paper Shell", LIGHT_FG, {
    "Window": (PAPER, "#f3f3f1"), "View": (CASE, CASE2), "Button": (HAIR, EDGE),
    "Header": (PAPER, CASE), "Header][Inactive": (PAPER, CASE),
    "Complementary": (PAPER, CASE), "Tooltip": (HAIR, CASE)}, SCHEMES["InfidelCarbonPaper"][3])
SHELL = ("Infidel Carbon Shell", DARK_FG, {
    "Window": (BLACK, G[90]), "View": (G[90], G[80]), "Button": (G[80], "#333333"),
    "Header": (BLACK, G[90]), "Header][Inactive": (BLACK, G[90])}, SCHEMES["InfidelCarbonGray100"][3])


def scheme(name, title, fg, sets, wm):
    out = ["[ColorEffects:Disabled]", "Color=" + rgb(G[60]), "ColorAmount=0", "ColorEffect=0",
           "ContrastAmount=0.65", "ContrastEffect=1", "IntensityAmount=0.1", "IntensityEffect=2", "",
           "[ColorEffects:Inactive]", "ChangeSelectionColor=false", "Color=" + rgb(G[60]), "ColorAmount=0",
           "ColorEffect=0", "ContrastAmount=0", "ContrastEffect=0", "Enable=false", "IntensityAmount=0",
           "IntensityEffect=0", ""]
    sets = dict(sets)
    light = fg is LIGHT_FG
    sets.setdefault("Complementary", (W, G[10]) if light else (BLACK, G[90]))
    sets.setdefault("Tooltip", (G[20], G[10]) if light else (G[80], "#333333"))
    sets["Selection"] = (BLUE[60], BLUE[70])
    for s, (bg, alt) in sorted(sets.items()):
        f = SEL_FG if s == "Selection" else fg
        out += [f"[Colors:{s}]", "BackgroundAlternate=" + rgb(alt), "BackgroundNormal=" + rgb(bg),
                "DecorationFocus=" + rgb(BLUE[60]), "DecorationHover=" + rgb(BLUE[60])]
        out += [f"Foreground{k}={rgb(v)}" for k, v in sorted(f.items())] + [""]
    out += ["[General]", f"ColorScheme={name}", f"Name={title}", "shadeSortColumn=true", "",
            "[KDE]", "contrast=0", "", "[WM]"]
    wm = dict(wm, activeBlend=wm["activeBackground"], inactiveBlend=wm["inactiveBackground"])
    out += [f"{k}={rgb(v)}" for k, v in sorted(wm.items())]
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- SVG helpers
CSS = {"Text": G[10], "Background": BLACK, "ViewBackground": G[90], "ButtonBackground": G[80],
       "ButtonText": G[10], "Highlight": BLUE[60], "HighlightedText": W, "PositiveText": "#42be65",
       "NeutralText": "#f1c21b", "NegativeText": "#ff9ba0"}
STYLE = '<style type="text/css" id="current-color-scheme">' + "".join(
    f".ColorScheme-{k}{{color:{v};}}" for k, v in CSS.items()) + "</style>"


def col(c, op=1):
    """A theme class name, a #hex colour, or None for transparent."""
    if c is None:
        return 'fill="#000000" fill-opacity="0"'
    if c.startswith("#") or c.startswith("url"):
        return f'fill="{c}" fill-opacity="{op}"'
    return f'class="ColorScheme-{c}" fill="currentColor" fill-opacity="{op}"'


def rect(x, y, w, h, c=None, op=1, i=None):
    return f'<rect{f" id=\"{i}\"" if i else ""} x="{x}" y="{y}" width="{w}" height="{h}" {col(c, op)}/>'


class Svg:
    """Collects elements top to bottom, so nothing overlaps."""

    def __init__(self):
        self.body, self.defs, self.y = [], [], 8

    def add(self, name, w, h, draw):
        """draw(x, y) returns markup; a clear rect fixes the element's size."""
        self.body.append(f'<g id="{name}">{rect(8, self.y, w, h)}{draw(8, self.y)}</g>')
        self.y += h + 8

    def hint(self, name, w=4, h=4):
        self.body.append(rect(8, self.y, w, h, "#ff00ff", 1, name))
        self.y += h + 8

    def frame(self, prefix="", fill=None, op=1, lines=None, b=4, margins=None, mid=24):
        """Nine-slice frame. lines: {side: (width, colour, opacity)} drawn on the outer edge."""
        lines = lines or {}
        p = prefix + "-" if prefix else ""
        x0, y0 = 8, self.y
        cols = {"left": (x0, b), "": (x0 + b, mid), "right": (x0 + b + mid, b)}
        rows = {"top": (y0, b), "": (y0 + b, mid), "bottom": (y0 + b + mid, b)}
        for rn, (y, h) in rows.items():
            for cn, (x, w) in cols.items():
                name = (rn + cn) or "center"
                # Lines own their pixels, so translucent parts never stack.
                l = lines.get("left") if cn == "left" else None
                r = lines.get("right") if cn == "right" else None
                t = lines.get("top") if rn == "top" else None
                bt = lines.get("bottom") if rn == "bottom" else None
                iy, ih, ix, iw = y, h, x, w
                parts = [rect(x, y, w, h)]
                if t:
                    parts.append(rect(x, y, w, t[0], *t[1:])); iy += t[0]; ih -= t[0]
                if bt:
                    parts.append(rect(x, y + h - bt[0], w, bt[0], *bt[1:])); ih -= bt[0]
                if l:
                    parts.append(rect(x, iy, l[0], ih, *l[1:])); ix += l[0]; iw -= l[0]
                if r:
                    parts.append(rect(x + w - r[0], iy, r[0], ih, *r[1:])); iw -= r[0]
                if fill and iw > 0 and ih > 0:
                    parts.append(rect(ix, iy, iw, ih, fill, op))
                self.body.append(f'<g id="{p}{name}">{"".join(parts)}</g>')
        self.y += 2 * b + mid + 8
        for side, m in (margins or {}).items():
            self.hint(f"{p}hint-{side}-margin", m, m)

    def shadow(self, prefix="shadow", size=12, op=0.3, dy=2, hints=True):
        """Carbon's 0 2px 6px shadow, as nine slices."""
        n = f"s{self.y}"
        stops = "".join(f'<stop offset="{o}" stop-color="#000" stop-opacity="{round(op * (1 - o) ** 2, 4)}"/>'
                        for o in (0, .15, .3, .45, .6, .8, 1))
        y0, m = self.y, 24
        for k, (x1, y1, x2, y2) in {"top": (0, 1, 0, 0), "bottom": (0, 0, 0, 1),
                                    "left": (1, 0, 0, 0), "right": (0, 0, 1, 0)}.items():
            self.defs.append(f'<linearGradient id="{n}{k}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{stops}</linearGradient>')
        for k, (cx, cy) in {"topleft": (1, 1), "topright": (0, 1), "bottomleft": (1, 0), "bottomright": (0, 0)}.items():
            self.defs.append(f'<radialGradient id="{n}{k}" cx="{cx}" cy="{cy}" r="1" fx="{cx}" fy="{cy}">{stops}</radialGradient>')
        for name, x, y, w, h in [
                ("topleft", 8, y0, size, size), ("top", 8 + size, y0, m, size), ("topright", 8 + size + m, y0, size, size),
                ("left", 8, y0 + size, size, m), ("right", 8 + size + m, y0 + size, size, m),
                ("bottomleft", 8, y0 + size + m, size, size), ("bottom", 8 + size, y0 + size + m, m, size),
                ("bottomright", 8 + size + m, y0 + size + m, size, size)]:
            self.body.append(rect(x, y, w, h, f"url(#{n}{name})", 1, f"{prefix}-{name}"))
        self.body.append(rect(8 + size, y0 + size, m, m, None, 1, f"{prefix}-center"))
        self.y += 2 * size + m + 8
        if hints:
            for side, v in {"top": size - dy, "bottom": size + 0, "left": size, "right": size}.items():
                self.hint(f"{prefix}-hint-{side}-margin", v, v)

    def save(self, path, style=True):
        h = self.y + 8
        write(path, f'<svg xmlns="http://www.w3.org/2000/svg" width="240" height="{h}" viewBox="0 0 240 {h}">'
                    f'<defs>{STYLE if style else ""}{"".join(self.defs)}</defs>{"".join(self.body)}</svg>\n')


# ---------------------------------------------------------------- Plasma theme
SUBTLE, STRONG = ("Text", 0.16), ("Text", 0.45)


def box(w, c, op=1):
    return {s: (w, c, op) for s in ("top", "bottom", "left", "right")}


def m(v, h=None):
    h = v if h is None else h
    return {"top": v, "bottom": v, "left": h, "right": h}


def plasma(ID, name, about, shell):
    T = f"plasma/desktoptheme/{ID}"
    light = shell[1] is LIGHT_FG
    write(f"{T}/metadata.json", json.dumps({"KPlugin": {
        "Id": ID, "Name": name, "Version": VERSION, "License": "GPL-3.0-or-later",
        "Description": f"Plasma shell after IBM Carbon: {about}, square, one blue. Not an IBM product.",
        "Authors": [{"Name": "Yosafat Marselino"}]}, "X-Plasma-API": "5.0"}, indent=4) + "\n")
    write(f"{T}/plasmarc", "[AdaptiveTransparency]\nenabled=false\n\n[ContrastEffect]\nenabled=false\n\n[BlurBehindEffect]\nenabled=false\n")
    write(f"{T}/colors", scheme(ID, *shell))

    def save(s, name, *variants):
        for v in ("",) + variants:
            s.save(f"{T}/{v}{name}.svg")

    s = Svg(); s.frame("", "Background", 1, box(1, *SUBTLE), b=4, margins=m(8)); s.shadow(size=10)
    save(s, "dialogs/background", "solid/", "opaque/", "translucent/")
    s = Svg(); s.frame("", "ButtonBackground", 1, b=4, margins=m(8)); s.shadow(size=8, op=0.24)
    save(s, "widgets/tooltip", "solid/", "opaque/", "translucent/")
    s = Svg(); s.frame("", "ViewBackground" if shell is SHELL_PAPER else "Background", 1, box(1, *SUBTLE), b=4, margins=m(4)); s.shadow(size=8)
    for side, v in m(4).items():
        s.hint(f"thick-hint-{side}-margin", v, v)
    save(s, "widgets/panel-background", "solid/", "opaque/", "translucent/")
    s = Svg(); s.frame("", "Background", 1, box(1, *SUBTLE), b=4, margins=m(12)); save(s, "widgets/background", "solid/", "translucent/", "opaque/")
    s = Svg(); s.frame("", "Background", 0.8, b=4, margins=m(12)); save(s, "widgets/translucentbackground")

    s = Svg()
    s.frame("normal", "ButtonBackground", 1, b=5, margins=m(7, 8))
    s.frame("hover", "ButtonText", 0.12, b=5, margins=m(7, 8))
    s.frame("pressed", *(("ButtonText", 0.32) if light else ("Highlight", 1)), b=5, margins=m(7, 8))
    s.frame("focus", None, 1, box(2, "Highlight"), b=5, margins=m(7, 8))
    s.frame("shadow", None, b=5, margins=m(0) and {k: 1 for k in m(1)})
    s.frame("toolbutton-hover", "Text", 0.12, b=5, margins=m(5))
    s.frame("toolbutton-pressed", "Text", 0.24, {"bottom": (2, "Highlight", 1)}, b=5, margins=m(5))
    s.frame("toolbutton-focus", None, 1, box(2, "Highlight"), b=5, margins=m(5))
    save(s, "widgets/button")

    s = Svg()
    s.frame("base", "ViewBackground", 1, {"bottom": (1, *STRONG)}, b=5, margins=m(7, 12))
    s.frame("hover", "Text", 0.06, {"bottom": (1, *STRONG)}, b=5, margins=m(7, 12))
    s.frame("focus", None, 1, box(2, "Highlight"), b=5, margins=m(2))
    s.frame("focusframe", None, 1, box(2, "Highlight"), b=5, margins=m(2))
    s.hint("hint-focus-over-base")
    save(s, "widgets/lineedit")

    bar = {"left": (3, "Highlight", 1)}
    s = Svg()
    s.frame("normal", None); s.frame("hover", "Text", 0.12)
    s.frame("selected", "Text", 0.16, bar); s.frame("selected+hover", "Text", 0.22, bar)
    save(s, "widgets/viewitem")
    s = Svg()
    s.frame("normal", None, margins=m(6, 8)); s.frame("hover", "Text", 0.12)
    s.frame("pressed", "Text", 0.2, bar, margins=m(6, 8)); s.frame("section", "Text", 0.08, margins=m(6, 8))
    s.add("separator", 24, 1, lambda x, y: rect(x, y, 24, 1, *SUBTLE))
    save(s, "widgets/listitem")

    # The active task carries a 3px blue edge, like the current page in a Carbon header.
    s = Svg()
    for loc in ("", "south-", "north-", "east-", "west-"):
        edge = "left" if loc in ("east-", "west-") else "bottom"
        s.frame(loc + "normal", None, margins=m(8))  # leaves 24 px for the app icon in a 40 px panel
        s.frame(loc + "minimized", None)
        s.frame(loc + "hover", "Text", 0.12)
        s.frame(loc + "focus", "Text", 0.18, {edge: (3, "Highlight", 1)})
        s.frame(loc + "attention", "Text", 0.1, {edge: (3, "NeutralText", 1)})
        s.frame(loc + "progress", "PositiveText", 0.35)
    for d, pts in {"bottom": (0, 0, 8, 0, 4, 4), "top": (0, 4, 8, 4, 4, 0),
                   "left": (4, 0, 4, 8, 0, 4), "right": (0, 0, 0, 8, 4, 4)}.items():
        w, h = (8, 4) if d in ("top", "bottom") else (4, 8)
        s.add(f"group-expander-{d}", w, h, lambda x, y, p=pts: f'<path {col("Text")} d="M{x+p[0]} {y+p[1]}L{x+p[2]} {y+p[3]}L{x+p[4]} {y+p[5]}Z"/>')
    save(s, "widgets/tasks")

    s = Svg()
    for loc, edge in {"north": "bottom", "south": "top", "west": "right", "east": "left"}.items():
        s.frame(f"{loc}-active-tab", "Text", 0.08, {edge: (2, "Highlight", 1)}, margins=m(8, 12))
    save(s, "widgets/tabbar")

    s = Svg()
    s.frame("header", "Background", 1, {"bottom": (1, *SUBTLE)}); s.frame("footer", "Background", 1, {"top": (1, *SUBTLE)})
    for side, v in m(8).items():
        s.hint(f"hint-{side}-margin", v, v)
    save(s, "widgets/plasmoidheading")

    s = Svg()
    s.frame("plain", None, 1, box(1, *SUBTLE), margins=m(4)); s.frame("raised", "ViewBackground", 1, margins=m(4))
    s.frame("sunken", "ViewBackground", 1, box(1, *SUBTLE), margins=m(4)); save(s, "widgets/frame")
    s = Svg(); s.frame("", "Background", 1, {"bottom": (1, *SUBTLE)}, margins=m(4)); save(s, "widgets/toolbar")
    s = Svg()
    s.frame("normal", None, margins=m(4)); s.frame("hover", "Text", 0.12, margins=m(4)); s.frame("pressed", "Text", 0.2, margins=m(4))
    save(s, "widgets/menubaritem")
    s = Svg()
    s.frame("normal", "Text", 0.14); s.frame("hover", "Text", 0.26); s.frame("active", "Highlight", 0.4 if light else 1, {"bottom": (3, "Highlight", 1)})
    save(s, "widgets/pager")
    s = Svg()
    s.add("horizontal-line", 24, 1, lambda x, y: rect(x, y, 24, 1, *SUBTLE))
    s.add("vertical-line", 1, 24, lambda x, y: rect(x, y, 1, 24, *SUBTLE)); save(s, "widgets/line")

    def circle(cx, cy, r, c, op=1):
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" {col(c, op)}/>'

    def ring(cx, cy, r, c, sw=1, op=1):
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" class="ColorScheme-{c}" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-opacity="{op}"/>'

    # Toggle, square: a hairline frame with a small black knob, solid blue with a white knob when on.
    # Plasma starts the "on" bar 1 px further right, so the left hairline sits 1 px in and the knobs differ by 1 px.
    s = Svg()
    s.hint("hint-bar-size", 34, 16)
    for part, w, h, lines in (
            ("topleft", 4, 4, ((1, 0, 3, 1), (1, 1, 1, 3))), ("top", 22, 4, ((0, 0, 22, 1),)), ("topright", 4, 4, ((0, 0, 4, 1), (3, 1, 1, 3))),
            ("left", 4, 8, ((1, 0, 1, 8),)), ("center", 22, 8, ()), ("right", 4, 8, ((3, 0, 1, 8),)),
            ("bottomleft", 4, 4, ((1, 3, 3, 1), (1, 0, 1, 3))), ("bottom", 22, 4, ((0, 3, 22, 1),)), ("bottomright", 4, 4, ((0, 3, 4, 1), (3, 0, 1, 3)))):
        s.add(f"inactive-{part}", w, h, lambda x, y: "".join(rect(x + a, y + b, c, d, "Text") for a, b, c, d in lines))
        s.add(f"active-{part}", w, h, lambda x, y: rect(x, y, w, h, "Highlight"))
    s.add("handle", 16, 16, lambda x, y: rect(x + 5, y + 4, 8, 8, "Text"))
    s.add("handle-active", 16, 16, lambda x, y: rect(x + 4, y + 4, 8, 8, "#ffffff"))
    # Plasma has one hover knob for on and off, so it must show on both.
    for n in ("handle-hover", "handle-pressed"):
        s.add(n, 16, 16, lambda x, y: rect(x + 4.5, y + 4, 8, 8, "Text") + rect(x + 5.5, y + 5, 6, 6, "#ffffff"))
    s.add("handle-focus", 20, 20, lambda x, y: f'<rect x="{x+3.5}" y="{y+3.5}" width="13" height="13" class="ColorScheme-Highlight" fill="none" stroke="currentColor" stroke-width="1"/>')
    s.add("handle-shadow", 16, 16, lambda x, y: "")
    s.hint("hint-stretch-borders"); save(s, "widgets/switch")

    # Checkbox: Plasma draws a small button and puts this over it when ticked. A black box with a light tick.
    s = Svg()
    s.add("checkbox", 16, 16, lambda x, y: rect(x, y, 16, 16, "Text") + f'<path d="M{x+3.5} {y+8.2}l3 3 6-6.2" class="ColorScheme-ViewBackground" fill="none" stroke="currentColor" stroke-width="1.6"/>')
    s.add("radiobutton", 16, 16, lambda x, y: circle(x + 8, y + 8, 4, "Text")); save(s, "widgets/checkmarks")

    s = Svg()
    s.hint("hint-handle-size", 16, 16)
    s.frame("groove", "Text", 0.3, b=1, mid=8); s.frame("groove-highlight", "Highlight", 1, b=1, mid=8)
    for o in ("horizontal", "vertical"):
        s.add(f"{o}-slider-handle", 16, 16, lambda x, y: circle(x + 8, y + 8, 7, "Text"))
        s.add(f"{o}-slider-hover", 20, 20, lambda x, y: circle(x + 10, y + 10, 9, "Text"))
        s.add(f"{o}-slider-focus", 22, 22, lambda x, y: ring(x + 11, y + 11, 10, "Highlight", 2))
        s.add(f"{o}-slider-shadow", 16, 16, lambda x, y: "")
    save(s, "widgets/slider")

    s = Svg()
    s.hint("hint-size", 16, 16)
    s.add("normal", 16, 16, lambda x, y: ring(x + 8, y + 8, 7, "Text", 1))
    s.add("checked", 16, 16, lambda x, y: ring(x + 8, y + 8, 7, "Text", 1))
    s.add("hover", 16, 16, lambda x, y: circle(x + 8, y + 8, 7, "Text", 0.12))
    s.add("focus", 20, 20, lambda x, y: ring(x + 10, y + 10, 9, "Highlight", 2))
    s.add("symbol", 8, 8, lambda x, y: circle(x + 4, y + 4, 4, "Text"))
    s.add("shadow", 16, 16, lambda x, y: ""); save(s, "widgets/radiobutton")

    s = Svg()
    s.hint("hint-scrollbar-size", 6, 6)
    for o in ("vertical", "horizontal"):
        s.frame(f"background-{o}", None, b=1, mid=4)
    s.frame("slider", "Text", 0.4, b=1, mid=4); s.frame("mouseover-slider", "Text", 0.7, b=1, mid=4)
    save(s, "widgets/scrollbar")
    for o in ("horizontal", "vertical"):
        s = Svg(); s.hint("hint-bar-size", 4, 4)
        s.frame("bar-inactive", "Text", 0.24, b=1, mid=4); s.frame("bar-active", "Highlight", 1, b=1, mid=4)
        save(s, f"widgets/bar_meter_{o}")


# ---------------------------------------------------------------- window decoration
# 16px glyphs, 1px strokes on whole pixels where possible
GLYPH = {
    "close": '<path d="M3.5 3.5l9 9M12.5 3.5l-9 9"/>',
    "minimize": '<path d="M3 8.5h10"/>',
    "maximize": '<path d="M3.5 3.5h9v9h-9z"/>',
    "restore": '<path d="M3.5 5.5h7v7h-7z"/><path d="M5.5 5.5v-2h7v7h-2"/>',
    "keepabove": '<path d="M3 3.5h10M8 13.5v-7M4.5 9.5L8 6l3.5 3.5"/>',
    "keepbelow": '<path d="M3 12.5h10M8 2.5v7M4.5 6.5L8 10l3.5-3.5"/>',
    "alldesktops": '<path d="M2.5 2.5h4v4h-4zM9.5 2.5h4v4h-4zM2.5 9.5h4v4h-4zM9.5 9.5h4v4h-4z"/>',
    "shade": '<path d="M3 3.5h10M4.5 10.5L8 7l3.5 3.5"/>',
    "help": '<path d="M5.5 6c0-3.3 5-3.3 5-.2 0 2-2.5 2-2.5 4.2M8 12v1.5"/>',
    "appmenu": '<path d="M2 4.5h12M2 8.5h12M2 12.5h12"/>',
}
TITLE, BW, PAD = 32, 40, 12


def aurorae(name, title, a_bg, a_fg, a_line, i_bg, i_fg, i_line, hover):
    A = f"aurorae/themes/{name}"
    s = Svg()

    def deco(prefix, bg, line, op):
        """Shadow and 1px outline sit in the border slices; the bar colour fills the rest."""
        b, mid, y0, n = PAD + 1, 32, s.y, prefix.replace("-", "")
        stops = "".join(f'<stop offset="{o}" stop-color="#000" stop-opacity="{round(op * (1 - o) ** 2, 4)}"/>'
                        for o in (0, .15, .3, .45, .6, .8, 1))
        for k, c in {"t": (0, 1, 0, 0), "b": (0, 0, 0, 1), "l": (1, 0, 0, 0), "r": (0, 0, 1, 0)}.items():
            s.defs.append('<linearGradient id="%s%s" x1="%s" y1="%s" x2="%s" y2="%s">%s</linearGradient>' % (n, k, *c, stops))
        for k, c in {"tl": (1, 1), "tr": (0, 1), "bl": (1, 0), "br": (0, 0)}.items():
            s.defs.append(f'<radialGradient id="{n}{k}" cx="{c[0]}" cy="{c[1]}" r="1">{stops}</radialGradient>')
        X = [8, 8 + b, 8 + b + mid]; Y = [y0, y0 + b, y0 + b + mid]; u = lambda k: f"url(#{n}{k})"
        g = lambda i, *p: s.body.append(f'<g id="{prefix}-{i}">{"".join(p)}</g>')
        g("topleft", rect(X[0], Y[0], PAD, PAD, u("tl")), rect(X[0] + PAD, Y[0], 1, PAD, u("t")), rect(X[0], Y[0] + PAD, PAD, 1, u("l")), rect(X[0] + PAD, Y[0] + PAD, 1, 1, line))
        g("top", rect(X[1], Y[0], mid, PAD, u("t")), rect(X[1], Y[0] + PAD, mid, 1, line))
        g("topright", rect(X[2] + 1, Y[0], PAD, PAD, u("tr")), rect(X[2], Y[0], 1, PAD, u("t")), rect(X[2] + 1, Y[0] + PAD, PAD, 1, u("r")), rect(X[2], Y[0] + PAD, 1, 1, line))
        g("left", rect(X[0], Y[1], PAD, mid, u("l")), rect(X[0] + PAD, Y[1], 1, mid, line))
        g("center", rect(X[1], Y[1], mid, mid, bg))
        g("right", rect(X[2] + 1, Y[1], PAD, mid, u("r")), rect(X[2], Y[1], 1, mid, line))
        g("bottomleft", rect(X[0], Y[2] + 1, PAD, PAD, u("bl")), rect(X[0] + PAD, Y[2] + 1, 1, PAD, u("b")), rect(X[0], Y[2], PAD, 1, u("l")), rect(X[0] + PAD, Y[2], 1, 1, line))
        g("bottom", rect(X[1], Y[2] + 1, mid, PAD, u("b")), rect(X[1], Y[2], mid, 1, line))
        g("bottomright", rect(X[2] + 1, Y[2] + 1, PAD, PAD, u("br")), rect(X[2], Y[2] + 1, 1, PAD, u("b")), rect(X[2] + 1, Y[2], PAD, 1, u("r")), rect(X[2], Y[2], 1, 1, line))
        s.y += 2 * b + mid + 8

    deco("decoration", a_bg, a_line, 0.3)
    deco("decoration-inactive", i_bg, i_line, 0.14)
    # Taller than any title bar, so the tile never repeats.
    for p, c in (("decoration-maximized", a_bg), ("decoration-maximized-inactive", i_bg)):
        s.body.append(rect(8, s.y, 96, 96, c, 1, f"{p}-center")); s.y += 104
    s.save(f"{A}/decoration.svg", style=False)

    for g, path in GLYPH.items():
        s = Svg()
        states = {"active": (None, 1, a_fg), "hover": (hover[0], 1, a_fg), "pressed": (BLUE[60], 1, W),
                  "inactive": (None, 1, i_fg), "hover-inactive": (hover[1], 1, BLACK if hover[1] == G[30] else W),
                  "pressed-inactive": (BLUE[60], 1, W), "deactivated": (None, 1, G[60])}
        if g == "close":
            states |= {"hover": ("#da1e28", 1, W), "hover-inactive": ("#da1e28", 1, W), "pressed": ("#a2191f", 1, W), "pressed-inactive": ("#a2191f", 1, W)}
        for st, (bg, op, fg) in states.items():
            s.add(f"{st}-center", BW, TITLE, lambda x, y: (rect(x, y, BW, TITLE, bg, op) if bg else "") +
                  f'<g transform="translate({x + (BW - 16) // 2} {y + (TITLE - 16) // 2})" fill="none" stroke="{fg}" stroke-width="1.2">{path}</g>')
        s.save(f"{A}/{g}.svg", style=False)

    write(f"{A}/{name}rc", f"""[General]
ActiveTextColor={rgb(a_fg)},255
InactiveTextColor={rgb(i_fg)},255
TitleAlignment=Left
TitleVerticalAlignment=Center
Animation=70
Shadow=true
UseTextShadow=false

[Layout]
BorderLeft=1
BorderRight=1
BorderBottom=1
TitleEdgeTop=0
TitleEdgeBottom=0
TitleEdgeLeft=8
TitleEdgeRight=0
TitleEdgeTopMaximized=0
TitleEdgeBottomMaximized=0
TitleEdgeLeftMaximized=8
TitleEdgeRightMaximized=0
TitleBorderLeft=8
TitleBorderRight=12
TitleHeight={TITLE}
ButtonWidth={BW}
ButtonHeight={TITLE}
ButtonWidthMenu=20
ButtonSpacing=0
ButtonMarginTop=0
ButtonMarginTopMaximized=0
ExplicitButtonSpacer=8
PaddingTop={PAD}
PaddingBottom={PAD}
PaddingLeft={PAD}
PaddingRight={PAD}
""")
    write(f"{A}/metadata.json", json.dumps({"KPackageStructure": "KWin/Aurorae", "KPlugin": {
        "Id": name, "Name": title, "Version": VERSION, "License": "GPL-3.0-or-later",
        "Description": "Square window frame after IBM Carbon. Not an IBM product.",
        "Authors": [{"Name": "Yosafat Marselino"}], "ServiceTypes": ["KWin/Aurorae"], "EnabledByDefault": True}}, indent=4) + "\n")
    write(f"{A}/metadata.desktop", f"[Desktop Entry]\nName={title}\nX-KDE-PluginInfo-Name={name}\nX-KDE-PluginInfo-Version={VERSION}\nX-KDE-PluginInfo-License=GPL-3.0-or-later\n")


# ---------------------------------------------------------------- wallpaper, on Carbon's 2x grid
def wallpaper():
    U = 120  # 16 x 9 tiles on 1920 x 1080

    def draw(bg, line, tiles):
        o = [f'<rect width="1920" height="1080" fill="{bg}"/>']
        o += [f'<rect x="{i * U}" width="1" height="1080" fill="{line}"/>' for i in range(1, 16)]
        o += [f'<rect y="{i * U}" width="1920" height="1" fill="{line}"/>' for i in range(1, 9)]
        for c, r, w, h, f in tiles:
            o.append(f'<rect x="{c * U}" y="{r * U}" width="{w * U}" height="{h * U}" fill="{f}"/>')
        return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="3840" height="2160">' + "".join(o) + "</svg>"

    # Stairs at the two outer corners; the middle stays empty for the clock and password field.
    dark = [(15, 3, 1, 6, BLUE[60]), (14, 5, 1, 4, BLUE[70]), (13, 6, 1, 3, BLUE[80]), (12, 7, 1, 2, "#001d6c"), (11, 8, 1, 1, G[90]),
            (0, 0, 1, 2, G[90]), (1, 0, 1, 1, "#1f1f1f")]
    light = [(15, 3, 1, 6, BLUE[60]), (14, 5, 1, 4, "#4589ff"), (13, 6, 1, 3, BLUE[40]), (12, 7, 1, 2, BLUE[30]), (11, 8, 1, 1, BLUE[20]),
             (0, 0, 1, 2, G[20]), (1, 0, 1, 1, "#ebebeb")]
    paper = light[:5] + [(0, 0, 1, 2, HAIR), (1, 0, 1, 1, CASE)]
    A, P = "wallpapers/InfidelCarbon", "wallpapers/InfidelCarbonPaper"
    for B, d, a in ((A, "images", draw(G[10], "#e8e8e8", light)), (A, "images_dark", draw(BLACK, "#1f1f1f", dark)), (P, "images", draw(PAPER, "#eeeeec", paper))):
        write(f"{B}/contents/{d}/src.svg", a)
        src = OUT / B / "contents" / d / "src.svg"
        subprocess.run(["magick", "-background", "none", str(src), "-resize", "3840x2160!", "-strip", "-define", "png:compression-level=9", str(src.with_name("3840x2160.png"))], check=True)
        src.unlink()
    for B, name in ((A, "Infidel Carbon"), (P, "Infidel Carbon Paper")):
        shutil.copy(OUT / B / "contents/images/3840x2160.png", OUT / B / "contents/screenshot.png")
        write(f"{B}/metadata.json", json.dumps({"KPackageStructure": "Wallpaper/Images", "KPlugin": {
        "Id": B.split("/")[1], "Name": name, "License": "CC0-1.0", "Authors": [{"Name": "Yosafat Marselino"}]}}, indent=4) + "\n")


# ---------------------------------------------------------------- global themes and splash
SPLASH = """import QtQuick
import org.kde.kirigami as Kirigami

// Gray 100 page: a greeting, and a line that keeps moving until the desktop is ready.
// It does not follow "stage": KSplash raises that early, then waits for seconds.
Rectangle {
    id: root
    property int stage
    readonly property int unit: Math.round(Math.min(width, height) / 9)
    readonly property bool motion: Kirigami.Units.longDuration > 1
    readonly property int hour: new Date().getHours()
    color: "#161616"

    Text {
        id: greeting
        anchors.horizontalCenter: parent.horizontalCenter
        y: Math.round(root.height / 2 - height - root.unit * 0.2)
        text: root.hour < 5 ? "Good night" : root.hour < 12 ? "Good morning" : root.hour < 18 ? "Good afternoon" : "Good evening"
        color: "#f4f4f4"
        font.family: "IBM Plex Sans"
        font.pixelSize: Math.round(root.unit * 0.5)
        transform: Translate { id: rise }
    }

    Rectangle {
        id: track
        anchors.horizontalCenter: parent.horizontalCenter
        y: Math.round(root.height / 2 + root.unit * 0.2)
        width: greeting.width * open
        height: 2
        property real open: 1
        color: "#393939"
        clip: true

        // The two ends move on their own curves, so the line stretches and closes as it crosses.
        Rectangle {
            id: line
            property real head: root.motion ? 0 : 1
            property real tail: 0
            x: track.width * tail
            width: track.width * (head - tail)
            height: parent.height
            color: "#0f62fe"
            SequentialAnimation {
                running: root.motion
                loops: Animation.Infinite
                ParallelAnimation {
                    NumberAnimation { target: line; property: "head"; from: 0; to: 1; duration: 1100; easing.type: Easing.InOutCubic }
                    SequentialAnimation {
                        PropertyAction { target: line; property: "tail"; value: 0 }
                        PauseAnimation { duration: 400 }
                        NumberAnimation { target: line; property: "tail"; from: 0; to: 1; duration: 1100; easing.type: Easing.InOutCubic }
                    }
                }
                PauseAnimation { duration: 100 }
            }
        }
    }

    // Entrance: the line opens from its centre while the greeting rises into place.
    ParallelAnimation {
        running: root.motion
        NumberAnimation { target: track; property: "open"; from: 0; to: 1; duration: 700; easing.type: Easing.OutQuint }
        NumberAnimation { target: greeting; property: "opacity"; from: 0; to: 1; duration: 600; easing.type: Easing.OutCubic }
        NumberAnimation { target: rise; property: "y"; from: root.unit * 0.25; to: 0; duration: 700; easing.type: Easing.OutQuint }
    }
}
"""


def globaltheme(pkg, title, scheme_id, shell_id, deco, icons, page=None):
    L = f"plasma/look-and-feel/{pkg}"
    write(f"{L}/metadata.json", json.dumps({"KPackageStructure": "Plasma/LookAndFeel", "KPlugin": {
        "Id": pkg, "Name": title, "Version": VERSION, "License": "GPL-3.0-or-later",
        "Description": "After IBM Carbon. Not an IBM product.", "Authors": [{"Name": "Yosafat Marselino"}]},
        "Keywords": "Desktop;Workspace;Appearance;Look and Feel;", "X-Plasma-APIVersion": "2"}, indent=4) + "\n")
    write(f"{L}/contents/defaults", f"""[kdeglobals][KDE]
widgetStyle=Breeze

[kdeglobals][General]
ColorScheme={scheme_id}

[kdeglobals][Icons]
Theme={icons}

[plasmarc][Theme]
name={shell_id}

[kcminputrc][Mouse]
cursorTheme=breeze_cursors

[kwinrc][org.kde.kdecoration2]
library=org.kde.kwin.aurorae.v2
theme=__aurorae__svg__{deco}

[ksplashrc][KSplash]
Theme={pkg}
""")
    sp = SPLASH
    if page:
        sp = sp.replace("Gray 100 page", "White page").replace("#161616", "@").replace("#f4f4f4", BLACK).replace("@", page).replace("#393939", G[20])
    write(f"{L}/contents/splash/Splash.qml", sp)



def splashes():
    """Splash-only packages from splash/*.qml, on the Paper page. Choose one in System Settings, Splash Screen."""
    src = pathlib.Path(__file__).resolve().parent / "splash"
    names = ["Dots", "Clock", "Horizon", "Ink", "Daily"]
    line = (OUT / "plasma/look-and-feel/infidel-carbon-paper/contents/splash/Splash.qml").read_text()
    for n in names:
        L = f"plasma/look-and-feel/infidel-splash-{n.lower()}"
        write(f"{L}/metadata.json", json.dumps({"KPackageStructure": "Plasma/LookAndFeel", "KPlugin": {
            "Id": f"infidel-splash-{n.lower()}", "Name": f"Infidel Splash {n}", "Version": VERSION, "License": "GPL-3.0-or-later",
            "Authors": [{"Name": "Yosafat Marselino"}]}, "X-Plasma-APIVersion": "2"}, indent=4) + "\n")
        write(f"{L}/contents/splash/Splash.qml", (src / f"{n}.qml").read_text())
        if n == "Daily":
            write(f"{L}/contents/splash/Line.qml", line)
            for m in names[:-1]:
                write(f"{L}/contents/splash/{m}.qml", (src / f"{m}.qml").read_text())


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    for name, args in SCHEMES.items():
        write(f"color-schemes/{name}.colors", scheme(name, *args))
    plasma(ID, "Infidel Carbon Gray 100", "Gray 100", SHELL)
    plasma(ID + "-light", "Infidel Carbon White", "White", SHELL_LIGHT)
    plasma(ID + "-paper", "Infidel Carbon Paper", "Paper", SHELL_PAPER)
    aurorae("infidel-carbon-paper", "Infidel Carbon Paper", CASE, BLACK, G[50], HAIR, G[70], G[40], (HAIR, EDGE))
    aurorae("infidel-carbon-white", "Infidel Carbon White", W, BLACK, G[50], G[20], G[70], G[40], (G[20], G[30]))
    aurorae("infidel-carbon-dark", "Infidel Carbon Gray 100", G[80], W, G[60], G[90], G[30], G[80], (G[70], G[80]))
    wallpaper()
    globaltheme("infidel-carbon-white", "Infidel Carbon White", "InfidelCarbonWhite", ID + "-light", "infidel-carbon-white", "InfidelCarbon", W)
    globaltheme("infidel-carbon-paper", "Infidel Carbon Paper", "InfidelCarbonPaper", ID + "-paper", "infidel-carbon-paper", "InfidelCarbon", PAPER)
    globaltheme("infidel-carbon-gray100", "Infidel Carbon Gray 100", "InfidelCarbonGray100", ID, "infidel-carbon-dark", "InfidelCarbonDark")
    splashes()


# ---------------------------------------------------------------- checks
def check():
    import re, xml.dom.minidom as D
    bad = 0

    def lum(c):
        v = [x / 255 for x in map(int, c.split(","))]
        v = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in v]
        return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]

    low = 99
    for f in [*OUT.glob("color-schemes/*.colors"), *OUT.glob("plasma/desktoptheme/*/colors")]:
        for sec, body in re.findall(r"^\[(Colors:.*)\]\n((?:.+\n)+)", f.read_text(), re.M):
            kv = dict(l.split("=") for l in body.split())
            for b in ("BackgroundNormal", "BackgroundAlternate"):
                for k, v in kv.items():
                    if k.startswith("Foreground"):
                        x, y = sorted((lum(v), lum(kv[b])))
                        r = (y + .05) / (x + .05); low = min(low, r)
                        if r < 4.5:
                            bad += 1; print(f"contrast {r:.2f} {f.name} {sec} {k} on {b}")
    for f in OUT.rglob("*.svg"):
        ids = [e.getAttribute("id") for e in D.parse(str(f)).getElementsByTagName("*") if e.hasAttribute("id")]
        if len(ids) != len(set(ids)):
            bad += 1; print("duplicate id", f)
    for f in OUT.rglob("*.json"):
        json.loads(f.read_text())
    print(f"lowest text contrast {low:.2f}, problems {bad}, files {sum(1 for x in OUT.rglob('*') if x.is_file())}")
    return bad


if __name__ == "__main__":
    main()
    sys.exit(1 if check() else 0)
