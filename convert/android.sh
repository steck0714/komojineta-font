#!/bin/sh
# Android(Termux)用。準備: pkg install python termux-api と Termux:API アプリ
# 使い方: sh convert/android.sh [small|std|big]
exec python "$(dirname "$0")/linux.py" "$@"
