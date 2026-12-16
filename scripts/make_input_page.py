#!/usr/bin/env python3
"""font/KomojiNeta.ttf を埋め込んだ、小文字入力ページ web/komoji_input.html を作る(iPhone / iPad / ブラウザ用)。"""
import base64
from fontTools import subset

cm = subset.load_font('font/KomojiNeta.ttf', subset.Options()).getBestCmap()
keep = [c for c in cm if c < 0x80 or 0x3000 <= c <= 0x30FF or 0xFF00 <= c <= 0xFF5F or 0xE000 <= c <= 0xE3FF]
o = subset.Options(); o.layout_features = ['*']; o.glyph_names = True
f = subset.load_font('font/KomojiNeta.ttf', o)
s = subset.Subsetter(o); s.populate(unicodes=keep); s.subset(f)
subset.save_font(f, '/tmp/KN-input.ttf', o)
B = base64.b64encode(open('/tmp/KN-input.ttf', 'rb').read()).decode()

PAGE = r'''<!doctype html>
<html lang="ja"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Komoji Neta 小文字入力</title>
<style>
@font-face{font-family:KN;src:url(data:font/ttf;base64,__B64__) format("truetype")}
:root{color-scheme:light dark}
body{font:16px -apple-system,sans-serif;max-width:720px;margin:1em auto;padding:0 1em}
textarea{width:100%;height:9em;font:28px/1.4 KN,monospace;box-sizing:border-box;padding:.5em}
button{font:inherit;padding:.6em 1em;margin:.3em .3em .3em 0;border-radius:.5em;border:1px solid #888}
#mode.on{background:#2a7;color:#fff;border-color:#2a7}
small{color:#888}
</style>
<h1>小文字入力</h1>
<p><button id="mode">小文字: OFF</button><button id="copy">コピー</button><button id="clear">消す</button></p>
<textarea id="t" autocapitalize="off" autocorrect="off" spellcheck="false" placeholder="英語キーボードで入力"></textarea>
<p><small>小文字: ONの間、半角の a-z / 0-9 が小さい文字になります。日本語キーボードの変換中は効きません(英語キーボードに切り替えて使います)。
外付けのJISキーボードなら ¥キーでも切り替わります(Shift+¥ は |)。他のアプリへ貼り付けて小さく見えるのは、そのアプリで Komoji Neta を使える場合だけです。</small></p>
<script>
const t = document.getElementById('t'), btn = document.getElementById('mode');
let small = false;
function toPUA(ch) {
  if (/^[a-z]$/.test(ch)) return String.fromCodePoint(0xE041 + ch.charCodeAt(0) - 97);
  if (/^[0-9]$/.test(ch)) return String.fromCodePoint(0xE010 + ch.charCodeAt(0) - 48);
  return null;
}
function setMode(v) { small = v; btn.textContent = '小文字: ' + (small ? 'ON' : 'OFF'); btn.classList.toggle('on', small); t.focus(); }
btn.addEventListener('click', () => setMode(!small));
t.addEventListener('beforeinput', e => {
  if (!small || e.inputType !== 'insertText' || !e.data || e.data.length !== 1) return;
  const out = toPUA(e.data);
  if (!out) return;
  e.preventDefault();
  t.setRangeText(out, t.selectionStart, t.selectionEnd, 'end');
});
t.addEventListener('keydown', e => {
  if (e.code === 'IntlYen' && !(e.shiftKey || e.ctrlKey || e.altKey || e.metaKey)) {
    e.preventDefault();
    if (!e.repeat) setMode(!small);
  }
});
document.getElementById('clear').addEventListener('click', () => { t.value = ''; t.focus(); });
document.getElementById('copy').addEventListener('click', async () => {
  try { await navigator.clipboard.writeText(t.value); } catch (_) { t.select(); document.execCommand('copy'); }
});
</script>
</html>
'''
open('web/komoji_input.html', 'w').write(PAGE.replace('__B64__', B))
print('wrote web/komoji_input.html, embedded KB', len(B) * 3 // 4 // 1024)
