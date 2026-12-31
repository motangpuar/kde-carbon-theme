#!/usr/bin/bash
# Render the theme in a private off-screen session: preview.sh <white|paper|gray100> <outdir> [desktop|lock|controls|login|menus|splash|logout|union|readme]
# Own runtime dir, config and D-Bus, so the running desktop is not touched.
set -u
V=$1; O=$(realpath -m "$2"); WHAT=${3:-desktop}; ROOT=$(dirname "$(realpath "$0")"); mkdir -p "$O"
T=$(mktemp -d "${TMPDIR:-/tmp}/carbon.XXXX"); mkdir -p "$T"/{run,config,data,cache,state}; chmod 700 "$T/run"
trap 'rm -rf "$T"' EXIT
cp -r "$ROOT/out/." "$T/data/"; ln -s "$HOME/.local/share/fonts" "$T/data/fonts"; mkdir -p "$T/data/icons"
# Icons: a kde-carbon-icons checkout next to this one, else the installed set.
ICONS=${ICONS:-$ROOT/../kde-carbon-icons}; [ ! -d "$ICONS/out/icons" ] || cp -r "$ICONS/out/icons/." "$T/data/icons/"
for d in "$HOME"/.local/share/icons/*; do [ -e "$T/data/icons/${d##*/}" ] || ln -s "$d" "$T/data/icons/"; done
export XDG_RUNTIME_DIR=$T/run XDG_CONFIG_HOME=$T/config XDG_DATA_HOME=$T/data XDG_CACHE_HOME=$T/cache XDG_STATE_HOME=$T/state
export KWIN_SCREENSHOT_NO_PERMISSION_CHECKS=1 LIBGL_ALWAYS_SOFTWARE=1 QT_QPA_PLATFORMTHEME=kde XDG_CURRENT_DESKTOP=KDE KDE_FULL_SESSION=true KDE_SESSION_VERSION=6 V O WHAT T ROOT WP
unset WAYLAND_DISPLAY DISPLAY DBUS_SESSION_BUS_ADDRESS WAYLAND_SOCKET SYSTEMD_EXEC_PID INVOCATION_ID
WP=InfidelCarbon
case $V in white) S=InfidelCarbonWhite D=infidel-carbon-white N=infidel-carbon-light M=images I=InfidelCarbon;; paper) S=InfidelCarbonPaper D=infidel-carbon-paper N=infidel-carbon-paper M=images WP=InfidelCarbonPaper I=InfidelCarbon;; *) S=InfidelCarbonGray100 D=infidel-carbon-dark N=infidel-carbon M=images_dark I=InfidelCarbonDark;; esac
cat "$T/data/color-schemes/$S.colors" > "$T/config/kdeglobals"
k() { kwriteconfig6 --file "$@"; }
k kdeglobals --group Icons --key Theme ${ICON:-$I}; k kdeglobals --group KDE --key widgetStyle Breeze
for f in font menuFont toolBarFont; do k kdeglobals --group General --key $f "IBM Plex Sans,10.5,-1,5,400,0,0,0,0,0,0,0,0,0,0,1"; done
k kdeglobals --group WM --key activeFont "IBM Plex Sans,10.5,-1,5,600,0,0,0,0,0,0,0,0,0,0,1"
k plasmarc --group Theme --key name $N
k kwinrc --group org.kde.kdecoration2 --key library org.kde.kwin.aurorae.v2
k kwinrc --group org.kde.kdecoration2 --key theme __aurorae__svg__$D
k kwinrc --group org.kde.kdecoration2 --key BorderSizeAuto false
k kwinrc --group org.kde.kdecoration2 --key BorderSize ${BORDER:-Tiny}
k kscreenlockerrc --group Greeter --key WallpaperPlugin org.kde.image
k kscreenlockerrc --group Greeter --group Wallpaper --group org.kde.image --group General --key Image "file://$T/data/wallpapers/$WP/contents/$M/3840x2160.png"
cat > "$T/inner.sh" <<'I'
shot() { sleep "$1"; [ -S "$XDG_RUNTIME_DIR/$WAYLAND_DISPLAY" ] && kill -0 $PPID 2>/dev/null || exit; timeout 20 spectacle -b -n -f -o "$O/$V-$2.png" 2>/dev/null; }
if [ "$WHAT" = union ] || [ "$WHAT" = readme ] || [ -n "${UNION:-}" ]; then
  # Apps drawn by Union with the Carbon style. UNION=1 does the same for "menus".
  mkdir -p "$XDG_DATA_HOME/union/styles"; python3 "$ROOT/union.py" "$XDG_DATA_HOME/union/styles"
  export QT_STYLE_OVERRIDE=Union QT_QUICK_CONTROLS_STYLE=org.kde.union UNION_STYLE_NAME=infidel-carbon
fi
if [ "$WHAT" = lock ]; then
  timeout 40 /usr/libexec/kscreenlocker_greet --testing --immediateLock >"$O/lock.log" 2>&1 &
  shot 7 lock
elif [ "$WHAT" = menus ]; then
  # Real apps with tabs; each opens its own menu over D-Bus.
  act() { gdbus call --session -d "$1" -o "$2" -m org.kde.KMainWindow.activateAction "$3" 2>&1; }
  svc() { gdbus call --session -d org.freedesktop.DBus -o / -m org.freedesktop.DBus.ListNames | grep -oE "org\.kde\.$1-[0-9]+" | head -1; }
  timeout 50 dolphin --new-window /usr/share /usr/lib /etc >/dev/null 2>&1 & A=$!
  sleep 5; D=$(svc dolphin); act $D /dolphin/Dolphin_1 hamburger_menu; shot 2 menu-dolphin; kill $A
  timeout 40 kate -n "$ROOT/build.py" "$ROOT/README.md" "$ROOT/preview.sh" >/dev/null 2>&1 & A=$!
  sleep 5; D=$(svc kate); act $D /kate/MainWindow_1 options_show_menubar; act $D /kate/MainWindow_1 hamburger_menu; shot 2 menu-kate; kill $A
  timeout 30 konsole --separate >/dev/null 2>&1 & A=$!
  sleep 3; D=$(svc konsole); act $D /konsole/MainWindow_1 new-tab; act $D /konsole/MainWindow_1 new-tab; act $D /konsole/MainWindow_1 hamburger_menu; shot 2 menu-konsole; kill $A
  timeout 20 systemsettings kcm_keyboard >/dev/null 2>&1 & shot 5 settings
elif [ "$WHAT" = readme ]; then
  # The pictures in README.md: the desktop with two KDE apps side by side.
  R="$T/config/kwinrulesrc"; r() { printf '[%s]\nDescription=%s\nposition=%s\npositionrule=3\nsize=%s\nsizerule=3\nwmclass=%s\nwmclassmatch=2\n\n' "$1" "$2" "$3" "$4" "$2" >> "$R"; }
  r 1 dolphin 60,70 860,820; r 2 systemsettings 960,70 900,820; printf '[General]\ncount=2\nrules=1,2\n' >> "$R"
  gdbus call --session -d org.kde.KWin -o /KWin -m org.kde.KWin.reconfigure >/dev/null 2>&1
  timeout 50 plasmashell --no-respawn >"$O/shell.log" 2>&1 & sleep 9
  plasma-apply-wallpaperimage "$T/data/wallpapers/$WP" >/dev/null 2>&1; pkill -s 0 -x plasma-welcome
  timeout 30 dolphin --new-window /usr/share /usr/lib >/dev/null 2>&1 & sleep 3
  timeout 30 systemsettings kcm_keyboard >/dev/null 2>&1 &
  shot 13 readme
elif [ "$WHAT" = union ]; then
  # KDE apps drawn by Union with the Carbon style: old widgets, QML pages, and real apps.
  (timeout 9 oxygen-demo6 ${DEMO:-} 2>&1; echo "demo exit $?") >"$O/union.log" & shot 5 union-demo; wait %1
  (timeout 11 systemsettings kcm_keyboard 2>&1; echo "settings exit $?") >>"$O/union.log" & shot 7 union-settings; wait %2
  (timeout 9 dolphin --new-window /usr/share /usr/lib 2>&1; echo "dolphin exit $?") >>"$O/union.log" & shot 5 union-dolphin; wait %3
  (timeout 9 kate -n "$ROOT/build.py" "$ROOT/README.md" 2>&1; echo "kate exit $?") >>"$O/union.log" & shot 5 union-kate; wait %4
elif [ "$WHAT" = login ]; then
  timeout 30 /usr/libexec/plasma-login-greeter --test >"$O/login.log" 2>&1 &
  shot 7 login
  kill %1; timeout 15 /usr/bin/plasma-login-wallpaper >"$O/login-wallpaper.log" 2>&1 &
  shot 5 login-wallpaper
elif [ "$WHAT" = logout ]; then
  # Opens over a window, through the same D-Bus service as the real one. Nothing is pressed, and "all" has no countdown.
  mkdir -p "$T/data/dbus-1/services"
  printf '[D-BUS Service]\nName=org.kde.LogoutPrompt\nExec=%s\n' "$ROOT/logout/logout-greeter" > "$T/data/dbus-1/services/org.kde.LogoutPrompt.service"
  gdbus call --session -d org.freedesktop.DBus -o / -m org.freedesktop.DBus.ReloadConfig >/dev/null 2>&1
  timeout 15 dolphin --new-window /usr/share >/dev/null 2>&1 &
  sleep 3; timeout 10 gdbus call --session -d org.kde.LogoutPrompt -o /LogoutPrompt -m org.kde.LogoutPrompt.promptAll >"$O/logout.log" 2>&1
  shot 3 logout
elif [ "$WHAT" = splash ]; then
  # Test mode closes the splash after a few seconds, so each frame gets its own run.
  for i in ${FRAMES:-0.6 1.1 1.6}; do
    timeout 6 ksplashqml --nofork --test ${SPLASH:-infidel-carbon-$V} >>"$O/splash.log" 2>&1 & A=$!
    shot $i splash-$i; kill $A 2>/dev/null; wait $A 2>/dev/null
  done
elif [ "$WHAT" = controls ]; then
  mkdir -p "$T/data/plasma/plasmoids"; cp -r "$ROOT/gallery" "$T/data/plasma/plasmoids/infidel.carbon.gallery"
  printf '[1]\nDescription=max\nmaximizehoriz=true\nmaximizehorizrule=3\nmaximizevert=true\nmaximizevertrule=3\nwmclass=plasmawindowed\nwmclassmatch=2\n\n[General]\ncount=1\nrules=1\n' > "$T/config/kwinrulesrc"
  gdbus call --session -d org.kde.KWin -o /KWin -m org.kde.KWin.reconfigure >/dev/null 2>&1; sleep 1
  timeout 30 plasmawindowed infidel.carbon.gallery >"$O/controls.log" 2>&1 &
  shot 7 controls
else
  timeout 55 plasmashell --no-respawn >"$O/shell.log" 2>&1 &
  sleep 9
  plasma-apply-wallpaperimage "$T/data/wallpapers/$WP" >/dev/null 2>&1
  timeout 45 systemsettings kcm_keyboard >/dev/null 2>&1 &
  sleep 4
  timeout 40 dolphin --new-window /usr/share >/dev/null 2>&1 &
  shot 7 windows
  gdbus call --session -d org.kde.plasmashell -o /PlasmaShell -m org.kde.PlasmaShell.activateLauncherMenu >/dev/null 2>&1
  shot 4 menu
fi
I
timeout ${LIMIT:-75} dbus-run-session -- kwin_wayland --virtual --width 1920 --height 1080 --scale ${SCALE:-1} --no-lockscreen --no-global-shortcuts --exit-with-session "bash $T/inner.sh" >"$O/kwin.log" 2>&1
ls -l "$O"/*.png
