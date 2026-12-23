#!/bin/zsh
# step.sh NAME SUP STATE CMDS: shot after each command
S="${0:A:h}"; W="${0:A:h:h:h}"; cd $S
N=$1;U=$2;L=$3;shift 3;rm -rf step/$N;mkdir -p step/$N;A=();i=100;for c in "$@";do A+=("$c");[[ $c == (tap|run|mash)* ]]&&{A+=("shot=$S/step/$N/$i.png");i=$((i+1));};done
SUP=$S/$U "$W/emu/run.sh" "$W/menus/DSV menus7/DSV menus7.m3u" load=$S/$L $A | grep -v ^shot; python3 "$W/emu/sheet.py" step/$N.png 5 step/$N/*.png
