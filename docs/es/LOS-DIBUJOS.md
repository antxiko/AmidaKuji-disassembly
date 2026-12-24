# Los dibujos

Todos salen de los bytes de la ROM (`tools/pantallas.py`). Las letras de los textos son las de la BIOS del MSX: el cartucho no lleva las suyas.

## La portada

![la portada](../imagenes/portada.png)

![el logotipo](../imagenes/logo.png)

*Son 256 bytes, desde 0xB700: el perro del gramófono, Victor y JVC. El nombre del juego no sale en la portada.*

## El pollito y el gato

![el pollito](../imagenes/pollito.gif) ![el gato](../imagenes/gato.gif)

![los dibujos del pollito](../imagenes/pollito_dibujos.png)

*Cuatro dibujos (0xBB00): dos hacia cada lado. Subiendo recto no cambia; solo anda al cruzar un peldaño.*

![los dibujos del gato](../imagenes/gato_dibujos.png)

*Los del gato (0xBB80), igual.*

![una vida](../imagenes/vida.png)

*El pollito de frente (0xB840), que solo sale en el marcador: una vida.*

## La escalera

![las casillas](../imagenes/casillas.png)

*Las cuatro casillas (0xB900). Abajo, en la fila elegida: el dibujo es el mismo y lo que cambia es el color.*

![las combinaciones](../imagenes/combinaciones.png)

*Las 16 filas posibles (0xBF90). Seis no llevan ningún peldaño, y nunca hay dos seguidos.*

![el rótulo](../imagenes/amida.png)

*El rótulo del marcador (0xB880), escrito a mano.*

## Las pantallas

![la partida](../imagenes/partida.png)

![el final](../imagenes/game_over.png)

*GAME OVER. La última vida sigue dibujada: la borra el BASIC un momento después (línea 270).*
