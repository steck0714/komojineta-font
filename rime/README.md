# KomojiNeta 入力方式(RIME)

打った英数字・記号が、そのまま 小 / 中 / 大 の文字になります。かな入力は未対応です。
実機では未テストです。

## 入れ方
1. `font/KomojiNeta.ttf` を入れる(以前に入れたフォントがあれば入れ直す)。
2. `komojineta.schema.yaml` と `lua` フォルダを、RIME のユーザーフォルダにコピーする。
3. 同じ場所の `default.custom.yaml` に次を書く(ファイルがあれば、`patch:` の下に2行目以降を足す)。

```yaml
patch:
  "schema_list/@next":
    schema: komojineta
```

4. RIME を「再配置 / 重新部署(Deploy)」して、入力方式で KomojiNeta を選ぶ。

| OS | アプリ | ユーザーフォルダ |
|---|---|---|
| Windows | Weasel | `%APPDATA%\Rime` |
| macOS | Squirrel | `~/Library/Rime` |
| Linux (IBus) | ibus-rime | `~/.config/ibus/rime` |
| Linux (Fcitx5) | fcitx5-rime | `~/.local/share/fcitx5/rime` |
| Android | Trime | 通常は内部ストレージの `rime`(設定で確認) |
| iPhone | Hamster | アプリのファイル共有・取り込み機能から入れる |

Linux では Lua プラグイン(Debian/Ubuntu なら `librime-plugin-lua`)も必要です。

## 切り替え
- PC: `Ctrl + .` で 小 → 中 → 大。
- メニュー(`F4` または Ctrl + `)からも選べます。スマホはこちらを使います。

文字が表示できるのは、Komoji Neta フォントを使っている場所だけです。
