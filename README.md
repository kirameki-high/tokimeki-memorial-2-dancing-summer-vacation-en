# Tokimeki Memorial 2 Substories: Dancing Summer Vacation — PlayStation English patch

Tools, English script and notes for an unofficial English translation of *Tokimeki Memorial 2 Substories:
Dancing Summer Vacation* (ときめきメモリアル2 Substories Dancing Summer Vacation, Konami / KCE Tokyo, 2000,
PlayStation, two discs).

**Version 0.7.2 (29 December 2026).** The whole game is translated. Get the patches from the
[Releases](https://github.com/kirameki-high/tokimeki-memorial-2-dancing-summer-vacation-en/releases) page.
What changed in each version, and how versions are numbered, is in [CHANGELOG.md](CHANGELOG.md).

- In English: every scene (15,489 lines and choices), menus, memory card messages, name entry, the dance
  game's text and song titles, background signs, the game logo and the ending credits.
- The small patch leaves the credits in Japanese. They are a video, and redrawing them makes the full patch
  about 80 MB a disc instead of 1 to 3 MB.

| | |
|---|---|
| ![Title screen with the English logo](docs/screenshots/title.png) | ![Hikari asks where to go, in English](docs/screenshots/scene.png) |
| ![Miyuki waits while you choose one of three English replies](docs/screenshots/choice.png) | ![The dance game](docs/screenshots/dance.png) |

The translation and tools were made with Claude (Anthropic), directed by Craig.

## Disclaimer

This is an unofficial fan project, not affiliated with, endorsed by or sponsored by Konami. *Tokimeki Memorial*
and all related names, characters and artwork belong to Konami Digital Entertainment.

This repository contains no disc images, BIOS files, extracted artwork or Japanese script. The four screenshots above
are © Konami and only show what the translation looks like. You need your own copy of the game. Only xdelta patches are ever released, never patched images.

## Which discs you need

The Japanese PlayStation version, both discs, as BIN/CUE images. Only Track 1 of each disc changes.

| Track 1 (MD5) | Disc 1 (SLPM-86549) | Disc 2 (SLPM-86550) |
|---|---|---|
| Original | `0205ef86f46ab9c7b35071c5b9f254e2` | `a17bd1fd9075077682f84cef181a6f41` |
| v0.7.2 | `7add612b98c0c87226b4ac3973ab3d55` | `8afe17183bd1078b54944f49d5a4d4de` |
| v0.7.2 small | `cf61034beda08c2eef7dfd80537e309f` | `0e34ddb603dcd25c331a6ddcbbfbc1ee` |
| v0.7.1 | `69af262d349dc48dc3872e5ae569d7bf` | `28f28658db9d246affee338833a3fc70` |
| v0.7.1 small | `5de2e646c1b8f76180294d6c02fdf622` | `5048ae99c09861e5b8db8528951f5aff` |
| v0.7.0 | `2f2b2cf89a7be3edef784deea4c13ae4` | `960cdd1300713f77e22e3ce73a657aed` |
| v0.7.0 small | `fd2528f31b40217f5fa5dddf1242a721` | `610a7eb5616524a88b71426605335442` |
| v0.6.0 | `3e8ef9c4b1a533d9f79d6bb5713105a1` | `b30f03f7649d074f3cae90f3ccb56cc1` |
| v0.6.0 small | `ac0ae0719415e77f7a39adc7d08902ad` | `f09e9fc538c1a4226f2d9d3270284ace` |

## Installing a patch

The patches go on the original Japanese discs, not on discs that already have an earlier version.

1. Copy each disc's folder and work on the copy.
2. Patch the `(Track 1).bin` file of each disc with the `.xdelta` file for the same disc:

   ```sh
   xdelta3 -d -s "ORIGINAL Track 1.bin" "DSV-English-v0.7.2-disc1.xdelta" "NEW Track 1.bin"
   ```

3. Put the new file in the copy under exactly the old name. The `.cue` and the other tracks stay as they are.
4. OpenEmu needs an `.m3u` text file listing both `.cue` files, one per line. Add that to the library.
5. Start from the title screen, not from a save state made with the Japanese version. Memory card saves from the
   Japanese version work.

## Known limits

- The song lyrics are still in Japanese, and so is some very small or cut-off print in the pictures
  ([Work/menus/SIGNS.md](Work/menus/SIGNS.md) lists it).
- Tested in OpenEmu's PlayStation core and RetroArch's DuckStation core with a Japanese BIOS, not on a real
  PlayStation.
- All eight endings were reached, with some dance results and phone calls set by the test tool. Two were played as
  full routes on v0.6.0. The other six were reached on v0.5.1, which has the same story text.
- Every line the original game can show was seen on screen in English, some of them by forcing a scene to an unusual
  branch. The other 34 lines are in code the original game never runs.
- Two station names on signs are guesses at the reading.
- Five staff names in the credits are still guesses, and a few others rest on one source. They are listed in
  [Work/menus/STAFF.md](Work/menus/STAFF.md).
- Memory card saves from the Japanese version were tested and work. Until you save over one, the save list shows its
  date in Japanese. EVS data and data from the main *Tokimeki Memorial 2* game were not tested.

## What is where

| Folder | Contents |
|---|---|
| `translations/` | The English script, one file per scene, one line per line of the game. Names and style are in `STYLE.md` |
| `handoff/` | Numbered notes (disc analysis, first build, narrow font, workflow), file lists, and tools that read the discs. Its `README.md` was written before translation began |
| `Work/tools/` | Checks the script, adds the narrow font, builds the discs and makes the patches |
| `Work/menus/` | Menu, name entry, dance game, song title, sign, logo and credits work. Start with `NOTES.md`; the sign wording is in `SIGNS.md` and the staff names in `STAFF.md` |
| `Work/emu/` | Runs a build without a window for testing (macOS, uses OpenEmu's own emulator core and BIOS, or a RetroArch core) |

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

The same script always gives the same discs. Steps 1 to 3 give exactly the build that v0.5.1 and later versions were made from.

To check a finished build, `python3 Work/tools/readback.py "BUILD FOLDER"` reads every story line back out of both
discs and compares it with the script.

## Changing a line

Edit the scene's file in `translations/`, keeping the same number of lines, then run steps 2 to 5. `主役` stands for
the player's name and `%e` for the nickname, so leave both as they are. The rest of the rules are in
[translations/STYLE.md](translations/STYLE.md).
