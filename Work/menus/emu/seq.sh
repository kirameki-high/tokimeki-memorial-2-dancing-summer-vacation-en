#!/bin/zsh
# seq.sh PREFIX STATE CMDS...: like w.sh, but a shot after every command; s/PREFIX.png
setopt nonomatch nocaseglob;P=$1;S=$2;shift 2;rm -f s/${P}_*.png;A=();i=10
for c in "$@";do A+=($c);[[ $c == (tap|run|mash)* ]]&&{A+=("shot=s/${P}_$i.png");i=$((i+1));};done
./p.sh load=s/$S $A | grep -vc '^shot';ls s/${P}_*.png | wc -l;python3 -W ignore sheet.py s/$P.png 4 s/${P}_*.png
