#!/bin/sh
# Linux: 文字を選択してショートカットで実行する。使い方: sh linux_hotkey.sh [small|std|big]
# X11: xdotool xclip / Sway など: wtype wl-clipboard / GNOME・KDE の Wayland: ydotool wl-clipboard
sleep 0.4   # ショートカットのキーを離すのを待つ
press() {   # $1 = c または v
    if [ "$XDG_SESSION_TYPE" = x11 ]; then
        xdotool key --clearmodifiers "ctrl+$1"
    elif ! wtype -M ctrl "$1" -m ctrl 2>/dev/null; then
        [ "$1" = c ] && code=46 || code=47
        ydotool key 29:1 $code:1 $code:0 29:0
    fi
}
press c
sleep 0.2
python3 "$(dirname "$0")/linux.py" "${1:-small}" || exit 1
press v
