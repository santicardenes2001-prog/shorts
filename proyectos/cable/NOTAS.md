# ¿Cómo cruza internet el océano? — notas

- **Formato:** "cómo" en cadena de problemas (decisión del usuario del 11/12/2026: no se rige por las reglas del
  canal), versión Short. Armazón común en `proyectos/cadena/marco.py` (tiempos, escenas con fundido y punch,
  subtítulos, efectos al 40%, render en paralelo, `--escenas`, `--loop`).
- **Audio:** ElevenLabs, Agustín – Warm & Expressive (Eleven v4, estabilidad 50, similitud 75), toma 1, generado el
  13/12/2026 desde el navegador integrado (cuenta en plan Free: sin licencia comercial). `procesar_voz.py --sin-eq
  --pausa 0.3`, 16 kHz mono y `transcribir.py` → `audio/palabras.json`.
- **Guion (158 palabras; la última frase, "Esto es una linterna", se cortó el 13/12 para que no se repita al empalmar):** linterna (1 y 0) → cruzar 6.000 km → la luz se abre (fibra de vidrio fina como un pelo,
  rebota adentro) → el vidrio se come la luz (a los 70 km casi nada) → repetidor; unos cien → sin enchufes en el fondo
  → 10.000 voltios desde la costa por un tubo de cobre → ancla que corta, barco con gancho que lo pesca y lo une →
  casi todo lo que viaja entre continentes, este video también → "Y todo empieza con una luz que se prende y se
  apaga" → el loop sigue con "Esto es una linterna".
- **Fuentes:** repetidores cada ~70 km y ~100 en un cable de 7.000 km (Meta, vía Safeguard); alimentación de ~11 kV
  desde la estación (NEC Technical Journal); grosor de manguera y fibras del diámetro de un pelo (TeleGeography,
  FAQ); 150 a 200 cortes por año, 70–80% por pesca y anclas (ICPC); Marea, 6.600 km, a más de 17.000 pies
  (Microsoft / ITPro); reparación con rezón (ASME, Hackaday); más del 99% del tráfico internacional (ITU).
- **Transcripción:** el reconocedor se comió "a" (vuelve a encender), "del mar" y escribió "cobro del" por "cobre
  dentro del" y "una ancla"; transcribiendo los tramos solos aparecen bien ("En el fondo del mar no hay enchufes",
  "Dentro del cable, y si un ancla…"). `align_times` interpola las tres palabras que faltan.
- **Segundos clave:** el reto ("haz que ese mensaje cruce el océano") a los 6,6 s; primer dato fuerte (hilo de vidrio
  fino como un pelo) a los 13,4 s; el ancla a los 35,0 s.
- **Escenas:** linterna con cara (1/0, chorro de bits, ¡HOLA!) → corte del Atlántico con costas, 6.000 KM, cono de luz
  que se pierde (PROBLEMA 1, SE PIERDE) → la linterna mete la luz en el hilo; lupa PELO/FIBRA → tubo curvo con el rayo
  en zigzag (REBOTA, NO SE ESCAPA) → fibra recta con regla de km; bolita de luz que se cansa (contador 0→70 KM, CASI
  NADA) → REPETIDOR que la reanima → fondo del mar con repetidores (× 100) → fondo de cerca: repetidor preocupado y
  enchufe tachado (PROBLEMA 2) → estación en la costa, rayo, corriente de cobre que prende los repetidores, sección
  del cable (COBRE) → barco y ancla (CORTE), barco cablero con pórtico y rezón, UNIDO → mapa del mundo con cables
  (CASI TODO) → celular con este video viajando por un cable (ESTE VIDEO) → linterna que se prende y se apaga →
  primer cuadro.
- **Loop:** el video termina en "…se prende y se apaga" (voz cortada en 47,20 s, en el silencio antes de "Esto", con
  fundido de 15 ms) y desde "apaga" dibuja `d_apertura(t - TOTAL)`: la linterna apagada del primer cuadro. Diferencia
  media primer/último cuadro sin subtítulos: 0,04.
- **COLA:** 0,5 s. **Duración:** 47,7 s.
- **Salida:** `salidas/como_cruza_internet_el_oceano.mp4`, 1080×1920, 30 fps, −14,2 LUFS (pico −2,9 dBTP).
