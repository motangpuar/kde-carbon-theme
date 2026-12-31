# Session ledger

## Current Status
- Works on Plasma 6.8.4 with Plasma Login Manager. Paper version in daily use since 2026-12-28.

## Known Blockers
- Plasma 6.8.4 ignores a logout screen in a global theme; it reads the shell package only, with a fixed black background. `logout/logout-greeter` patches a copy at each start, through a user D-Bus service. Never put a partial `org.kde.plasma.desktop` shell in `~/.local/share/plasma/shells`: the desktop would load it too.
- Lock and login screen layouts belong to Plasma; only colours, font, controls and wallpaper change.
- `plasma-login-wallpaper` draws the login wallpaper, not the greeter.
- Maximized title bar tiles are 96 px tall so they never repeat.

## Next Steps
- See the real login screen and splash after a reboot.
- Optional: a square app style to replace Breeze.

## Chronological History
- 2026-12-31: switch redrawn in `build.py`, `union/carbon.css`, `gtk/gtk3.css`, `gtk/gtk4.css`: hairline frame and 8 px knob, blue when on. Plasma uses one hover knob for on and off, and starts the "on" bar 1 px further right.
- 2026-12-31: Plasma switch and checkbox square (`widgets/switch`, `widgets/checkmarks`), live. Union style added (`union.py`, `union/carbon.css`), switched on for host and `archfox` through `kdeglobals`. Learned: Union reads variables while loading a rule, so later overrides of `--corner-radius` do nothing; apps take the text of a selected row from the colour scheme, so rows must be blue; hidden sessions cannot open menus (no real click), check those live.
- 2026-12-31: GTK switches are square at user request; the Plasma ones are still round.
- 2026-12-31, 16:15: GTK side reworked after the user found it far from the Plasma theme. `gtk/gtk3.css`, `gtk/gtk4.css`, `gtk/names.css` copy the sizes in `build.py`; compare with `./preview.sh paper <dir> controls`. GTK 4 no longer uses Breeze. The preview prints the title bar height (32 plus the line). GTK 3 measures a title bar with title and subtitle outside any window, so `.title` is tiny there. Clipped first letters in the preview come from its cairo renderer, not the theme.
- 2026-12-31: GTK side added (`gtk.py`, `gtk/`). Learned: GTK 3 on Wayland reads theme names from GSettings, not `settings.ini`; portals delay test windows by seconds, so the preview runs without a session bus; Homebrew's `gsettings` writes to its own keyfile, use `/usr/bin/gsettings`.
- 2026-12-28: logout screen follows the theme. Preview: `./preview.sh paper <folder> logout`.
- 2026-12-28: five splash-only packages from `splash/*.qml` (Dots, Clock, Horizon, Ink, Daily). Preview: `SPLASH=infidel-splash-dots ./preview.sh paper <folder> splash`.
- 2026-12-28: splash redrawn: greeting by time of day and a line that moves until the desktop is ready. The old bar followed KSplash stages and stood still for most of the 14 s. Preview with `preview.sh paper <folder> splash`.
- 2026-12-28: Paper variant added: pages `#fafaf9`, bars `#ebebe9`, after the Braun theme in Obsidian vault 104.
- 2026-12-28: first version; icons moved to `kde-carbon-icons`.
