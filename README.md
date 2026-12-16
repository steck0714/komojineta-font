# KomojiNeta-font

全部の文字が「なぜか小さい」ネタフォントです。
ひらがな・カタカナ・英数字・記号(スペース含む)を、小書き仮名くらいのサイズに縮めて左下に寄せています。
さらに、**もっと小さい「小文字版」**を全文字ぶん用意しました(`か`や`さ`の小文字は本来Unicodeに無いので、フォント側で作っています)。

An experimental joke font where every kana / Latin letter / digit / symbol is drawn at "small kana" size,
with an even smaller second tier ("komoji") for every character.

> 漢字は対象外です(元のサイズのまま)。
> **スマホ・タイピングアプリでの動作は未検証です。** 下の「使える場所」を参照してください。

## 二段構造

| 段 | 倍率(元フォント比) | 出し方 |
|---|---|---|
| 標準 | 0.70 | 普通に入力した文字がそのまま小さくなる |
| 小文字 | 0.48 | OpenType機能 `smcp`(`ss01` / `c2sc` / `sinf` でも可)、または私用領域 U+E000〜E179 |

```css
@font-face { font-family: "Komoji Neta"; src: url("fonts/KomojiNeta.woff2") format("woff2"); }
.k  { font-family: "Komoji Neta"; }
.ks { font-family: "Komoji Neta"; font-feature-settings: "smcp"; }  /* 全部を小文字版に */
```

OpenType機能が使えない場所では、私用領域の文字として直接入力できます。

```
echo 'こんにちは ABC' | python3 tools/to_komoji.py
```

対応表は `font/pua_map.json`(通常の文字 → 小文字版のコードポイント)です。

## ファイル

| ファイル | 用途 |
|---|---|
| `font/KomojiNeta.ttf` | 本体(TrueType)。PC・Android・iPhoneのフォント導入アプリ向け |
| `font/KomojiNeta.woff2` / `.woff` | Webフォント用 |
| `font/pua_map.json` | 小文字版(私用領域)の対応表 |
| `web/demo.html` | 動作確認ページ(フォント埋め込み済み・単体で開ける) |
| `web/compare15pt.html` | 15pt指定で通常フォントと見比べるページ |
| `build.py` / `build_formats.py` / `scripts/make_demo.py` | ビルドスクリプト(フォント・WOFF/WOFF2・デモ) |
| `tools/to_komoji.py` | テキストを小文字版(私用領域)に変換 |

## 使える場所(目安・実機での確認はこれから)

- **PC(Windows / macOS / Linux)**: `.ttf` をインストールするだけです。
- **Android**: `.ttf` を受け付けるフォント変更アプリ・ランチャー・メーカー純正のフォント機能を使います。機種や端末のバージョンで可否が違い、APK形式でしか受け付けない機能もあります。
- **iPhone / iPad**: フォント導入アプリ経由で `.ttf` を構成プロファイルとして入れる方式が一般的です。システム全体のフォントは変わらず、対応アプリ内でのみ使えます。
- **タイピングアプリ・ワープロ**: アプリがフォントの読み込みと `smcp` に対応しているかによります。`smcp` が効かないアプリでは、`tools/to_komoji.py` で作った私用領域の文字を使ってください。

OpenType(`.otf`、CFFアウトライン)は作っていません。TrueTypeアウトラインのままです。

## ビルド

```sh
pip install fonttools brotli
sh scripts/fetch_base.sh          # ベースフォントの取得
python3 build.py                  # font/KomojiNeta.ttf を生成
python3 build_formats.py          # WOFF / WOFF2 を生成
python3 scripts/make_demo.py      # web/ のデモページを生成
python3 build.py --s1 0.8 --s2 0.6   # 倍率を変えて作り直す(「っ」サイズ寄り)
```

## ライセンス

ベースは [M PLUS 1p](https://github.com/google/fonts/tree/main/ofl/mplus1p)(Copyright 2016 The M+ Project Authors)で、
SIL Open Font License 1.1 のもとで改変・再配布しています。このフォントも同じ OFL 1.1 です(`LICENSE-OFL.txt`)。
ビルドスクリプトのコードも自由に使ってください。

## タイピングで小文字を打つ(Google日本語入力 / Mozc)

| 打ち方 | 出る文字 |
|---|---|
| `l` + ローマ字(`lka` `lko`) | ひらがなの小文字 |
| `x` + ローマ字(`xka` `xko`) | カタカナの小文字 |

`xa` `xtu` `xya` などは標準のまま(ぁ っ ゃ)です。`lka` は標準の ヵ から ゕ に変わります。

大文字(通常サイズ)は Shift を押したまま打ちます。`KA` でひらがな、`QKA` でカタカナです。事前にプロパティの「シフトキーでの入力切替」を「オフ」にしてください。CSSでは `font-feature-settings: "ss02"` です。

Shift を押したまま小文字の打ち方(`LKA`)をすると、標準サイズになります(カタカナは `XKA`)。

変換だけなら、文章をコピーしてから次を実行します(`small` / `std` / `big`)。結果はクリップボードに入ります。

| OS | コマンド |
|---|---|
| Windows | `powershell -ExecutionPolicy Bypass -File convert\windows.ps1 small` |
| macOS | `osascript -l JavaScript convert/mac.js small` |
| Linux | `python3 convert/linux.py small` |
| Android (Termux) | `sh convert/android.sh small` |

打った文字をその場で変換する方法は [HOTKEY.md](HOTKEY.md) にあります。

半角英数の小文字は、JISキーボードの ¥ キーを切り替えキーにして直接打てます([YENKEY.md](YENKEY.md): Windows / macOS / Linux / iPhone)。

漢字は小文字にしません。

1. プロパティ → 一般 → ローマ字テーブル「編集」→ 編集 → エクスポート(例: `current.txt`)
2. `python3 tools/make_romaji_table.py current.txt`
3. 同じ画面で `ime/merged.txt` をインポート

`ime/komoji_romaji.txt` は追加分だけのファイルです。これだけをインポートすると通常のローマ字入力が消えるので、手順どおり合体させてください。
