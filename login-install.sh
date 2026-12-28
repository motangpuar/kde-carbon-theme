#!/usr/bin/bash
# Put the Carbon theme on the Plasma login screen. Run with pkexec or sudo.
#   login-install.sh install <fonts folder> [light|paper|dark]   (backup in /var/lib/infidel-carbon-backup)
#   login-install.sh undo     restore the earlier login screen and remove the files
set -euo pipefail
ROOT=$(dirname "$(realpath "$0")"); D=/usr/local/share; H=/var/lib/plasmalogin; B=/var/lib/infidel-carbon-backup
MINE=(color-schemes/InfidelCarbonWhite.colors color-schemes/InfidelCarbonGray100.colors color-schemes/InfidelCarbonPaper.colors plasma/desktoptheme/infidel-carbon-paper plasma/desktoptheme/infidel-carbon plasma/desktoptheme/infidel-carbon-light wallpapers/InfidelCarbon wallpapers/InfidelCarbonPaper fonts/infidel-carbon icons/InfidelCarbon icons/InfidelCarbonDark)
if [ "${1:-}" = undo ]; then
    cp -a "$B/plasmalogin.conf" /etc/plasmalogin.conf
    cp -a "$B/kdeglobals" $H/.config/kdeglobals
    if [ -e "$B/plasmarc" ]; then cp -a "$B/plasmarc" $H/.config/plasmarc; else rm -f $H/.config/plasmarc; fi
    for f in "${MINE[@]}"; do rm -rf "${D:?}/$f"; done
    restorecon -RF $H/.config /etc/plasmalogin.conf; echo "login screen restored"; exit
fi
if [ ! -e $B ]; then
    install -d -m 700 $B; cp -a /etc/plasmalogin.conf $H/.config/kdeglobals $B/
    [ ! -e $H/.config/plasmarc ] || cp -a $H/.config/plasmarc $B/
fi
umask 022
WP=InfidelCarbon
case "${3:-light}" in light) ICONS=InfidelCarbon SCHEME=InfidelCarbonWhite THEME=infidel-carbon-light IMG=images;; paper) ICONS=InfidelCarbon SCHEME=InfidelCarbonPaper THEME=infidel-carbon-paper IMG=images WP=InfidelCarbonPaper;; *) ICONS=InfidelCarbonDark SCHEME=InfidelCarbonGray100 THEME=infidel-carbon IMG=images_dark;; esac
install -d $D/icons $D/color-schemes $D/plasma/desktoptheme $D/wallpapers $D/fonts/infidel-carbon
cp -r --no-preserve=mode,ownership "$ROOT"/out/color-schemes/*.colors $D/color-schemes/
cp -r --no-preserve=mode,ownership "$ROOT"/out/plasma/desktoptheme/* $D/plasma/desktoptheme/
cp -r --no-preserve=mode,ownership "$ROOT"/out/wallpapers/* $D/wallpapers/
# Icons are optional: a built kde-carbon-icons checkout next to this one.
SET="$ROOT/../kde-carbon-icons/out/icons"
if [ -d "$SET" ]; then rm -rf $D/icons/InfidelCarbon $D/icons/InfidelCarbonDark; cp -r --no-preserve=mode,ownership "$SET"/* $D/icons/; fi
cp --no-preserve=mode,ownership "$2"/IBMPlexSans/* $D/fonts/infidel-carbon/
restorecon -RF $D; fc-cache $D/fonts
# Swap the colour groups, keep everything else in the login user's kdeglobals.
python3 -I - $H/.config/kdeglobals $D/color-schemes/$SCHEME.colors <<'P'
import re, sys
old, new = (open(p).read() for p in sys.argv[1:])
groups = lambda t: re.findall(r"^(\[.*\])\n((?:(?!\[).*\n?)*)", t, re.M)
mine = lambda h: h.startswith(("[Colors:", "[ColorEffects:", "[WM]"))
keep = [h + "\n" + b for h, b in groups(old) if not mine(h)]
add = [h + "\n" + b for h, b in groups(new) if mine(h)]
with open(sys.argv[1], "w") as f:
    f.write("\n".join(x.rstrip("\n") + "\n" for x in keep + add))
P
as() { runuser -u plasmalogin -- env HOME=$H XDG_CONFIG_HOME=$H/.config kwriteconfig6 "$@"; }
cd /
as --file kdeglobals --group General --key ColorScheme $SCHEME
as --file kdeglobals --group Icons --key Theme $ICONS
for k in font menuFont toolBarFont; do as --file kdeglobals --group General --key $k "IBM Plex Sans,10.5,-1,5,400,0,0,0,0,0,0,0,0,0,0,1"; done
as --file plasmarc --group Theme --key name $THEME
kwriteconfig6 --file /etc/plasmalogin.conf --group Greeter --group Wallpaper --group org.kde.image --group General --key Image "file://$D/wallpapers/$WP/contents/$IMG/3840x2160.png"
chown plasmalogin:plasmalogin $H/.config/{kdeglobals,plasmarc}; chmod 600 $H/.config/kdeglobals; chmod 644 /etc/plasmalogin.conf
restorecon -RF $H/.config /etc/plasmalogin.conf
echo "== result"; cat /etc/plasmalogin.conf; ls -lZ /etc/plasmalogin.conf $H/.config/{kdeglobals,plasmarc}; cat $H/.config/plasmarc
grep -nE '^\[|^(ColorScheme|font)=' $H/.config/kdeglobals
echo "== readable by the login user"
runuser -u plasmalogin -- test -r $D/wallpapers/$WP/contents/$IMG/3840x2160.png && echo wallpaper ok
runuser -u plasmalogin -- test -r $D/plasma/desktoptheme/$THEME/widgets/lineedit.svg && echo theme ok
runuser -u plasmalogin -- env HOME=$H fc-match "IBM Plex Sans"
