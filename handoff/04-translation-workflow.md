# 04 Translation workflow (22 Dec 2026)

- One text file per overlay: `translations/<OVERLAY>.txt`, one English line per row of `script_jp.tsv` in the same order. Names and style: `translations/STYLE.md`.
- `Work/tools/checktr.py` checks widths, line counts, labels, choice numbers, and writes `translations/script_en.tsv`.
- `Work/tools/build.py` (no arguments) checks that overlays fit; with ORIG_D1 ORIG_D2 OUT_D1 OUT_D2 it builds both discs. It reuses freed Japanese string slots, then adds the rest after the overlay's end, within its last sector.
- Done: every scene file (all 75 overlays with text, 15,489 of 15,489 rows). Still to do: name entry, main program messages, picture text, credits. Built as `Work/DSV test4`, run in OpenEmu's Mednafen core on 23 Dec 2026 (see `Work/emu/README.md`). `Work/tools/review.py` writes the side-by-side page `translations/review.html`.
- Room is tight: English fills nearly all freed space, so some overlays will need to grow past their last sector (move the file; untested).
- Many scenes repeat whole conversations. Draft with `@OTHER a b n` lines and run `Work/tools/expand.py`, which copies the earlier English only where the Japanese is identical.
- `Work/tools/rebuild.sh` checks every line, rebuilds `DSV test4` from fresh copies, confirms the originals are unchanged and refreshes the review page. Overlays whose English does not fit with 4-byte aligned strings are packed without padding (SMI826 so far); the only reader is the BIOS strcpy, which copies byte by byte.
- `Work/tools/tm.py NAME` prints only the lines of a new overlay that are not already translated elsewhere; `tm.py -w DIR NAME` merges the new English with the reused lines.

**Name width (23 Dec 2026):** names can have 6 letters in the combined build, so `checktr.py` keeps 78 px free wherever 主役 appears (McCown = 68, Tanaka = 57). Only names such as WWWWWW (96) could still be cut. 33 lines were shortened for this and test4 was rebuilt. The build to play is the newest one in `Work/menus`, made on top of test4.
