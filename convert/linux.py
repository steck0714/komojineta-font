#!/usr/bin/env python3
"""クリップボードの文章を変換する。使い方: python3 convert/linux.py [small|std|big]
Wayland は wl-clipboard、X11 は xclip、Android(Termux)は termux-api が必要。"""
import json, os, shutil, subprocess, sys, unicodedata

font = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'font')

def load(name):
    with open(os.path.join(font, name)) as f:
        return {chr(int(k, 16)): chr(int(v, 16)) for k, v in json.load(f).items()}

def convert(text, size):
    maps = {'small': load('pua_map.json'), 'big': load('pua_big_map.json'), 'std': {}}
    back = {v: k for m in maps.values() for k, v in m.items()}
    return ''.join(maps[size].get(back.get(c, c), back.get(c, c)) for c in unicodedata.normalize('NFC', text))

def clipboard():
    if shutil.which('termux-clipboard-get'):
        return ['termux-clipboard-get'], ['termux-clipboard-set']
    if os.environ.get('WAYLAND_DISPLAY') and shutil.which('wl-paste'):
        return ['wl-paste', '-n'], ['wl-copy']
    if shutil.which('xclip'):
        return ['xclip', '-selection', 'clipboard', '-o'], ['xclip', '-selection', 'clipboard']
    sys.exit('クリップボード用のコマンドがありません(wl-clipboard / xclip / termux-api)')

if __name__ == '__main__':
    size = sys.argv[1] if len(sys.argv) > 1 else 'small'
    if size not in ('small', 'std', 'big'):
        sys.exit('small / std / big のどれかを指定してください')
    get, put = clipboard()
    text = subprocess.run(get, capture_output=True, check=True).stdout.decode('utf-8')
    subprocess.run(put, input=convert(text, size).encode('utf-8'), check=True)
    print('変換しました:', size)
