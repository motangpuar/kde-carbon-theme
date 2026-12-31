#!/usr/bin/env python3
"""Build the Infidel Carbon style for KDE's Union engine: union.py <folder>.

Copies the installed Breeze style (BSD-2-Clause), sets its corner size to 0 and adds union/carbon.css.
Union reads variables while it loads each rule, so the corner size has to change in the copy itself.
"""
import pathlib
import shutil
import sys

SRC, BREEZE = pathlib.Path(__file__).parent / "union", pathlib.Path("/usr/share/union/styles/breeze")
CHANGE = {
    "--corner-radius: 5px;": "--corner-radius: 0px;",
}

out = pathlib.Path(sys.argv[1]) / "infidel-carbon"
shutil.rmtree(out, ignore_errors=True)
shutil.copytree(BREEZE, out, copy_function=shutil.copyfile)
css = out / "contents/css"
text = (css / "variables.css").read_text()
for old, new in CHANGE.items():
    if text.count(old) != 1:
        sys.exit(f"Breeze changed, not found once: {old}")
    text = text.replace(old, new)
(css / "variables.css").write_text(text)
shutil.copyfile(SRC / "carbon.css", css / "carbon.css")
with open(css / "style.css", "a") as f:
    f.write('@import "carbon.css";\n')
shutil.copyfile(SRC / "metadata.json", out / "metadata.json")
