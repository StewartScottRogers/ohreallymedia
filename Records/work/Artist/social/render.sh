#!/bin/sh
# Renders each card to a 1280x640 PNG with headless Microsoft Edge. Run from this folder: sh render.sh
edge="/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
here=$(pwd -W 2>/dev/null || pwd)
for f in surly surl curl snippy snip scowly scowl; do
  printf '<!doctype html><html><body style="margin:0;overflow:hidden;background:#000"><img src="%s.svg" width="1280" height="640" style="display:block"></body></html>' "$f" > "_$f.html"
  "$edge" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --window-size=1280,640 \
    --screenshot="$here/$f.png" "file:///$here/_$f.html" >/dev/null 2>&1
  rm -f "_$f.html"
done
