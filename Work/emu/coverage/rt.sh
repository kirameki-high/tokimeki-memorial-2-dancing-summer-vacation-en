#!/bin/zsh
S="${0:A:h}"; W="${0:A:h:h:h}"
mkdir -p $S/sups $S/route; cp -R $S/sup0 $S/sups/rt$1; SUP=$S/sups/rt$1 "$W/emu/run.sh" "$W/menus/DSV menus5/DSV menus5.m3u" load=$S/s5 tap=circle:6:120 route=700000:$1:$S/route/r$1:1:$S/route/st$1 | grep -v '^shot'
