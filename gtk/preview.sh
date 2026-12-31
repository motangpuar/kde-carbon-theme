#!/usr/bin/bash
# Draw GTK 3, GTK 4 and libadwaita windows off-screen: gtk/preview.sh <out.png> [colors.css]. Runs on the host, the windows in archfox.
set -u; MENU=${MENU:-}
O=$(realpath -m "$1"); R=$(dirname "$(dirname "$(realpath "$0")")"); C=$(realpath "${2:-$HOME/.config/gtk-4.0/colors.css}")
T=$(mktemp -d "$HOME/.cache/gtkprev.XXXX"); trap 'rm -r "$T"' EXIT; mkdir -p "$T"/{run,home/.themes,home/.local/share,cfg/gtk-3.0,cfg/gtk-4.0,kcfg}; chmod 700 "$T/run"
python3 "$R/gtk.py" "$T/home/.themes"; ln -s "$HOME/.local/share/icons" "$HOME/.local/share/fonts" "$T/home/.local/share/"
for v in 3 4; do cp "$C" "$T/cfg/gtk-$v.0/colors.css"; echo "@import 'colors.css';" > "$T/cfg/gtk-$v.0/gtk.css"
  printf '[Settings]\ngtk-theme-name=Infidel-Carbon\ngtk-icon-theme-name=InfidelCarbon%s\ngtk-font-name=IBM Plex Sans 11\ngtk-xft-dpi=108134\ngtk-decoration-layout=icon:minimize,maximize,close\n' "${ICONS:-}" > "$T/cfg/gtk-$v.0/settings.ini"; done
mkdir -p "$T/cfg/glib-2.0/settings"; printf "[org/gnome/desktop/interface]\ngtk-theme='Infidel-Carbon'\nicon-theme='InfidelCarbon%s'\nfont-name='IBM Plex Sans 11'\n[org/gnome/desktop/wm/preferences]\nbutton-layout='icon:minimize,maximize,close'\n" "${ICONS:-}" > "$T/cfg/glib-2.0/settings/keyfile"
cp "$T/home/.themes/"*.css "$T/cfg/gtk-4.0/"; echo "@import 'infidel-carbon.css';" >> "$T/cfg/gtk-4.0/gtk.css"
cat > "$T/in.sh" <<I
export HOME=$T/home XDG_CONFIG_HOME=$T/cfg XDG_DATA_HOME=$T/home/.local/share XDG_RUNTIME_DIR=$T/run WAYLAND_DISPLAY=$T/run/gtk GDK_BACKEND=wayland GSK_RENDERER=cairo GSETTINGS_BACKEND=keyfile ADW_DISABLE_PORTAL=1 GTK_USE_PORTAL=0 ADW_DEBUG_COLOR_SCHEME=${SCHEME:-prefer-light}
unset DISPLAY; export DBUS_SESSION_BUS_ADDRESS=unix:path=/nonexistent PYTHONWARNINGS=ignore  # no portals: they delay each window
for k in 3 4 adw; do python3 $R/gtk/gallery.py \$k 11 $MENU 2>&1 | sed "s/^/\$k: /" & sleep .7; done; wait
I
cat > "$T/out.sh" <<I
sleep 10; spectacle -b -n -f -o $O; sleep 1
I
printf '[Windows]\nPlacement=Smart\n' > "$T/kcfg/kwinrc"
(sleep 2; timeout 25 distrobox enter archfox -- bash "$T/in.sh" > "$O.log" 2>&1) &
env -u WAYLAND_DISPLAY -u DISPLAY QT_NO_XDG_DESKTOP_PORTAL=1 XDG_RUNTIME_DIR="$T/run" XDG_CONFIG_HOME="$T/kcfg" KWIN_SCREENSHOT_NO_PERMISSION_CHECKS=1 timeout 25 dbus-run-session kwin_wayland --virtual --socket gtk --width 1560 --height 900 --no-lockscreen --exit-with-session "env QT_QPA_PLATFORM=wayland bash $T/out.sh" >/dev/null 2>&1
wait; cut -c1-220 "$O.log" | grep -v MESA | sort | uniq -c | sort -rn | head -${LINES_MAX:-14}
