#!/usr/bin/bash
# Build and install the theme for this user, without switching to it. install.sh remove takes it away.
set -eu
cd "$(dirname "$(realpath "$0")")"; D=${XDG_DATA_HOME:-$HOME/.local/share}
if [ "${1:-}" = remove ]; then
    rm -rf "$D"/plasma/desktoptheme/infidel-carbon{,-light,-paper} "$D"/plasma/look-and-feel/infidel-carbon-{white,paper,gray100} \
        "$D"/aurorae/themes/infidel-carbon-{white,paper,dark} "$D"/wallpapers/InfidelCarbon{,Paper} "$D"/color-schemes/InfidelCarbon{White,Paper,Gray100}.colors
    echo "removed"; exit
fi
python3 build.py; mkdir -p "$D"; cp -r out/. "$D/"
echo "Installed. Switch with: plasma-apply-lookandfeel -a infidel-carbon-white   (or -paper, -gray100)"
