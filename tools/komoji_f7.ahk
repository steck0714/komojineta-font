; 半角英数(IMEオフ)で英数字を打ったあと F7 を押すと、直前のひと続きを小文字にする
; Windows + AutoHotkey v2 用。表示には Komoji Neta が必要
#Requires AutoHotkey v2.0
#SingleInstance Force

buf := ""
ih := InputHook("V I1")
ih.OnChar := OnTyped
ih.KeyOpt("{Backspace}{Delete}{Enter}{Tab}{Escape}{Left}{Right}{Up}{Down}{Home}{End}{PgUp}{PgDn}", "N")
ih.OnKeyDown := (*) => Reset()
ih.Start()

OnTyped(hook, chars) {
    global buf
    buf := RegExMatch(chars, "^[0-9A-Za-z]+$") ? buf . chars : ""
}
Reset() {
    global buf := ""
}
ImeOpen() {
    if !(hwnd := WinExist("A"))
        return false
    ime := DllCall("imm32\ImmGetDefaultIMEWnd", "Ptr", hwnd, "Ptr")
    return DllCall("user32\SendMessageW", "Ptr", ime, "UInt", 0x283, "Ptr", 5, "Ptr", 0, "Ptr")
}

~LButton::Reset()
~RButton::Reset()

; 日本語入力中の F7(カタカナ変換)はそのまま
#HotIf buf != "" && !ImeOpen()
F7:: {
    global buf
    small := ""
    Loop Parse buf
        small .= Chr(0xE000 + Ord(A_LoopField) - 0x20)
    SendInput("{Backspace " StrLen(buf) "}")
    SendText(small)
    buf := ""
}
#HotIf

; Alt を押しながら英数字を打つと、その場で小文字になる(Alt+Shift+英字 は小さい A-Z)
; 半角英数(IMEオフ)のときだけ。この間、Alt+F などのメニュー操作は使えません
TypeSmall(code, *) {
    Reset()
    SendText(Chr(0xE000 + code - 0x20))
}
HotIf (*) => !ImeOpen()
Loop Parse "abcdefghijklmnopqrstuvwxyz" {
    Hotkey("!" A_LoopField, TypeSmall.Bind(Ord(A_LoopField)))
    Hotkey("!+" A_LoopField, TypeSmall.Bind(Ord(StrUpper(A_LoopField))))
}
Loop Parse "0123456789"
    Hotkey("!" A_LoopField, TypeSmall.Bind(Ord(A_LoopField)))
HotIf
