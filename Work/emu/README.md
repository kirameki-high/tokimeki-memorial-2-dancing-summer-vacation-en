# Windowless test emulator (23 Dec 2026)

`Work/emu/run.sh "GAME.m3u" command command ...` loads OpenEmu's Mednafen core (x86_64, 1.26.1) without a window and runs about 300 frames a second. OpenEmu stays closed and its saves are not touched (memory cards start blank; set SUP=folder to keep them). The emulator core and BIOS are the ones OpenEmu uses. Not covered: OpenEmu's own window scaling, shaders and key setup.

Commands (one argument each, run in order; use absolute paths for files):
- A disc swap is `disc=2`; `auto` does it by itself when the game asks.
- `run=N` run N frames (60 = 1 second)
- `tap=BUTTON:hold:after` e.g. `tap=circle:6:300`; `mash=BUTTON:count:hold:after`. Buttons: up down left right triangle circle cross square l1 l2 r1 r2 start select
- `shot=FILE.png`; `save=FILE`, `load=FILE` (states); `disc=N`
- `peek=ADDR` prints the string there; `poke=ADDR:text` writes ASCII; `copyw=FROM:TO:BYTES` (addresses in hex, no 0x)
- `auto=FRAMES:SEED:IDLE:PREFIX:EVERY` presses Circle through the story, picks random choices, logs each text page (Shift-JIS) to PREFIX.txt, a screenshot every EVERY pages and at choices, stops after IDLE frames with no new text

Title to first scene: `run=2700 tap=start:6:200 tap=start:6:400 tap=start:6:300 tap=circle:6:300 tap=circle:6:300 tap=circle:6:300 tap=down:6:30 tap=circle:6:300` (name entry is now open), `mash=circle:8:6:40 tap=triangle:6:120` then `mash=circle:8:6:40 tap=triangle:6:120` (name あああ あああ, at "is this OK?"), then `tap=circle:6:200`.

Jump to any scene: at "is this OK?", `copyw=ADDR:80061544:8` with ADDR from `scenes.txt` puts that overlay in place of sMy816; then press Circle. The player name used in text is at 80070678.

A saved state holds the program that was in memory. After changing the main program, start again from boot instead of loading an old state.
`sheet.py OUT.png COLUMNS IMAGES...` makes a contact sheet at 4:3.

## Results, 23 Dec 2026 (DSV test4)
- All 76 story overlays jumped to and auto-played for about 4 minutes of game time each, random choices, one run each: no crash, no garbled text found. 3,963 of 9,856 distinct English lines were reached; the rest are later branches. Screenshots were sampled, not all viewed.
- A long wait with an empty box (sMa822, sMi827) is a dance sequence, not a hang.
- `%e` lines only show when the byte at 80070660 is 5 (EVS voice-name data loaded); that check is in the original code. Forced with `poke=80070660:$'\x05' poke=80073e68:Kenny`, the line shows correctly. An English player name also works: `poke=80070678:Ken` after the name is confirmed.
