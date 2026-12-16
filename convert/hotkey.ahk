; Windows (AutoHotkey v2): 文字を選択して Ctrl+Alt+7=小 / 8=標準 / 9=大
#Requires AutoHotkey v2.0
^!7::Convert("small")
^!8::Convert("std")
^!9::Convert("big")

Convert(size) {
    old := ClipboardAll()
    A_Clipboard := ""
    Send("^c")
    if ClipWait(1) {
        RunWait('powershell -NoProfile -ExecutionPolicy Bypass -File "' A_ScriptDir '\windows.ps1" ' size, , "Hide")
        Send("^v")
        Sleep(500)
    }
    A_Clipboard := old
}
