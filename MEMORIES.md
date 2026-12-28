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
- 2026-12-28: logout screen follows the theme. Preview: `./preview.sh paper <folder> logout`.
- 2026-12-28: five splash-only packages from `splash/*.qml` (Dots, Clock, Horizon, Ink, Daily). Preview: `SPLASH=infidel-splash-dots ./preview.sh paper <folder> splash`.
- 2026-12-28: splash redrawn: greeting by time of day and a line that moves until the desktop is ready. The old bar followed KSplash stages and stood still for most of the 14 s. Preview with `preview.sh paper <folder> splash`.
- 2026-12-28: Paper variant added: pages `#fafaf9`, bars `#ebebe9`, after the Braun theme in Obsidian vault 104.
- 2026-12-28: first version; icons moved to `kde-carbon-icons`.
