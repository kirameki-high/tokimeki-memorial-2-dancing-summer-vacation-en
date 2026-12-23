#!/bin/zsh
# en.sh NAME PICK SEED: on from route 53's last save (partner route) with these choices
S="${0:A:h}"; W="${0:A:h:h:h}"
rm -rf $S/sups/en$1; mkdir -p $S/sups; cp -R $S/sup0 $S/sups/en$1; mkdir -p $S/en; export PICK="$2"
PSX=$S/psx_v4 OVDIR=$S/ov6 SUP=$S/sups/en$1 "$W/emu/run.sh" "$W/menus/DSV menus7/DSV menus7.m3u" disc=2 load=$S/route6/st53 route=110000:$3:$S/en/$1:2 | grep -v '^shot'
echo "$1: $(grep -a "\[in" $S/en/$1.txt | sed "s/.*in //;s/.BIN.*//;s/]//" | uniq | tr "\n" " ") $(grep -ac stopped $S/en/$1.txt)"
