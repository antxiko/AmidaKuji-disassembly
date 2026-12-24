# The game

*Amidakuji* is a Japanese way of drawing lots: vertical lines joined by loose rungs. You pick a line, follow it, and cross over at every rung. Here a chick does it on the way up, and some cats on the way down.

![a game](imagenes/partida.gif)

*51 seconds of a game, played with the cursor keys by a program (`tools/partida.py`). Nothing touched in memory.*

## How to play

The chick climbs by itself and cannot be moved. What you move are **the rungs**:

- **Up and down** choose a row, shown lighter. There are eleven.
- **Right and left** slide all its rungs one line along. A rung that falls off one side comes back on the other.

![a row being slid](imagenes/filas.gif)

*The same row, five times to the right and five to the left.*

A row cannot be slid while there is a cat on it (`fila_ocupada`, 0x9553).

It is played with the cursor keys or the joystick in port 1: whichever was used to leave the title screen. During the game the buttons do nothing.

## The points

One point for every rung the chick crosses completely, and there is no other way to score. The screen writes a zero after it, so it reads 10. The high score starts at 1000.

## The cats

They come down by the same rules as the chick: they follow their line and cross at every rung. At first there are three at most, and every 128 steps climbed there can be one more, up to six (`dificultad`, 0xA900).

The cats are not spread evenly. They appear at random, but the randomness is bytes of the computer's BIOS, and in the two BIOSes examined (Sony HB-201P and National CF-3300) 61 % of the valid ones fall on the two leftmost lines. The chick starts on the left too.

## The end

There are three lives and no way to earn more. There are no rounds and no ending either: you climb until a cat touches the chick for the third time.

![the end](imagenes/final.gif)

*The last life, without touching anything.*
