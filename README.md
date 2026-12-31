# KDE Carbon Theme

A KDE Plasma 6 theme after the IBM Carbon design system, in white, paper (warm grey white) and dark. IBM did not make or endorse it.

| White | Paper | Dark |
|---|---|---|
| ![White desktop](docs/light.png) | ![Paper desktop](docs/paper.png) | ![Dark desktop](docs/dark.png) |

| Part | Names |
|---|---|
| Global themes, with splash | `infidel-carbon-white`, `infidel-carbon-paper`, `infidel-carbon-gray100` |
| More splashes, on Paper | `infidel-splash-dots`, `-clock`, `-horizon`, `-ink`, `-daily` |
| Plasma themes | `infidel-carbon-light`, `infidel-carbon-paper`, `infidel-carbon` |
| Colours | `InfidelCarbonWhite`, `InfidelCarbonPaper`, `InfidelCarbonGray100` |
| Window frames | `infidel-carbon-white`, `infidel-carbon-paper`, `infidel-carbon-dark` |
| Wallpaper | `InfidelCarbon`, light and dark; `InfidelCarbonPaper` |
| Logout screen | Plasma's own, with the theme's background (`logout/`) |
| Icons | separate: [kde-carbon-icons](../kde-carbon-icons) |

## Install

```bash
./install.sh          # needs Python 3 and ImageMagick
plasma-apply-lookandfeel -a infidel-carbon-white
./install.sh remove
```

- Font: IBM Plex Sans at 10.5 pt (14 px). Install it and choose it in System Settings.
- Window borders: choose "Tiny" for the 1 px frame. "Normal" draws about 4 px.
- App buttons and menus keep the Breeze style, with slightly round corners.

## Login screen

For Plasma Login Manager. It backs up the old settings first. The folder must hold `IBMPlexSans/`.

```bash
pkexec bash $PWD/login-install.sh install ~/.local/share/fonts light   # or paper, dark
pkexec bash $PWD/login-install.sh undo
```

## Work on it

- Edit `build.py`, not `out/`. Each build checks text contrast (4.5:1 or more) and the files.
- See it first: `./preview.sh white|paper|gray100 <folder> [desktop|lock|controls|login|menus|splash|logout|union]` renders in a private off-screen session.

## Licence

GPL 3.0 or later. See [LICENSE](LICENSE). The wallpaper is CC0.

## KDE apps

Breeze draws KDE apps with round corners and has no setting for it. `union.py` builds `infidel-carbon`, a style for Union, KDE's newer style engine (Plasma 6.8, marked "In Development"). It copies the installed Breeze style (BSD-2-Clause) and adds `union/carbon.css`. Run it again after a Plasma update. Try it on one app:

    QT_STYLE_OVERRIDE=Union QT_QUICK_CONTROLS_STYLE=org.kde.union UNION_STYLE_NAME=infidel-carbon dolphin

To use it for every app, set `widgetStyle=Union` and `unionStyle=infidel-carbon` in group `[KDE]` of `~/.config/kdeglobals`. A Distrobox container needs the same two lines and a link to `~/.local/share/union`. KDE apps from Flatpak keep Breeze.

## GTK

`gtk.py` builds `Infidel-Carbon`, a theme for GTK 3, and `infidel-carbon.css`, a user style for every GTK 4 app (libadwaita apps take no theme). Sizes are those of the Plasma theme: controls and title bar 32 px, window buttons 40 px, text 14 px. Both read the colours that Plasma writes to `~/.config/gtk-*/colors.css`, so they follow the active colour scheme. Picture: `docs/gtk.png`. Preview: `gtk/preview.sh <out.png>`.

The GTK 3 theme starts from Breeze GTK (BSD-3-Clause and CC0-1.0, texts in `gtk/breeze`).
