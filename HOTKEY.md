# 打った文字をその場で変換する

文章を打つ → 変換したい部分を選択 → ショートカット、で入力欄の文字が置き換わります。漢字は変わりません。
Komoji Neta で表示していない場所では、小さい・大きい文字は正しく見えません。

| キー | 大きさ |
|---|---|
| Ctrl+Alt+7 | 小さい |
| Ctrl+Alt+8 | 標準 |
| Ctrl+Alt+9 | 大きい |

日本語入力中の文字は、Enter で確定してから選択します(直前の行なら Shift+Home が楽です)。

## Windows
1. AutoHotkey v2 を入れる。
2. `convert/hotkey.ahk` をダブルクリックする。

半角英数なら、選択せずに F7 で変換する `tools/komoji_f7.ahk` も使えます。

## macOS
1. Hammerspoon を入れ、システム設定でアクセシビリティを許可する。
2. `convert/hammerspoon.lua` の中身を `~/.hammerspoon/init.lua` に追記し、`dir` を直して再読み込みする。

## Linux
デスクトップのキーボード設定で「独自のショートカット」を作り、次のコマンドを割り当てます(パスは自分の置き場所に直す)。

    sh /home/ユーザー名/komojineta-font/convert/linux_hotkey.sh small

| 環境 | 必要なもの |
|---|---|
| X11 | xdotool, xclip |
| Wayland (Sway など) | wtype, wl-clipboard |
| Wayland (GNOME, KDE) | ydotool (ydotoold の起動と /dev/uinput の権限が必要), wl-clipboard |

端末アプリはコピーのキーが違うため対象外です。

## Android
どのアプリでも効くショートカットキーは用意できません。次のどちらかです。

- 簡単: 文章をコピー → Termux:Widget に登録した `android.sh` をタップ → 貼り付け。
- 選択メニューから置き換え: Tasker と AutoShare の Text Processing を使う(設定は自分で組む必要があります)。参考: https://joaoapps.com/?p=2612
