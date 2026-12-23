#!/bin/zsh
# p.sh COMMANDS...: run a build with no window (OpenEmu's own core and BIOS; OpenEmu's saves are not touched). GAME=path.m3u SUP=folder for its memory cards
D=${0:A:h}; cd $D
export DYLD_FRAMEWORK_PATH=/Applications/OpenEmu.app/Contents/Frameworks
G="${GAME:-$D/../DSV menus4/DSV menus4.m3u}"
./psx2 "${SUP:-$D/sup}" "$G" "$@" 2>&1 | grep -v 'Mednafen\]'
