# Menus, pictures and movies (23 Dec 2026)

Everything here is separate from the scene script and `DSV test4`, which is only read. Built as `Work/menus/DSV menus4` (test4 plus English menus, dance game text, name entry and song titles; lower numbers are earlier builds). **Checked in the emulator core, 23 Dec 2026** (see the end). The original discs are unchanged (Track 1 checksums rechecked).

## Done
- Main program text: `exe_en.tsv` -> `tools/exetext.py`, applied after `Work/tools/textpatch.py`. Save, load, format, options, disc-swap prompts, map labels, phone book names, date line, save-slot dates. References are rewritten; 468 bytes of old text space are left.
- Title menu: S_START01-03.TML -> `tools/titlemenu.py`. Pictures: S_SYSTEM.BMP and S_CAUTION.BMP -> `tools/pictures.py`. Output is in `out/`, same sizes as the originals.
- Build: `python3 -W ignore Work/menus/tools/build_menus.py "Work/DSV test4" "Work/menus/DSV menus2"` from the game folder. It checks that only its own sectors differ from the source build.
- Dance game text (BIN/TOKIDDR.BIN): `ddr_en.tsv` -> `tools/ddrtext.py`, data only, no code change. Warning, how-to-play, cheer and arrow lines, song titles. Title-screen safety strip (CDROM1/YAM_D/TITLE.TPM): `tools/ddrtitle.py` -> `out/TITLE.TPM`.

## Findings
- Dance game drawing: 800cbfe8 (flag 0x8000) takes kanji from the BIOS (16 px) and one-byte letters from the game's own 8 px font at the right of CDROM1/WAT/FONT/FONT.TPM: A-Z a-z 0-9 ! ? . - % ' and space. No comma or colon. `#` draws a double exclamation mark.
- How-to-play lines are revealed two bytes at a time into 32-byte buffers (800d45b8), so they need an even length and at most 30 letters. Voice sets: 0 default, 1 Miyuki, 2 Kaori, 3 and 4 the twins (identical in Japanese, kept identical).
- Left in Japanese in TOKIDDR.BIN: the song lyrics (80098200-80098e74) and the developers' debug menu (8009ad44-8009af48).
- TML (decoded): `TML0`, u32 size, pages, layers, first page offset, layer table offset; page offsets at 0x20. Pages are 8-bit TIMs, only the first has a palette. Layer = name offset, count, data offset. Sprite = 12 bytes: end-of-picture mark (2), page, u, v, w, h, x16, y16, x; list ends with FFFF. `tools/tmlr.py` draws them.
- Text drawn by 80019700 / 800198b4 (window titles, hints) and 8001ac58 (phone book) is one 16 px cell per letter; ASCII is widened by the game. The first six phone book names have 8 cells. The name-entry grid (80019a34) skips ASCII, so it needs full-width letters.
- The disc-swap prompts and save-card titles are copied by fixed length, so they must stay in their own slots.
- 134 background scenes checked: Japanese only on shop signs. Left alone.
- S_CAUTION's clean background comes from the wordless copy in TITLE.TPM.

## Movies
- OPEN and OPEN2 have identical pictures and different sound. No Japanese on screen except the logo.
- END, ENDKR, ENDMI, ENDMY: 100 s each, 272x192, 15 fps, scrolling Japanese credits burned into the picture, with different artwork behind. Checked at one frame a second. The sound was not listened to.

## Left
1. (done in menus5) Ending credits.
2. Seen in the emulator since (23 Dec 2026, afternoon), all fine: dance cheer lines, records and rankings with scores, a filled Album, formatting a card, a full card. Still not seen: the "load/save/format failed" messages, which need a card failure.

## menus3 (23 Dec 2026)
- Name entry: `tools/nameentry.py`, run after textpatch and exetext. New code at 80024ff4-800255ec (3 bytes left), prompt buffer 80010ed8. One ASCII byte per letter, 6 letters per name; surname 80070678, given name 80070670. The limit comes from the 8-byte save fields.
- Message boxes are sized by byte length (length/2 x 16 px) and the button icon covers the last 16 px, so `exetext.py` pads messages with spaces. Titles and save-list cells are one letter per 16 px cell: period of day has 4 cells ("Late", not "Night"), empty slots show "(New)".
- Dance game song list hints (only on Disc 2, CDROM2/YAM_D/SELECT_M.TPM): `tools/ddrselect.py` -> `out/SELECT_M.TPM`. Disc 2 files are in `x/cd2`.
- Seen working: title menu, options, system data question, name entry, first scene, story dance, save, overwrite question, load from a fresh boot (name comes back), disc swap, Extras menu, dance game warning, title, menu, options, song list and play, empty Album.
- Seen later, see point 2 above: cheer lines, records, rankings, filled Album, formatting. Not seen: messages for a failed load, save or format.
- Left in Japanese: song title banners (SELECT_M.TPM items 9-15, RECORD.TPM, DEMO.TPM), song lyrics, movie credits, the Japanese game logo.
- About 10 of 3,424 lines with the player's name pass 448 px with a 6-letter surname such as Tanaka, and are cut at the edge.
- Emulator: `emu/seq.sh PREFIX STATE CMDS` makes a contact sheet, one shot per command. After `disc=2` the driver waits in real time, which the core needs. To reach Extras without finishing the game: load `s/T` (title menu), `hex=80010514:244c0180`, start a game and finish name entry. It then asks for Disc 2 and opens Extras.

## menus4 (23 Dec 2026)
- Built on the test4 rebuilt after 01:24 (33 shortened name lines), so the note above about lines over 448 px is out of date.
- Song titles: `tools/songpics.py` (run `tools/ddrselect.py` first) -> `out/cd2/`, copied to CDROM2 by `build_menus.py`. It covers WAT/BG/TTL_*.TPX, the same pictures inside WAT/BG/<song>.TPX (In a Spring Breeze has two extra faint copies), SELECT_M, RECORD and DEMO. `tools/lzopt.py` is a tighter packer for the same format.
- Leave the dance game title idle to see how to play, ranking, the attract screen and a demo dance.
- The dance font's g, p, q, y have no room below the line, so they sit high. That is the original font.
- Screenshot names: macOS ignores case, so `a_10.png` and `A_10.png` are the same file.

## menus5 (23 Dec 2026): ending credits in English
- END, ENDKR, ENDMI, ENDMY sit on both discs with identical content. `build_menus.py` writes `out/mov/*.STR` into both, video sectors only, keeping each disc's own sector addresses.
- Every movie is 11 still pictures with hard cuts, a fade in and a fade out, so each picture was rebuilt from frames where no text covered it. Nothing was painted by hand.
- Steps (work files in `x/mov`): `tools/credscroll.c` (scroll position per frame, NAME.o3), `tools/credmask.c` (text mask, joined across movies into NAME.m1), `tools/credplate.c STR m1 o3 NAME` (clean pictures and fades), `tools/credtext.py` (the English text and its layout: edit names here, run in `x/mov`), `tools/credenc.c d1_NAME.STR NAME ../../out/mov/NAME.STR` (draws and encodes into the same sectors). `tools/mdec.h` is the video decoder/encoder; it reproduces all 6,000 original frames bit for bit.
- To change a name: edit credtext.py, run it in `x/mov`, run credenc for the four movies, then build_menus.
- END scrolls slightly faster, and its lines sit up to 24 px lower than in the others.
- Checked: ffmpeg decodes the new files; all four play through in the emulator (played in place of the opening by changing the file name at 800701c4 in memory). Not reached by finishing a route.
- Name sources: cast from Japanese Wikipedia; songwriters from squareenixmusic.com's page for this game's soundtrack.
- Staff readings: sources, corrections and remaining guesses are in `STAFF.md`.

## Release v0.5 (23 Dec 2026)
Patches made from `DSV menus5` with `Work/tools/make_patches.sh "Work/menus/DSV menus5" v0.5`, in `Patches/v0.5` (full) and `Patches/v0.5 small` (credits movies left as in the original). All four rebuild their disc exactly. Checksums are in each README.txt. xdelta3 with a 1 GB window takes over 14 minutes and swaps; 128 MB takes about a minute and gives the same size.

## Release v0.5.1 (23 Dec 2026)
Patches made from `DSV menus6` (built from `Work/DSV test5`), in `Patches/v0.5.1` and `Patches/v0.5.1 small`. `rebuild.sh` now writes `DSV test5`. What changed and why is in `CHANGELOG.md`.

## Signs and logo in English (23 Dec 2026, evening): `DSV pics2`
- Built from `Work/DSV test5`, so v0.5.1 plus pictures. `DSV pics1` is an earlier try of the same and can be deleted.
- To include it in any build: just run `tools/build_menus.py SOURCE TARGET`. It picks up `out/*.BMP` and `out/*.TML` (48 scene/Album pictures, E_HM000, E_MY017, S_START00) and `out/mov/OPEN.STR`, `OPEN2.STR` (Disc 1 only).
- Signs: `tools/signs.py [NAME...]` with the wording and coordinates in `tools/signjobs.py`. Run in `Work/menus`. Size and palette stay as they were.
- Logo: `tools/logo.py` (title screen, `out/S_START00.TML`). For the openings: in `x/mov`, `openenc OPEN.STR avg oldlogo.yuv`, then `python3 tools/logo.py movie` in `Work/menus`, then `openenc OPEN.STR logo.raw ../../out/mov/OPEN.STR` and the same for OPEN2 (`tools/openenc.c`; compile with `clang -O2 -w`). It changes 73 frames at the end (1276-1348); all other video is untouched.
- Checked in the emulator: both openings to the end (OPEN2 by writing its disc position 81130300 over OPEN's at 8000935c after about 900 frames), title screen, title menu, and all 48 pictures shown inside a scene (by swapping the file entry of M247_03A1 in memory; see `emu/bg.sh`). E_MY017 and E_HM000 were seen by playing sMy8162 and sHm818 through the dance. State `emu/s/k3s` is the "All right?" question, the right place for scene jumps.
- Readings that are guesses: Madarao Highlands (真多羅尾高原駅), Mishina Beach (三品海岸駅).
- Left in Japanese: the 大 crest on the diner curtain, print too small to read (train adverts, station boards, body of the arcade poster, two stalls in D203_06N2, the shrine pedestal, a flower board), the cut-off letters in M255_01A2, the lucky cat's coin, the small Album thumbnails, pictures the game never uses, lyrics.

## Release v0.6.0 (23 Dec 2026)
Patches made from `DSV menus7` (built from `Work/DSV test5`; the same discs as `DSV pics2`), in `Patches/v0.6.0` and `Patches/v0.6.0 small`: v0.5.1 plus the pictures. The small patch keeps the Japanese credits but has the English logo in the openings. Log in `CHANGELOG.md`. First named v0.5.2. How to number the next version is at the top of `CHANGELOG.md`.

## Staff names corrected (24 Dec 2026, after v0.6.0)
Watashiba, Niide (twice) and Niisato changed in `tools/credtext.py`; the four ending movies in `out/mov` were re-encoded. About 135 frames differ in each. The v0.6.0 versions are in `out_v060_mov`. All four played in the emulator. Not in any release yet.
Second round the same day, from the MobyGames list: Studio Foma, Denrakusha, Sakemi, Masayoshi Takahashi, Harashinai, Hitomi Saito. Movies re-encoded again and played to the end in the emulator; these are the ones for v0.6.1.

## Release v0.6.1 (24 Dec 2026)
Patches made from `Work/menus/DSV v0.6.1` (built from `Work/DSV test5`), in `Patches/v0.6.1` and `Patches/v0.6.1 small`. Against v0.6.0 only the four credits movies differ, on both discs; the small patch makes the same discs as v0.6.0 small. Japanese memory card saves tested, see `CHANGELOG.md`. Known leftover: the Japanese logo on empty Album pictures.

## Release v0.7.0 (24 Dec 2026)
English logo on empty Album slots: `tools/nowpri.py` (run in `Work/menus`) writes `out/S_NOWPRI.BMP`, and `build_menus.py` picks it up. It fits the Japanese title logo to the old picture for place and fading, then draws the English letters there. Patches from `Work/menus/DSV v0.7.0` in `Patches/v0.7.0` and `Patches/v0.7.0 small`. The full build ran with an almost final picture; the final one was then written over it in both discs (a rebuild gives the same result). Screenshot: `album-v0.7.0.png`.

## Release v0.7.1 (24 Dec 2026)
Options menu fixes in `exe_en.tsv` (hints start with three wide spaces, where the button picture goes) and `tools/exetext.py` (volume lines padded to the original length: the box is as wide as its longest line, and the vibration line is only there with a DualShock). Patches from `Work/menus/DSV v0.7.1`.

## Version on the title screen (from v0.7.2, 29 Dec 2026)
`tools/stamp.py` draws `v` plus the text of the `VERSION` file (main folder) under the right end of "Dancing Summer Vacation". `build_menus.py` calls it on every build, so raise `VERSION` before building. It uses the empty lower part of the subtitle sprites in S_START00.TML; `out/S_START00.TML` itself has no number.
