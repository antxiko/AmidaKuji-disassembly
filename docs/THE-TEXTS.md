# The texts

Everything is in English in the ROM.

| Original | What it is | Where |
|---|---|---|
| Victor / JVC | the brand, as a drawing | 0xB700 |
| hit any key | the title screen | line 120 |
| HI-SCORE | the high score | 0xBFC0 and 0xBFC4 |
| SCORE | the points | 0xBFC4 |
| Amida | the name of the game, as a drawing | 0xB880 |
| GAME OVER | the end of the game | 0xBFE7 and 0xBFEC |
| c)JVC | © JVC. It is in the ROM and never shown | 0xBFCB |

## Who signs it

The first six lines of the program are comments, seen only by whoever lists it:

    10 REM *******************
    20 REM *** Amida GAME  ***
    30 REM *** Copyright   ***
    40 REM *** 1984 (C) by ***
    50 REM ***  Victor CCS ***
    60 REM *******************

That is all the ROM says: Victor, 1984. Not one person's name, and no Pony Canyon. The catalogues say something else: [Generation MSX](https://forums.generation-msx.nl/software/victor-co-of-japan-jvc/amida-kuji/comments/2) lists it as a Victor/JVC game from November 1983, and [Wikipedia's list of MSX games](https://en.wikipedia.org/wiki/List_of_MSX_games) gives Pony Canyon as the publisher, also in 1983. That date is used here, but the ROM does not confirm it. What CCS stands for is not known.
