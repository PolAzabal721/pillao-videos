# Guiones de las 21 historias de Pillao Cartas (lote c3, dic 2026). Voz de Marcos. Cada vídeo, un escenario distinto.
# Las palabras entre *asteriscos* salen en amarillo en los subtítulos.
# Frase: f (texto), cam (plano, cerca, lado, ladoI, alto, abierto, bajo, detalle, dos, espalda), pose ("prota" o {quien: "pose/cara"}),
# prop (accesorios), donde (mano, manoI, dos, mesa, flota, pj:<quien>), fx (lluvia:N, monedas:N, confeti:N, rayos), icono (id[@c|@d]), chip, anim (abrir, girar).
V = []
def v(id, escenario, gancho, prota, frases, otros=None, props=None, hashtags=""):
    V.append(dict(id=id, escenario=escenario, gancho=gancho, prota=prota, otros=otros or {}, props=props or {}, frases=frases, hashtags=hashtags))

AZUL = 0x2b3fd1
# 1 · Pikachu Illustrator (real)
v("c3-01", "redaccion", "Una carta de un concurso de dibujo acaba de venderse por 16 millones",
  {"ropa": AZUL},
  [dict(f="Esta *carta* era el premio de un concurso de dibujo… y acaba de venderse por *dieciséis millones*.", cam="plano", pose="sorpresa/sorpresa", prop=["holo:11"], donde="flota", fx=["rayos"], icono="dolar"),
   dict(f="Japón, *1998*. Una revista infantil pide a los niños que dibujen criaturas para el juego de cartas.", cam="abierto", pose={"prota": "escribe/feliz"}, icono="dibujo"),
   dict(f="A los *ganadores* les manda un regalo que no se vende en ninguna tienda.", cam="lado", pose="ensena/feliz", prop=["carta:5"], donde="mano", icono="regalo"),
   dict(f="Una carta con un *pincel* dibujado: la carta del *ilustrador*.", cam="detalle", prop=["holo:11"], donde="mesa", icono="estrella@d"),
   dict(f="Se repartieron unas *treinta y nueve*. Ni una más.", cam="cerca", pose="piensa/normal", chip="≈ 39 copias"),
   dict(f="Pasan los años… y esos niños crecen sin saber lo que guardan en un cajón.", cam="alto", pose="hombros/normal", icono="reloj"),
   dict(f="Un youtuber famoso consigue la única copia en estado *perfecto*: cinco millones de dólares.", cam="dos", pose={"prota": "senala/feliz", "b": "celebra/feliz"}, prop=["slab:11"], donde="pj:b", chip="5.275.000 $", icono="trofeo@d"),
   dict(f="Y en *febrero* de este año la subasta: *dieciséis millones* y medio.", cam="bajo", pose="celebra/feliz", fx=["monedas:40"], chip="16.492.000 $"),
   dict(f="Récord mundial para una carta que empezó como el *premio* de un dibujo.", cam="plano", pose="saluda/feliz", icono="trofeo"),
   dict(f="Así que si de pequeño ganaste un *concurso*… mira bien en ese cajón.", cam="cerca", pose="senalaI/feliz", icono="lupa@d")],
  otros={"b": {"ropa": 0xffb703, "peinado": "pinchos", "pelo": 0xf4d35e}},
  hashtags="#pokemontcg #cartaspokemon #coleccionismo #curiosidades")

# 2 · Black Lotus (real)
v("c3-02", "subasta", "Una carta de 1993 con una flor dibujada se pagó como un piso",
  {"ropa": 0x6a4c93, "peinado": "mono", "pelo": 0x3d2b1f},
  [dict(f="Esta *flor* dibujada en una carta de 1993 se pagó como un *piso*.", cam="plano", pose="sorpresa/sorpresa", prop=["holo:2"], donde="flota", fx=["rayos:ffffff"], icono="flor"),
   dict(f="Se llama *Loto Negro*, y salió en la primera tirada del juego de cartas *Magic*.", cam="lado", pose="ensena/feliz", prop=["carta:2"], donde="mano", icono="estrella@d"),
   dict(f="El efecto era *brutal*: la juegas, la sacrificas y te da tres de maná de golpe.", cam="cerca", pose="puno/feliz", icono="rayo"),
   dict(f="Tan *bestia* que acabó prohibida en casi todos los formatos.", cam="ladoI", pose="hombros/normal", icono="candado@d"),
   dict(f="Y como nunca se volvió a imprimir, cada copia que queda vale *más* cada año.", cam="alto", pose="piensa/normal", icono="sube"),
   dict(f="En *2021* sale a subasta una copia casi *perfecta*.", cam="abierto", pose={"prota": "quieto/normal", "b": "llama/feliz"}, prop=["slab:2"], donde="mesa", icono="martillo"),
   dict(f="La gente sube… y sube… y sube.", cam="dos", pose={"prota": "sorpresa/sorpresa", "b": "llama/grita"}, chip="300.000 $", chipCol="#ffb703"),
   dict(f="Martillazo final: *quinientos once mil* dólares.", cam="bajo", pose="celebra/feliz", fx=["monedas:40"], chip="511.100 $"),
   dict(f="Por una carta de *1993* que en su día venía en un sobre de unos pocos dólares.", cam="detalle", prop=["sobre"], donde="mesa", icono="sobre"),
   dict(f="Una *flor* pequeñita… con el precio de una casa.", cam="cerca", pose="saluda/feliz", icono="casa@d")],
  otros={"b": {"ropa": 0x1d3557, "gafas": True, "peinado": "calvo", "barba": 0xdddddd}},
  hashtags="#magicthegathering #mtg #blacklotus #coleccionismo")

# 3 · El Anillo Único (real)
v("c3-03", "cabana_nieve", "Solo existía una carta así en el mundo… y la encontró un chico de Toronto",
  {"ropa": 0xbc4749, "gorro": 0x2a9d8f},
  [dict(f="Solo existía *una* carta así en todo el mundo… y la encontró un chico de *Toronto*.", cam="plano", pose="sorpresa/sorpresa", prop=["holo:9"], donde="flota", fx=["rayos:ffd23f"], icono="anillo"),
   dict(f="En *2023* Magic saca cartas de *El Señor de los Anillos*.", cam="abierto", pose="sentado/feliz", prop=["caja"], donde="mesa", icono="libro"),
   dict(f="Y esconden una sola copia numerada del *Anillo Único*. Una entre millones de sobres.", cam="detalle", prop=["sobre"], donde="mesa", icono="lupa@d"),
   dict(f="Medio mundo se pone a buscarla. Una tienda de Nueva York ofrece *un millón*.", cam="lado", pose="piensa/normal", chip="1.000.000 $"),
   dict(f="Y una tienda de *España* sube la apuesta: *dos millones* de euros.", cam="ladoI", pose="sorpresa/sorpresa", chip="2.000.000 €", chipCol="#ffb703", icono="mundo"),
   dict(f="Entonces Brook, un chico que trabaja en una tienda de Toronto, abre un sobre… y *ahí está*.", cam="cerca", pose="abre/sorpresa", prop=["sobre"], donde="dos", anim="abrir", fx=["lluvia:10"]),
   dict(f="Le *tiemblan* las manos. Lo graba y lo sube a TikTok.", cam="bajo", pose="sujeta/sorpresa", prop=["holo:9"], donde="dos", icono="camara"),
   dict(f="Y al final se la vende a un *cantante* famoso, fan de Magic de toda la vida.", cam="dos", pose={"prota": "ensena/feliz", "b": "celebra/feliz"}, prop=["slab:9"], donde="mano", icono="estrella@d"),
   dict(f="Por algo más de *dos millones* de dólares.", cam="plano", pose="celebra/feliz", fx=["monedas:40"], chip="+2.000.000 $"),
   dict(f="*Una* carta en todo el mundo… y le tocó a él.", cam="cerca", pose="saluda/feliz", icono="corazon")],
  otros={"b": {"ropa": 0x222222, "peinado": "largo", "pelo": 0x3d2b1f, "barba": 0x3d2b1f}},
  hashtags="#magicthegathering #mtg #señordelosanillos #onering")

# 4 · Tyler y la carta única (real)
v("c3-04", "hospital", "Hay una carta de la que solo existe una copia… y se hizo para un niño",
  {"ropa": 0x3a86ff, "peinado": "pinchos", "pelo": 0x6f4518},
  [dict(f="Hay una carta de *Yu-Gi-Oh!* de la que solo existe *una* copia… y se hizo para un niño.", cam="plano", pose="saluda/feliz", prop=["holo:13"], donde="flota", fx=["rayos:80ffdb"], icono="corazon"),
   dict(f="Se llamaba *Tyler*, tenía cáncer y le encantaba el juego.", cam="cerca", pose="sentado/normal", icono="hospital"),
   dict(f="Una fundación que cumple *deseos* de niños enfermos le preguntó qué quería.", cam="lado", pose={"prota": "piensa/feliz", "b": "ensena/feliz"}, icono="regalo@d"),
   dict(f="Y Tyler pidió… *diseñar su propia carta*.", cam="dos", pose={"prota": "sorpresa/sorpresa", "b": "celebra/feliz"}, prop=["carta:13"], donde="pj:b"),
   dict(f="Imaginó un *guerrero*, y los creadores del juego lo hicieron realidad.", cam="detalle", prop=["holo:13"], donde="mesa", icono="dibujo"),
   dict(f="La imprimieron *una sola vez*. Nunca ha salido en ningún sobre.", cam="alto", pose="sujeta/feliz", prop=["holo:13"], donde="dos", chip="1 de 1"),
   dict(f="Y lo mejor de la historia: Tyler *se curó*.", cam="bajo", pose="celebra/feliz", fx=["confeti"], icono="estrella@d"),
   dict(f="Hoy es una de las cartas más *raras* del mundo.", cam="ladoI", pose="ensena/feliz", prop=["slab:13"], donde="mano", icono="trofeo"),
   dict(f="Pero lo importante nunca fue el precio. Fue la carta de *su* deseo.", cam="cerca", pose="saluda/feliz", icono="corazon@d")],
  otros={"b": {"ropa": 0xffffff, "peinado": "coleta", "pelo": 0x1b1726}},
  hashtags="#yugioh #cartasyugioh #historiasbonitas #coleccionismo")

# 5 · Colegios que prohibieron las cartas (real)
v("c3-05", "aula", "En 1999 muchos colegios prohibieron estas cartas",
  {"ropa": 0xff9f1c, "gorra": 0xe63946},
  [dict(f="En *1999* muchos colegios *prohibieron* estas cartas.", cam="plano", pose="sorpresa/sorpresa", prop=["carta:4"], donde="flota", icono="candado"),
   dict(f="Las cartas de *Pokémon* acababan de llegar y *todo* el patio estaba enganchado.", cam="abierto", pose="corre/feliz", fx=["lluvia:14"], icono="colegio@d"),
   dict(f="Se cambiaban en el recreo, en clase… y debajo de la *mesa* durante el examen.", cam="lado", pose="escribe/feliz", prop=["carta:6"], donde="mesa"),
   dict(f="Y empezaron los problemas: cambios *injustos*, cartas que desaparecían, peleas.", cam="dos", pose={"prota": "hombros/normal", "b": "puno/grita"}, icono="aviso"),
   dict(f="Los niños mayores cambiaban cartas *normales* por las brillantes de los pequeños.", cam="ladoI", pose={"prota": "triste/triste", "b": "ensena/feliz"}, prop=["holo:7"], donde="pj:b"),
   dict(f="Y los profesores dijeron *basta*: cartas *prohibidas* dentro del colegio.", cam="alto", pose={"prota": "triste/triste", "b": "senala/normal"}, icono="candado@d"),
   dict(f="Pasó en colegios de medio mundo, de Estados Unidos a *Europa*.", cam="cerca", pose="piensa/normal", icono="mundo"),
   dict(f="Así que si te *requisaron* alguna… no eras el único.", cam="plano", pose="saluda/feliz", icono="corazon@d")],
  otros={"b": {"ropa": 0x2d6a4f, "gafas": True, "peinado": "mono", "pelo": 0x6c584c}},
  hashtags="#pokemon #cartaspokemon #nostalgia #años90")

# 6 · La caja falsa del youtuber (real)
v("c3-06", "plato_tv", "Pagó tres millones y medio por una caja de sobres… y dentro no era lo que parecía",
  {"ropa": 0x111111, "peinado": "flequillo", "pelo": 0xf4d35e},
  [dict(f="Pagó *tres millones y medio* por una caja de sobres… y dentro no era lo que parecía.", cam="plano", pose="sorpresa/sorpresa", prop=["caja"], donde="mesa", icono="aviso", chip="3.500.000 $", chipCol="#e5484d"),
   dict(f="Era una caja de la *primera edición* de Pokémon, de *1999*, sin abrir.", cam="detalle", prop=["caja"], donde="mesa", icono="estrella"),
   dict(f="El comprador, un youtuber famoso, la iba a abrir *en directo* delante de miles de personas.", cam="abierto", pose={"prota": "saluda/feliz", "b": "ensena/feliz"}, icono="tele@d"),
   dict(f="Unos expertos la revisan antes y cortan el *plástico* con cuidado.", cam="lado", pose={"prota": "piensa/normal", "b": "agacha/normal"}, icono="tijeras"),
   dict(f="Abren el primer sobre y… *no son cartas de Pokémon*.", cam="cerca", pose="sorpresa/grita", prop=["sobre"], donde="mesa", anim="abrir"),
   dict(f="Eran cartas de *G.I. Joe*, un juego de soldaditos que no tenía nada que ver.", cam="dos", pose={"prota": "triste/triste", "b": "hombros/normal"}, fx=["lluvia:12"]),
   dict(f="La caja era *falsa*. Alguien la había rellenado y la había vuelto a precintar.", cam="alto", pose="triste/triste", icono="candado@d"),
   dict(f="Tres millones y medio… por un puñado de cartas de *soldaditos*.", cam="bajo", pose="hombros/normal", chip="−3.500.000 $", chipCol="#e5484d"),
   dict(f="Por eso los coleccionistas lo repiten siempre: antes de pagar, *revisa la caja*.", cam="plano", pose="senala/feliz", icono="lupa@d")],
  otros={"b": {"ropa": 0x6c757d, "gafas": True, "peinado": "calvo"}},
  hashtags="#pokemon #cartaspokemon #estafa #coleccionismo")

# 7 · El Blastoise de prueba (real)
v("c3-07", "reunion90", "Esta carta nunca salió a la venta… y se pagó a 360.000 dólares",
  {"ropa": 0x1982c4, "gafas": True},
  [dict(f="Esta carta *nunca* salió a la venta… y se pagó a *trescientos sesenta mil* dólares.", cam="plano", pose="sorpresa/sorpresa", prop=["holo:1"], donde="flota", fx=["rayos:5ee7df"], chip="360.000 $"),
   dict(f="Estamos en *1998*. Una empresa americana quiere vender las cartas de Pokémon fuera de Japón.", cam="abierto", pose={"prota": "ensena/feliz", "b": "sentado/normal"}, icono="mundo"),
   dict(f="Pero antes tiene que *convencer* a Nintendo.", cam="dos", pose={"prota": "llama/feliz", "b": "piensa/normal"}, icono="pregunta@d"),
   dict(f="Así que imprime unas pocas cartas de *muestra* en inglés para enseñarlas en la reunión.", cam="detalle", prop=["carta:1"], donde="mesa", icono="libro"),
   dict(f="Una de ellas, un *Blastoise* brillante de prueba.", cam="cerca", pose="sujeta/feliz", prop=["holo:1"], donde="dos", icono="estrella@d"),
   dict(f="La reunión sale *bien*… y esas muestras desaparecen de la vista durante años.", cam="lado", pose={"prota": "celebra/feliz", "b": "saluda/feliz"}),
   dict(f="Más de *veinte años* después, una aparece en una casa de subastas.", cam="alto", pose="piensa/normal", icono="martillo"),
   dict(f="Y en *2021* alguien paga por ella trescientos sesenta mil dólares.", cam="bajo", pose="celebra/feliz", fx=["monedas:36"], chip="360.000 $"),
   dict(f="Una carta que solo existía para *convencer*… y acabó convenciendo a todos.", cam="plano", pose="saluda/feliz", icono="corazon")],
  otros={"b": {"ropa": 0x8d99ae, "peinado": "calvo", "barba": 0x5c5c5c}},
  hashtags="#pokemon #cartaspokemon #blastoise #coleccionismo")

# 8 · La carta que se tiraba desde arriba (real, con leyenda)
v("c3-08", "sotano", "Hubo una carta de Magic que se jugaba tirándola desde lo alto",
  {"ropa": 0x264653, "peinado": "coleta", "pelo": 0x9a3412},
  [dict(f="Hubo una carta de Magic que se jugaba *tirándola* desde lo alto.", cam="plano", pose="lanza/feliz", prop=["carta:8"], donde="flota", fx=["lluvia:8"], icono="rayo"),
   dict(f="Se llamaba *Orbe del Caos* y salió en *1993*.", cam="cerca", pose="ensena/feliz", prop=["holo:8"], donde="mano", icono="estrella@d"),
   dict(f="Sus instrucciones decían: déjala caer sobre la mesa desde *treinta centímetros* como mínimo.", cam="alto", pose="lanza/feliz", icono="dados"),
   dict(f="Y todas las cartas del rival que *tocara*… destruidas.", cam="detalle", prop=["carta:3", "carta:4", "carta:5"], donde="mesa", icono="fuego"),
   dict(f="Así que la gente empezó a hacer *trampas* con mucho arte.", cam="dos", pose={"prota": "piensa/feliz", "b": "puno/grita"}),
   dict(f="Dicen que hubo quien la *rompía* en pedacitos para tocar más cartas a la vez.", cam="lado", pose="lanza/feliz", fx=["confeti:50"], icono="tijeras@d"),
   dict(f="Al final la *prohibieron* en los torneos y dejaron de imprimirla.", cam="ladoI", pose={"prota": "triste/triste", "b": "hombros/normal"}, icono="candado"),
   dict(f="Hoy es una *pieza de museo* para los coleccionistas de Magic.", cam="bajo", pose="sujeta/feliz", prop=["slab:8"], donde="dos", icono="trofeo@d"),
   dict(f="La única carta en la que *apuntar* era más importante que la estrategia.", cam="plano", pose="saluda/feliz", icono="estrella")],
  otros={"b": {"ropa": 0xe9c46a, "peinado": "flequillo", "pelo": 0x1b1726, "gafas": True}},
  hashtags="#magicthegathering #mtg #curiosidades #juegosdecartas")

# 9 · Los menús infantiles del 25 aniversario (real)
v("c3-09", "hamburgueseria", "En 2021 la gente compraba menús infantiles… y tiraba la comida",
  {"ropa": 0xe63946},
  [dict(f="En *2021* la gente compraba menús infantiles… y se iba sin mirar la *comida*.", cam="plano", pose="sorpresa/sorpresa", prop=["sobre"], donde="flota", icono="hamburguesa"),
   dict(f="Pokémon cumplía *veinticinco* años y una cadena de hamburgueserías regalaba sobres en sus menús.", cam="abierto", pose="saluda/feliz", icono="regalo@d", chip="25 años"),
   dict(f="Sobres pequeñitos, de *cuatro* cartas. Para los niños.", cam="detalle", prop=["sobre", "carta:1", "carta:2"], donde="mesa"),
   dict(f="Pero los *revendedores* hicieron cuentas.", cam="cerca", pose="piensa/normal", icono="euro"),
   dict(f="Compraban menús a *montones*, se quedaban los sobres y los revendían por internet.", cam="lado", pose={"prota": "hombros/normal", "b": "corre/feliz"}, fx=["lluvia:16"], icono="carro@d"),
   dict(f="Los niños llegaban y ya *no quedaban* sobres.", cam="dos", pose={"prota": "triste/triste", "b": "triste/triste"}, icono="aviso"),
   dict(f="La cadena tuvo que poner *límites*: tantos sobres por persona y por pedido.", cam="alto", pose={"prota": "senala/normal"}, icono="candado"),
   dict(f="Unos sobres pensados para los *niños*… convertidos en negocio.", cam="cerca", pose="hombros/normal", icono="pregunta@d"),
   dict(f="Así que si tu hermano pequeño se quedó sin el suyo… ya sabes *por qué*.", cam="plano", pose="saluda/feliz", icono="corazon")],
  otros={"b": {"ropa": 0x6c757d, "gorra": 0x111111}},
  hashtags="#pokemon #cartaspokemon #reventa #curiosidades")

# 10 · Las tiendas que dejaron de vender cartas (real)
v("c3-10", "supermercado", "Una cadena de tiendas enorme dejó de vender cartas de Pokémon",
  {"ropa": 0x2a9d8f, "gorra": 0xffb703},
  [dict(f="Una cadena de tiendas *enorme* tuvo que dejar de vender cartas de Pokémon.", cam="plano", pose="sorpresa/sorpresa", prop=["caja"], donde="mesa", icono="tienda"),
   dict(f="Estados Unidos, *2021*. Las cartas viven un boom y los precios se disparan.", cam="abierto", pose="anda/feliz", icono="sube@d"),
   dict(f="Cada vez que llegaba un *pedido*, había cola antes de abrir.", cam="lado", pose={"prota": "corre/feliz", "b": "corre/feliz"}, icono="reloj"),
   dict(f="Los estantes se vaciaban en *minutos*… y la mayoría acababan en reventa.", cam="detalle", prop=["caja"], donde="mesa", fx=["lluvia:10@mesa"], icono="carro@d"),
   dict(f="Hasta que en mayo hubo una *pelea* en el aparcamiento de una tienda por unas cartas.", cam="dos", pose={"prota": "puno/grita", "b": "sorpresa/sorpresa"}, icono="aviso"),
   dict(f="Y la cadena dijo *basta*: nada de cartas en las tiendas durante una temporada.", cam="alto", pose="triste/triste", icono="candado@d"),
   dict(f="Solo se podían comprar por *internet*.", cam="cerca", pose="ensena/normal", prop=["movil"], donde="mano", icono="mundo"),
   dict(f="Unas cartas de *colorines*… que pusieron en jaque a una cadena gigante.", cam="plano", pose="hombros/feliz", icono="cartas")],
  otros={"b": {"ropa": 0x9d4edd, "peinado": "coleta", "pelo": 0x1b1726}},
  props={"movil": {"pantalla": "TIENDA ONLINE|Cartas|Añadir"}},
  hashtags="#pokemon #cartaspokemon #reventa #historias")

# 11 · La caja de galletas de la abuela (inventada)
v("c3-11", "desvan", "Mi abuela guardaba algo en una caja de galletas… y no eran galletas",
  {"ropa": 0x5390d9},
  [dict(f="Mi abuela guardaba algo en una *caja de galletas*… y no eran galletas.", cam="plano", pose="sujeta/sorpresa", prop=["lata"], donde="dos", icono="pregunta"),
   dict(f="La encontré subiendo al *desván* a buscar los adornos de Navidad.", cam="abierto", pose="anda/feliz", icono="casa@d"),
   dict(f="Estaba al fondo de un *baúl*, debajo de mantas que olían a otra época.", cam="lado", pose="agacha/normal", prop=["lata"], donde="mesa"),
   dict(f="Dentro había *sobres* sin abrir… de cuando mi padre era pequeño.", cam="detalle", prop=["sobre", "sobre:2"], donde="mesa", icono="reloj"),
   dict(f="Mi abuela se los *confiscó* un día por portarse mal… y se le olvidó devolvérselos.", cam="dos", pose={"prota": "piensa/feliz", "b": "hombros/feliz"}),
   dict(f="Bajé corriendo con la caja. Mi padre la vio y se puso *blanco*.", cam="cerca", pose={"prota": "corre/feliz"}, icono="aviso@d"),
   dict(f="Abrimos uno *juntos*, en la mesa de la cocina.", cam="ladoI", pose="abre/feliz", prop=["sobre"], donde="dos", anim="abrir", fx=["lluvia:12"]),
   dict(f="No salió nada de *valor*. Salió algo mejor: mi padre contando historias de su colegio toda la tarde.", cam="alto", pose="sentado/feliz", icono="corazon"),
   dict(f="El otro sobre sigue *cerrado*. Lo abriremos cuando yo tenga hijos.", cam="plano", pose="saluda/feliz", prop=["sobre:2"], donde="flota")],
  otros={"b": {"ropa": 0xb5838d, "peinado": "mono", "pelo": 0xdddddd, "gafas": True, "vestido": True}},
  props={"sobre:2": {"a": "#3a86ff", "b": "#80ffdb", "c": "#1d3557", "n": 7}},
  hashtags="#cartas #historias #abuela #nostalgia")

# 12 · La bici a cambio de una carta (inventada)
v("c3-12", "parque", "Cambié mi bici por una carta… y fue el peor cambio de mi vida",
  {"ropa": 0xf72585, "gorra": 0x3a0ca3},
  [dict(f="Con diez años cambié mi *bici* por una sola carta.", cam="plano", pose="ensena/feliz", prop=["holo:4"], donde="mano", icono="bici"),
   dict(f="Un chaval del barrio la sacó en el *parque* y brillaba como un trozo de sol.", cam="abierto", pose={"prota": "sorpresa/sorpresa", "b": "ensena/feliz"}, prop=["holo:4"], donde="pj:b", fx=["rayos"]),
   dict(f="—Te la cambio por tu bici, me dijo. Y yo dije que *sí* sin pensarlo.", cam="dos", pose={"prota": "celebra/feliz", "b": "saluda/feliz"}),
   dict(f="Llegué a casa *andando*, con la carta en el bolsillo como si fuera un tesoro.", cam="lado", pose="anda/feliz", icono="casa@d"),
   dict(f="Mi madre me preguntó por la bici… y ahí empezó el *problema*.", cam="cerca", pose="triste/triste", icono="aviso"),
   dict(f="Me obligó a ir a buscar al chaval para *deshacer* el cambio.", cam="ladoI", pose="corre/normal"),
   dict(f="Pero el chaval ya se había ido de *vacaciones* con mi bici.", cam="alto", pose="hombros/triste", icono="calendario@d"),
   dict(f="Un verano entero *andando*… con la carta guardada en una funda.", cam="bajo", pose="anda/normal", prop=["slab:4"], donde="mano"),
   dict(f="Años después la miré en internet. Valía *dos euros*.", cam="detalle", prop=["movil"], donde="mesa", chip="2 €", chipCol="#e5484d"),
   dict(f="Pero oye… *qué bonita* brillaba.", cam="plano", pose="saluda/feliz", prop=["holo:4"], donde="flota", fx=["rayos"])],
  otros={"b": {"ropa": 0x4cc9f0, "peinado": "pinchos", "pelo": 0x6f4518}},
  props={"movil": {"pantalla": "Precio hoy|2,00 €"}},
  hashtags="#cartas #historias #infancia #humor")

# 13 · La tienda que cerraba (inventada)
v("c3-13", "tienda", "El último día de la tienda de cartas del barrio, el dueño hizo algo que nadie esperaba",
  {"ropa": 0x8338ec},
  [dict(f="El último día de la tienda de cartas de mi barrio, el dueño hizo algo que *nadie* esperaba.", cam="plano", pose="quieto/normal", icono="tienda"),
   dict(f="Tomás llevaba *treinta años* detrás de ese mostrador.", cam="dos", pose={"prota": "saluda/feliz", "b": "saluda/feliz"}, icono="reloj@d"),
   dict(f="Ahí aprendimos a *jugar* media generación del barrio.", cam="abierto", pose="sentado/feliz", prop=["carta:1", "carta:2"], donde="mesa"),
   dict(f="Pero el alquiler subió y tuvo que *cerrar*.", cam="cerca", pose={"prota": "triste/triste"}, icono="baja"),
   dict(f="El último sábado nos llamó a *todos* los que habíamos jugado allí alguna vez.", cam="lado", pose={"b": "llama/feliz", "prota": "anda/feliz"}),
   dict(f="Sacó una caja de sobres que llevaba *años* guardando…", cam="detalle", prop=["caja"], donde="mesa", icono="regalo"),
   dict(f="…y la *repartió* entera: un sobre para cada uno.", cam="ladoI", pose={"prota": "sujeta/sorpresa", "b": "ensena/feliz"}, prop=["sobre"], donde="dos"),
   dict(f="Los abrimos a la vez, como cuando éramos pequeños.", cam="alto", pose="abre/feliz", prop=["sobre"], donde="dos", anim="abrir", fx=["lluvia:14"]),
   dict(f="Ese día no *ganó* nadie… y a la vez ganamos todos.", cam="plano", pose="celebra/feliz", fx=["confeti"], icono="corazon@d")],
  otros={"b": {"ropa": 0x6c584c, "peinado": "calvo", "barba": 0xbbbbbb, "gafas": True}},
  hashtags="#cartas #tiendadebarrio #historias #comunidad")

# 14 · La carta partida (inventada)
v("c3-14", "dormitorio", "Mi hermano y yo partimos una carta por la mitad… y la guardamos así diez años",
  {"ropa": 0xffbe0b, "peinado": "pinchos", "pelo": 0x3d2b1f},
  [dict(f="Mi hermano y yo *partimos* una carta por la mitad… y la guardamos así *diez años*.", cam="plano", pose="ensena/feliz", prop=["carta:6"], donde="mano", icono="tijeras"),
   dict(f="Era la única carta *brillante* que teníamos, y los dos la queríamos.", cam="cerca", pose={"prota": "sujeta/feliz"}, prop=["holo:6"], donde="dos", fx=["rayos"]),
   dict(f="Discutimos toda la *noche*, cada uno desde su litera.", cam="lado", pose={"prota": "puno/grita", "b": "puno/grita"}, icono="luna@d"),
   dict(f="Hasta que mi hermano cogió las *tijeras*… y la cortó por la mitad.", cam="dos", pose={"b": "lanza/feliz", "prota": "sorpresa/sorpresa"}),
   dict(f="Media para ti, media para mí. *Problema resuelto*.", cam="detalle", prop=["carta:6", "carta:9"], donde="mesa"),
   dict(f="Él se fue a estudiar *fuera*, y cada uno se llevó su mitad.", cam="alto", pose={"prota": "saluda/triste", "b": "anda/feliz"}, icono="tren"),
   dict(f="Diez años después, en su *boda*, me dio un sobrecito.", cam="ladoI", pose={"b": "ensena/feliz", "prota": "sorpresa/sorpresa"}, prop=["sobre"], donde="pj:b", icono="corazon@d"),
   dict(f="Dentro estaba su mitad… *pegada* a una nota: «ya está entera».", cam="cerca", pose="sujeta/feliz", prop=["holo:6"], donde="dos", fx=["rayos:ffd23f"]),
   dict(f="La carta no vale nada. Pero no la *cambio* por ninguna.", cam="plano", pose="celebra/feliz", fx=["confeti"])],
  otros={"b": {"ropa": 0x06d6a0, "peinado": "flequillo", "pelo": 0x3d2b1f}},
  hashtags="#cartas #hermanos #historias #emocionante")

# 15 · La botella del mar (inventada)
v("c3-15", "playa", "El mar me devolvió una botella… y dentro había una carta",
  {"ropa": 0x00b4d8, "gorra": 0xffffff},
  [dict(f="El mar me devolvió una *botella*… y dentro había una carta.", cam="plano", pose="sorpresa/sorpresa", prop=["botella"], donde="mano", icono="botella"),
   dict(f="La vi brillar en la *orilla* al atardecer, medio enterrada en la arena.", cam="abierto", pose="anda/feliz", icono="ola@d"),
   dict(f="Era de *cristal* verde, con un corcho y un papel enrollado.", cam="detalle", prop=["botella"], donde="mesa"),
   dict(f="Dentro, una carta brillante y una nota: «*Para quien la encuentre*».", cam="cerca", pose="sujeta/sorpresa", prop=["holo:14"], donde="dos", fx=["rayos:ffd23f"]),
   dict(f="La firmaba un niño de *Portugal*. Ponía su ciudad y la fecha: hacía *tres años*.", cam="lado", pose="piensa/normal", icono="mundo"),
   dict(f="Le escribí por *carta* a la dirección de su colegio, sin muchas esperanzas.", cam="alto", pose="escribe/feliz", icono="sobre@d"),
   dict(f="Un mes después llegó la *respuesta*… con otra carta de regalo.", cam="dos", pose={"prota": "celebra/feliz", "b": "saluda/feliz"}, prop=["carta:3"], donde="mano"),
   dict(f="Ahora nos *cambiamos* cartas por correo cada verano.", cam="bajo", pose="ensena/feliz", fx=["lluvia:10"], icono="corazon"),
   dict(f="Todo por una *botella* que tardó tres años en llegar.", cam="plano", pose="saluda/feliz", prop=["botella"], donde="flota")],
  otros={"b": {"ropa": 0xff5d8f, "peinado": "coleta", "pelo": 0x6f4518}},
  hashtags="#cartas #historias #playa #amistad")

# 16 · El sobre en la lavadora (inventada)
v("c3-16", "lavanderia", "Metí un sobre de cartas en la lavadora sin querer",
  {"ropa": 0x7209b7},
  [dict(f="Metí un *sobre* de cartas en la lavadora… sin querer.", cam="plano", pose="sorpresa/grita", prop=["sobre"], donde="flota", icono="lavadora"),
   dict(f="Lo había comprado esa *mañana* y me lo dejé en el bolsillo del pantalón.", cam="lado", pose="hombros/normal", icono="reloj@d"),
   dict(f="Me acordé cuando la lavadora ya estaba *centrifugando*.", cam="cerca", pose="sorpresa/sorpresa", icono="aviso"),
   dict(f="Cuarenta minutos *eternos* mirando el tambor dar vueltas.", cam="alto", pose="quieto/normal"),
   dict(f="Al sacarlo… el sobre estaba *intacto*. Ni una gota dentro.", cam="detalle", prop=["sobre"], donde="mesa", fx=["rayos:80ffdb"], icono="estrella@d"),
   dict(f="Resulta que el *papel de aluminio* de los sobres aguanta más de lo que parece.", cam="dos", pose={"prota": "ensena/feliz", "b": "piensa/normal"}, prop=["sobre"], donde="mano"),
   dict(f="Lo abrí allí mismo, delante de una señora que esperaba su *colada*.", cam="ladoI", pose="abre/feliz", prop=["sobre"], donde="dos", anim="abrir", fx=["lluvia:10"]),
   dict(f="Y me salió la carta más *brillante* que he tenido nunca.", cam="bajo", pose="celebra/feliz", prop=["holo:12"], donde="flota", fx=["rayos"]),
   dict(f="Desde entonces la llamo *la recién lavada*.", cam="plano", pose="saluda/feliz", icono="corazon")],
  otros={"b": {"ropa": 0xffd6a5, "peinado": "mono", "pelo": 0x999999, "vestido": True}},
  hashtags="#cartas #humor #historias #mala suerte".replace(" suerte", "suerte"))

# 17 · La final del torneo del colegio (inventada)
v("c3-17", "gimnasio", "Gané la final del torneo del cole con la carta que nadie quería",
  {"ropa": 0x3a86ff, "peinado": "coleta", "pelo": 0x1b1726},
  [dict(f="Gané la final del torneo del cole con la carta que *nadie* quería.", cam="plano", pose="celebra/feliz", prop=["carta:15"], donde="flota", icono="trofeo"),
   dict(f="El *gimnasio* lleno, mesas por todas partes y medio colegio mirando.", cam="abierto", pose="anda/feliz", icono="colegio@d"),
   dict(f="Mi rival tenía cartas *carísimas*. Yo, un mazo hecho con lo que me sobraba.", cam="dos", pose={"prota": "hombros/normal", "b": "ensena/feliz"}, prop=["holo:3"], donde="pj:b"),
   dict(f="En mi mazo había una carta *ridícula*: un bichito con nada de vida.", cam="detalle", prop=["carta:15"], donde="mesa"),
   dict(f="Todos se reían de ella. Hasta mis *amigos*.", cam="lado", pose="triste/triste", icono="aviso"),
   dict(f="Pero tenía un efecto que nadie *leía*: copiaba el ataque del rival.", cam="cerca", pose="piensa/feliz", icono="bombilla@d"),
   dict(f="Última ronda. Mi rival saca su carta más *fuerte*…", cam="ladoI", pose={"b": "lanza/feliz", "prota": "quieto/normal"}, prop=["holo:3"], donde="mesa"),
   dict(f="…y mi bichito le devuelve el golpe con su *propio* ataque.", cam="bajo", pose="lanza/feliz", fx=["rayos:ff5d8f"], icono="rayo"),
   dict(f="*Campeona*. Con la carta que todos habían tirado a la basura.", cam="alto", pose="celebra/feliz", fx=["confeti"], icono="trofeo@d"),
   dict(f="Moraleja: *lee* las cartas. Todas.", cam="plano", pose="senala/feliz", icono="lupa")],
  otros={"b": {"ropa": 0x111111, "gorra": 0xe63946}},
  hashtags="#cartas #torneo #historias #juegosdecartas")

# 18 · La carpeta del camión de mudanza (inventada)
v("c3-18", "mudanza", "Perdí mi carpeta de cartas en una mudanza… y apareció 300 kilómetros después",
  {"ropa": 0xf3722c, "gorra": 0x277da1},
  [dict(f="Perdí mi carpeta de cartas en una mudanza… y apareció a *trescientos kilómetros*.", cam="plano", pose="sorpresa/sorpresa", prop=["carpeta"], donde="flota", icono="camion"),
   dict(f="Nos mudábamos de ciudad y lo metimos *todo* en un camión.", cam="abierto", pose={"prota": "sujeta/feliz", "b": "sujeta/feliz"}, icono="casa@d"),
   dict(f="Al deshacer cajas, la carpeta con mis cartas de toda la vida… *no estaba*.", cam="cerca", pose="triste/triste", icono="aviso"),
   dict(f="Revisamos cada caja *tres veces*. Nada.", cam="lado", pose="agacha/normal", fx=["lluvia:8"]),
   dict(f="Dos semanas después, el conductor del camión nos *llama*.", cam="dos", pose={"prota": "sorpresa/sorpresa", "b": "llama/feliz"}, prop=["movil"], donde="mano", icono="camion@d"),
   dict(f="La carpeta se había *escurrido* detrás de un asiento… y viajó con él a otra mudanza.", cam="alto", pose="hombros/feliz", icono="mundo"),
   dict(f="Al abrirla vio las cartas y pensó: *esto alguien lo echa de menos*.", cam="detalle", prop=["carpeta"], donde="mesa"),
   dict(f="Nos la devolvió *gratis*. Solo pidió una cosa.", cam="ladoI", pose={"b": "ensena/feliz", "prota": "sujeta/feliz"}, prop=["carpeta"], donde="dos"),
   dict(f="Una carta para su *hija*. Le di la más bonita que tenía.", cam="bajo", pose="ensena/feliz", prop=["holo:10"], donde="mano", fx=["rayos"], icono="corazon"),
   dict(f="Trescientos kilómetros… y volvió *entera*.", cam="plano", pose="saluda/feliz", icono="estrella")],
  otros={"b": {"ropa": 0x577590, "gorra": 0xffffff, "barba": 0x3d2b1f}},
  props={"movil": {"pantalla": "Llamada|Camión mudanzas"}},
  hashtags="#cartas #historias #mudanza #buenagente")

# 19 · El rastro de los domingos (inventada)
v("c3-19", "mercadillo", "Compré una caja de dos euros en el rastro… y dentro había algo que no tocaba",
  {"ropa": 0x2b9348},
  [dict(f="Compré una caja de *dos euros* en el rastro… y dentro había algo que no tocaba.", cam="plano", pose="ensena/feliz", prop=["caja:2"], donde="mano", chip="2 €", icono="tienda"),
   dict(f="Domingo por la mañana, puestos de *todo*: discos, juguetes, ropa vieja.", cam="abierto", pose="anda/feliz", icono="calendario@d"),
   dict(f="En una caja de cartón ponía: «*cartas variadas*, dos euros».", cam="detalle", prop=["caja:2"], donde="mesa"),
   dict(f="Casi todo eran cartas *normales*… pero en el fondo había un sobre de papel.", cam="cerca", pose="agacha/normal", prop=["sobre:3"], donde="mano", icono="lupa"),
   dict(f="Dentro: *fotos* de una familia en una playa y una carta escrita a mano.", cam="lado", pose="sujeta/sorpresa", icono="camara@d"),
   dict(f="Era de un abuelo a su *nieto*: le dejaba sus cartas favoritas.", cam="dos", pose={"prota": "piensa/triste", "b": "hombros/normal"}, icono="corazon"),
   dict(f="Volví al puesto y le pregunté al vendedor de *dónde* salía la caja.", cam="ladoI", pose={"prota": "llama/normal", "b": "piensa/normal"}),
   dict(f="De un *vaciado* de piso. El nieto no sabía nada.", cam="alto", pose="hombros/normal", icono="casa"),
   dict(f="Tardamos tres semanas, pero lo *encontramos*.", cam="bajo", pose="celebra/feliz", fx=["confeti"], icono="estrella@d"),
   dict(f="Dos euros… por la mejor *carta* que he entregado nunca.", cam="plano", pose="saluda/feliz", prop=["sobre:3"], donde="flota")],
  otros={"b": {"ropa": 0x6c584c, "gorra": 0x333333, "barba": 0x888888}},
  props={"caja:2": {"texto": "2 €", "a": "#c9a66b", "b": "#b08968", "c": "#7f5539", "precinto": False}, "sobre:3": {"a": "#f4f1de", "b": "#e9d8a6", "c": "#d4a373", "texto": "PARA TI"}},
  hashtags="#cartas #rastro #historias #emocionante")

# 20 · El intercambio del andén (inventada)
v("c3-20", "anden", "Un desconocido en un andén me cambió una carta… y me dejó un mensaje",
  {"ropa": 0x4361ee, "peinado": "largo", "pelo": 0x6f4518},
  [dict(f="Un *desconocido* me cambió una carta en un andén… y escondió algo detrás.", cam="plano", pose="sorpresa/sorpresa", prop=["carta:12"], donde="flota", icono="tren"),
   dict(f="Mi tren llevaba *una hora* de retraso y yo ordenaba mis cartas en un banco.", cam="abierto", pose="sentado/normal", prop=["carpeta"], donde="mesa", icono="reloj@d"),
   dict(f="Un señor se sentó al lado: —¿Cambias *repetidas*?", cam="dos", pose={"b": "ensena/feliz", "prota": "sentado/feliz"}),
   dict(f="Estuvimos media hora *cambiando* cartas como dos niños.", cam="lado", pose={"prota": "ensena/feliz", "b": "ensena/feliz"}, fx=["lluvia:8"]),
   dict(f="Llegó su tren, me dio una carta *rápido* y se fue corriendo.", cam="ladoI", pose={"b": "corre/feliz", "prota": "saluda/feliz"}, prop=["carta:12"], donde="mano"),
   dict(f="Al darle la vuelta vi algo escrito a *boli*.", cam="cerca", pose="sujeta/sorpresa", prop=["carta:12"], donde="dos", anim="girar"),
   dict(f="«Gracias por la mejor *media hora* del mes. Pásala cuando alguien la necesite».", cam="detalle", prop=["carta:12"], donde="mesa", icono="corazon"),
   dict(f="La llevé en la cartera *dos años*.", cam="alto", pose="quieto/feliz", icono="calendario"),
   dict(f="Hasta que vi a un chaval *solo* en otro andén, con su mazo.", cam="bajo", pose="anda/feliz", icono="cartas@d"),
   dict(f="Ahora la tiene él. Y espero que algún día la *pase* también.", cam="plano", pose="saluda/feliz", icono="estrella")],
  otros={"b": {"ropa": 0x6d6875, "gorra": 0x22223b, "barba": 0xcccccc, "gafas": True}},
  hashtags="#cartas #historias #desconocidos #buenagente")

# 21 · La noche de tormenta (inventada)
v("c3-21", "bosque_noche", "Una tormenta nos dejó encerrados en una tienda de campaña… con un mazo de cartas",
  {"ropa": 0x52b788, "gorro": 0xe63946},
  [dict(f="Una tormenta nos dejó *encerrados* en una tienda de campaña… con un solo mazo de cartas.", cam="plano", pose="sorpresa/sorpresa", prop=["carta:16"], donde="flota", icono="tormenta"),
   dict(f="Campamento de *verano*, cinco amigos y una noche que iba a ser de hoguera.", cam="abierto", pose={"prota": "saluda/feliz", "b": "celebra/feliz"}, icono="luna@d"),
   dict(f="Empezó a *llover* tan fuerte que apagó el fuego en un minuto.", cam="lado", pose="corre/sorpresa", icono="tormenta"),
   dict(f="Nos metimos todos en una tienda para *dos*.", cam="dos", pose={"prota": "agacha/feliz", "b": "agacha/feliz"}),
   dict(f="Sin móviles, sin luz… solo una linterna y el mazo de *mi hermano*.", cam="cerca", pose="sujeta/normal", prop=["carta:16"], donde="dos", icono="bombilla"),
   dict(f="Inventamos un juego *nuevo*: cada carta tenía que contar una historia de miedo.", cam="detalle", prop=["carta:1", "carta:2", "carta:3"], donde="mesa", icono="libro@d"),
   dict(f="A las tres de la mañana seguíamos *riéndonos*.", cam="alto", pose="celebra/feliz", fx=["lluvia:10"]),
   dict(f="Cuando paró la tormenta, *nadie* quería salir.", cam="ladoI", pose={"prota": "quieto/feliz", "b": "hombros/feliz"}, icono="estrella"),
   dict(f="Ese mazo sigue en la *mochila* de campamento. Nunca lo hemos vuelto a separar.", cam="plano", pose="saluda/feliz", prop=["carpeta"], donde="mano", icono="corazon@d")],
  otros={"b": {"ropa": 0xffb703, "gorra": 0x023047}},
  hashtags="#cartas #campamento #historias #amigos")
