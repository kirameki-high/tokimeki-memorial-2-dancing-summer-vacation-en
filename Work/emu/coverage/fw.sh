#!/bin/zsh
# fw.sh NAME FLAG SEED: from the evening of 8/27, with this girl's phone call set, on to her ending
S=${0:A:h}; W="${0:A:h:h:h}"
mkdir -p $S/fw $S/sups; rm -f $S/fw/$1.txt; cp -R $S/sup0 $S/sups/fw$1; export PICK="Go home|Sure, let's go together|Go to bed" RFLAGS="827 80073fb2 0|827 $2 1"
PSX=$S/psx_v4 OVDIR=$S/ov6 SUP=$S/sups/fw$1 "$W/emu/run.sh" "$W/menus/DSV menus7/DSV menus7.m3u" disc=2 load=$S/route6/st41 route=70000:$3:$S/fw/$1:2 | grep -v '^shot'
echo "$1: $(grep -a "\[in" $S/fw/$1.txt | sed "s/.*in //;s/.BIN.*//;s/]//" | uniq | tr "\n" " ") $(grep -ac stopped $S/fw/$1.txt)"
