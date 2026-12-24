# El juego

El *amidakuji* es un sorteo japonés: líneas verticales unidas por peldaños sueltos. Se elige una línea, se sigue, y en cada peldaño se cruza a la de al lado. Aquí lo hace un pollito, hacia arriba, y unos gatos, hacia abajo.

![una partida](../imagenes/partida.gif)

*51 segundos de una partida, jugada con los cursores por un programa (`tools/partida.py`). Nada tocado en la memoria.*

## Cómo se juega

El pollito sube solo y no se le puede mover. Lo que se mueve son **los peldaños**:

- **Arriba y abajo** eligen una fila, que se ve más clara. Hay once.
- **Derecha e izquierda** corren todos sus peldaños una línea. El que se sale por un lado vuelve por el otro.

![una fila que se corre](../imagenes/filas.gif)

*La misma fila, cinco veces a la derecha y cinco a la izquierda.*

No se puede correr una fila si hay un gato en ella (`fila_ocupada`, 0x9553).

Se juega con los cursores o con el mando del puerto 1: con lo que se use para salir de la portada. Durante la partida los botones no hacen nada.

## Los puntos

Un punto por cada peldaño que el pollito cruza entero, y no hay otra forma de ganarlos. La pantalla escribe un cero detrás, así que se lee 10. El récord empieza en 1000.

## Los gatos

Bajan con las mismas reglas que el pollito: siguen su línea y cruzan en cada peldaño. Al principio hay tres como mucho a la vez, y cada 128 pasos de subida puede haber uno más, hasta seis (`dificultad`, 0xA900).

Los gatos no salen repartidos por igual. Salen al azar, pero el azar son bytes de la BIOS del ordenador, y en las dos BIOS que se han mirado (Sony HB-201P y National CF-3300) el 61 % de los que valen caen en las dos líneas de la izquierda. El pollito también empieza por la izquierda.

## El final

Hay tres vidas y no se gana ninguna más. Tampoco hay rondas ni un final: se sube hasta que un gato toca al pollito por tercera vez.

![el final](../imagenes/final.gif)

*La última vida, sin tocar nada.*
