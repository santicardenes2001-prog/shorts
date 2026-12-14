# ¿Cómo funciona la vista? — notas

- **Formato:** "cómo" en cadena de problemas (decisión del usuario del 11/12/2026: no se rige por las reglas del
  canal), versión Short. Armazón común en `proyectos/cadena/marco.py` (tiempos, escenas con fundido y punch,
  subtítulos, efectos al 40%, render en paralelo, `--escenas`, `--loop`).
- **Audio:** ElevenLabs, Agustín – Warm & Expressive (Eleven v4, estabilidad 50, similitud 75), toma 1, generado el
  13/12/2026 desde el navegador integrado (cuenta en plan Free: sin licencia comercial). `procesar_voz.py --sin-eq
  --pausa 0.3`, 16 kHz mono y `transcribir.py` → `audio/palabras.json`.
- **Guion (169 palabras; el final "esto es una caja con un agujero" se cortó el 13/12 para que no se repita al empalmar):** caja con agujero → dibuja lo de afuera dado vuelta → así empieza tu ojo → borrosa → lente
  adelante (córnea) → una sola distancia → otra lente blanda que un músculo redondea → más de cien millones de
  sensores: bastones (poca luz, blanco y negro) y conos (colores) → los cables pasan por delante y salen por un punto
  sin sensores → agujero en la imagen, el cerebro lo rellena → nítido solo en el centro → el ojo salta 3 veces por
  segundo → en cada salto se mancha y el cerebro la apaga → lo que ves es lo que tu cerebro arma → "Y todo empieza igual:" → el loop sigue con "Esto es una caja con un
  agujero".
- **Fuentes:** 110 a 125 millones de bastones y ~6,4 millones de conos (Webvision, NCBI); punto ciego donde salen
  ~1 millón de fibras del nervio óptico (USC iLab); ~3 sacadas por segundo (Frontiers for Young Minds); supresión
  sacádica (Wikipedia, "Saccadic masking"; J. Neurophysiol. 2016).
- **Ojo:** la caja de costado se redondea (rrect con radio creciente) hasta el globo; la imagen del fondo se ve en
  una lupa arriba a la derecha (dada vuelta), borrosa con superficies achicadas y agrandadas.
- **Ojo con:** repite la idea de "¿Por qué nunca ves tus ojos moverse?" (los saltos y el apagón): no publicarlos
  seguidos.
- **Segundos clave:** sin pregunta; primer dato fuerte ("Dado vuelta") a los 5,2 s; PROBLEMA 1 a los 7,8 s; punto
  ciego ("Ahí no hay sensores") a los 30,1 s; "a ciegas" a los 44,1 s.
- **Escenas:** árbol y caja; rayos que se cruzan en el agujero; lupa con el árbol dado vuelta (DADO VUELTA) → la caja
  se vuelve ojo (TU OJO) → pupila ancha y rayos que no coinciden (PROBLEMA 1, BORROSA) → córnea y rayos que se juntan
  (LENTE, tilde) → la flor se acerca y se borra (CERCA, BORROSA) → cristalino y músculos que lo redondean (BLANDA,
  MÚSCULO, tilde) → mosaico de sensores (100.000.000+, BLANCO Y NEGRO con luna, COLORES) → cables amarillos por
  delante que salen en un manojo (PROBLEMA 2, SIN SENSORES) → paisaje con agujero negro que el cerebro rellena con un
  pincel → borroso salvo el centro (NÍTIDO) → ojo de frente que salta y el círculo nítido que lo sigue (3 POR
  SEGUNDO) → manchas y negro con el cerebro y el interruptor (A CIEGAS, ?) → ENTRA ≠ VES y el cerebro que lo arma (LO
  ARMA) → el ojo vuelve a ser caja → primer cuadro.
- **Loop:** voz cortada en 51,57 s (silencio antes de "Esto"); el ojo se vuelve caja durante "Y todo empieza igual" y
  desde ahí el cierre es `d_apertura(t - TOTAL)`. Diferencia media primer/último cuadro: 0,03.
- **COLA:** 0,5 s. **Duración:** 52,1 s.
- **Salida:** `salidas/como_funciona_la_vista.mp4`, 1080×1920, 30 fps, −14,1 LUFS (pico −2,8 dBTP).
