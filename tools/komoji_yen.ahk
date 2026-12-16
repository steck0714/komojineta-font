; Komoji Neta: JIS配列の ¥| キーを「小文字モード」切り替えキーにする(Windows / AutoHotkey v2)
;   ¥ キー(sc07D) ...... 押すたびに 小文字モード ON/OFF
;   Shift+¥ ............. | (モードに関係なく)
;   ろ \_ キー(sc073) ... 何もしない(\ と _ のまま)
; 小文字モード中の a-z / 0-9 は私用領域 U+E041〜 / U+E010〜(font/pua_map.json)で入力される。
; 半角英数(IMEオフ)のときだけ変換する。日本語入力中は普通に打てる。表示には Komoji Neta が必要。
#Requires AutoHotkey v2.0
#SingleInstance Force

small := false

ImeOpen() {
    if !(hwnd := WinExist("A"))
        return false
    ime := DllCall("imm32\ImmGetDefaultIMEWnd", "Ptr", hwnd, "Ptr")
    return DllCall("user32\SendMessageW", "Ptr", ime, "UInt", 0x283, "Ptr", 5, "Ptr", 0, "Ptr")
}

ShowState() {
    ToolTip(small ? "小文字 ON" : "小文字 OFF")
    SetTimer(() => ToolTip(), -800)
}

ToggleSmall(*) {
    global small
    small := !small
    ShowState()
}

SendSmall(ch, *) {
    if ch >= "0" && ch <= "9"
        SendText(Chr(0xE010 + Ord(ch) - 48))
    else
        SendText(Chr(0xE041 + Ord(ch) - 97))
}

Hotkey("$sc07D", ToggleSmall)                      ; ¥キーだけ(ろキーは sc073 なので別物)
Hotkey("$+sc07D", (*) => SendText("|"))            ; Shift+¥ は常に |

HotIf (*) => small && !ImeOpen()
Loop 26
    Hotkey("$" Chr(96 + A_Index), SendSmall.Bind(Chr(96 + A_Index)))
Loop 10
    Hotkey("$" Chr(47 + A_Index), SendSmall.Bind(Chr(47 + A_Index)))
HotIf
