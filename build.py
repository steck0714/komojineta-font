#!/usr/bin/env python3
"""Komoji Neta: 全文字を小書き仮名サイズに縮めるネタフォントのビルドスクリプト。

標準(コードポイントそのまま) = S1 倍、小文字(.kmj, OpenType smcp/ss01/c2sc/sinf + 私用領域) = S2 倍。
使い方: python3 build.py [--base src/MPLUS1p-Regular.ttf] [--s1 0.70] [--s2 0.48] [--out fonts]
"""
import argparse, json, os
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

ap = argparse.ArgumentParser()
ap.add_argument('--base', default='src/MPLUS1p-Regular.ttf')
ap.add_argument('--out', default='font')
ap.add_argument('--s1', type=float, default=0.70, help='標準サイズの倍率')
ap.add_argument('--s2', type=float, default=0.48, help='小文字の倍率')
ap.add_argument('--ybase', type=float, default=-120, help='縮小の基準線(これより下は動かない)')
ap.add_argument('--name', default='Komoji Neta')
ap.add_argument('--version', default='1.200', help='フォントのバージョン')
a = ap.parse_args()
S1, S2, YB = a.s1, a.s2, a.ybase

f = TTFont(a.base)
gs = f.getGlyphSet()
cmap = dict(f.getBestCmap())
glyf, hmtx = f['glyf'], f['hmtx']

targets = list(range(0x20, 0x7F))                                   # ASCII 英数字・記号・スペース
targets += list(range(0x3041, 0x3097)) + [0x309B, 0x309C, 0x309D, 0x309E]  # ひらがな
targets += list(range(0x30A1, 0x30FB)) + [0x30FC, 0x30FD, 0x30FE]          # カタカナ
targets += [0x3001, 0x3002, 0x300C, 0x300D, 0x30FB, 0x3000]
targets += list(range(0xFF01, 0xFF5F))                              # 全角英数記号
targets = [c for c in targets if c in cmap]

def shrink(name, s):
    pen = TTGlyphPen(gs)
    gs[name].draw(TransformPen(pen, (s, 0, 0, s, 0, YB * (1 - s))))
    return pen.glyph(), round(gs[name].width * s)

# 大文字(.big) = 元の通常サイズ。縮小で上書きする前にコピーしておく
big_glyphs = {}
for cp in targets:
    n = cmap[cp]
    big_glyphs[n] = shrink(n, 1.0)

done = {}
for cp in targets:
    n = cmap[cp]
    if n not in done:
        g1, a1 = shrink(n, S1); g2, a2 = shrink(n, S2)
        done[n] = (g1, a1, g2, a2)

order = f.getGlyphOrder()[:]
new, pua, pua_cp = {}, {}, 0xE000
for cp in targets:
    n = cmap[cp]
    if n not in new:
        new[n] = (n + '.kmj', pua_cp); pua_cp += 1
    pua[cp] = new[n][1]
for n, (g1, a1, g2, a2) in done.items():
    glyf[n] = g1; hmtx[n] = (a1, 0)
    sn = new[n][0]
    glyf[sn] = g2; hmtx[sn] = (a2, 0); order.append(sn)
big, big_pua = {}, {}
for i, (n, (g, w)) in enumerate(big_glyphs.items()):
    bn = n + '.big'
    glyf[bn] = g; hmtx[bn] = (w, 0); order.append(bn)
    big[n] = (bn, 0xE200 + i)
for cp in targets:
    big_pua[cp] = big[cmap[cp]][1]
f.setGlyphOrder(order)
for n in list(hmtx.metrics):
    g = glyf[n]; g.recalcBounds(glyf)
    hmtx[n] = (hmtx[n][0], getattr(g, 'xMin', 0) if g.numberOfContours else 0)

for t in ('GSUB', 'GPOS', 'fpgm', 'prep', 'cvt ', 'gasp', 'vmtx', 'vhea', 'VORG', 'GDEF'):
    if t in f: del f[t]
f['maxp'].numGlyphs = len(order)

for t in f['cmap'].tables:
    if t.isUnicode():
        for cp in targets:
            pc, sn = new[cmap[cp]][1], new[cmap[cp]][0]
            if t.format == 4 and pc > 0xFFFF: continue
            t.cmap[pc] = sn
            if 0x41 <= cp <= 0x5A:                                  # Shift で打つ A-Z は通常サイズ
                t.cmap[cp] = big[cmap[cp]][0]
            if 0x41 <= cp <= 0x5A: t.cmap[0xE400 + cp - 0x41] = cmap[cp]   # 中サイズの A-Z
            bn, bc = big[cmap[cp]]
            t.cmap[bc] = bn
f['post'].formatType = 2.0
f['post'].extraNames = []; f['post'].mapping = {}

fea = "languagesystem DFLT dflt;\nlanguagesystem latn dflt;\nlanguagesystem kana dflt;\n"
subs = "; ".join(f"sub {n} by {s}" for n, (s, _) in new.items()) + ";"
subs = subs[:-1] + "".join(f"; sub {big[cmap[c]][0]} by {new[cmap[c]][0]}" for c in range(0x41, 0x5B)) + ";"
for tag in ('smcp', 'ss01', 'c2sc', 'sinf'):
    fea += f"feature {tag} {{ {subs} }} {tag};\n"
fea += "feature ss02 { " + "; ".join(f"sub {n} by {s}" for n, (s, _) in big.items()) + "; } ss02;\n"
addOpenTypeFeaturesFromString(f, fea)

ps = a.name.replace(' ', '')
for rec in f['name'].names:
    if rec.nameID in (1, 16): rec.string = a.name
    elif rec.nameID == 4: rec.string = a.name + ' Regular'
    elif rec.nameID == 6: rec.string = ps + '-Regular'
    elif rec.nameID == 5: rec.string = 'Version ' + a.version
    elif rec.nameID == 3: rec.string = f'{a.version};{ps}-Regular'
f['head'].fontRevision = float(a.version)
os.makedirs(a.out, exist_ok=True)
path = os.path.join(a.out, ps + '.ttf')
f.save(path)
json.dump({hex(k): hex(v) for k, v in pua.items()}, open(os.path.join(a.out, 'pua_map.json'), 'w'), indent=0)
json.dump({hex(k): hex(v) for k, v in big_pua.items()}, open(os.path.join(a.out, 'pua_big_map.json'), 'w'), indent=0)
print('wrote', path, 'glyphs', len(order), 'targets', len(targets))
