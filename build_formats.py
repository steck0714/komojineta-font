#!/usr/bin/env python3
"""font/KomojiNeta.ttf から WOFF / WOFF2 を作る(要 brotli)。"""
from fontTools.ttLib import TTFont
src = 'font/KomojiNeta.ttf'
for flavor, ext in (('woff', 'woff'), ('woff2', 'woff2')):
    f = TTFont(src); f.flavor = flavor; f.save(f'font/KomojiNeta.{ext}'); print('wrote', ext)
