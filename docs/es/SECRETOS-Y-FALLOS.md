# Secretos y fallos

## Un objeto que alguien apagó

El juego iba a tener algo que recoger. El código está entero: sacarlo (`objeto`, 0x9400), cogerlo (`objeto_cogido`, 0x9900) y que lo pise un gato (`objeto_pisado`, 0x9B00). Pero las tres rutinas empiezan por un `ret`, que las deja sin hacer nada.

Según ese código, valía 200 o 500 puntos de los que se ven en pantalla, y si un gato lo pisaba se volvía rojo y mortal. Esto último está leído, no ejecutado.

![el objeto](../imagenes/objeto.gif)

***La ROM está cambiada en la memoria** para esta imagen: sin los tres `ret`, con tres objetos por salir y con el fallo de abajo corregido.*

**Tampoco habría salido encendiéndolo.** La rutina calcula la altura del objeto y la guarda en la casilla de la x (0x944E), así que se queda fuera de la pantalla. Se ha probado: quitando los `ret` y pidiendo tres objetos, en 250 pasos no aparece ninguno.

![su dibujo](../imagenes/objeto_dibujos.png)

*Ni siquiera tiene dibujo: es un cuadrado lleno (0xBC80), blanco o rojo.*

## Una ronda que no acaba nunca

En 0x911D hay un final de ronda: once pasos más, y uno sumado a un contador que nadie lee. Ningún salto lleva hasta ahí.

## Lo que quedó de otro programa

Detrás del BASIC (0x8525) hay trozos de otro más largo, con una línea 1570. El programa de hoy acaba en la 410.

## Los fallos

**"hit any key" no es verdad.** Solo valen los cursores, la barra espaciadora y el mando del puerto 1. RETURN no hace nada (líneas 350 a 390).

**El juego no se acelera.** Cada 32 pasos de subida rebaja un valor que empieza en 0x4000 (`dificultad`, 0xA900). La espera entre pasos es justo de 0x4000 vueltas, pero lleva el número escrito y no mira ese valor (`espera_paso`, 0x91C0). Medido en una partida de 1.400 pasos: 0,121 segundos por paso en los 200 primeros y 0,122 en los 200 últimos. Que la idea fuera acelerarlo es una suposición, aunque los dos números iguales la apoyan.

**Seis gatos de golpe.** Debería entrar un gato más cada 128 pasos. Pero si en ese momento el pollito está cruzando un peldaño, no sube, la cuenta sigue en el mismo número y se suma uno **en cada paso**: de tres a seis en tres pasos. Pasó sin buscarlo en la partida grabada.

**La música pierde una nota.** Al llegar al final vuelve al principio, pero la voz A se queda con el 0 que marcaba el final en vez de leer su nota (0xA81C).

**El "c)JVC" que no se ve.** El juego manda escribirlo, pero la cadena empieza por un 0, que quiere decir "aquí acaba" (0xBFCA). Lo más fácil es que ahí fuera el paréntesis que falta.

**La pantalla revuelta.** Antes de la primera partida se ven un instante todas las letras y siete sprites de prueba.

![la pantalla revuelta](../imagenes/arranque.png)

**Un récord que no se ve.** El código máquina pone 250 de récord y la línea siguiente del BASIC lo cambia por 100.
