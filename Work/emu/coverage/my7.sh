#!/bin/zsh
# my.sh SEED FRAMES PICK
S=${0:A:h}; F=""; for d in 819 820 821 822 823 824 825 826 827 828 829; do for a in 80073ebc 80073ebd 80073ebe 80073ebf 80073f5a 80073f5b 80073f5c; do F="$F|$d $a 1"; done; done
export RFLAGS="$F" PICK="$3"; sed "s/route=400000/route=$2/" $S/rt7.sh > $S/rt7_$1.sh; mkdir -p $S/route7; zsh $S/rt7_$1.sh $1
