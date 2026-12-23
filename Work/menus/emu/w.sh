#!/bin/zsh
# w.sh PREFIX LOADSTATE CMDS... : every tap is followed by a screenshot; makes s/PREFIX.png
setopt nonomatch nocaseglob;P=$1;L=$2;shift 2;rm -f s/${P}_*.png;A=();i=10
for c in "$@";do A+=($c);[[ $c == (tap|run|mash)* ]]&&{A+=("shot=s/${P}_$i.png");i=$((i+1));};done
B=();[[ $L == - ]]||B=(load=s/$L)
./p.sh $B $A | grep -v '^shot';python3 -W ignore sheet.py s/$P.png 3 s/${P}_*.png
