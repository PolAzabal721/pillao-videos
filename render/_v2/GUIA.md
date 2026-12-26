# Vídeos de bloques v2: guía completa (22-dic-2026)

Estilo aprobado por Pol el 22-dic («quiero todos los vídeos con la misma animación, voces y formato»). **Vídeo de referencia: `render/v2-hl2`** (Half-Life 2,
publicación `v2-piloto`). Todo vídeo nuevo se hace igual que ese. El estilo anterior (`render/_bloques` y `_lote3`) queda solo como archivo: no usarlo.

## 1. Qué tiene que tener SIEMPRE un vídeo
1. **Vertical 1080×1920, 30 fps, 45–65 s**, sonido estéreo a −14 LUFS que dura lo mismo que la imagen.
2. **Gancho en los 2 primeros segundos**: imagen fuerte (el momento más loco de la historia, adelantado) y rótulo de dos líneas arriba (blanca y amarilla) hasta 2,7 s.
3. **Historia real, comprobada en internet antes de grabar la voz** (2 fuentes). Muchos guiones de `_lote3` tienen errores: se reescriben, no se copian.
   (Ej.: el de Half-Life 2 decía que lo detuvieron yendo al avión; fue en su casa. Y que lo colgó él; él siempre dijo que lo filtró otro.) Lo dudoso se quita o se dice «según él».
4. **Orden**: gancho → contexto en una frase → algo pasa → se complica → diálogo con gracia → giro → consecuencia → «¿y el juego?» → precio.
   Frases cortas habladas (6–16 palabras), 14–18 frases, unos 850–950 caracteres. **Al menos 3 frases las dicen los personajes**, no el narrador. Una broma final.
5. **Sin personas reales con nombre** ni diálogos atribuidos a ellas: «un hacker», «el jefe», «el creador». Los diálogos son una dramatización evidente.
6. **Personajes, carteles y juegos de fondo inventados.** Del juego real solo sale su carátula al final. Nada de imitar personajes ni logos de marcas.
7. **Un plano distinto cada 1,5–4 s** (22–26 planos), mínimo **5 decorados** por vídeo y no repetir la misma escena estrella en dos vídeos seguidos.
8. **Nunca**: plano vacío, personaje quieto, emoji pegado, bocadillos de texto, temblor de cámara, fondo liso, subtítulos que se pisan, abrir con un precio.
9. **Final**: la caja del juego con su carátula girando, confeti, precio de HOY (mirar la ficha en pillaojuegos.com), «en <tienda> · visto el dd/mm» y pillaojuegos.com.
   La última frase compara el precio con algo («menos que un café») y tiene que ser verdad.

## 2. Voces (ElevenLabs)
- Modelo **eleven_v4** (respaldo automático: eleven_v3 y eleven_multilingual_v2). `language_code: es`. Lo hace `voces.py`.
- Voces peninsulares: **N** narrador = David Martin; **H** protagonista joven = Johnny; **J** jefe o persona mayor = Carmelo. Para una mujer: Lydia. Los identificadores están en `voces.py` (`ID`);
  otra voz = otra letra en `ID` y en `AJ` (estabilidad y estilo).
- Cada frase lleva su **tono** entre corchetes en inglés: `[whispers]`, `[shouting]`, `[nervous]`, `[friendly]`, `[scared]`, `[dramatic]`, `[mysterious]`, `[amused]`, `[warm]`, `[cheerful]`… No se lee en voz alta.
- **Ritmo**: narrador ×1,15; personajes ×1,08 (`"ritmo"` del guion). `preparar.py` recorta los silencios.
- Los años y números difíciles se escriben con letras («dos mil tres»). `*así*` marca la palabra clave (etiqueta roja en el subtítulo).
- **Gasto**: ~930 caracteres por vídeo más los sonidos. El plan no permite pasarse. Mirar el cupo con el flujo «ElevenLabs: voces, modelos y cupo». Lo ya grabado no se vuelve a pagar.
- Orden: primero el guion definitivo y comprobado; después la voz. No grabar pruebas.

## 3. Sonido
- `sonidos.json`: efectos propios del vídeo, creados con ElevenLabs («descripción en inglés», segundos). Unos 15. Los que valgan para otros vídeos se copian de `v2-hl2/son`.
- `sonido.py`: `EFECTOS` (tiempo, archivo, volumen), `AMBIENTES` y `MUSICA` (desde, hasta, archivo, volumen). Los tiempos salen de la voz: `TT[i]` = inicio de la frase i; `pal(i, n)` = momento de la palabra n.
- Reglas: ambiente en cada decorado (0,25–0,45), un efecto en cada corte y en cada acción, **música por tramos** (3–7 cambios según lo que se cuenta; volumen 0,22–0,34). La música y los efectos bajan solos al hablar.
- Música en `render/_lote3/musica`; efectos comunes en `render/_comun/sfx2`.

## 4. Archivos de un vídeo (`render/v2-<nombre>/`)
| Archivo | Qué es |
|---|---|
| `guion.json` | id, gancho («PARTE 1… PARTE 2»), juego (titulo, id, img, precio, tienda, fecha), ritmo, pausas por frase, cola y frases {v, f, tono} |
| `sonidos.json` / `sonido.py` | efectos que hay que crear / cuándo suena cada cosa |
| `escenas.py` | decorados, personajes, qué hace cada uno y planos de cámara |
| `render.json` | {"res", "muestras", "publicacion"}: al subirlo se lanza el render |
| **`v2-<nombre>.txt`** | **Obligatorio (norma de Pol, 24-dic):** el título y la descripción de ese vídeo. Ver «El TXT de cada vídeo» |
| `voz/`, `voz.json`, `son/` | los crea el flujo de voces (se guardan en el repo) |

### El TXT de cada vídeo
Cada vídeo nace con su TXT, con el mismo nombre (`render/v2-ftl/v2-ftl.txt`), y su texto es solo suyo: ninguna descripción repetida. Se escribe a la vez que el guion. Formato:

```
TÍTULO: Pidieron 10.000 $ y les dieron 200.000 🤯

DESCRIPCIÓN:
Pidieron 10.000 dólares… y les cayeron 200.000 🤯

(el texto entero, con sus etiquetas al final)
```
- Título: hasta 90 letras, sin `#shorts` (se añade solo en YouTube, donde `#fyp #parati` pasa a `#shorts`).
- El flujo de render lo sube a la publicación al lado del MP4. Sin TXT no renderiza, salvo pruebas (`"prueba": true` en `cola.json`).
- El panel (pillaojuegos.com/videos.html → «Del repositorio») lo coge solo: al elegir el vídeo pone su título y su descripción. Lo prepara el flujo «Catálogo de vídeos» (rama `main`, `catalogo/montar.py`) cada hora y al acabar cada render.

## 5. Pasos
1. Rama `bloques-v2`. Crear la carpeta con `guion.json` y `sonidos.json` y subirlos → el flujo «Bloques v2: voces y sonidos» graba y los guarda. `git pull`.
2. `python3 render/_v2/preparar.py render/v2-X` → `plan.json` (tiempos, volumen de la voz por fotograma) y `tex/` (texturas, pantallas y carteles; los nuevos se añaden ahí).
3. Escribir `escenas.py` (partir del de `v2-hl2`).
4. **Ver un fotograma de cada plano antes de renderizar nada entero**: `RES=33 MUESTRAS=12 SALIDA=fot blender -b -P render/_v2/motor.py -- render/v2-X 20,85,140…` (~6 s por fotograma) y mirarlos todos juntos.
5. Subir `render.json` con res 40 y muestras 10 → borrador completo en ~30 min. Mirar una hoja de fotogramas y comprobar que audio y vídeo duran igual.
6. Corregir y subir `render.json` con **res 100 y muestras 16** → final. Sale en la publicación del repo. Máquinas de GitHub, gratis (repositorio público).
7. Apuntarlo en BITACORA-VIDEOS.md (repo GameCheaper). **Buffer no se toca sin que Pol lo diga.**

## 6. Motor (`motor.py`)
- Blender 5.3 (bpy 5.3.1), Cycles, color «Khronos PBR Neutral», exposición 0, reducción de ruido OpenImageDenoise, desenfoque de fondo (f 1,6 en primeros planos; 3–5 en generales).
- **Todo se calcula por fotograma con funciones del tiempo**, sin claves de Blender: por eso se puede partir en trozos.
- Medidas: un personaje mide ~3,8 y mira hacia −Y; la cámara está en −Y y mira hacia +Y. Cada decorado va en su sitio (x = 0, 200, 400…).
- `Pj(tipo, grupo, pos, giro, escala)`. Tipos en `TIPO` (ropa, pelo, piel, gorra, barba, gafas, cascos, capucha…); cortes: revuelto, lado, corto, melena, afro. Un personaje lleva la misma ropa todo el vídeo.
- Qué hace, siempre como listas (tiempo, valor, duración): `.poses`, `.emos`, `.mira` (x, y de −1 a 1), `.sitio`, `.giros`; y `.anda` (desde, hasta, pasos/s), `.salta` (inicio, altura, duración), `.tiembla`. `.voz = "H"` hace que mueva la boca con esa voz.
- Emociones (`EMO`): normal, feliz, susto, enfado, pillo, pena, serio, nervio, sueno. Poses (`POSE`): pie, manos_arriba, enfado, golpe_arriba, golpe, teclea, senala, movil, explica, ofrece, triunfo, sentado, sent_explica, sent_ofrece, vigila_i, vigila_d, triste, esposado, cruza, apunta, susurra, casco…
- Solo: parpadeo, respiración, cabeza que acompaña al hablar, cejas con la voz, boca con 5 aberturas según el volumen, estirar y encoger al saltar.
- `DECORADOS["X"] = (grupo, actualiza(t), (color ambiente, fuerza))` y `PLANOS = [(desde, hasta, decorado, cam(posición0, posición1, mira0, mira1, lente0, lente1, f))]`. La cámara se mueve siempre despacio (acercar, alejar o de lado).
- Piezas: `caja`, `cil`, `bola`, `plano` (imagen), `luz`, `mat`, `matimg` (emis ≥ 0,7 = pantalla encendida; menos = cartel iluminado). Todo con bordes redondeados. En `escenas.py`: cuarto, ventana, monitor, teclado, telefono, auricular, disco, lampara, planta, libros, silla.
- Luz de cada decorado: principal cálida grande delante a un lado, relleno de otro color al otro lado y contraluz detrás. De noche, tiras y pantallas encendidas; nunca gris.

## 7. Acabado (`capa.py`) y mezcla (`mezcla.py`)
- Brillo suave en las luces, viñeta, subtítulos de 1–3 palabras a y=1390 que saltan al ritmo de la voz (narrador amarillo, H verde, J azul; clave en etiqueta roja), letra Bricolage Grotesque con borde oscuro.
- Zona segura: nada importante por debajo de y=1700 ni entre y=1320 y 1460 (subtítulos). Los carteles del decorado, por encima.

## 8. Fallos ya vistos (no repetir)
- Un personaje sentado necesita poses `sent…` o se pone de pie y la silla lo atraviesa. El respaldo de la silla va a su espalda (girarla si él se gira).
- Los monitores y mesas tapan caras: comprobar cada primer plano. De espaldas al ordenador, usar vigila_i / vigila_d para que se le vea la cara.
- El teléfono va colgado de la cabeza (`auricular`), no de la mano. Los papeles que vuelan se abren a los lados para no tapar la cara.
- De día, no subir la luz ni la exposición: se quema al añadir el brillo.
- Trabajar en la rama `bloques-v2`; antes de subir, `git branch --show-current`. No subir ramas temporales a `main`.

## Publicar en Buffer (automático, 22-dic)
- La cola es `render/_v2/publicar.json` (rama bloques-v2): un bloque por vídeo con su enlace, su texto, y el título, texto y categoría de YouTube. Va junto para que un vídeo no salga nunca con la descripción de otro.
- Al terminar cada vídeo: subirlo a su publicación, mirar fotogramas y sonido, comprobar que el enlace responde y poner `"listo": true`. Sin eso no se programa.
- La tarea programada «Pillao Juegos: rellenar Buffer» (lun, jue y sáb) coge los listos en orden: TikTok e Instagram 8:30, 12:30 y 20:30; YouTube 8:30.

## Novedades (22-dic, noche)
- **`decorados.py`**: piezas comunes (cuarto, ventana, monitor, silla, planta, `cam`…). Cada `escenas.py` empieza cargándolo; ya no hace falta copiar el de `v2-hl2`.
- **`texturas.py`** en la carpeta del vídeo: sus pantallas y carteles. Lo ejecuta `preparar.py` al final (usa `cartel`, `lienzo`, `centro`, `fn`).
- **`"voces"`** en `guion.json`: cambia la voz de una letra o añade letras (ver `v2-hermanos`).
- **Final sin juego**: `"juego": {"cierre": "pillaojuegos.com"}` quita precio y tienda (ver `v2-hermanos`).
- **`cola.json`** lanza el render de uno o varios vídeos: {"proyectos", "res", "muestras", "publicacion"}. Las tandas esperan turno; subir otra cola sustituye a la que espera, no a la que está en marcha. `render.json` ya no se usa.
- **Tiempo real**: un vídeo de 71 s a calidad final tarda unas 3 h con 20 máquinas. Las escenas con mucha gente son las más lentas.
- Con poca altura de pared o de cielo sale una franja gris arriba: paredes de 17 y cielo de 110 en planos generales. Ceja: giro positivo = enfado en los personajes; en caras hechas a mano, comprobarlo.

## Novedades (23-dic)
- **`sets.py`** (después de `decorados.py`): habitación completa `hab`, `mesa`, `letrero` + `pop` (cartel que aparece), `juego` (caja final con la carátula), `confeti`, `lluvia` (nieve, monedas), `humo`, `ojos` (cara para objetos), `fiesta`, `nave`, `kw(frase, "palabra")` = momento en que se dice una palabra. Ejemplos: v2-hades, v2-celeste, v2-ftl, v2-elite, v2-portal.
- **Carátula**: usar la vertical de Steam `https://cdn.cloudflare.steamstatic.com/steam/apps/<id>/library_600x900.jpg`, no la apaisada.
- **Contraplano** (cámara mirando hacia −Y): hace falta pared trasera y luz propia que solo existan en ese plano (ver `rw` y `lr` en v2-portal).
- Letreros: que quepan enteros en el encuadre; la franja de arriba del primer plano, libre para el gancho.
- Carpeta nueva: `git sparse-checkout add render/v2-X` antes de `git pull`, o no aparece lo que graba el flujo de voces.

## «¿A o B?» (24-dic, visto bueno de Pol al prototipo)
- Vídeos `render/v2-ab-*` (gato, ascensor, espejo, nave, boton, papa, millon, consola, genio, examen). Máximo 40 s: comprobar la duración que imprime `preparar.py`.
- `guion.json`: `"opciones": {"a": "…", "b": "…"}`; una frase empieza por `*A*:`, la siguiente por `*B*:` y la última es la pregunta. `capa.py` pone solo las tarjetas y la caja de comentario. `"semitonos"` cambia el tono de una voz y `"filtro"` la pasa por radio.
- `piezas_ab.py` (después de `decorados.py` y `sets.py`): TA/TB/TQ (A, B y pregunta), `letrasAB`, `duda`, `puerta`, `sofa`, `tele`, `mando`, `fajo`, `billete`, `maletin`, `boton`, `Gato`, `casco`/`traje`, `mundo`, `vapor`, `cuadro`, `vaho`, `pared_hueco`, `corazon`, `coche`…
- `sonido_ab.py`: desde `sonido.py`, `exec(open(A + "/sonido_ab.py").read())`. Da `kw`, `Z`, `cortes()` y `FINAL`.
- `consola` y `papa` usan fotos fijas hechas con el propio motor (`c0.jpg`…, `foto.jpg`): si cambia el escenario, hay que repetirlas (entorno `FOTO=1`).

## Motor mejorado (24-dic)
- Unas 5 veces más rápido por fotograma. Personajes con párpados de verdad, colorete, tela en la ropa, inercia de brazos, cabeza y pelo, y peso al moverse. Emociones y posturas nuevas en `EMO` y `POSE` (`super`, `apenado`, `flota`, `sent_mando`…).
- `planos` como lista de fotogramas saca uno por plano (`EN=.6`). `SOLO=n,n` en `capa.py` guarda fotogramas sueltos con subtítulos.
- Antes del render final, SIEMPRE un borrador en movimiento (1 de cada 3 fotogramas, `RES=17 MUESTRAS=2`): caza lo que no se ve en las fotos (franja blanca del ascensor, gota gigante delante de la cámara, carteles que se quedan de más).
- La postura `triste` agacha tanto la cabeza que tapa la cara: en primeros planos usar `apenado`.

## Muñeco de palo con física (24-dic, PRUEBA, pendiente del visto bueno de Pol)
- `_v2/palo/`: `fisica.c` (partículas, músculos, choques), `cuerpo.py` (esqueleto y posturas; `Mundo.avanza`) y `palo.py` (dibujo: tubos que se doblan con fuelles, cara, manos con dedos, bufanda, pelotas).
- `v2-palo-prueba/simula.py` calcula el movimiento y guarda `sim.npz` (120 pasos por segundo; hace falta `gcc`). El render solo lee `sim.npz`. Con `PRUEBA=1 VG=(…) VB=…` prueba otras caídas.
- `mezcla.py` pone `asetpts=N/SR/TB` en cada pista: sin eso, ffmpeg 6 deja el principio de las voces sin marca de tiempo y el recorte se las come (con una sola frase desaparecía casi todo el sonido).

## Stickman de goma (24-dic, pedido de Pol: «más elástico al recibir golpes, hundible»)
- `v2-palo-goma/`: misma base que `v2-palo-prueba`, con la cabeza y las pelotas blandas. En `fisica.c`, `gel()` mueve una malla de gelatina (vuelve a su forma, tiembla y conserva el volumen) que se hunde contra pelotas, escalones y suelo.
- `Mundo.bl` / `Mundo.kb`: cuánto se hunde cada nodo antes de tocar «hueso» y con qué fuerza empuja de vuelta. `Mundo.elastico(1)` = huesos de goma (cuello, brazos y piernas se estiran hasta 1,55-1,75 veces); `elastico(0)` = firmes.
- Más o menos blando: `Gelatina(wg=…)` (más bajo = más deformación y temblor), `ze` (cuánto tarda en parar), `wl` (lo suave que es el hundimiento), `kp` (volumen).
- Dibujo: `Palo(g, sim, True)`; ojos, cejas, boca y colorete se deforman con la piel (`Blanda.afin`, `Blanda.campo`). La cámara lenta va en `sim.npz` (`ls`, `lv`).
- La caída depende muchísimo de la velocidad inicial: buscar una buena probando muchas con `PRUEBA=1 VG=(…) VB=(…)`.

## Historias de 40 s (24-dic, visto bueno de Pol a «La olla»: «está muy chulo, haz todos los que puedas»)
- 21 vídeos: `v2-olla`, `v2-cartucho`, `v2-torre`, `v2-abeja`, `v2-riada`, `v2-plaga`, `v2-minas`, `v2-mister`, `v2-pirata`, `v2-boicot`, `v2-gusanos`, `v2-quince`, `v2-nivel157`, `v2-bolsa`, `v2-ultimos`, `v2-tren`, `v2-magdalenas`, `v2-espera`, `v2-adios`, `v2-luna`, `v2-cancion`. Publicación `v2-historias`. Ninguna historia, escenario ni movimiento se repite entre ellos: antes de hacer otro, mirar esta lista y el catálogo.
- **Máximo unos 40 s**. En `guion.json`, `"aire": 0.2` recorta los silencios dentro de cada frase y `ritmo` acelera la voz (1,08–1,29); cambiarlos no gasta créditos. Las voces salen un 10–15 % más largas de lo que se calcula.
- **Gancho**: algo fuerte tiene que pasar antes de 0,5 s (explosión, golpe, algo que cae, algo que no debería estar ahí). Cortes de 1,5 a 3 s; ningún plano quieto de más de 3 s.
- `lucha.py`: posturas de espada, `jarras`, `pecho`, `caida`, `volando`, estelas, vuelos por los aires. `mundo.py`: exteriores y objetos (montaña, pino, agua con olas, barca, cascada, casona, hoguera, avioneta, coche, volquete, excavadora, esqueleto), `Gusano`, `bazuca`, `cohete`, `boom` (explosión), `pieza` (cubos de gominola), `tarta`, `saquito`, `Vagon` (con piernas), `magdalena`. En `v2-luna`: `Luna` y `Dragon`; en `v2-espera`: `Heli` y `Oso`; en `v2-cancion`: `guitarra` y `nota`.
- **Nombres**: no llamar a una variable igual que una función del motor (`lin`, `co`, `luna`, `mando`, `tela`…): rompe el render. `mat()` reutiliza el material si los datos son iguales: para encender o apagar luces por separado, darles un valor un poco distinto (`.2 + .002 * k`).
- `ojos()` ya trae su tamaño en `v.scale`: no ponerle otra escala encima. Carteles: escala 0,95 como mucho a 8 m de la cámara y sin nada delante.
- **Montaje suelto**: cada vídeo de la tanda se monta y se sube en cuanto acaba su último trozo; ya no espera al resto.
- **Segunda tanda (24-dic, noche), 15 vídeos**: `v2-policia`, `v2-cerdo`, `v2-fantasma`, `v2-carga`, `v2-factura`, `v2-chapas`, `v2-niebla`, `v2-autobus`, `v2-marcianos`, `v2-secreto`, `v2-habitacion`, `v2-catedral`, `v2-repito`, `v2-misiles`, `v2-cincuenta`. Tampoco se repiten sus historias, escenarios ni personajes.
- Piezas nuevas de `mundo.py`: `muro`, `trozos` (pared que se rompe en trozos irregulares), `Patrulla`, `descap`, `caracol`, `Cerdo`, `hazfant`, `chapa`, `botella`, `brumas`, `autobus`, `Marciano`, `Maquina` (recreativa con cara y brazos), `catedral` (se monta sola desde el cielo), `Bocadillo` (una frase con piernas), `misil` (se desmonta), `contador` (marcador de cifras que giran), `Pompon` (pájaro de lana inventado), `casajuego`. En `v2-secreto`: `huevo` (se abre) y `letrasc` (neón que cambia de color).
- `kw(i, "palabra")` coge la PRIMERA palabra que empiece así («no» encuentra «noticias», «en» la primera «en»): con palabras cortas, comprobar el tiempo o buscar la palabra exacta.
- Carátulas de juegos nuevos de Steam: la dirección `…/apps/<id>/library_600x900.jpg` da 404. Coger la buena de `cov` en `precios.json` de la web (`sc:<id>/<código>/library_600x900.jpg` → `https://shared.cloudflare.steamstatic.com/store_item_assets/steam/apps/<id>/<código>/library_600x900.jpg`). Si `portada0.jpg` queda a 0 bytes, el render falla.
- **Últimas 5 (25-dic)**: `v2-codigo` (código Konami), `v2-bar` (Pong), `v2-polizon` (la criatura colada en Pokémon), `v2-multitud` (Twitch Plays Pokémon) y `v2-solitario` (el Solitario enseñaba a usar el ratón).
- Más piezas de `mundo.py`: `carta`, `raton`, `flecha` (puntero gigante), `birrete`, `tecla`/`hunde` (botones de mando gigantes), `Mini` (muñequito de 6 piezas para multitudes de más de 100), `Bicho` (criaturas inventadas, 6 tipos), `Colado`, `cartucho_g`, `fosil`, `globo`. En `v2-bar`: `Cabina` (recreativa que se hincha), `palmera`; en `v2-codigo`: `Avispa` (nave), `roca_e`; en `v2-solitario`: `Profe` (carta con cara), `pc90`.
- **Volumen**: `mezcla.py` hace una segunda pasada: si el vídeo queda por debajo de -14,6 LUFS, lo sube con limitador hasta unos -14,2.
- **Calidad**: SIEMPRE la máxima, `res` 100 y `muestras` 16 (Pol, 25-dic 0:13: «no bajes la calidad»). El `res` 75 que se puso el 24-dic a las 23:45 no llegó a usarse.
- Hasta 36 vídeos por tanda: el flujo reparte los 256 trozos entre todos.
- **Que no se vea el final del decorado**: `fon` lleva detrás un fondo cinco veces mayor, `cuarto` y `hab` prolongan suelo y paredes, y `solo_cam(objetos)` sirve para prolongar cualquier otra pared sin cambiar la luz. Antes de lanzar: `python3 render/_v2/bordes.py render/v2-X` (tarda un minuto) avisa del plano y el segundo donde se ve el vacío.
- **Primer fotograma**: tiene que verse claro y con algo ya en marcha (el tren empieza ya entrando; el cuarto del míster lleva luz propia hasta que caen las paredes).
- **Arreglar un trozo sin repetir el vídeo**: `render/_v2/parche.json` con el flujo original y los fotogramas; salen como artefactos `par-*` y se montan encima de los `fot-*`.
- Medido el 25-dic con los mismos 5 fotogramas: Linux de GitHub 34 s, Mac de GitHub 55 s. El límite es de la cuenta (unas 10 máquinas a la vez entre todas), así que no compensa usar Mac.
- En el PC de Pol (RTX 3080) el motor usa la gráfica si se le pasa `GPU=1`; la calidad es la misma.
- **Precio que tapa el nombre del juego**: el cartel del precio va a 1236 de alto; si ahí tapa el nombre en la carátula, se sube con `render/_v2/precio_y.json` (`"v2-X": 300`). Comprobarlo antes de lanzar con `SOLO=<fotograma final>` en `capa.py`. Si el vídeo ya está hecho, basta con volver a montarlo con `parche.json` (no hay que repetir fotogramas).
- **Título del principio**: si es una sola línea de más de 18 letras, `capa.py` lo parte en dos para que se lea grande. Si choca con un cartel, una barra o algo importante de la escena, se sube con `render/_v2/gancho_y.json` (`"v2-X": [altura de la primera línea, separación, tamaño máximo]`; normal `[186, 110, 96]`).
- **Subtítulo que tapa algo que hay que leer o una cara**: se mueve en ese tramo con `render/_v2/sub_y.json` (`"v2-X": [[segundo inicial, segundo final, altura]]`).
- **Revisar SIEMPRE los 2 primeros segundos, fotograma a fotograma**: con la cámara cerca, un cartel de la escena puede quedar detrás del título (pasó en boicot y multitud: se escondió el cartel hasta el cambio de plano y se repitieron solo esos fotogramas; en quince y nivel157 bastó con subir el título).
- **Tanda terminada el 26-dic: 41 historias en `v2-historias`.** Todas a `res` 100 y `muestras` 16.
