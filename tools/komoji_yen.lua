-- Komoji Neta: JIS配列の ¥| キーを「小文字モード」切り替えキーにする(macOS / Hammerspoon)
--   ¥ キー ......... 押すたびに 小文字モード ON/OFF
--   Shift+¥ ......... 通常どおり | (Cmd/Ctrl/Option との組み合わせも通常どおり)
--   ろ \_ キー ...... 何もしない
-- 小文字モード中の a-z / 0-9 は私用領域 U+E041〜 / U+E010〜(font/pua_map.json)で入力される。
-- 「ABC」などの英数入力のときだけ変換する(日本語入力中は変換しない)。
-- 使い方: Hammerspoon を入れて、アクセシビリティを許可し、このファイルの中身を ~/.hammerspoon/init.lua に追記して再読み込み。
local small = false
local YEN = 93  -- kVK_JIS_Yen

local function alertState()
  hs.alert.show(small and "小文字 ON" or "小文字 OFF", 0.6)
end

local function isAsciiSource()
  local id = hs.keycodes.currentSourceID() or ""
  return id:find("^com%.apple%.keylayout") ~= nil
end

local function toPUA(ch)
  if ch:match("^[a-z]$") then return utf8.char(0xE041 + ch:byte() - 97) end
  if ch:match("^[0-9]$") then return utf8.char(0xE010 + ch:byte() - 48) end
  return nil
end

komojiYenTap = hs.eventtap.new({ hs.eventtap.event.types.keyDown }, function(e)
  local f = e:getFlags()
  if e:getKeyCode() == YEN then
    if f.shift or f.cmd or f.ctrl or f.alt then return false end
    if e:getProperty(hs.eventtap.event.properties.keyboardEventAutorepeat) == 0 then
      small = not small
      alertState()
    end
    return true
  end
  if small and isAsciiSource() and not (f.cmd or f.ctrl or f.alt or f.shift) then
    local out = toPUA(e:getCharacters() or "")
    if out then
      hs.eventtap.keyStrokes(out)
      return true
    end
  end
  return false
end)
komojiYenTap:start()
