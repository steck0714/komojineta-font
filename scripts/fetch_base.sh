#!/bin/sh
# ベースフォント(M PLUS 1p Regular, OFL)を取得する
set -e
mkdir -p src
curl -L -o src/MPLUS1p-Regular.ttf \
  https://raw.githubusercontent.com/google/fonts/main/ofl/mplus1p/MPLUS1p-Regular.ttf
