#!/usr/bin/env python3
"""Google日本語入力 / Mozc 用のローマ字テーブルを作る。
l + ローマ字 = ひらがなの小文字、x + ローマ字 = カタカナの小文字。漢字は対象外。

  python3 tools/make_romaji_table.py                追加分だけを ime/komoji_romaji.txt に出力
  python3 tools/make_romaji_table.py 書き出した.txt  現在のテーブルと合体して ime/merged.txt に出力
"""
import json, os, sys

root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
pua = json.load(open(os.path.join(root, 'font', 'pua_map.json')))

ROWS = """a あ|i い|u う|e え|o お|ka か|ki き|ku く|ke け|ko こ|ga が|gi ぎ|gu ぐ|ge げ|go ご
sa さ|si し|shi し|su す|se せ|so そ|za ざ|zi じ|ji じ|zu ず|ze ぜ|zo ぞ
ta た|ti ち|chi ち|tu つ|tsu つ|te て|to と|da だ|di ぢ|du づ|de で|do ど
na な|ni に|nu ぬ|ne ね|no の|ha は|hi ひ|hu ふ|fu ふ|he へ|ho ほ
ba ば|bi び|bu ぶ|be べ|bo ぼ|pa ぱ|pi ぴ|pu ぷ|pe ぺ|po ぽ
ma ま|mi み|mu む|me め|mo も|ya や|yu ゆ|yo よ|ra ら|ri り|ru る|re れ|ro ろ
wa わ|wi ゐ|we ゑ|wo を|nn ん|vu ゔ"""

# Unicode に本物の小書き文字があるものは、それを使う(他のフォントでも表示でき、変換もできる)
STANDARD = dict(zip('あいうえおつやゆよわかけ', 'ぁぃぅぇぉっゃゅょゎゕゖ'))

def kata(c):
    return chr(ord(c) + 0x60)

table = {}
for item in ROWS.replace('\n', '|').split('|'):
    roma, ch = item.split()
    for prefix, f in (('l', lambda c: c), ('x', kata)):
        # xa xtu xya などは標準の打ち方(ぁ っ ゃ)のまま残す。xka xke は標準でも ヵ ヶ
        if prefix == 'x' and ch in STANDARD and ch not in 'かけ':
            continue
        out = f(STANDARD[ch]) if ch in STANDARD else chr(int(pua[hex(ord(f(ch)))], 16))
        table[prefix + roma] = out

lines = [f'{k}\t{v}' for k, v in table.items()]
name = 'komoji_romaji.txt'
if sys.argv[1:]:
    with open(sys.argv[1], encoding='utf-8-sig') as fp:
        base = [l for l in fp.read().splitlines() if l and l.split('\t')[0] not in table]
    lines, name = base + lines, 'merged.txt'

os.makedirs(os.path.join(root, 'ime'), exist_ok=True)
with open(os.path.join(root, 'ime', name), 'w', encoding='utf-8', newline='\n') as fp:
    fp.write('\n'.join(lines) + '\n')
print(f'wrote ime/{name} ({len(table)} 件追加)')
