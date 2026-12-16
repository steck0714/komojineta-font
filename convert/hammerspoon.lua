-- macOS (Hammerspoon): 文字を選択して Ctrl+Option+7=小 / 8=標準 / 9=大
-- ~/.hammerspoon/init.lua に追記する。下のパスは自分の置き場所に直す
local dir = os.getenv("HOME") .. "/komojineta-font/convert"

local function convert(size)
  local old = hs.pasteboard.getContents()
  hs.pasteboard.clearContents()
  hs.eventtap.keyStroke({"cmd"}, "c")
  hs.timer.doAfter(0.3, function()
    if hs.pasteboard.getContents() then
      hs.execute(string.format('/usr/bin/osascript -l JavaScript "%s/mac.js" %s', dir, size))
      hs.eventtap.keyStroke({"cmd"}, "v")
    end
    hs.timer.doAfter(0.5, function() if old then hs.pasteboard.setContents(old) end end)
  end)
end

for key, size in pairs({["7"] = "small", ["8"] = "std", ["9"] = "big"}) do
  hs.hotkey.bind({"ctrl", "alt"}, key, nil, function() convert(size) end)
end
