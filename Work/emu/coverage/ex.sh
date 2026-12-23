#!/bin/zsh
# ex.sh NAME FRAMES SEED IDLE
S="${0:A:h}"; W="${0:A:h:h:h}"
a=$(grep -i "^$1 " "$W/emu/scenes.txt"|cut -d' ' -f2); mkdir -p $S/r/$1 $S/sups; cp -R $S/sup0 $S/sups/$1_$3
SUP=$S/sups/$1_$3 "$W/emu/run.sh" "${GAME:-$W/menus/DSV menus7/DSV menus7.m3u}" explore=$2:$3:$4:$S/r/$1/s$3:$a:$S/${5:-fl2/${(U)1}.txt}:$S/${6:-s5} | grep -v '^shot'
rm -rf $S/sups/$1_$3
