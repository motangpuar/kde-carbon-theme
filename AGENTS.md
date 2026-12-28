# kde-carbon-theme

## Overview
KDE Plasma 6 theme after the IBM Carbon design system.

## Toolchain
Python 3 standard library, ImageMagick, Bash.

## Commands
- Build and check: `python3 build.py`
- Preview: `./preview.sh white|paper|gray100 <folder> [desktop|lock|controls|login|menus|splash|logout]`
- Install: `./install.sh`

## Rules
- Edit `build.py`; `out/` is generated and not in git.
- Preview before installing. Keep the private `XDG_RUNTIME_DIR` in `preview.sh`: without it a test disturbs the running desktop.
- Never use `ydotool` in tests; it types into the live session.
- Read `MEMORIES.md` first and update it last.
