#!/usr/bin/env python3
"""普通のテキストを「小文字」(私用領域の文字)に変換して表示する。
キーボードアプリやSNSなど、OpenType機能(smcp)が使えない場所向け。
例: echo 'こんにちは ABC' | python3 tools/to_komoji.py
    (表示には Komoji Neta がインストールされた環境が必要)
"""
import json, os, sys
m = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'fonts', 'pua_map.json')))
text = sys.stdin.read() if not sys.argv[1:] else ' '.join(sys.argv[1:])
print(''.join(chr(int(m[hex(ord(c))], 16)) if hex(ord(c)) in m else c for c in text), end='')
