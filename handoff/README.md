# Dancing Summer Vacation: start here

Handoff for an English fan translation of **Tokimeki Memorial 2 Substories: Dancing Summer Vacation** (PS1, Konami/KCE Tokyo, 2000), owned by Craig. Written 22 Dec 2026 from a read-only analysis of both discs. Nothing has been translated, patched or run in an emulator yet.

**The short version:** this is a good candidate. The whole script is plain, uncompressed Shift-JIS, and it has already been dumped. The first real job is a small code patch, because the game draws every letter in a 16-pixel-wide cell using the font inside the PlayStation BIOS.

## Files here
| File | What it is |
|---|---|
| `01-disc-analysis.md` | All findings, with addresses, and what is still unknown |
| `script_jp.tsv` | 15,489 displayed lines and choices: file, code offset, kind, string offset, bytes, voice clip, speaker, Japanese |
| `disc1_files.txt`, `disc2_files.txt` | File lists: path, start sector, size, XA attributes (two header lines first) |
| `tools/` | Python 3 scripts (only `gfx.py` needs Pillow) |
| `images/` | Decoded UI pictures and contact sheets of the opening and ending movies |

## Tools (run from inside `tools/`, on Track 1 .bin files; none writes to a disc image)
- `iso.py IMAGE` lists files. `Disc(path).read(lba, size)` reads one.
- `extract.py IMAGE OUTDIR` pulls out the small files (overlays, program, pictures), e.g. into `x1`.
- `arc.py` reads DATA.ARC. It expects the image as `d1.bin` in the current folder, with DATA.ARC at sector 10311 (Disc 1).
- `dump_script.py BIN BIN2 BIN3 BIN4` makes `script_jp.tsv` from extracted overlay folders.
- `gfx.py OUT.png FILE.TPM ...` unpacks and draws pictures. `lz()` is a packer that round-trips with our own unpacker.
- `da.py FILE BASE SKIP ADDR COUNT` disassembles, e.g. `da.py SLPM_865.49 80010000 800 800160a0 200`. Overlays use base `80098000`, skip `0`.
- `callers.py ADDR ...` and `calls.py` find who calls a function. They expect extracted files under `x1/`.
- `xasector.py IMAGE` tests the EDC/ECC code. `fix(sector)` repairs a sector after an edit.

## Do these next, in this order
1. Ask Craig which emulator and BIOS they use. Set up the Japanese, English, Patches and Work folders. Work only on copies.
2. **Prove the build path:** change one early line to ASCII of the same byte length or shorter, repair the sector, boot it, take a screenshot.
3. **Fix the letter width:** patch the text drawing at `0x800160a0` to use a narrow English font stored in the game. See the analysis for how it works.
4. **Prove longer lines:** put English strings at the end of one overlay and repoint them.
5. Research the cast and agree the glossary and style with Craig, then pilot one scene before translating everything.

Craig's other projects use the skill `ps1-tokimeki-translation` for this workflow, if it has been saved to their account.

## Rules
- Never change the original .bin/.cue files. Release xdelta patches only, never disc images.
- `script_jp.tsv`, the images and extracted files contain game content, so keep them out of any public repo.
- This is a Tokimeki Memorial **2** game (Hibikino High). Don't reuse the Tokimeki Memorial 1 cast glossary, except for guests Yuina Himoo and Yuko Asahina.
