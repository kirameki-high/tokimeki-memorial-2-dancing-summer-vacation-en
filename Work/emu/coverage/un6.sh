#!/bin/zsh
# un6.sh SCENE FRAMES SEED [FLAGFILE] [FORCEFILE]: play a scene until its unseen lines have shown
S=${0:A:h}; cd $S; mkdir -p want; [[ -n $5 ]] && { export FORCE=$S/$5 WANT=$S/${5%.txt}.want } || export WANT=$S/want/${(U)1}.txt
PSX=$S/psx_v3 GAME="${S:h:h}/menus/DSV menus7/DSV menus7.m3u" ./ex.sh $1 $2 $3 ${IDLE:-3000} ${4:-fl2/${(U)1}.txt}
