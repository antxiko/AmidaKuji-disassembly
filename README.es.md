# Amida Kuji - desensamblado comentado

*(Also [in English](README.md).)*

El desensamblado comentado de **Amida Kuji** (Victor / Pony Canyon, 1983) para MSX, un cartucho de 16 KB: un programa en BASIC con la partida en código máquina.

- **100 %** del binario explicado: 3.088 bytes de código y 13.296 de datos con nombre; ni un byte sin asignar.
- **41,5 %** de las instrucciones comentadas, 156 rutinas y etiquetas.
- El listado reensambla en el volcado **byte a byte** (`make verify`).
- El programa en BASIC entero, línea a línea: [EL PROGRAMA EN BASIC](docs/es/EL-PROGRAMA.md).
- El objeto que alguien apagó, los gatos que salen de golpe y otros hallazgos: [SECRETOS Y FALLOS](docs/es/SECRETOS-Y-FALLOS.md).
- Cada imagen y cada sonido sale de leer la ROM o de ejecutarla en un Z80 escrito en Python.

La web: <https://antxiko.github.io/AmidaKuji-disassembly/es/>
(en inglés: <https://antxiko.github.io/AmidaKuji-disassembly/>).

## Rehacerlo

La imagen del original no se distribuye. Pon la tuya en la raíz como `amidakuji.rom` (sha1 `57851440...`) y ejecuta `make`. Los detalles están en [POR DENTRO](docs/es/POR-DENTRO.md).

## Legal

El juego es de sus titulares. La licencia de `LICENSE` cubre solo las herramientas, los comentarios, el análisis y la documentación. Lee [AVISO-LEGAL.md](AVISO-LEGAL.md).
