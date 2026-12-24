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

More commands:
- `hex=ADDR:BYTES` writes raw bytes in memory order (a MIPS word goes in lowest byte first); `ram=FILE` saves memory.
- `route=...` and `until=...` play a full route; `explore=FRAMES:SEED:IDLE:PREFIX:ENTRY:FLAGFILE:BASESTATE` plays one scene again and again from a state at "is this OK?", tries every option of every menu, and gives each fresh start random story flags. FLAGFILE lines are `address size value value ...`; repeat a line to make it nearly certain, the last one wins. `SKIPDANCE=20` in the environment leaves most dances early, so more story is played.
- Scripts for this are in `coverage/`: `ex.sh` (one scene), `flags2.py` (which flags a scene reads), `ana.py` (lines seen), `un.py SCENE` (unseen lines), `gate.py SCENE` (which flags stand in front of unseen lines), `reach.py v` (unseen lines, split into reachable and dead code), `pdisc.py` (test disc with a condition forced). Run them from inside `coverage/`. The `.sh` scripts also need files that are not in the repository because they hold game data, so make your own: `s5` (a state saved at "is this OK?"), `sup0` (a folder of blank memory cards), `ov6/` (the scene files of the build), `route6/st41` and `route6/st53` (states saved during full routes), `ddr64` (the first 64 bytes of the dance game's scene file, used to notice when a dance starts; `DDR64=FILE` names another place), and `psx_v3` and `psx_v4` (compiled from `../psx.m`).
- Useful addresses: 8006fd84 date (816 to 829, 2 bytes), 8006fd86 time of day, 8006fd98 result of the last dance, 80070684 last choice or scene step, 8001ac58 the "who should I call?" picker (its answer also goes to 80070684: 5 Homura, 11 Takumi, 12 Jun).

## Results, 23 Dec 2026, afternoon (DSV menus5)
- One full route to Hikari's ending, English credits and back to the title: passed.
- All 76 story overlays played with many flag combinations: 9,650 of 9,851 distinct lines (98%) came up in English. No crash and no wrong text. "Stops" were only the opening movie, and the endings, which stay black after the credits because a jumped-to scene still sits in slot 80061544. With `hex=80061544:d0040180648a0980` after the jump, the Hikari, Kaori, Miho and Miyuki endings all return to the title. Endings need `disc=2` first.
- The other 201 lines pass the automatic check (width, characters, labels) but were not seen; at least 34 of them sit in code the original game never runs.
- Some choices are cut in the original and show as a blank row (sMy816 "Don't go", sMi822 and sMi826 option 2). With the condition forced they show and play correctly.

## Results, 23 Dec 2026 (DSV test4)
- All 76 story overlays jumped to and auto-played for about 4 minutes of game time each, random choices, one run each: no crash, no garbled text found. 3,963 of 9,856 distinct English lines were reached; the rest are later branches. Screenshots were sampled, not all viewed.
- A long wait with an empty box (sMa822, sMi827) is a dance sequence, not a hang.
- `%e` lines only show when the byte at 80070660 is 5 (EVS voice-name data loaded); that check is in the original code. Forced with `poke=80070660:$'\x05' poke=80073e68:Kenny`, the line shows correctly. An English player name also works: `poke=80070678:Ken` after the name is confirmed.

## Results, 23 Dec 2026, evening (DSV menus6, v0.5.1)
Changed scenes (sShop, sMi823, sHmEnd), a new game from boot and the dance game (from sAs818) run in English. `python3 Work/tools/readback.py "Work/menus/DSV menus6"` found all 15,489 lines right on both discs.

## Added 23 Dec 2026, evening
Environment variables for `run.sh`: `PSX=FILE` another emulator binary; `OVDIR=FOLDER` names overlays in the log; `FORCE=FILE` lines of `address word` patched into the loaded scene; `WANT=FILE` stops and takes a picture when all these lines have shown (use 主役 for the player's name); `PICK="text|text"` menu options to prefer; `RFLAGS="day address value|..."` story flags to set on a day of a route.
Scripts in `coverage/`: `rt.sh SEED` (random full route), `steer.sh`, `my.sh SEED FRAMES PICK` (full route with chosen options and good dance results), `fw.sh NAME FLAG SEED` (from 27 August to a phone-call ending, from `route6/st41`), `en.sh` (from `route6/st53`, the evening of the fireworks on Miyuki's route), `un6.sh` with `force/` (forces a branch to show an unseen line), `menus.py LOG` (menus and picks), `d.py`, `xref.py`.
- How the endings are chosen: 80073ec4 is 3 when no partner is promised (set in sChange), 1 or 2 for the two partner routes (set in sMi821 by "Because I like Kotobuki-san"). Phone-call flags for 27 August: Akane 80073fb2, Hikari 80073f1c, Homura 80073fe4, Kaedeko 8007407a, Kotoko 80073f4e.
- To show a memory card message: `hex=8002793c:NN001024` forces message NN.

## Results, 23 Dec 2026, evening (DSV menus6, same text as v0.6.0)
- 12 random full routes from the name screen to the title: all passed, all with Hikari's ending. Steered: Kaori, Miyuki, Kotoko as full routes; Akane, Hikari, Homura, Kaedeko, Kotoko from 27 August on.
- All memory card messages shown, including failed save, load and format: English and inside their boxes.
- Unseen lines down from 201 to 34, all in code the original never runs. Every line the game can show has now been seen in English (some with a branch forced). No text needed fixing.
- On v0.6.0 (DSV menus7): start from power-on, one random full route (Hikari) and one steered full route to Miho's ending, all back to the title: passed. That makes all eight endings.

## Results, 24 Dec 2026: Japanese memory card saves (v0.6.0 and v0.6.1)
- Passed: a save from 8/16 (played to Hikari's ending on v0.6.0) and one from 8/25 (to Kaori's ending on v0.6.1), saving beside and over a Japanese save, Extras and Album from a finished Japanese game's system file. Name used: surname 以い企, given name ソ噌そ (its first letter ends in the byte 5C). Not tested: EVS and main-game data.
- To move a card between builds, rename its `.0.mcr`/`.1.mcr` files to the new playlist name. After loading, check the name (80070670, 80070678) and date (8006fd84) before trusting a run: a missed key press starts a new game instead.
- `PICK` and `until` compare as Shift-JIS, and the disc swap is also recognised in the original Japanese game, so `route` works there.

## Second emulator, 24 Dec 2026: DuckStation (RetroArch core)
`psx` can also drive a libretro core with the same commands: `LR=/path/duckstation_libretro.dylib LRSYS=FOLDER SUP=CARDS run.sh GAME.m3u ...`. LRSYS holds the BIOS as `scph5500.bin`. `LROPT="key=value;..."` changes core options, `LRLOG=1` shows the core's log. It uses the software renderer, a plain controller (no vibration, unlike the OpenEmu core), its own saved states, and cards named `NAME_1.mcd` (same format as `.mcr`).
- Passed on v0.7.0: name entry, save and reload, two full routes to Hikari's ending with the disc change, dances, credits and return to the title.
- Found there: the Options box was too narrow with a plain controller. Fixed in v0.7.1.
- Passed on v0.7.1: Options with both controller types, Extras, one song in the dance game, Album. One full route from power-on to Hikari's ending and back to the title.
- An empty Record screen shows no song titles in the Japanese original either.
