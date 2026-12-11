#!/usr/bin/env python3
"""fonts/KomojiNeta.ttf を埋め込んだ単体動作のデモ(web/demo.html, web/compare15pt.html)を作る。"""
import base64
from fontTools import subset
from fontTools.ttLib import TTFont

cm = TTFont('fonts/KomojiNeta.ttf').getBestCmap()
keep = [c for c in cm if c < 0x80 or 0x3000 <= c <= 0x30FF or 0xFF00 <= c <= 0xFF5F or 0xE000 <= c <= 0xE200]
o = subset.Options(); o.layout_features = ['*']; o.glyph_names = True
f = subset.load_font('fonts/KomojiNeta.ttf', o)
s = subset.Subsetter(o); s.populate(unicodes=keep); s.subset(f)
subset.save_font(f, '/tmp/KN-sub.ttf', o)
B = base64.b64encode(open('/tmp/KN-sub.ttf', 'rb').read()).decode()
FACE = '@font-face{font-family:KN;src:url(data:font/ttf;base64,%s) format("truetype")}' % B
SAMPLE = 'あいうえお かきくけこ ABCabc 123 !?'

demo = f'''<!doctype html><meta charset="utf-8"><title>Komoji Neta v1.0</title>
<style>{FACE}
body{{font:16px sans-serif;max-width:760px;margin:2em auto;padding:0 1em}}
.k{{font-family:KN,monospace;font-size:48px;line-height:1.4}}
.ref{{font-size:48px;line-height:1.4;color:#c33}}
textarea{{width:100%;height:5em;font:inherit}}
</style>
<h1>Komoji Neta v1.0</h1>
<p id="st">フォント読み込み確認中…</p>
<p>赤=通常フォント(比較用) / 黒=Komoji Neta 標準</p>
<div class="ref">{SAMPLE}</div>
<div class="k">{SAMPLE}</div>
<p>小文字(font-feature-settings: 'smcp')</p>
<div class="k" style="font-feature-settings:'smcp'">{SAMPLE}</div>
<p>入力欄</p>
<textarea id="t">こんにちは、せかい!Hello 2026</textarea>
<p><label><input type="checkbox" id="s">小文字にする(smcp)</label></p>
<div class="k" id="o"></div>
<script>
const t=document.getElementById('t'),s=document.getElementById('s'),o=document.getElementById('o');
function r(){{o.textContent=t.value;o.style.fontFeatureSettings=s.checked?"'smcp'":'normal'}}
t.oninput=s.onchange=r;r();
document.fonts.load('48px KN','あ').then(()=>{{document.getElementById('st').textContent=
 document.fonts.check('48px KN','あ')?'✅ Komoji Neta を読み込めました':'❌ 読み込めていません(通常フォントで表示中)'}});
</script>'''
open('web/demo.html', 'w').write(demo)

cmp_ = f'''<!doctype html><meta charset="utf-8"><title>15pt比較</title>
<style>{FACE}
body{{font:14px sans-serif;max-width:800px;margin:2em auto}}
.r{{font-size:15pt;line-height:2;border-bottom:1px solid #ddd}}
.n{{font-family:KN}}
small{{color:#888;display:block;font:12px/1 sans-serif;font-feature-settings:normal}}
</style>
<h2>すべて 15pt 指定</h2>
<div class="r" style="font-family:sans-serif"><small>通常フォント 15pt</small>{SAMPLE} ぁぃぅぇぉっ</div>
<div class="r n"><small>Komoji Neta 標準(約70%)</small>{SAMPLE} ぁぃぅぇぉっ</div>
<div class="r n" style="font-feature-settings:'smcp'"><small>Komoji Neta 小文字 smcp(約48%)</small>{SAMPLE} ぁぃぅぇぉっ</div>
<div class="r" style="font-family:sans-serif;font-size:10.5pt"><small>参考:通常フォント 10.5pt(=15ptの70%)</small>{SAMPLE}</div>
<div class="r" style="font-family:sans-serif;font-size:7.2pt"><small>参考:通常フォント 7.2pt(=15ptの48%)</small>{SAMPLE}</div>'''
open('web/compare15pt.html', 'w').write(cmp_)
print('demo written, embedded KB', len(B) * 3 // 4 // 1024)
