# KDE Carbon Theme

A KDE Plasma 6 theme after the IBM Carbon design system, in white, paper (warm grey white) and dark. It covers the desktop, KDE apps, GTK apps, and the splash, lock, login and logout screens. IBM did not make or endorse it.

![Paper desktop with Dolphin and System Settings](docs/paper.png)

| White | Dark |
|---|---|
| ![White desktop](docs/light.png) | ![Dark desktop](docs/dark.png) |

The icons are a separate project, [kde-carbon-icons](https://github.com/motangpuar/kde-carbon-icons). The pictures use its style `InfidelCarbonColourPale`.

## Design

- Corners are square. Only radio buttons, slider handles and the busy ring are round. Carbon's own toggle is round; this one is square on purpose.
- Greys separate areas. Blue marks the open tab, focus, the selected row in KDE apps, and a toggle that is on.
- Toggle: a hairline frame with a small knob when off, solid blue with a white knob when on.
- Ticked checkbox: black with a light tick, the reverse in dark.
- Text fields have a line below and no box. The field in use gets a 2 px blue frame.
- Text is IBM Plex Sans at 14 px. Controls are 32 px high.

![Plasma controls in paper and dark](docs/controls.png)

## Parts

| Part | Names |
|---|---|
| Global themes, with splash | `infidel-carbon-white`, `infidel-carbon-paper`, `infidel-carbon-gray100` |
| More splashes, on Paper | `infidel-splash-dots`, `-clock`, `-horizon`, `-ink`, `-daily` |
| Plasma themes | `infidel-carbon-light`, `infidel-carbon-paper`, `infidel-carbon` |
| Colours | `InfidelCarbonWhite`, `InfidelCarbonPaper`, `InfidelCarbonGray100` |
| Window frames | `infidel-carbon-white`, `infidel-carbon-paper`, `infidel-carbon-dark` |
| KDE app style, for Union | `infidel-carbon` |
| GTK theme | `Infidel-Carbon`, and a user style for GTK 4 |
| Wallpaper | `InfidelCarbon`, light and dark; `InfidelCarbonPaper` |
| Logout screen | Plasma's own, with the theme's background (`logout/`) |

## Install

```bash
./install.sh          # needs Python 3 and ImageMagick
plasma-apply-lookandfeel -a infidel-carbon-paper   # or -white, -gray100
./install.sh remove
```

- Font: IBM Plex Sans at 10.5 pt (14 px). Install it and choose it in System Settings.
- Window borders: choose "Tiny" for the 1 px frame. "Normal" draws about 4 px.
- KDE apps keep Breeze and its round corners until you switch them, see below.
- GTK 3 apps: choose `Infidel-Carbon` in System Settings. GTK 4 apps follow after a restart of the app.

## KDE apps

Breeze draws KDE apps with round corners and has no setting for it. `union.py` builds `infidel-carbon`, a style for Union, KDE's newer style engine (Plasma 6.8, marked "In Development"). `install.sh` installs it but does not switch it on. Try it on one app:

```bash
QT_STYLE_OVERRIDE=Union QT_QUICK_CONTROLS_STYLE=org.kde.union UNION_STYLE_NAME=infidel-carbon dolphin
```

Use it for every app, or go back to Breeze:

```bash
kwriteconfig6 --file kdeglobals --group KDE --key unionStyle infidel-carbon
kwriteconfig6 --file kdeglobals --group KDE --key widgetStyle Union    # Breeze to go back
```

- Run `./install.sh` again after a Plasma update: the style starts from a copy of the installed Breeze style.
- A Distrobox container needs the same two settings and a link to `~/.local/share/union`.
- KDE apps from Flatpak keep Breeze.

## GTK apps

![GTK 3, GTK 4 and libadwaita windows, light and dark](docs/gtk.png)

`gtk.py` builds a theme for GTK 3 and a user style for every GTK 4 app, because libadwaita apps take no theme. Both have the sizes of the Plasma theme and read the colours that Plasma writes to `~/.config/gtk-*/colors.css`, so they follow the active colour scheme.

## Login screen

For Plasma Login Manager. It backs up the old settings first. The folder must hold `IBMPlexSans/`.

```bash
pkexec bash $PWD/login-install.sh install ~/.local/share/fonts light   # or paper, dark
pkexec bash $PWD/login-install.sh undo
```

## Work on it

- Edit `build.py`, not `out/`. Each build checks text contrast (4.5:1 or more) and the files.
- KDE apps: `union/carbon.css`. GTK apps: `gtk/gtk3.css`, `gtk/gtk4.css`.
- See it first: `./preview.sh white|paper|gray100 <folder> [desktop|lock|controls|login|menus|splash|logout|union|readme]` renders in a private off-screen session. `gtk/preview.sh <out.png>` does the same for GTK.
- After a change to the look, draw the pictures again: `ICON=InfidelCarbonColourPale ./preview.sh paper <folder> readme`.

## Licence

GPL 3.0 or later. See [LICENSE](LICENSE). The wallpaper is CC0. The Union style starts from Breeze (BSD-2-Clause), the GTK 3 theme from Breeze GTK (BSD-3-Clause and CC0-1.0, texts in `gtk/breeze`).
