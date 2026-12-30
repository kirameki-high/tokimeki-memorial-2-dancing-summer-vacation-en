# Changelog: Dancing Summer Vacation English translation

Version numbers follow semantic versioning (MAJOR.MINOR.PATCH), as Craig asked on 24 December 2026:
- PATCH (0.6.0 to 0.6.1): only fixes, such as spellings, wording or bugs.
- MINOR (0.6.0 to 0.7.0): something new in English, such as more pictures, or a new feature.
- MAJOR: 1.0.0 is the first finished release. After that, a new major number is for a change that breaks something for players, such as old saves.
- The number is the same on the patch folder, patch files, zip, read-me and this log. A published version is never changed; a fix gets a new number. Build folders keep their own names, listed under each version. v0.5 counts as 0.5.0.

## v0.7.2 (29 December 2026)
- Proofreading: 24 lines in 14 scenes corrected, where the English was mistranslated or unclear.
- New: the title screen shows the version number, under the logo. It comes from the `VERSION` file, and every build stamps it (`Work/menus/tools/stamp.py`).
- Checked: all 15,489 lines read back correctly on both discs; only the 14 scenes and the title picture differ from v0.7.1; the title screen and every corrected line seen in the emulator; all four patches rebuild their disc exactly.
- Not tested: a new full playthrough.
- Build: `Work/menus/DSV v0.7.2`. Checksums are in the README.txt beside each patch.

## v0.7.1 (24 December 2026)
- Fixed: with a plain controller (no vibration) the Options box was too narrow. "Load Game" and "Load EVS" were cut off and the volume bars stuck out. The original pads its volume lines with spaces to keep the box wide; the English ones now do the same. This bug was in every earlier version.
- Fixed: a stray arrow beside the button picture in the Volume and On/Off hints.
- No story text or pictures changed. Against v0.7.0 only the main program differs, on both discs.
- Tested for the first time in a second emulator, RetroArch's DuckStation core (2021 version): three full routes, two on v0.7.0 and one from power-on on v0.7.1, all to Hikari's ending with the disc change, credits and return to the title. Saving, loading, Extras, the dance game and the Album work there too.
- Checked: Options with both controller types; all 15,489 lines read back correctly on both discs; all four patches rebuild their disc exactly.
- Not tested: main Tokimeki Memorial 2 save data and EVS data, and a real console.
- Build: `Work/menus/DSV v0.7.1`, made from `Work/DSV test5`. Checksums are in the README.txt beside each patch.

## v0.7.0 (24 December 2026)
- The faint game logo on empty Album slots is now in English, drawn like the English logo on the title screen. It is one picture, `S_NOWPRI.BMP`, used for every empty slot.
- Includes the nine corrected names of v0.6.1. Craig chose to skip publishing v0.6.1 and go straight to this version.
- No story text changed. Against v0.6.1 only the 4 disc sectors that hold this picture differ, on each disc.
- Checked: all 15,489 lines read back correctly on both discs; all four patches rebuild their disc exactly; started from power-on; the disc change, Extras menu and empty Album pages seen in the emulator (Extras was opened with a shortcut, not by finishing the game).
- Build: `Work/menus/DSV v0.7.0`, made from `Work/DSV test5`. Checksums are in the README.txt beside each patch.

## v0.6.1 (24 December 2026, not published)
- Nine staff and company names in the ending credits corrected. Names and sources: `Work/menus/STAFF.md`. Readings that are still guesses are listed there too.
- Only the four credits movies changed (END, ENDKR, ENDMI, ENDMY, on both discs). The small patch keeps the Japanese credits, so it makes exactly the same discs as the v0.6.0 small patch.
- Memory card saves from the original Japanese version tested, and nothing needed fixing. Saves from 8/16 and 8/25, made with a name typed in Japanese, load with the name intact and play on to Hikari's and Kaori's endings and back to the title. Saving next to or over them works. The system file of a finished Japanese game opens Extras and the Album. The save list shows the date of such a save in Japanese until that slot is saved over. The first save was tested on the v0.6.0 build, whose program is the same.
- Still in Japanese in this version: the faint logo on empty Album pictures (done in v0.7.0).
- Checked: all 15,489 lines read back correctly on both discs; all four patches rebuild their disc exactly; started from power-on; credits seen with the new names.
- Build: `Work/menus/DSV v0.6.1`, made from `Work/DSV test5`. Checksums are in the README.txt beside each patch.

## v0.6.0 (23 December 2026)
- Background signs and the game logo (title screen and opening movies) are now in English. Wording: `Work/menus/SIGNS.md`.
- No story text changed since v0.5.1. A search of the program files found only song lyrics (kept in Japanese on purpose), an unused developer menu and one unused line still in Japanese.
- Patch sizes: full 82 MB and 81 MB; small 2.4 MB and 1.4 MB (v0.5.1 small was 0.7 MB and 1.2 MB).
- Checked: all 15,489 lines read back correctly on both discs; all four patches rebuild their disc exactly. All eight endings were reached, with credits and the return to the title screen (two full routes on v0.6.0, the others on v0.5.1, which has the same text). The test tool set some dance results and phone calls by itself. Every line the original game can show was seen on screen in English, some of them by forcing a scene to its unusual branch.
- Called v0.5.2 for a few hours before release; renumbered because the English pictures are new content. The files inside did not change.
- Build: `Work/menus/DSV menus7`, made from `Work/DSV test5`. Checksums are in the README.txt beside each patch.

## v0.5.1 (23 December 2026)
Craig asked for the characters to be checked against the Tokimeki Memorial wiki (tokimemo.fandom.com) and approved these two changes.
- **Godrilla is now Godriller**, Homura's favourite toy robot (ゴッドリラー). Why: the wiki uses this spelling, and the toy has a drill. 5 lines: 4 in `SSHOP.txt` (one of them a choice, stored twice) and 1 in `SHMEND.txt`.
- **Gray-chan is now Grey-chan**, Miyuki's favourite cartoon character (グレイちゃん). Why: the wiki uses this spelling. 1 line in `SMI823.txt`.
- Kept on purpose: Junichiro (wiki: Jun'ichirou) and Mei Ijuin (wiki: Ijuuin).
- Build tools: text is now packed in a fixed order (`Work/tools/build.py`, `Work/menus/tools/ddrtext.py`), so the same script always gives the same discs. This moves text around inside the files, so many files differ from v0.5 although only these 6 lines read differently.
- New tool: `Work/tools/readback.py` reads every story line back out of a finished build and compares it with the script.
- Checked: all 15,489 lines read back correctly on both discs; the changed lines, a new game and the dance game were run in the emulator; all four patches rebuild their disc exactly.
- Build: `Work/menus/DSV menus6`, made from `Work/DSV test5`. Checksums are in the README.txt beside each patch.

## v0.5 (23 December 2026)
First complete version: story, menus, name entry, dance game text, song titles and ending credits in English. Build: `Work/menus/DSV menus5`.
