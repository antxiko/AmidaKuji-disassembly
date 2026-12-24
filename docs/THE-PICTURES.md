# The pictures

All of them come from the bytes of the ROM (`tools/pantallas.py`). The letters of the texts are the MSX BIOS's own: the cartridge does not carry any.

## The title screen

![the title screen](imagenes/portada.png)

![the logo](imagenes/logo.png)

*It is 256 bytes, from 0xB700: the gramophone dog, Victor and JVC. The name of the game does not appear on the title screen.*

## The chick and the cat

![the chick](imagenes/pollito.gif) ![the cat](imagenes/gato.gif)

![the chick's drawings](imagenes/pollito_dibujos.png)

*Four drawings (0xBB00): two facing each way. Climbing straight up it does not change; it only walks when crossing a rung.*

![the cat's drawings](imagenes/gato_dibujos.png)

*The cat's (0xBB80), the same.*

![one life](imagenes/vida.png)

*The chick seen from the front (0xB840), which only appears on the score panel: one life.*

## The ladder

![the tiles](imagenes/casillas.png)

*The four tiles (0xB900). Below, in the chosen row: the drawing is the same and what changes is the colour.*

![the combinations](imagenes/combinaciones.png)

*The 16 possible rows (0xBF90). Six have no rungs at all, and there are never two in a row.*

![the lettering](imagenes/amida.png)

*The lettering on the score panel (0xB880), written by hand.*

## The screens

![the game](imagenes/partida.png)

![the end](imagenes/game_over.png)

*GAME OVER. The last life is still drawn: BASIC erases it a moment later (line 270).*
