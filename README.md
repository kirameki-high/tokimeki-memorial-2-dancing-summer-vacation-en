# Tokimeki Memorial 2 Substories: Dancing Summer Vacation — PlayStation English patch

Tools, English script and notes for an unofficial English translation of *Tokimeki Memorial 2 Substories:
Dancing Summer Vacation* (ときめきメモリアル2 Substories Dancing Summer Vacation, Konami / KCE Tokyo, 2000,
PlayStation, two discs).

**Status (23 December 2026):** translated and in final testing. No patch has been released yet.

- In English: every scene (15,489 lines and choices), menus, memory card messages, name entry, the dance
  game's text and song titles, and the ending credits.
- Still in Japanese: the song lyrics and the game logo.
- About 20 staff names in the credits are best guesses. They are listed in [Work/menus/NOTES.md](Work/menus/NOTES.md).

The translation and tools were made with Claude (Anthropic), directed by Craig.

## Disclaimer

This is an unofficial fan project, not affiliated with, endorsed by or sponsored by Konami. *Tokimeki Memorial*
and all related names, characters and artwork belong to Konami Digital Entertainment.

This repository contains no disc images, BIOS files, pictures or Japanese script. You need your own copy of
the game. Only xdelta patches are ever released, never patched images.

## Which discs you need

The Japanese PlayStation version, both discs, as BIN/CUE images. Only Track 1 of each disc changes.

| Original Track 1 | Program | MD5 |
|---|---|---|
| Disc 1 | SLPM_865.49 | `0205ef86f46ab9c7b35071c5b9f254e2` |
| Disc 2 | SLPM_865.50 | `a17bd1fd9075077682f84cef181a6f41` |

## What is where

| Folder | Contents |
|---|---|
| `translations/` | The English script, one file per scene, one line per line of the game. Names and style are in `STYLE.md` |
| `handoff/` | Numbered notes (disc analysis, first build, narrow font, workflow), file lists, and tools that read the discs. Its `README.md` was written before translation began |
| `Work/tools/` | Checks the script, adds the narrow font, builds the discs and makes the patches |
| `Work/menus/` | Menu, name entry, dance game, song title and credits work. Start with `NOTES.md` |
| `Work/emu/` | Runs a build without a window for testing (macOS, uses OpenEmu's own emulator core and BIOS) |

The folder names match the working folder on purpose: the tools find each other by these paths.

## Building

You need Python 3.10 or newer and `python3 -m pip install -r requirements.txt`. The `.sh` scripts, the fonts used
for pictures and the test emulator need macOS. `make_patches.sh` needs `xdelta3`.

Put the two disc folders in the top folder, named `Dancing Summer Vacation (Japan) (Disc 1)` and `(Disc 2)`,
with the images one folder further down. Git ignores them, and the originals are never changed.

**1. Get the Japanese script out of your own Disc 1.** The checker and the builder need it.

```sh
python3 handoff/tools/extract.py "path/to/Disc 1 (Track 1).bin" Work/x1
python3 handoff/tools/dump_script.py Work/x1/BIN Work/x1/BIN2 Work/x1/BIN3 Work/x1/BIN4 > handoff/script_jp.tsv
```

**2. Check the translation.** This tests line widths, line counts, labels and choices, and writes
`translations/script_en.tsv`. It should end with `problems: 0`.

```sh
python3 Work/tools/checktr.py
```

**3. Build the script and font** onto copies of both Track 1 files:

```sh
python3 Work/tools/build.py ORIGINAL_1.bin ORIGINAL_2.bin COPY_1.bin COPY_2.bin
```

**4. Add the menus, pictures and credits.** `Work/menus/tools/build_menus.py SOURCE_BUILD NEW_BUILD` does this
from finished pictures and movies in `Work/menus/out/`, which are not in this repository because they contain
game artwork. `Work/menus/NOTES.md` says which tool makes each one.

**5. Make the patches** with `Work/tools/make_patches.sh "BUILD FOLDER" VERSION`. It writes a full patch and a
small one that leaves the credits movies in Japanese, and checks that each patch rebuilds its disc exactly.

Steps 1 to 3 were run from only the files in this repository and the original discs on 23 December 2026, and
every line read back correctly from the result. Steps 4 and 5 have only been run in the original working folder.

## Changing a line

Edit the scene's file in `translations/`, keeping the same number of lines, then run steps 2 to 5. `主役` stands for
the player's name and `%e` for the nickname, so leave both as they are. The rest of the rules are in
[translations/STYLE.md](translations/STYLE.md).
