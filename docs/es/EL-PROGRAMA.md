# El programa en BASIC

El MSX encuentra este programa al encender y lo ejecuta como si alguien hubiera escrito RUN. Son 41 líneas y 1.296 bytes. Pone la portada, elige el mando y llama a dos rutinas en código máquina: la que prepara los gráficos (`init0`, 0x9300) y la que juega la partida entera (`main1`, 0x9046).

<style>pre{white-space:pre-wrap;overflow-wrap:anywhere;color:var(--oro);margin:1.6rem 0 .3rem}pre code{white-space:pre-wrap}</style>

Este es el programa entero, tal como sale de la ROM (`tools/basic.py`), con lo que hace cada línea.

    10 REM *******************

El rótulo del principio, seis líneas de comentario.

    20 REM *** Amida GAME  ***

El nombre del juego: Amida.

    30 REM *** Copyright   ***

De quién es...

    40 REM *** 1984 (C) by ***

...desde 1984...

    50 REM ***  Victor CCS ***

...Victor CCS, así escrito.

    60 REM *******************

El final del rótulo.

    70 CLEAR 300,&HF000-1:DEFINT A-Z:SCREEN 0:SCREEN 2,2,1,2,1:COLOR 15,5,5:CLS

300 bytes para cadenas y el BASIC por debajo de 0xF000. Todas las variables, enteras. SCREEN 2 con sprites de 16 x 16; letras blancas sobre azul claro.

    80 B=BASE(10):FOR I=0 TO 255:VPOKE I+&H100+B,&H20:NEXT

Llena de espacios el segundo tercio de la pantalla, para poner el logotipo.

    90 B=BASE(11):FOR I=&H0 TO &H20*8-1:VPOKE 8*&H100+I+B,&H9F:NEXT

El color de las 32 primeras letras de ese tercio: el dibujo en rojo claro y el fondo en blanco.

    100 B=BASE(10):FOR I=0 TO 1:FOR J=0 TO &HF:VPOKE I*32+J+&H100+8+B,I*16+J:NEXT:NEXT

El sitio del logotipo: las letras 0 a 31, en dos filas de 16, desde la fila 8 y la columna 8.

    110 B=BASE(12):FOR L=0 TO 1:FOR I=0 TO 7:FOR J=0 TO 15:VPOKE 8*&H100+L* 128+J*8+I+B,PEEK(&HB700+J*8+I+L*128):NEXT:NEXT:NEXT

Su dibujo: 256 bytes de la ROM, desde 0xB700, uno a uno con PEEK y VPOKE.

    120 PSET(88,160),0:OPEN"grp:" FOR OUTPUT AS #1:PRINT #1,"hit any key"

PSET solo sirve para dejar el cursor de los gráficos en (88,160); ahí escribe "hit any key".

    130 GOSUB 340

Espera a que alguien se mueva o dispare, y apunta con qué.

    140 '%%%%% game init %%%%%

Un comentario: preparar el juego.

    150 B=BASE(10):POKE &HD000,B MOD 256:POKE &HD001,B\256   'VRAM

Le dice al código máquina dónde está cada tabla de la VRAM. En 0xD000, la de nombres.

    160 B=BASE(11):POKE &HD004,B MOD 256:POKE &HD005,B\256   'COLOR

En 0xD004, la de colores.

    170 B=BASE(12):POKE &HD002,B MOD 256:POKE &HD003,B\256   'PCG

En 0xD002, la de dibujos.

    180 B=BASE(13):POKE &HD006,B MOD 256:POKE &HD007,B\256   'VRAM SP

En 0xD006, la de atributos de los sprites.

    190 B=BASE(14):POKE &HD008,B MOD 256:POKE &HD009,B\256   'PCG SP

En 0xD008, la de dibujos de los sprites.

    200 DEFUSR0=&H9300'INIT0

USR0: el sonido y los gráficos (0x9300).

    210 DEFUSR1=&H9046'main1

USR1: una partida entera (0x9046).

    220 HL=100 MOD 256:HH=100 \ 256

El récord de salida, 100, en dos bytes. En pantalla lleva un cero más: 1000.

    230 '%%%%% game main %%%%%

Un comentario: el juego. Aquí se vuelve después de cada partida.

    240 A=USR0(0) 'init0

Los gráficos a la VRAM. También deja el récord en 250, que se cambia en la línea siguiente.

    250 POKE &HD02A,HL:POKE &HD02B,HH

El récord que haya.

    260 A=USR1(0)

La partida. Vuelve con el GAME OVER en pantalla.

    270 B=BASE(10)+413:VPOKE B+0,32:VPOKE B+1,32:VPOKE B+32,32:VPOKE B+33,32

Borra la última vida: cuatro letras, en la fila 12, columna 29.

    280 HL=PEEK(&HD02A):HH=PEEK(&HD02B)

Recoge el récord, por si se ha pasado.

    290 PLAY"V15T255L64O8CO7BAGFEDC","V15T255L64O7GFEDCO6BAG","V15T255L64O7EDCO6BAGFE"

Dos escalas hacia abajo, a tres voces.

    300 IF INKEY$<>"" THEN 300

Tira las teclas que se hayan pulsado.

    310 GOSUB 340

Espera otra vez a que alguien se mueva o dispare.

    320 GOTO 230

Otra partida.

    330 END

No llega nunca: la línea anterior siempre salta.

    340 'INPDEV SET

Un comentario: elegir el mando.

    350 IF STICK(1)<>0 THEN DV=1:GOTO 400

¿Se mueve el mando del puerto 1? Se juega con él.

    360 IF STRIG(1)<>0 THEN DV=1:GOTO 400

¿Su botón?

    370 IF STICK(0)<>0 THEN DV=0:GOTO 400

¿Los cursores? Se juega con el teclado.

    380 IF STRIG(0)<>0 THEN DV=0:GOTO 400

¿La barra espaciadora?

    390 GOTO 350

Nada: otra vez. No mira ninguna otra tecla, aunque la portada diga "any key".

    400 POKE &HD031,DV

Lo apunta para el código máquina: 1 el mando, 0 los cursores.

    410 RETURN

Y vuelve a donde lo llamaron.
