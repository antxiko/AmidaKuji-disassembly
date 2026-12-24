# Amida Kuji - commented disassembly

*(También [en español](README.es.md).)*

The commented disassembly of **Amida Kuji** (Victor / Pony Canyon, 1983) for the MSX, a 16 KB cartridge: a BASIC program with the game itself in machine code.

- **100 %** of the binary explained: 3,088 bytes of code and 13,296 of named data; not one byte unassigned.
- **41.5 %** of the instructions commented, 156 routines and labels.
- The listing reassembles into the dump **byte for byte** (`make verify`).
- The whole BASIC program, line by line: [THE BASIC PROGRAM](docs/THE-PROGRAM.md).
- The item somebody switched off, the cats that turn up all at once and other finds: [SECRETS AND BUGS](docs/SECRETS-AND-BUGS.md).
- Every picture and sound comes from reading the ROM or running it on a Z80 written in Python.

The site: <https://antxiko.github.io/AmidaKuji-disassembly/>
(in Spanish: <https://antxiko.github.io/AmidaKuji-disassembly/es/>).

## Rebuilding it

The image of the original is not distributed. Put yours in the root as `amidakuji.rom` (sha1 `57851440...`) and run `make`. The details are in [UNDER THE HOOD](docs/UNDER-THE-HOOD.md).

## Legal

The game belongs to its rights holders. The licence in `LICENSE` covers only the tools, comments, analysis and documentation here. See [LEGAL-NOTICE.md](LEGAL-NOTICE.md).
