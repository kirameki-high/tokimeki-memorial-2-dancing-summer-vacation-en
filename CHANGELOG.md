# Changelog: Dancing Summer Vacation English translation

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
