-- KomojiNeta: 打った英数字・記号を、選んだ大きさの文字にしてそのまま確定する
local ORDER = { "km_small", "km_mid", "km_big" }
local ACCEPTED, NOOP = 1, 2

local function current(ctx)
  for i, name in ipairs(ORDER) do
    if ctx:get_option(name) then return i end
  end
  return 1
end

return function(key, env)
  if key:release() then return NOOP end
  local ctx = env.engine.context

  if key:repr() == "Control+period" then
    local nxt = current(ctx) % #ORDER + 1
    for i, name in ipairs(ORDER) do ctx:set_option(name, i == nxt) end
    return ACCEPTED
  end
  if key:ctrl() or key:alt() or key:super() then return NOOP end

  local c = key.keycode
  if c < 0x21 or c > 0x7E then return NOOP end  -- スペースや矢印などはそのまま

  local size, out = current(ctx), c
  if size == 1 then
    out = 0xE000 + c - 0x20
  elseif size == 3 then
    out = 0xE200 + c - 0x20
  elseif c >= 0x41 and c <= 0x5A then
    out = 0xE400 + c - 0x41                      -- 中サイズの大文字
  end
  env.engine:commit_text(utf8.char(out))
  return ACCEPTED
end
