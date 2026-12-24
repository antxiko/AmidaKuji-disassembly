# Secrets and bugs

## An item somebody switched off

The game was going to have something to pick up. The code is all there: bringing it out (`objeto`, 0x9400), picking it up (`objeto_cogido`, 0x9900) and a cat stepping on it (`objeto_pisado`, 0x9B00). But all three routines start with a `ret`, which leaves them doing nothing.

According to that code it was worth 200 or 500 points as shown on screen, and if a cat stepped on it, it turned red and deadly. That last part has been read, not run.

![the item](imagenes/objeto.gif)

***The ROM is changed in memory** for this picture: without the three `ret`s, with three items left to appear and with the bug below fixed.*

**It would not have appeared even switched on.** The routine works out the item's height and stores it in the slot for x (0x944E), so it stays off the screen. It has been tried: removing the `ret`s and asking for three items, none appears in 250 steps.

![its drawing](imagenes/objeto_dibujos.png)

*It does not even have a drawing: it is a solid square (0xBC80), white or red.*

## A round that never ends

At 0x911D there is an end of round: eleven more steps, and one added to a counter nobody reads. No jump leads there.

## What was left of another program

After the BASIC (0x8525) there are scraps of a longer one, with a line 1570. Today's program ends at 410.

## The bugs

**"hit any key" is not true.** Only the cursor keys, the space bar and the joystick in port 1 work. RETURN does nothing (lines 350 to 390).

**The game does not speed up.** Every 32 steps climbed it lowers a value that starts at 0x4000 (`dificultad`, 0xA900). The wait between steps is exactly 0x4000 turns, but it has the number written in and does not look at that value (`espera_paso`, 0x91C0). Measured in a game of 1,400 steps: 0.121 seconds per step in the first 200 and 0.122 in the last 200. That the idea was to speed it up is a guess, although the two matching numbers support it.

**Six cats at once.** One more cat should come in every 128 steps. But if the chick is crossing a rung at that moment, it is not climbing, the count stays on the same number and one is added **on every step**: from three to six in three steps. It happened, without being sought, in the recorded game.

**The music loses a note.** On reaching the end it goes back to the start, but voice A keeps the 0 that marked the end instead of reading its note (0xA81C).

**The "c)JVC" that is never seen.** The game asks for it to be written, but the string starts with a 0, which means "it ends here" (0xBFCA). Most likely the missing bracket was there.

**The scrambled screen.** Before the first game all the letters and seven test sprites are visible for an instant.

![the scrambled screen](imagenes/arranque.png)

**A high score nobody sees.** The machine code sets the high score to 250 and the next line of BASIC changes it to 100.
