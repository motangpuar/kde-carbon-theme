#!/usr/bin/bash
# Build and install the theme for this user, without switching to it. install.sh remove takes it away.
set -eu
cd "$(dirname "$(realpath "$0")")"; D=${XDG_DATA_HOME:-$HOME/.local/share}
if [ "${1:-}" = remove ]; then
    rm -rf "$D"/plasma/desktoptheme/infidel-carbon{,-light,-paper} "$D"/plasma/look-and-feel/infidel-carbon-{white,paper,gray100} "$D"/plasma/look-and-feel/infidel-splash-{dots,clock,horizon,ink,daily} \
        "$D"/aurorae/themes/infidel-carbon-{white,paper,dark} "$D"/wallpapers/InfidelCarbon{,Paper} "$D"/color-schemes/InfidelCarbon{White,Paper,Gray100}.colors
    rm -rf "$D/infidel-carbon" "$D/dbus-1/services/org.kde.LogoutPrompt.service"
    echo "removed"; exit
fi
python3 build.py; mkdir -p "$D"; cp -r out/. "$D/"
# Logout screen: a user D-Bus service takes the place of Plasma's.
mkdir -p "$D/infidel-carbon" "$D/dbus-1/services"; install -m 755 logout/logout-greeter "$D/infidel-carbon/"
printf '[D-BUS Service]\nName=org.kde.LogoutPrompt\nExec=%s\n' "$D/infidel-carbon/logout-greeter" > "$D/dbus-1/services/org.kde.LogoutPrompt.service"
echo "Installed. Switch with: plasma-apply-lookandfeel -a infidel-carbon-white   (or -paper, -gray100)"
