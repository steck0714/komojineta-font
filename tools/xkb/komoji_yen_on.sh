#!/bin/sh
# Linux (X11 / xkb): ¥ キーで小文字モード切り替え を有効にする
# 元の配列に戻すときは: setxkbmap jp   (または komoji_yen_off.sh)
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$HOME/.xkb/symbols"
cp "$DIR/symbols/komoji" "$HOME/.xkb/symbols/komoji"
setxkbmap -I"$HOME/.xkb" -layout "komoji,komoji" -variant "normal,small"
echo "有効にしました。¥キーで小文字モードが切り替わります(Shift+¥ は |)"
