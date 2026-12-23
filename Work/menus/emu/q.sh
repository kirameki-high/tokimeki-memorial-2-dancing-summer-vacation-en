#!/bin/zsh
# q.sh CMDS...: p.sh on the newest pictures build
D=${0:A:h}; GAME="${GAME:-$D/../DSV pics2/DSV pics2.m3u}" SUP=$D/supq $D/p.sh "$@"
