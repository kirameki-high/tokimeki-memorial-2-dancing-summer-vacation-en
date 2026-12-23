#!/bin/zsh
# steer.sh SEED KIND
case $2 in
 miho) export PICK="Enter with her|This might be a chance|Promise to find her|Ask Shirayuki|You must really love|I'd do it for anyone";;
 kaori) export PICK="Enter with her|Promise to find her|Ask Yae|want to go to the fire|You'll be fine";;
 miyuki) export PICK="Enter with her|Practice, practice|That's not like you|Tell her to find|Keep going";;
 akane) export RFLAGS="827 80073fb2 1";; hikari) export RFLAGS="827 80073f1c 1";; homura) export RFLAGS="827 80073fe4 1";; kaedeko) export RFLAGS="827 8007407a 1";; kotoko) export RFLAGS="827 80073f4e 1";;
esac
echo "$2 $(${0:A:h}/rt.sh $1)"
