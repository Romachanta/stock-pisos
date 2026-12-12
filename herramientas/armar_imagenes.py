"""Arma imagenes.json: código de artículo -> foto oficial del fabricante.

Manuel (12/12/2026): "las imagenes que mostras de cada modelo. Tienen nombre y marca.
Busca en las paginas oficiales o en la web y coloca la imagen ideal."

Solo se usan fotos de la pieza (la cara del cerámico) sacadas de las páginas oficiales
de cada marca. Si no hay foto oficial del mismo diseño y color, el modelo queda sin foto
y la página muestra el dibujo de siempre: mejor un dibujo que la foto de otro piso.
"""
import json, re, sys

ALB = 'https://alberdi.com.ar/admin/img/producto/'
LOU = 'https://ceramicas-lourdes.com.ar/v2/img/'
CN = 'https://cerronegro.com.ar/wp-content/uploads/'
CAN = 'https://ceramicacanuelas.com.ar/wp-content/uploads/'
TEN = 'https://tendenza.com.ar/wp-content/uploads/'
SP = 'https://www.sanpietroporcelanato.com/wp-content/uploads/'
VITE = 'https://www.viteporcellanato.com/admin/img/producto/'
ILVA = 'https://ilva.com.ar/wp-content/uploads/'

# Alberdi: (id de producto en alberdi.com.ar, color) -> se busca en alberdi.txt
alberdi = {}
for linea in open(sys.argv[1] + '/alberdi.txt', encoding='utf-8'):
    nombre, colores = linea.rstrip('\n').split('|', 1)
    for c in colores.split(';'):
        color, ruta = c.split('>')
        pid = ruta.split('/')[0]
        alberdi[(pid, color.strip().lower())] = ALB + ruta.replace('~', '/prod/lg/')

def a(pid, color):
    return alberdi[(str(pid), color.lower())]

MAPA = {
    # ---- Alberdi cerámica
    '0128765': a(158, 'Beige'),        # 34x51 Calacata beige
    '0128768': a(419, 'Blanco'),       # Glace
    '0128362': a(156, 'Marrón'),       # Salerno marrón
    '0128464': a(420, 'Blanco'),       # Snow
    '0128769': a(208, 'Gris'),         # Veneto gris
    '0128767': a(109, 'Aimara'),       # Aimara (línea Mapuche)
    '0129389': a(476, 'Marrón'),       # Azara marrón
    '0128764': a(158, 'Beige'),        # 36x36 Calacata beige
    '0128412': a(84, 'Beige'),         # California beige
    '0128510': a(338, 'Beige'),        # Ceibo beige
    '0128511': a(332, 'Gris'),         # Jónico gris
    '0128465': a(339, 'Plata'),        # Arcadia plata
    '0128358': a(361, 'Gris'),         # Boccaccio
    '0128887': a(362, 'Gris'),         # Catalunya gris
    '0327264': a(122, 'Piedra Caliza'),
    '0129420': a(314, 'Terra'),        # Rívoli terra
    '0127096': a(84, 'Gris'),          # California gris
    '0128554': a(490, 'Gris'),         # Cardinales gris
    '0129419': a(490, 'Gris'),         # Cardinales 61x61
    '0127093': a(492, 'Gris'),         # Portland gris
    '0128515': a(218, 'Marrón'),       # Stage marrón
    # ---- Alberdi porcellanato
    '0328456': a(242, 'Dark'), '0328457': a(242, 'White'),
    '0128367': a(327, 'Brown'), '0126243': a(327, 'Grey'),     # Madison
    '0128707': a(466, 'Intenso'),      # Marupa intenso
    '0328460': a(496, 'Beige'), '0129236': a(496, 'Beige'), '0129237': a(496, 'Gris'),  # Medley
    '0129342': a(356, 'Alaska'),
    '0129341': a(468, 'Intenso'),      # Arica intenso
    '0329265': a(281, 'Encino'),
    '0129238': a(484, 'Marrón'),       # Pehuén marrón
    '0128991': a(385, 'Black'), '0128370': a(385, 'Black'),   # Akros
    '0128705': a(386, 'Bianco'), '0128371': a(386, 'Bianco'), '0329261': a(471, 'Bianco'),  # Bari
    '0128368': a(352, 'Grey'),         # Bristol grey
    '0128992': a(458, 'Tiza'),         # Calgary tiza pulido
    '0128366': a(240, 'Bianco'), '0129002': a(240, 'Bianco'),  # Ferrara
    '0128589': a(459, 'Gris'),         # Imola gris
    '0129166': a(242, 'White'), '0129413': a(242, 'Dark'), '0329576': a(242, 'White'),
    '0329262': a(242, 'Dark'), '0128841': a(242, 'White'), '0129673': a(242, 'White'),  # Manhattan
    '0128993': a(464, 'Beige'), '0128994': a(464, 'Bianco'),  # Savona pulido
    '0128591': a(462, 'Marfil'),       # Tolima marfil
    '0129001': a(461, 'Gris'),         # Tupungato gris
    '0329577': a(439, 'Natural'),      # Burdeos natural
    '0128592': a(452, 'Beige'), '0129343': a(452, 'Gris'),    # Calacata pulido
    '0128708': a(445, 'Beige'),        # Calacata
    '0128364': a(221, 'Gris'),         # Domo gris
    '0329264': a(417, 'White'),        # Nasau white pulido
    '0128365': a(351, 'Cobalto'),      # Óxido cobalto
    '0129344': a(313, 'Gris'),         # Sahara gris
    '0328458': a(433, 'Gris'),         # Tartaria gris
    '0328459': a(432, 'Bianco'),       # Ancora bianco
    '0129167': a(467, 'Gris'),         # Basilea gris
    '0129168': a(478, 'Gris'),         # Oporto gris
    # ---- Lourdes
    '0129360': LOU + 'madera-lenga-satinada-gris-31x53.jpg',
    '0129608': LOU + 'muro-piedra-text-petroleo-31x53.jpg',
    '0129938': LOU + 'nieve-satinada-31x53.jpg',
    '0129243': LOU + 'subway-brillante-carrara-31x53.jpg',
    '0129060': LOU + 'subway-brillante-negro-31x53.jpg',
    '0129061': LOU + 'travertino-brillante-marfil-31x53.jpg',
    '0129055': LOU + 'blanco-plus-satinado-35x35.jpg',
    '0129291': LOU + 'cotto-satinado-azul-35x35.jpg',
    '0328977': LOU + 'cotto-satinado-gris-35x35.jpg',
    '0123233': LOU + 'cotto-satinado-marfil-35x35.jpg',
    '0125774': LOU + 'cotto-satinado-terra-35x35.jpg',
    '0129057': LOU + 'glaciar-brillante-gris-35x35.jpg',
    '0126098': LOU + 'grafiato-satinado-marfil-35x35.jpg',
    '0329861': LOU + 'travertino-satinado-gris-35x35.jpg',
    '0328979': LOU + 'blanco-plus-56x56.jpg',
    '0125944': LOU + 'calcareo-satinado-color-56x56.jpg',
    '0125107': LOU + 'calcareo-satinado-gris-56x56.jpg',
    '0329819': LOU + 'carrara-brillante-56x56.jpg',
    '0129242': LOU + 'cotto-satinado-gris-56x56.jpg',
    '0125946': LOU + 'cotto-satinado-marfil-56x56.jpg',
    '0125808': LOU + 'madera-eucalipto-satinado-beige-56x56.jpg',
    '0329818': LOU + 'madera-eucalipto-satinado-gris-56x56.jpg',
    '0129292': LOU + 'madera-eucalipto-satinado-marron-56x56.jpg',
    '0129059': LOU + 'leno-brillante-albino-56x56.jpg',
    '0129545': LOU + 'mediterraneo-texturizado-arena-56x56.jpg',
    '0129359': LOU + 'mediterraneo-texturizado-gris-56x56.jpg',
    '0328981': LOU + 'nantes-gris-56x56.jpg',
    '0129058': LOU + 'madera-pino-satinado-claro-56x56.jpg',
    # ---- Cerro Negro
    '0127114': CN + '2023/06/ASPEN-mate_500x500.jpg',
    '0126738': CN + '2023/06/GRANITO-GREY_500x500.jpg',
    '0115480': CN + '2023/06/amazonia-gris_500x500.jpg',
    '0126244': CN + '2024/10/59X59-GRANITO-out-grey.jpg',
    '0126156': CN + '2024/10/59X59-LIFE-gris.jpg',
    '0127552': CN + '2024/10/59X59-LIFE-gris.jpg',
    '0127367': CN + '2024/10/59X59-LIFE-tiza.jpg',
    '0126157': CN + '2023/07/LIFE-TIZA_500x500.jpg',
    '0126159': CN + '2023/07/MOMA-GRIS_500x500.jpg',
    '0125905': CN + '2023/07/500x500-GLACIAR-pulido-panel.jpg',
    '0125767': CN + '2023/07/500x500-MALBEC-panel-1.jpg',
    '0327789': CN + '2023/07/500x500-MALBEC-panel-1.jpg',
    '0125768': CN + '2024/10/59X59-BLEND-cemento-1.jpg',
    # ---- Cañuelas
    '0325156': CAN + '2024/11/macerata.jpg',
    '0129591': CAN + '2024/11/puglia.jpg',
    '0127371': CAN + '2024/11/udine.jpg',
    '0325157': CAN + '2024/11/VICENZA-web.jpg',
    '0320861': CAN + '2024/11/BIANCO-MATE-PANO.jpg',
    '0127005': CAN + '2024/11/calacata-brillanrte.jpg',
    '0124972': CAN + '2024/11/jerez-beige-1.jpg',
    '0323560': CAN + '2024/11/jerez-beige-1.jpg',
    '0115617': CAN + '2024/11/gijon_.jpg',
    '0325159': CAN + '2024/11/malaga-beige.jpg',
    '0128248': CAN + '2024/11/bariloche-web.jpg',
    '0128478': CAN + '2024/11/padua-beige.jpg',
    '0127820': CAN + '2024/11/padua-gris.jpg',
    '0118834': CAN + '2024/11/BOLOGNA_BEIGE_5.jpg',
    '0126938': CAN + '2024/11/CALACATA_F.jpg',
    '0317200': CAN + '2024/11/38d35-rimini-gris.jpg',
    '0328638': CAN + '2024/11/CANNES-C1.jpg',
    # ---- Tendenza (ojo: el Aspen 20x120 es madera, no el mármol Aspen 57x117)
    '0128272': TEN + '2024/09/fossil.jpg',
    '0324321': TEN + '2024/09/forest.jpg',
    '0325533': TEN + '2024/09/larch.jpg',
    '0125875': TEN + '2024/09/ALABASTER-1.jpg',
    '0128328': TEN + '2024/09/Frozzen-brillante-render-2.jpg',
    '0125841': TEN + '2024/09/Frozzen-brillante-render-2.jpg',
    '0127221': TEN + '2024/09/frozzen-30x62-render.jpg',
    '0128269': TEN + '2024/11/aspen-1.jpg', '0126903': TEN + '2024/11/aspen-1.jpg',
    '0128270': TEN + '2024/09/bone.jpg', '0127009': TEN + '2024/09/bone.jpg',
    '0326227': TEN + '2024/09/elegance.jpg',
    '0124691': TEN + '2024/09/lead.jpg',
    '0324318': TEN + '2024/09/steel.jpg', '0128972': TEN + '2024/09/steel.jpg',
    '0128271': TEN + '2024/09/sunny.jpg',
    '0128219': TEN + '2024/09/Black-Cement-1.jpg', '0125583': TEN + '2024/09/Black-Cement-1.jpg',
    '0127397': TEN + '2024/09/FOG_cara-1.jpg',
    '0128221': TEN + '2024/09/moonstone-1.jpg', '0126192': TEN + '2024/09/moonstone-1.jpg',
    '0126504': TEN + '2024/09/OBSIDIAN-1.jpg',
    '0127220': TEN + '2024/09/smoke-cara-1.jpg', '0124692': TEN + '2024/09/smoke-cara-1.jpg',
    '0128971': TEN + '2025/03/CONCEPT-C1.jpg',
    '0128970': TEN + '2025/03/MONTBLANC-C1.jpg',
    '0128969': TEN + '2025/03/PLATINUM-C2.jpg',
    # ---- San Pietro
    '0321623': SP + '2024/12/cementogris2.jpg',
    '0129382': SP + '2024/12/cementomarfil2.jpg',
    '0125719': SP + '2024/12/gloriabeige2.jpg',
    '0129610': SP + '2024/12/gloriagris2.jpg',
    '0321573': SP + '2024/12/kairogris2.jpg',
    '0129939': SP + '2024/12/kairomarfil2.jpg',
    '0129609': SP + '2024/12/carrarabrillante2.jpg',
    '0129742': SP + '2024/12/patagonicoarena2.jpg',
    '0129383': SP + '2024/12/patagonicomercurio2.jpg',
    # ---- Vite
    '0328247': VITE + '25/pieza/bianco-apuano.jpg',
    '0328249': VITE + '25/pieza/bianco-apuano.jpg',
    '0128782': VITE + '27/pieza/calacata.jpg',
    '0128833': VITE + '53/pieza/pecancara1.jpg',
    # ---- Ilva
    '0127743': ILVA + '2022/04/SOHO-LOUNGE-45X90-1-650x650-1.jpeg',
    '0327019': ILVA + '2022/06/LEGNI-ID%C3%89NTICA-IBIRA-1.jpg',
}

# Revisadas a ojo el 12/12/2026 y sacadas: la foto oficial no se parece al nombre
# (Manhattan Dark se ve clara, Bologna beige se ve madera oscura), o es un blanco liso
# que en el celular parece una foto rota (Alaska, Bianco mate), o no carga (Ibirá).
for c in ['0328456', '0129413', '0329262', '0118834', '0129342', '0320861', '0327019']:
    MAPA.pop(c, None)

modelos = {m['c']: m['n'] for m in json.load(open(sys.argv[2]))['modelos']}
faltan = [c for c in MAPA if c not in modelos]
if faltan:
    print('Códigos que no están en el listado:', faltan)
json.dump(dict(sorted((c, u) for c, u in MAPA.items() if c in modelos)),
          open(sys.argv[3], 'w'), indent=0, ensure_ascii=False)
print(len([c for c in MAPA if c in modelos]), 'de', len(modelos), 'modelos con foto oficial')
