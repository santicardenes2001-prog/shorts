# ¿Por qué nunca ves tus ojos moverse? — notas

Animación procedural (`ojos.py`), armazón de `voz.py`; usa `pantalla.py` (cerebro, celular, flecha), `picante.py`
(fondo, caritas, sonidos), `tierra.py` (carteles, sellos, signos, velocímetro, sol) y `bostezo.py` (el amigo). Vos
sale solo como la cabeza del reflejo, armada con `kit.head` (mirada con `look`).

- **Guion:** chat del 29/11/2026 ("crean nuevo guion sobre algo que tu cuerpo hace que no sabías"), reescrito tres
  veces a pedido del usuario: sin el reloj ni la cámara del celular; "estás ciego" como plato fuerte en el medio;
  armado como misterios encadenados (cada respuesta abre la pregunta siguiente); sin "saltar" ni "quietos".
  Fuentes: nadie ve moverse sus propios ojos en el espejo (Erdmann y Dodge, 1898; Wikipedia "Saccadic masking");
  unos 3 movimientos por segundo (SR Research; MIT Schiller Lab); uno de los movimientos más rápidos del cuerpo,
  alrededor de un quinto de segundo (CS Monitor); la supresión empieza ~50 ms antes del movimiento y dura ~50 ms
  después (Diamond et al., J. Neurosci. 2000); el cerebro estira hacia atrás lo que ves al llegar (Yarrow et al.,
  Nature 2001); 15 parpadeos por minuto y el cerebro suprime la imagen al parpadear (Scientific American; Bristow et
  al., UCL 2005); ~10% de las horas despierto con los ojos cerrados por parpadear (BPS Research Digest, 2019).
- **Audio:** ElevenLabs (Agustín – Warm, Expressive), segunda toma (la primera que subió el usuario era el guion de
  Voz). `procesar_voz.py --sin-eq --pausa 0.3`: 66,0 s -> 58,8 s, −14,2 LUFS. 190 palabras en 58,6 s: 3,24 palabras
  por segundo. `transcribir.py` se comió "miras" ("mientras este video"): transcribiendo el tramo solo aparece, y se
  agregó en `palabras.json` con su tiempo (13,1 a 13,5 s). Escribió "Te queda ciego" (dos veces, también en el tramo
  solo): la s de "quedas" se pega con la c de "ciego"; los subtítulos dicen "quedas" (conviene escuchar el 56,6 s).
  "3", "15" y "10" en cifra en `NARRACION`.
- **Segundos clave:** primer dato fuerte a los 7,7 s ("Pero quien te mira, sí los ve moverse"); misterio B a los 9,9 s
  ("No pasa solo en el espejo. Te está pasando ahora…"); "Por un instante, estás ciego" a los 27,4 s; pregunta C a
  los 36,6 s ("¿por qué no ves todo con agujeros negros?"); parpadeos a los 46,4 s.
- **Primer cuadro (G2):** espejo ovalado de madera con Vos de frente en el reflejo, brillos en el vidrio y un "?"
  amarillo arriba a la derecha.
- **Escenas:** apertura (una mira amarilla salta de un ojo al otro del reflejo y los ojos no se mueven; en
  "clavados" caen dos chinches rojas y el sello CLAVADOS) → el espejo se achica a la izquierda; Vos de frente con los
  ojos que van y vienen rapidísimo, con rayitas; entra el amigo y pone cara de sorpresa ("!"); cruz roja en el espejo
  y tilde en Vos → el espejo chico se tacha y se va; sube un celular con este mismo video (espejo, ESTE VIDEO y la
  barra) y dos ojos grandes arriba que lo recorren de palabra en palabra; cartel AHORA → corte seco a fondo oscuro:
  punto rojo a la izquierda; en "este" desaparece y aparece uno azul a la derecha → corte seco al ojo grande que cruza
  de lado a lado con estela, velocímetro que sube a MÁX → el ojo salta tres veces por segundo entre tres puntos;
  cartel 3 POR SEGUNDO y tres luces → polaroid con un paisajito que se barre en "manchón"; se inclina y aparece FOTO
  MOVIDA → el cerebro con cara pícara estira el bracito al interruptor VISTA; en "corta" lo baja y en "imagen" todo
  queda negro → negro total durante "Por un instante, estás ciego" → barra de progreso de este video con el tiempo
  real y rayitas negras (una por corte, tres por segundo); el ojo de arriba se pone negro en cada corte; cartel
  DECENAS DE VECES → el espejo con un primer plano de unos ojos: cambian de lugar y el vidrio queda negro justo en
  cada cambio; sello NO VES NADA → el paisaje grande con agujeros negros que titilan y "?" → cinta de película
  SALIDA (punto rojo) / VIAJE (negro) / LLEGADA (punto azul); el cerebro agarra el cuadro de la llegada y lo arrastra
  hasta el hueco; el ojo chiquito recién llega y cae el sello ¡YA ESTABA! → el ojo parpadea; barras MOVIMIENTO (corta)
  y PARPADEO (larga) → el ojo parpadea seguido, cartel 15 POR MINUTO; cinco negros que el cerebro borra con destellos
  → 10 relojitos; el último se pone negro con los ojos cerrados: 1 DE CADA 10 HORAS, sello A OSCURAS → cierre.
- **Loop (F4):** "Te quedas ciego todo el día, y por eso" -> "Nunca en tu vida viste tus propios ojos moverse." El
  cierre es la apertura con el tiempo corrido (`d_apertura(t - TOTAL)`) desde 56,4 s; el balanceo de Vos, los brillos
  del vidrio y el "?" usan frecuencias que dan vueltas enteras en `TOTAL` (`per()`). Diferencia media entre el primer y
  el último cuadro sin subtítulos: 0,1.
- **Vos (V2):** solo en la apertura (0 a 9,9 s, en el espejo y de frente cuando lo mira el amigo) y en el cierre
  (desde 56,4 s). El espejo de los 32 s muestra un primer plano de ojos, no a Vos.
- **Sonido:** solo golpes cortos (pop, tick, clic, clunk, plop, golpe, ding, whoosh), efectos al 40%.
- **COLA:** 0,3 s.
- **Duración (D1):** 59,0 s.
- **Salida:** `salidas/por_que_nunca_ves_tus_ojos_moverse.mp4`, 1080×1920, 30 fps, 59,0 s, −14,2 LUFS medidos en el
  MP4 final (pico −3,2 dBFS).
- **Revisión:** hojas de fotogramas de cada escena y de antes y después de cada corte. Se corrigió: el sello
  CLAVADOS y NO VES NADA pisaban los subtítulos; el texto SOLO quedaba debajo de la cruz; el cartel AHORA tapaba el
  celular; el cartel DE LOS MÁS RÁPIDOS tapaba el velocímetro (pasó a MÁX en el dial); en la cinta, el ojo que llega
  quedaba debajo de los subtítulos y las etiquetas decían ANTES (se confundía con "antes de haberlo visto"); el
  cerebro tapaba los negros en la escena de los parpadeos; los relojitos se pisaban; las rayitas de la barra la
  tapaban de negro; el loop no cerraba (balanceo y brillos).
- **Publicación:** título "¿Por qué nunca ves tus ojos moverse?". Descripción: "Mírate al espejo y pasa de un ojo al
  otro: nunca vas a ver tus ojos moverse. En cada movimiento tu cerebro corta la imagen, y por un instante estás
  ciego. Con los parpadeos hace lo mismo. #curiosidades #ciencia #sabiasque #cuerpohumano #ojos #cerebro. Fuentes:
  Erdmann y Dodge (1898), supresión sacádica · Diamond et al., Journal of Neuroscience (2000) · Bristow et al.,
  University College London (2005)." Comentario para fijar: "¿Lo probaste en el espejo? ¿Viste algo o nada?"
