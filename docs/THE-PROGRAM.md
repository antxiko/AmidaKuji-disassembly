# The BASIC program

The MSX finds this program when it is switched on and runs it as if somebody had typed RUN. It is 41 lines and 1,296 bytes. It puts up the title screen, chooses the controller and calls two machine code routines: the one that prepares the graphics (`init0`, 0x9300) and the one that plays the whole game (`main1`, 0x9046).

<style>pre{white-space:pre-wrap;overflow-wrap:anywhere;color:var(--oro);margin:1.6rem 0 .3rem}pre code{white-space:pre-wrap}</style>

This is the whole program, just as it comes out of the ROM (`tools/basic.py`), with what each line does.

    10 REM *******************

The opening banner, six comment lines.

    20 REM *** Amida GAME  ***

The name of the game: Amida.

    30 REM *** Copyright   ***

Whose it is...

    40 REM *** 1984 (C) by ***

...since 1984...

    50 REM ***  Victor CCS ***

...Victor CCS, spelled like that.

    60 REM *******************

The end of the banner.

    70 CLEAR 300,&HF000-1:DEFINT A-Z:SCREEN 0:SCREEN 2,2,1,2,1:COLOR 15,5,5:CLS

300 bytes for strings and BASIC below 0xF000. All variables are integers. SCREEN 2 with 16 x 16 sprites; white letters on light blue.

    80 B=BASE(10):FOR I=0 TO 255:VPOKE I+&H100+B,&H20:NEXT

Fills the middle third of the screen with spaces, to make room for the logo.

    90 B=BASE(11):FOR I=&H0 TO &H20*8-1:VPOKE 8*&H100+I+B,&H9F:NEXT

The colour of the first 32 characters of that third: the drawing in light red and the background in white.

    100 B=BASE(10):FOR I=0 TO 1:FOR J=0 TO &HF:VPOKE I*32+J+&H100+8+B,I*16+J:NEXT:NEXT

Where the logo goes: characters 0 to 31, in two rows of 16, from row 8 and column 8.

    110 B=BASE(12):FOR L=0 TO 1:FOR I=0 TO 7:FOR J=0 TO 15:VPOKE 8*&H100+L* 128+J*8+I+B,PEEK(&HB700+J*8+I+L*128):NEXT:NEXT:NEXT

Its drawing: 256 bytes of the ROM, from 0xB700, one by one with PEEK and VPOKE.

    120 PSET(88,160),0:OPEN"grp:" FOR OUTPUT AS #1:PRINT #1,"hit any key"

PSET is only there to leave the graphics cursor at (88,160); "hit any key" is written there.

    130 GOSUB 340

Waits for someone to move or fire, and notes what with.

    140 '%%%%% game init %%%%%

A comment: game init.

    150 B=BASE(10):POKE &HD000,B MOD 256:POKE &HD001,B\256   'VRAM

Tells the machine code where each VRAM table is. In 0xD000, the name table.

    160 B=BASE(11):POKE &HD004,B MOD 256:POKE &HD005,B\256   'COLOR

In 0xD004, the colour table.

    170 B=BASE(12):POKE &HD002,B MOD 256:POKE &HD003,B\256   'PCG

In 0xD002, the pattern table.

    180 B=BASE(13):POKE &HD006,B MOD 256:POKE &HD007,B\256   'VRAM SP

In 0xD006, the sprite attribute table.

    190 B=BASE(14):POKE &HD008,B MOD 256:POKE &HD009,B\256   'PCG SP

In 0xD008, the sprite pattern table.

    200 DEFUSR0=&H9300'INIT0

USR0: sound and graphics (0x9300).

    210 DEFUSR1=&H9046'main1

USR1: a whole game (0x9046).

    220 HL=100 MOD 256:HH=100 \ 256

The starting high score, 100, in two bytes. On screen it gets an extra zero: 1000.

    230 '%%%%% game main %%%%%

A comment: the game. It comes back here after each game.

    240 A=USR0(0) 'init0

The graphics to VRAM. It also sets the high score to 250, which the next line changes.

    250 POKE &HD02A,HL:POKE &HD02B,HH

The current high score.

    260 A=USR1(0)

The game. It returns with GAME OVER on screen.

    270 B=BASE(10)+413:VPOKE B+0,32:VPOKE B+1,32:VPOKE B+32,32:VPOKE B+33,32

Erases the last life: four characters, at row 12, column 29.

    280 HL=PEEK(&HD02A):HH=PEEK(&HD02B)

Picks up the high score, in case it was beaten.

    290 PLAY"V15T255L64O8CO7BAGFEDC","V15T255L64O7GFEDCO6BAG","V15T255L64O7EDCO6BAGFE"

Scales going down, in three voices.

    300 IF INKEY$<>"" THEN 300

Throws away any keys that were pressed.

    310 GOSUB 340

Waits again for someone to move or fire.

    320 GOTO 230

Another game.

    330 END

Never reached: the previous line always jumps.

    340 'INPDEV SET

A comment: choosing the input device.

    350 IF STICK(1)<>0 THEN DV=1:GOTO 400

Is the joystick in port 1 moving? It is played with that.

    360 IF STRIG(1)<>0 THEN DV=1:GOTO 400

Its button?

    370 IF STICK(0)<>0 THEN DV=0:GOTO 400

The cursor keys? It is played on the keyboard.

    380 IF STRIG(0)<>0 THEN DV=0:GOTO 400

The space bar?

    390 GOTO 350

Nothing: again. It checks no other key, even though the title screen says "any key".

    400 POKE &HD031,DV

Notes it for the machine code: 1 the joystick, 0 the cursor keys.

    410 RETURN

And back to whoever called.
