#!/usr/bin/bash
# Build and install the theme for this user, without switching to it. install.sh remove takes it away.
set -eu
cd "$(dirname "$(realpath "$0")")"; D=${XDG_DATA_HOME:-$HOME/.local/share}
if [ "${1:-}" = remove ]; then
    rm -rf "$D"/plasma/desktoptheme/infidel-carbon{,-light,-paper} "$D"/plasma/look-and-feel/infidel-carbon-{white,paper,gray100} "$D"/plasma/look-and-feel/infidel-splash-{dots,clock,horizon,ink,daily} \
        "$D"/aurorae/themes/infidel-carbon-{white,paper,dark} "$D"/wallpapers/InfidelCarbon{,Paper} "$D"/color-schemes/InfidelCarbon{White,Paper,Gray100}.colors
    rm -rf "$D/infidel-carbon" "$D/dbus-1/services/org.kde.LogoutPrompt.service"
    rm -rf "$HOME/.local/share/union/styles/infidel-carbon" "$HOME/.themes/Infidel-Carbon" "$HOME"/.config/gtk-4.0/infidel-carbon*.css; [ ! -f "$HOME/.config/gtk-4.0/gtk.css" ] || sed -i '/infidel-carbon.css/d' "$HOME/.config/gtk-4.0/gtk.css"
    echo "removed"; exit
fi
python3 build.py; mkdir -p "$D"; cp -r out/. "$D/"
# Logout screen: a user D-Bus service takes the place of Plasma's.
mkdir -p "$D/infidel-carbon" "$D/dbus-1/services"; install -m 755 logout/logout-greeter "$D/infidel-carbon/"
printf '[D-BUS Service]\nName=org.kde.LogoutPrompt\nExec=%s\n' "$D/infidel-carbon/logout-greeter" > "$D/dbus-1/services/org.kde.LogoutPrompt.service"
echo "Installed. Switch with: plasma-apply-lookandfeel -a infidel-carbon-white   (or -paper, -gray100)"
# KDE apps: a style for Union, KDE's style engine. Installed only; README.md says how to switch it on.
if [ -d /usr/share/union/styles/breeze ]; then mkdir -p "$HOME/.local/share/union/styles"; python3 union.py "$HOME/.local/share/union/styles"; fi
# GTK: a theme for GTK 3, and a user style for every GTK 4 app (libadwaita apps take no theme).
T=$(mktemp -d); python3 gtk.py "$T"; mkdir -p "$HOME/.themes" "$HOME/.config/gtk-4.0"
rm -rf "$HOME/.themes/Infidel-Carbon"; cp -r "$T/Infidel-Carbon" "$HOME/.themes/"; cp "$T"/infidel-carbon*.css "$HOME/.config/gtk-4.0/"; rm -r "$T"
C="$HOME/.config/gtk-4.0/gtk.css"; touch "$C"; grep -q infidel-carbon.css "$C" || printf "\n@import 'infidel-carbon.css';\n" >> "$C"
echo "GTK theme: choose Infidel-Carbon in System Settings > Colors & Themes > Application Style > GNOME/GTK. Flatpak apps need: flatpak override --user --filesystem=~/.themes:ro"
