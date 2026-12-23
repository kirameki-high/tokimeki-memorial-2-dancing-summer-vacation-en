# Changelog: Dancing Summer Vacation English translation

## v0.5.2 (23 December 2026)
- Background signs and the game logo (title screen and opening movies) are now in English. Wording: `Work/menus/SIGNS.md`.
- No story text changed since v0.5.1. A search of the program files found only song lyrics (kept in Japanese on purpose), an unused developer menu and one unused line still in Japanese.
- Patch sizes: full 82 MB and 81 MB; small 2.4 MB and 1.4 MB (v0.5.1 small was 0.7 MB and 1.2 MB).
- Checked: all 15,489 lines read back correctly on both discs; all four patches rebuild their disc exactly. All eight endings were reached, with credits and the return to the title screen (two full routes on v0.5.2, the others on v0.5.1, which has the same text). The test tool set some dance results and phone calls by itself. Every line the original game can show was seen on screen in English, some of them by forcing a scene to its unusual branch.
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
