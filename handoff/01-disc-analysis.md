# 01 Disc analysis

"Confirmed" means checked against the disc data or the code. Nothing here has been tested in a running game.

## Discs
| | Disc 1 | Disc 2 |
|---|---|---|
| Program | SLPM_865.49 | SLPM_865.50 |
| Track 1 MD5 | 0205ef86f46ab9c7b35071c5b9f254e2 | a17bd1fd9075077682f84cef181a6f41 |
| Track 1 sectors | 297,850 | 254,850 |
| Audio tracks | 2 (tracks 2-3) | 8 (tracks 2-9) |

- MODE2/2352, 2048 data bytes at offset 24 of each sector. `xasector.py` reproduced the original EDC/ECC on all 757 Form 1 sectors sampled. Form 2 sectors have a zero EDC, so leave it zero.
- The two programs are byte-identical. So are all 77 scene overlays, DATA.ARC and the ending movies, so one translation covers both discs. File positions differ.
- .DA files are CD audio tracks listed in the filesystem.

## What is where
| File | Contents |
|---|---|
| BIN, BIN2, BIN3, BIN4 (*.BIN) | 77 overlays, 4.0 MB: scene code plus its text. TOKIDDR.BIN is the dance game |
| DATA.ARC (364 MB) | 5,978 files: 551 BMP, 288 TML, 4,244 VM4 voice/sound clips, 385 VH/VB pairs, 125 TKD |
| OPEN, OPEN2 (Disc 1), END, ENDKR, ENDMI, ENDMY (.STR) | Movies |
| CDROM1 or CDROM2 | Dance game pictures (TPM/TPX), music and voices |
| DUMMY1.DAT 45.9 MB, DUMMY2.DAT 10.1 MB | Padding: every sector sampled in DUMMY1 is zero. Possible room for grown files |

DATA.ARC: u32 count, then 24-byte entries (name[16], u32 size, u32 offset from the start of the archive), data aligned to 2048. No checksum field was seen in the table.

## Text (confirmed)
- Plain NUL-terminated Shift-JIS, padded to 4 bytes, uncompressed. Overlays load at **0x80098000**; strings come first, then MIPS code.
- Each string is reached by a `lui a0` / `addiu a0` pair before a call, so a longer string can go elsewhere by editing those two instructions. There is no pointer table.
- 14,933 displayed lines and 556 choices. About 10,000 distinct strings and 152,000 characters once repeats are removed.
- A page is several line calls followed by a wait. Speaker names are typed into the text (`八重「`), and continuation lines are indented with full-width spaces.
- More text is in the main program: memory card messages, name entry, place names, the date line `１９９９年%d月%d日（%s曜日）`, disc-swap prompts.

| Address | Function |
|---|---|
| 0x8001c5dc | Add one line (a0 = text). Copies into a 256-byte line buffer at 0x80072e68 |
| 0x8001c894 | Add a choice. Up to 20; skips the first 2 bytes (the `１` label), so keep a 2-byte label |
| 0x8001c928 | Last choice, then show the menu |
| 0x80016748 | Wait at the end of a page (from how it is used) |
| 0x80017fd4 | Play voice clip a1 (a DATA.ARC name such as kr1010) |
| 0x800160a0 | Draw line a0 |
| 0x80015e48 | Turn one character into a 16x16 4bpp glyph |
| 0x8005bc08 | BIOS call B0:51h (Krom2RawAdd), which returns the kanji glyph |

### How a line is drawn
- 28 columns by 3 rows by default (gp+106 and gp+108; gp = 0x8006fd14). Each cell is 16 px, uploaded to VRAM at x = 512 + 4*column, y = 16*row.
- Letters come from the **console BIOS font**. ASCII is accepted, but converted to full-width letters. So English would show straight away, but only 28 characters per line.
- An 8 px font would give about 56 per line, and a variable-width font more. This needs a patch to 0x800160a0 and a font placed in the program or in spare RAM.
- `主役` anywhere in a line is replaced by the player's name (3 characters). `%e` inserts up to 12 characters from 0x80073e68, apparently the nickname. Any other `%x` is skipped, so avoid a literal %.
- The name grid is kana, so an English name needs its own patch.

## Pictures
- TPM/TPX (confirmed): u32 count, u32 offsets, then TIM pictures, raw or packed. All 21 pictures tried unpack to exactly the right size.
- Packing: a flag byte, lowest bit first; 0 = literal byte, 1 = code c. c = FF: end. C0-FE: copy c-B8 literal bytes. 80-BF: copy (c>>4)-6 bytes from (c&15)+1 back. 00-7F: next byte n; copy (c>>2)+3 bytes from ((c&3)<<8 | n) back.
- BMP: ordinary Windows bitmaps, mostly 512x240 with 256 colours. Easy to replace at the same size.
- Seen with Japanese text: S_SYSTEM.BMP (戻る/終了 buttons), S_CAUTION.BMP, the warning strip in TITLE.TPM. Not all 551 BMPs were checked.
- TML: "TML0" files, apparently animation layouts with packed pictures. Not decoded.

## Movies
- Standard PS1 STR, 15 fps, with 37.8 kHz stereo XA sound; ffmpeg decodes them. Openings are 320x176, endings 272x192.
- The ending credits are burned into the picture. The opening frames sampled show only the logo. No subtitles were seen, but the movies were only sampled every 4 seconds.

## Voices
- 8,192 displayed lines play during a voice clip, from 3,545 clips. 3,486 of those are in DATA.ARC; the other 59 (srobo0, vs0201 ...) were not located. Voiced lines use the same script text, with no separate subtitle copy found.
- Prefix gives the speaker: my Miyuki, kr Kaori, mi and ma the Shirayuki twins, hk Hikari, hm Homura, ko Kotoko, ak Akane, kd Kaedeko, mk Maeka, ju Junichiro, tk Takumi, me Mei, as Yuko, yu Yuina, vs sound effects.
- VM4 is headerless and made of 16-byte frames. Exact format unknown; not needed unless audio changes.
- EVS (the voice that speaks the player's name) can load data from the main game's memory card save. How it treats an English name is unknown.

## Cast (names from the game's data and ending credits; readings from TV Tropes, to be verified)
寿美幸 Miyuki Kotobuki, 八重花桜梨 Kaori Yae, 白雪美帆 Miho Shirayuki, her twin 白雪真帆 Maho, 陽ノ下光 Hikari Hinomoto, 水無月琴子 Kotoko Minazuki, 一文字茜 Akane Ichimonji, 赤井ほむら Homura Akai, 佐倉楓子 Kaedeko Sakura, 伊集院メイ Mei Ijuin, 麻生華澄 Kasumi Asou, 九段下舞佳 Maeka Kudanshita, 穂刈純一郎 Junichiro Hokari, 坂城匠 Takumi Sakaki. Guests from the first game: 朝日奈夕子 Yuko Asahina, 紐緒結奈 Yuina Himoo.

Miho and Maho both show as 白雪, and the twist that they are twins matters. Don't let speaker labels give it away before the scene does.

## Still unknown
1. How big an overlay can grow in RAM. TOKIDDR.BIN is 478 KB at the same address, which suggests room, but other data may be loaded nearby during a scene.
2. Whether files are found by name or by fixed sector (affects moving files).
3. Where the date line and place names are drawn, and their widths.
4. TML contents, and which BMPs have Japanese text.
5. Existing work: two web searches (Dec 2026) found no English patch for this game. A separate team was reported in 2023 to be translating the main Tokimeki Memorial 2: https://www.timeextension.com/news/2023/03/a-fan-translation-of-konami-dating-sim-tokimeki-memorial-2-is-in-the-works
