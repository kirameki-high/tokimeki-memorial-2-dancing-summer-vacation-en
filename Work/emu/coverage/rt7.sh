#!/bin/zsh
# rt.sh SEED: one full route from the name screen
S="${0:A:h}"; W="${0:A:h:h:h}"
rm -rf $S/sups/r7t$1; mkdir -p $S/sups; cp -R $S/sup0 $S/sups/r7t$1; mkdir -p $S/route7
PSX=${PSX:-$S/psx_v4} OVDIR=$S/ov6 SUP=$S/sups/r7t$1 "$W/emu/run.sh" "$W/menus/DSV menus7/DSV menus7.m3u" load=$S/s5 tap=circle:6:120 route=400000:$1:$S/route7/r$1:1:$S/route7/st$1 | grep -v '^shot'
echo "$1: $(grep -a "\[in" $S/route7/r$1.txt | sed "s/.*in //;s/.BIN.*//;s/]//" | uniq | tr "\n" " ")"
