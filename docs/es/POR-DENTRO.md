# Por dentro

## Rehacer la ROM

La imagen no se distribuye. Con la tuya en la raíz como `amidakuji.rom` (16.384 bytes, sha1 `57851440420ac87dc52b5a84aecffba7bcac7305`):

    make comprueba    # el sha256 del volcado
    make              # trazado, listado, reensamblado byte a byte y comprobaciones
    make test         # las pruebas (las del juego necesitan una BIOS de MSX con su BASIC)
    make imagenes     # las imágenes de la web (necesita PIL y la BIOS)
    make gif          # los GIF
    make musica       # los MP3 (necesita lameenc)
    make web          # las páginas, con Jekyll
    python3 tools/basic.py    # el programa en BASIC, en texto

## Las cifras

| | |
|---|---|
| bytes de código máquina | 3.088 |
| bytes de datos, con nombre | 13.296 |
| de todo el cartucho, bytes que son 0 | 11.535 |
| bytes sin identificar | 0 |
| instrucciones | 1.916 |
| instrucciones comentadas | 795 (41,5 %) |
| de las instrucciones, `nop` | 631 |
| rutinas y etiquetas | 156 |

Las reglas del juego están reescritas en Python (`tools/reglas.py`) y dan lo mismo que el cartucho en 450 pasos seguidos. Las 18 pantallas comparadas salen iguales punto por punto. Todo está medido en nuestro emulador con la BIOS del National CF-3300, no en un MSX real.

## Un cartucho lleno de huecos

El código no va seguido: cada parte empieza en una dirección redonda (0x9000, 0x9100, 0x9200...), con ceros detrás y con `nop` sueltos por dentro. Parece sitio dejado a propósito para retocar una rutina sin mover las demás, pero eso es una suposición.

| Zona | Qué hay |
|---|---|
| 0x8013-0x8522 | el programa en BASIC |
| 0x9000-0x9CAA | la partida: pasos, pollito, gatos, choques, tonadas |
| 0xA000-0xA928 | la escalera, la pantalla, el azar, el mando, la música |
| 0xB000-0xB127 | las notas |
| 0xB700-0xBCFF | los dibujos |
| 0xBF00-0xBFF0 | tablas y textos |

## La cabecera

INIT vale 0: no hay nada que arrancar. Lo que lleva es TEXT, en 0x8008, que apunta al programa en BASIC (0x8012). Por eso vive en 0x8000: el sitio normal de un cartucho, 0x4000, lo ocupa el propio BASIC.

## Un paso

`paso` (0x9160) hace siempre lo mismo: mueve el pollito, mete una fila nueva cada cuatro pasos, mueve los gatos, lee el mando, mira los choques, dibuja y espera. Son unos ocho pasos por segundo.

## La escalera

Es una tabla de 13 filas de 11 casillas en 0xD200. Cada fila nueva sale de `fila_al_azar`, que toma una de las 16 combinaciones de 0xBF90 y se salta un hueco detrás de cada peldaño: por eso nunca hay dos seguidos.

## El azar

`al_azar` (0xA6FA) no hace cuentas: lee bytes de la ROM del ordenador entre 0x0800 y 0x0BFF, y avanza lo que diga el registro R del Z80. En un MSX con otra BIOS, el azar es otro.

## La memoria

| Dirección | Qué hay |
|---|---|
| 0xD000 a 0xD009 | dónde está cada tabla de la VRAM; lo pone el BASIC |
| 0xD024 | lo subido |
| 0xD028, 0xD02A | los puntos y el récord |
| 0xD02E | las vidas |
| 0xD031 | con qué se juega |
| 0xD035 | la fila elegida |
| 0xD036 | cuántos gatos puede haber |
| 0xD050 | la espera que nadie usa |
| 0xD100 | doce objetos de cuatro bytes: y, x, hacia dónde y color |
| 0xD200 | la escalera |
| 0xD340 | la copia de la pantalla |
