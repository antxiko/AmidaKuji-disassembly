# Los textos

Todo está en inglés en la ROM.

| Original | En castellano | Dónde |
|---|---|---|
| Victor / JVC | la marca, en un dibujo | 0xB700 |
| hit any key | pulsa cualquier tecla | línea 120 |
| HI-SCORE | récord | 0xBFC0 y 0xBFC4 |
| SCORE | puntos | 0xBFC4 |
| Amida | el nombre del juego, en un dibujo | 0xB880 |
| GAME OVER | fin de la partida | 0xBFE7 y 0xBFEC |
| c)JVC | © JVC. Está en la ROM y no se ve nunca | 0xBFCB |

## Quién lo firma

Las seis primeras líneas del programa son comentarios que solo ve quien lo liste:

    10 REM *******************
    20 REM *** Amida GAME  ***
    30 REM *** Copyright   ***
    40 REM *** 1984 (C) by ***
    50 REM ***  Victor CCS ***
    60 REM *******************

Eso es todo lo que dice la ROM: Victor, 1984. Ni un nombre de persona, ni Pony Canyon. Los catálogos dicen otra cosa: [Generation MSX](https://forums.generation-msx.nl/software/victor-co-of-japan-jvc/amida-kuji/comments/2) lo tiene como juego de Victor/JVC de noviembre de 1983, y la [lista de juegos de MSX de Wikipedia](https://en.wikipedia.org/wiki/List_of_MSX_games) pone a Pony Canyon como editora, también en 1983. Aquí se usa esa fecha, pero la ROM no la confirma. Qué quiere decir CCS no se sabe.
