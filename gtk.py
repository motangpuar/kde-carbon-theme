#!/usr/bin/python3
"""Build the GTK side of the theme: gtk.py <folder>.

<folder>/Infidel-Carbon    theme for GTK 3, from Breeze GTK (BSD-3-Clause) and gtk/gtk3.css
<folder>/infidel-carbon.css  user style for every GTK 4 app; libadwaita apps take no theme
Colours are not in here: both read the names that Plasma writes to ~/.config/gtk-*/colors.css.
"""
import pathlib, re, shutil, sys

SRC = pathlib.Path(__file__).resolve().parent / "gtk"


def breeze():
    css = (SRC / "breeze/gtk-3.css").read_text()
    css = re.sub(r"(border(?:-[a-z]+)*-radius:)([^;}]*)", lambda m: m[1] + re.sub(r"\b(?!0)[\d.]+(mm|px)", "0", m[2]), css)
    # Window buttons: the icon theme's symbols in place of Breeze's round pictures.
    css = re.sub(r"background-image: [^;]*breeze-(close|maximized?|minimize)[^;]*;", "background-image: none;", css)
    out = []
    for block in css.split("}"):
        if "titlebutton" in block:
            for old in ("color: transparent;", "-gtk-icon-source: none;"):
                if f"-{old}" not in block:  # keep background-color and border-color
                    block = block.replace(old, "")
        if "{" in block and ":backdrop" in block:
            # An inactive window keeps its look; only the frame shows the difference.
            head, body = block.rsplit("{", 1)
            keep = [x for x in head.split(",") if ":backdrop" not in x.replace(":not(:backdrop)", "")]
            if not keep:
                continue
            block = ",".join(keep) + "{" + body
        out.append(block)
    return "}".join(out)


def tabs():
    """Blue line on the inner edge of the open tab, for tabs on each side."""
    out = ""
    for side, line in (("top", "0 -2px"), ("bottom", "0 2px"), ("left", "3px 0"), ("right", "-3px 0")):
        t = f"notebook > header.{side} > tabs > tab"
        out += (f"{t}, {t}:first-child, {t}:last-child, {t}:checked + tab {{ min-height: 32px; min-width: 24px; padding: 0 12px; margin: 0; border: none; background: transparent; color: @ink; box-shadow: none; }}\n"
                f"{t} > label {{ margin: 0; }}\n{t}:hover {{ background: @hover; }}\n"
                f"{t}:checked, {t}:checked:first-child, {t}:checked:not(:first-child), {t}:checked:not(:last-child) {{ padding: 0 12px; margin: 0; border: none; background: alpha(@ink, 0.08); box-shadow: inset {line} @blue; }}\n")
    return out


def main(out):
    t = out / "Infidel-Carbon"
    shutil.rmtree(t, ignore_errors=True)
    names = (SRC / "names.css").read_text()
    # GTK 4 has no folder here: it falls back to its built-in theme, and the user style does the rest.
    d = t / "gtk-3.0"
    d.mkdir(parents=True)
    (d / "gtk.css").write_text(breeze() + "\n" + names + (SRC / "gtk3.css").read_text().replace("SIDES\n", tabs()))
    (d / "gtk-dark.css").write_text('@import url("gtk.css");\n')
    shutil.copytree(SRC / "breeze/assets", t / "assets")
    (t / "index.theme").write_text("[Desktop Entry]\nType=X-GNOME-Metatheme\nName=Infidel Carbon\nComment=After the IBM Carbon design system. Not an IBM product.\nEncoding=UTF-8\n\n[X-GNOME-Metatheme]\nGtkTheme=Infidel-Carbon\n")
    shutil.copy(SRC / "gtk4.css", out / "infidel-carbon.css")
    (out / "infidel-carbon-names.css").write_text(names)


main(pathlib.Path(sys.argv[1]))
