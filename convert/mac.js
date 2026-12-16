// macOS 用(追加インストール不要)。使い方: osascript -l JavaScript convert/mac.js [small|std|big]
ObjC.import('Foundation');
function run(argv) {
  const size = argv[0] || 'small';
  if (!['small', 'std', 'big'].includes(size)) return 'small / std / big のどれかを指定してください';
  const app = Application.currentApplication();
  app.includeStandardAdditions = true;
  const script = $.NSProcessInfo.processInfo.arguments.js.map(a => a.js).find(a => a.endsWith('mac.js'));
  const dir = $(script).stringByDeletingLastPathComponent.js || '.';
  const load = name => {
    const s = $.NSString.stringWithContentsOfFileEncodingError(dir + '/../font/' + name, $.NSUTF8StringEncoding, null);
    const m = {};
    for (const [k, v] of Object.entries(JSON.parse(s.js))) m[String.fromCodePoint(+k)] = String.fromCodePoint(+v);
    return m;
  };
  const maps = { small: load('pua_map.json'), big: load('pua_big_map.json'), std: {} };
  const back = {};
  for (const m of [maps.small, maps.big]) for (const [k, v] of Object.entries(m)) back[v] = k;
  const out = Array.from(String(app.theClipboard()).normalize('NFC'), c => {
    const o = back[c] || c;
    return maps[size][o] || o;
  }).join('');
  app.setTheClipboardTo(out);
  return '変換しました: ' + size;
}
