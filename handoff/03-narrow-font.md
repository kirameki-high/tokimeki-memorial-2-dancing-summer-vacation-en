# 03 Narrow font patch (22 Dec 2026)

**Status:** built as `Work/DSV test2`. Now in `Work/DSV test4`. Confirmed on 23 Dec 2026 in OpenEmu's Mednafen core, run without a window (`Work/emu/README.md`): dialogue, three-row pages and choices are correct. That test found a bug the simulator missed: the 128-byte cell buffer at sp+88 overwrote the saved s0 at sp+212, which garbled the second menu choice. The line function's frame is now 256 bytes with saved registers at sp+216 and up. Builds made before 23 Dec 00:40 have the bug.

- `Work/tools/textpatch.py` replaces the glyph and line functions (80015cdc-80016747) with a proportional renderer. 80015cdc-80015e47 was an unused function (`deadcode.py`). The 18 calls to the old line function 800160a0 are redirected; the glyph function keeps its address and output.
- Font: Aileron (CC0, bundled with Pillow), rasterised by `makefont.py`. ASCII 0x20-0x7A only; anything above (`{|}~`) draws as a space. Lines are 448 px wide, roughly 50-58 letters. BIOS kanji stay 16 px.
- The player name (主役) and nickname (%e) are no longer padded to 3 letters, and may hold ASCII.
- A literal % still swallows the letter after it, as in the original.
- `Work/tools/build_test2.py` puts 17 longer English lines at the end of SMY816.BIN, repoints lui/addiu pairs and updates the file size in the disc directory. The overlay stayed inside its existing sectors (1,825 spare bytes). Both discs are patched.
- `Name: text` speaker labels and the wording are placeholders until style is agreed.
