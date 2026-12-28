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
- See it first: `./preview.sh white|paper|gray100 <folder> [desktop|lock|controls|login|menus|splash|logout]` renders in a private off-screen session.

## Licence

GPL 3.0 or later. See [LICENSE](LICENSE). The wallpaper is CC0.
