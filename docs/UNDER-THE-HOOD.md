# Under the hood

## Rebuilding the ROM

The image is not distributed. With yours in the root as `amidakuji.rom` (16,384 bytes, sha1 `57851440420ac87dc52b5a84aecffba7bcac7305`):

    make comprueba    # the sha256 of the dump
    make              # trace, listing, byte for byte reassembly and checks
    make test         # the tests (the game ones need an MSX BIOS with its BASIC)
    make imagenes     # the pictures of the site (needs PIL and the BIOS)
    make gif          # the GIFs
    make musica       # the MP3s (needs lameenc)
    make web          # the pages, with Jekyll
    python3 tools/basic.py    # the BASIC program, as text

## The figures

| | |
|---|---|
| bytes of machine code | 3,088 |
| bytes of data, named | 13,296 |
| of the whole cartridge, bytes that are 0 | 11,535 |
| unidentified bytes | 0 |
| instructions | 1,916 |
| commented instructions | 795 (41.5%) |
| of the instructions, `nop` | 631 |
| routines and labels | 156 |

The rules of the game are rewritten in Python (`tools/reglas.py`) and give the same as the cartridge for 450 steps in a row. The 18 screens compared come out the same dot by dot. Everything is measured on our own emulator with the National CF-3300's BIOS, not on a real MSX.

## A cartridge full of gaps

The code is not contiguous: each part starts at a round address (0x9000, 0x9100, 0x9200...), with zeros after it and loose `nop`s inside. It looks like room left on purpose to touch up one routine without moving the rest, but that is a guess.

| Area | What is there |
|---|---|
| 0x8013-0x8522 | the BASIC program |
| 0x9000-0x9CAA | the game: steps, chick, cats, collisions, jingles |
| 0xA000-0xA928 | the ladder, the screen, chance, the controller, the music |
| 0xB000-0xB127 | the notes |
| 0xB700-0xBCFF | the drawings |
| 0xBF00-0xBFF0 | tables and texts |

## The header

INIT is 0: there is nothing to start. What it has is TEXT, at 0x8008, which points to the BASIC program (0x8012). That is why it lives at 0x8000: the usual place for a cartridge, 0x4000, is taken by BASIC itself.

## One step

`paso` (0x9160) always does the same: it moves the chick, brings in a new row every four steps, moves the cats, reads the controller, checks the collisions, draws and waits. That is about eight steps a second.

## The ladder

It is a table of 13 rows of 11 tiles at 0xD200. Each new row comes from `fila_al_azar`, which takes one of the 16 combinations at 0xBF90 and skips a gap after every rung: that is why there are never two together.

## Chance

`al_azar` (0xA6FA) does no sums: it reads bytes of the computer's ROM between 0x0800 and 0x0BFF, moving on by whatever the Z80's R register says. On an MSX with another BIOS, chance is different.

## The memory

| Address | What is there |
|---|---|
| 0xD000 to 0xD009 | where each VRAM table is; set by BASIC |
| 0xD024 | how far it has climbed |
| 0xD028, 0xD02A | the points and the high score |
| 0xD02E | the lives |
| 0xD031 | what it is played with |
| 0xD035 | the chosen row |
| 0xD036 | how many cats there can be |
| 0xD050 | the wait nobody uses |
| 0xD100 | twelve objects of four bytes: y, x, which way and colour |
| 0xD200 | the ladder |
| 0xD340 | the copy of the screen |
