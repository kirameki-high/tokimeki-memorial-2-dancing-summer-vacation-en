# 02 First build test (22 Dec 2026)

**Confirmed in OpenEmu 2.4.1 (Mednafen 1.26.1):** a same-length edit to SMY816.BIN with the sector's EDC/ECC repaired boots and displays. The second opening line shows as `[name]「Oh, phone.` in full-width letters.
Screenshot: `Work/test1-first-english-line.jpg`. Build script: `Work/tools/build_test1.py`.

- OpenEmu refuses a single disc of this game ("could not load ROM"): its core knows both serials and requires an .m3u listing both .cue files. Use `Work/DSV test1/DSV test1.m3u` as the pattern (short file names).
- OpenEmu copies every imported build into its library (about 1.5 GB each).
- Keys in Craig's OpenEmu: Return = Start, D = Circle (confirm), S = Cross, arrows = d-pad.
- Name entry asks for the surname first and offers kana and kanji.
- Not tested: the disc swap, saving, a longer line.

**Testing without the screen (23 Dec 2026):** `Work/emu/run.sh` drives OpenEmu's own Mednafen core with no window. See `Work/emu/README.md`. Saving and the swap to Disc 2 work there.
