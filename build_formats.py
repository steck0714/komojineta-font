#!/usr/bin/env python3
"""fonts/KomojiNeta.ttf から WOFF / WOFF2 を作る(要 brotli)。"""
from fontTools.ttLib import TTFont
src = 'fonts/KomojiNeta.ttf'
for flavor, ext in (('woff', 'woff'), ('woff2', 'woff2')):
    f = TTFont(src); f.flavor = flavor; f.save(f'fonts/KomojiNeta.{ext}'); print('wrote', ext)
