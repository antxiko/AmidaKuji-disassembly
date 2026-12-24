# El sonido

Una música y tres tonadas. Cruzar un peldaño, puntuar o correr una fila no suena. Los MP3 se sintetizan con lo que el juego escribe en el chip de sonido (`tools/sonidos.py`): no están grabados de un MSX.

| | |
|---|---|
| La música de la partida, dos vueltas (0xB000) | <audio controls src="../audio/musica.mp3"></audio> |
| Una vida menos (0xB100) | <audio controls src="../audio/vida_perdida.mp3"></audio> |
| GAME OVER (`sonido_final`, 0x9C80) | <audio controls src="../audio/game_over.mp3"></audio> |
| Las escalas de después (línea 290 del BASIC) | <audio controls src="../audio/escalas.mp3"></audio> |

La de GAME OVER es la misma tonada de cada vida, tres veces y ocho veces más rápida.

## La música

Son 80 acordes de tres notas, uno cada diez interrupciones. Cada nota es un solo byte, y el volumen no lo lleva el programa: lo baja la envolvente del chip en cada acorde (`musica`, 0xA800).

Al dar la vuelta, la voz A se deja la primera nota: el porqué está en [SECRETOS Y FALLOS](SECRETOS-Y-FALLOS.html).
