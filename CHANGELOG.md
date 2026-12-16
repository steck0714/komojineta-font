# Changelog

## v1.3 (2026-12-16)
- ¥| キーを「小文字モード」切り替えキーにする仕組みを追加(`YENKEY.md`)。Shift+¥ は `|`、ろ(`\_`)は変更なし。
  - Windows: `tools/komoji_yen.ahk`(AutoHotkey v2)
  - macOS: `tools/komoji_yen.lua`(Hammerspoon)
  - Linux: `tools/xkb/`(xkb。コンパイル確認まで)
  - iPhone / iPad / ブラウザ: `web/komoji_input.html`(`scripts/make_input_page.py` で生成)
- フォントの字形は v1.2 と同じです。

## v1.2 (2026-12-16)
- RIME 用の入力方式 `rime/` を追加(小・中・大の切り替え、未テスト)。
- 中サイズの A–Z(U+E400〜E419)を追加。
- 不足していた `font/pua_map.json` を追加。
- 選択した文字をショートカットでその場変換する設定を追加(`HOTKEY.md`)。
- OSごとのクリップボード変換スクリプト(`convert/`)を追加。
- 半角英字の A–Z は通常サイズで表示(a–z と数字は今まで通り)。
- 半角英数で打った直後に F7 で小文字にする(または Alt を押しながら打つ)AutoHotkey スクリプト(`tools/komoji_f7.ahk`)を追加。
- 大文字(元の通常サイズ)を追加。OpenType `ss02`、私用領域 U+E200〜、Shift を押したままのローマ字入力(`KA` / `QKA`)で使えます。

## v1.1 (2026-12-16)
- Google日本語入力 / Mozc 用のローマ字テーブル生成(`tools/make_romaji_table.py`)を追加。`l` でひらがな、`x` でカタカナの小文字を入力できます。
- スクリプトが存在しない `fonts/` フォルダを参照していた不具合を修正。
- フォントの字形は v1.0 と同じです(内部のバージョン番号のみ更新)。

## v1.0 (2026-12-11)
- 初版リリース。ひらがな・カタカナ・ASCII・全角英数記号を二段構造(標準0.70 / 小文字0.48)で縮小。
- 小文字版は OpenType `smcp` / `ss01` / `c2sc` / `sinf`、および私用領域 U+E000〜E179 から利用可能。
- スペース(U+0020)も縮小(試作版では幅が元のままで、単語間が広く見えていた)。
- フォントのバージョン情報(name / head)を 1.000 に設定。
- TTF / WOFF / WOFF2 を同梱。TTF・WOFF・WOFF2 はブラウザ相当の検証ツール(OTS)を通過。
- デモページ内のラベルがフォント自身で表示されていた問題を修正。
