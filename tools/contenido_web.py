#!/usr/bin/env python3
"""EL CONTENIDO de la web de este juego: lo unico que es de este juego. Las cifras las comprueba tests/test_web.py."""

NOMBRE = 'Amida Kuji'
EDITOR = 'Victor / JVC'
ANIO = 1983
REPOSITORIO = 'https://github.com/antxiko/AmidaKuji-disassembly'
SHA1 = '57851440420ac87dc52b5a84aecffba7bcac7305'
TAM = 16384
CODIGO = 3088
DATOS = 13296
RUTINAS = 156
INSTRUCCIONES = 1916
COMENTARIOS = 795


def densidad(idioma):
    """El porcentaje comentado, con la coma o el punto de cada idioma."""
    d = "%.1f" % (100.0 * COMENTARIOS / INSTRUCCIONES)
    return d.replace(".", ",") if idioma == "es" else d


PIE_LEGAL = {'es': '<em>Amida Kuji</em> es un juego de Victor / JVC, publicado en 1983 seg&#250;n los cat&#225;logos, para MSX. Todos los '
       'derechos sobre el juego siguen siendo de sus titulares. Este trabajo es de preservaci&#243;n, estudio y '
       'documentaci&#243;n, y la imagen del original no se distribuye.',
 'en': '<em>Amida Kuji</em> is a Victor / JVC, catalogued as a 1983 release, game for the MSX. All rights in the game remain '
       'with their holders. This is preservation, study and documentation work, and the image of the original is not '
       'distributed.'}

PORTADA = {'es': {'titulo': 'Amida Kuji - desensamblado comentado',
        'claim': 'Un pollito sube por una escalera de sorteo japonesa, unos gatos bajan, y t&#250; solo puedes mover los '
                 'pelda&#241;os. Aqu&#237; est&#225; entero: el <b>programa en BASIC</b>, l&#237;nea a l&#237;nea, y la partida, '
                 'en c&#243;digo m&#225;quina. Y sus secretos: <b>un objeto apagado</b> que no habr&#237;a salido ni '
                 'encendi&#233;ndolo, y gatos que llegan de golpe.',
        'ficha': ['Victor / JVC - <b>1984 en la ROM, 1983 en los cat&#225;logos</b>',
                  '<b>16 KB</b>, de los que 11.535 bytes son cero',
                  '<b>MSX</b>',
                  'Volcado <b>57851440...</b>'],
        'aviso': '<b>Aqu&#237; no hay capturas de otro emulador.</b> Cada imagen sale de <b>leer la ROM</b> o de '
                 '<b>ejecutarla</b> en un Z80 escrito en Python, y las partidas est&#225;n jugadas con las teclas.'},
 'en': {'titulo': 'Amida Kuji - commented disassembly',
        'claim': 'A chick climbs a Japanese lottery ladder, cats come down it, and all you can do is slide the rungs. Here it is '
                 'whole: the <b>BASIC program</b>, line by line, and the game itself, in machine code. And its secrets: <b>a '
                 'switched-off item</b> that would not have appeared even switched on, and cats that arrive all at once.',
        'ficha': ['Victor / JVC - <b>1984 in the ROM, 1983 in the catalogues</b>',
                  '<b>16 KB</b>, 11,535 bytes of them zero',
                  '<b>MSX</b>',
                  'Dump <b>57851440...</b>'],
        'aviso': '<b>There are no screenshots from another emulator here.</b> Every picture comes from <b>reading the ROM</b> or '
                 '<b>running it</b> on a Z80 written in Python, and the games are played with the keys.'}}

PAGINAS = [[('THE-GAME.html',
   'EL-JUEGO.html',
   'The game',
   'El juego',
   'how to play, the ladder and the cats',
   'c&#243;mo se juega, la escalera y los gatos'),
  ('THE-PICTURES.html',
   'LOS-DIBUJOS.html',
   'The pictures',
   'Los dibujos',
   'the chick, the cat, the rungs and the logo',
   'el pollito, el gato, los pelda&#241;os y el logotipo'),
  ('THE-SOUND.html',
   'EL-SONIDO.html',
   'The sound',
   'El sonido',
   'the music and the three jingles, in MP3',
   'la m&#250;sica y las tres tonadas, en MP3'),
  ('THE-TEXTS.html',
   'LOS-TEXTOS.html',
   'The texts',
   'Los textos',
   'everything it writes, and who signs it',
   'todo lo que escribe, traducido, y qui&#233;n lo firma')],
 [('SECRETS-AND-BUGS.html',
   'SECRETOS-Y-FALLOS.html',
   'Secrets and bugs',
   'Secretos y fallos',
   'the switched-off item, the cats all at once and a speed-up that never comes',
   'el objeto apagado, los gatos de golpe y una aceleraci&#243;n que no llega')],
 [('THE-PROGRAM.html',
   'EL-PROGRAMA.html',
   'The BASIC program',
   'El programa en BASIC',
   'all 41 lines, with what each one does',
   'las 41 l&#237;neas, con lo que hace cada una'),
  ('UNDER-THE-HOOD.html',
   'POR-DENTRO.html',
   'Under the hood',
   'Por dentro',
   'rebuilding the ROM, the ladder, chance and the memory',
   'rehacer la ROM, la escalera, el azar y la memoria')]]

VIEJAS = {}

LOGOTIPO = 'amida.png'
