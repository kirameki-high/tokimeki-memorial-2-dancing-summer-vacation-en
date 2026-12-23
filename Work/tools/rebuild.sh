#!/bin/zsh
# check every line, rebuild "DSV test4" from fresh copies of the originals, refresh the review page
cd "${0:A:h}/.."; python3 tools/checktr.py | grep -v 'lines, wid' | cut -c1-330
python3 tools/build.py | grep BIG && exit 1
P="$PWD/.."; O="DSV test4"; A=$(ls "$P"/Dancing*1\)/*/*Track\ 1\).bin); B=$(ls "$P"/Dancing*2\)/*/*Track\ 1\).bin)
cp -c -f "$A" "$O/DSV1-T1.bin"; cp -c -f "$B" "$O/DSV2-T1.bin"; chmod u+w "$O"/*
python3 tools/build.py "$A" "$B" "$O/DSV1-T1.bin" "$O/DSV2-T1.bin" | grep -E 'ok|BIG'
[[ "$(md5 -q "$A" "$B" | tr '\n' ' ')" == "0205ef86f46ab9c7b35071c5b9f254e2 a17bd1fd9075077682f84cef181a6f41 " ]] && echo originals unchanged || echo ORIGINALS DIFFER
python3 tools/review.py
