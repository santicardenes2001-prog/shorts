# ¿Cómo funciona una PS5? — notas

Formato nuevo (pedido del usuario el 11/12/2026: "olvidate de las reglas, son videos distintos"): cadena de problemas
al estilo del video del martinete diésel ("This is a nail…"), de 3 a 5 minutos, con la PS5 armada pieza por pieza en
su lugar real (el desarmado oficial de Sony al revés: de adentro hacia afuera).

- **Guion:** `guion.py` (73 bloques, 848 palabras). Arranca con una calculadora (el "clavo" de este video) y escala:
  10 billones de cuentas por segundo → chip con dos cerebros (CPU de 8 núcleos que piensa, GPU con más de 2.000
  unidades que dibuja) → memoria GDDR6 en círculo (16 GB, 448 GB/s, mesa compartida) → SSD soldado (12 canales,
  5,5 GB/s; la PS4 tenía disco rígido de 50 a 100 MB/s) → descompresor (hacerlo con el procesador costaría 9 núcleos
  Zen 2; tiene 8) → fuente de 350 W, reguladores y capacitores (~1 V en el chip) → calor → disipador con heat pipes
  (líquido que se evapora y vuelve) que ocupa casi la mitad de la consola → metal líquido (galio e indio) con anillo
  de esponja, dos años de desarrollo → ventilador de 120 mm que toma aire por los dos lados → dos atrapa-polvo
  → radio/Bluetooth → antena → CPU; salida de video por cable → tele; lectora con dos capas contra el ruido
  → paneles que salen sin herramientas → recorrido completo de un salto → "Felicitaciones" → loop a la calculadora.
- **Fuentes:** desarmado oficial de Sony (PlayStation Blog, oct 2020; Ootori) y notas de GSMArena, Notebookcheck,
  iFixit, Android Central, TechSpot, What Hi-Fi; especificaciones de Mark Cerny ("Road to PS5", mar 2020: Kotaku,
  PC Gamer, Engadget, MobileSyrup); descompresor y "9 núcleos Zen 2" (TweakTown, Developer Tech); 10.600 millones de
  transistores y 2.304 unidades de sombreado (TechPowerUp, Notebookcheck); ocho GDDR6 en círculo (PlayStation Blog,
  desarmado de la PS5 Pro, 2025).
- **Inferencia propia, no de Sony:** "si una gota se escapa sobre la placa, la arruina" (el metal líquido conduce
  electricidad; Sony puso espuma para que no se escape). "~1 voltio" es el orden de tensión de un chip Zen 2.
- **Audio provisorio:** Piper `es_MX-ald-medium` (sherpa-onnx 1.13, `length_scale=0.8`), con `voz_provisoria.py`:
  288,7 s, 2,94 palabras por segundo, pausas de 0,24 s entre frases y 0,5 s entre secciones. Los tiempos por palabra
  son estimados dentro de cada frase (inicio y fin de frase exactos). Pronunciación forzada: "pléisteishon cinco",
  "pe ese cuatro", "cuatro ka". **Reemplazar por ElevenLabs:** `procesar_voz.py` → `audio/voz.wav`,
  `transcribir.py` → `audio/palabras.json`, y volver a renderizar (todo está atado a palabras del guion con `b()`).
- **Escenas:** calculadora (rayos X con interruptores, contador a 10 billones, NO LLEGA) → la calculadora se encoge
  en el chip de la placa (vista de arriba): lupa de interruptores, división en PIENSA/DIBUJA, zoom a núcleos y a la
  grilla de unidades, mundo de juego, malla de triángulos, tele de píxeles, la lista → memoria en círculo con pistas de
  cobre y paquetes → JUEGO que no entra → disco que gira (CARGANDO…, LENTO) → SSD soldado con chispas, 12 carriles,
  paquetes comprimidos, fila de 9 núcleos con el noveno en rojo, DESCOMPRESOR → mesa llena, mundo que se carga justo
  delante → enchufe con rayo (DEMASIADA FUERZA), fuente, reguladores y capacitores, osciloscopio (ruido → estable →
  tiembla → 2+2=5) → vista de costado: calor, termómetro, disipador que baja, tubo por dentro (sube vapor, baja
  líquido), consola de costado con el disipador ocupando casi la mitad, lupa de las caras rugosas (aire, pasta, metal
  líquido, gota que se escapa con chispas, almohadillas de esponja, 2 AÑOS) → consola de costado con ventilador de
  frente, aire que entra, cruza las aletas y sale caliente atrás, vista de arriba con aire por los dos paneles, polvo,
  atrapa-polvo y aspiradora → la placa completa con control, radio, antena, tele, lectora → los paneles se cierran →
  recorrido del salto (radio, antena, piensa, mesa, lista, dibuja, cable, tele) → fuente/calor/aire → consola
  cerrada con confeti → la calculadora del primer cuadro.
- **Control y consola:** dibujados genéricos, sin logos ni diseño de marca.
- **COLA:** 0,4 s. **Loop:** el cierre funde a `d_calc(0)`; diferencia media primer/último cuadro sin subtítulos: 2,1
  sobre 255.
- **Salida:** `salidas/como_funciona_ps5.mp4`, 1080×1920, 30 fps.
