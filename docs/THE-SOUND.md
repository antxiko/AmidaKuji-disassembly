# The sound

One tune and three jingles. Crossing a rung, scoring or sliding a row makes no sound. The MP3s are synthesised from what the game writes to the sound chip (`tools/sonidos.py`): they are not recorded from an MSX.

| | |
|---|---|
| The music of the game, twice round (0xB000) | <audio controls src="audio/musica.mp3"></audio> |
| One life less (0xB100) | <audio controls src="audio/vida_perdida.mp3"></audio> |
| GAME OVER (`sonido_final`, 0x9C80) | <audio controls src="audio/game_over.mp3"></audio> |
| The scales afterwards (BASIC line 290) | <audio controls src="audio/escalas.mp3"></audio> |

The GAME OVER one is the same jingle as for each life, three times over and eight times faster.

## The music

It is 80 three-note chords, one every ten interrupts. Each note is a single byte, and the program does not handle the volume: the chip's envelope fades it on every chord (`musica`, 0xA800).

When it loops, voice A skips its first note: the reason is in [SECRETS AND BUGS](SECRETS-AND-BUGS.html).
