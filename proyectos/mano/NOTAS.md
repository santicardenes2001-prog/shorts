# ¿Cómo se formaron tus dedos? — notas

- **Formato:** "cómo" en cadena de problemas (decisión del usuario del 11/12/2026: no se rige por las reglas del
  canal), versión Short. Armazón común en `proyectos/cadena/marco.py` (tiempos, escenas con fundido y punch,
  subtítulos, efectos al 40%, render en paralelo, `--escenas`, `--loop`).
- **Audio:** ElevenLabs, Agustín – Warm & Expressive (Eleven v4, estabilidad 50, similitud 75), toma 1, generado el
  13/12/2026 desde el navegador integrado (cuenta en plan Free: sin licencia comercial). `procesar_voz.py --sin-eq
  --pausa 0.3`, 16 kHz mono y `transcribir.py` → `audio/palabras.json`.
- **Guion (152 palabras; la última frase, "Esto es tu mano", se cortó el 13/12 para que no se repita al empalmar):** tu mano → en la panza no tenías dedos → a las 5 semanas una paleta → ¿de dónde salieron
  cinco? → no crecieron hacia afuera → cinco líneas (huesos) y carne de sobra → señal química, las células se
  destruyen solas, miles → huecos, se borró lo del medio → los patos: otra molécula bloquea la señal, membrana →
  yema: surcos que avanzan como olas desde tres puntos, donde chocan se dibuja la huella → única, ni un gemelo
  idéntico → antes eran una paleta → el loop sigue con "Esto es tu mano".
- **Fuentes:** paletas de las manos a las 5 semanas y dedos separados hacia las 7½–8 (EHD, UNSW Embryology; semanas
  desde la concepción); muerte programada de las células entre los dedos por BMP, bloqueada por Gremlin en los patos
  (Zou y Niswander 1996; Merino et al. 1999; Developmental Biology); huellas por ondas desde tres puntos (bajo la uña,
  centro de la yema, pliegue) que se encuentran (Glover et al., Cell 2023); gemelos idénticos con huellas distintas.
- **Huella:** campo de fase = mínimo de tres distancias (una por punto, con atraso de inicio); surcos donde
  cos(2π·fase/λ) es alto; los frentes avanzan con un radio y las costuras (donde cambia el punto que manda) se marcan
  en celeste en "chocaron".
- **Transcripción:** "chocar" por "chocaron" (sustitución 1 a 1, sin efecto).
- **Segundos clave:** pregunta ("¿de dónde salieron cinco?") a los 9,8 s; primer dato fuerte ("se destruyeron a sí
  mismas") a los 22,6 s; la huella a los 44,0 s.
- **Escenas:** mano abierta → rebobinado y panza (SIN DEDOS) → paleta (5 SEMANAS, 0 DEDOS, dedos fantasma, 5 y ?) →
  flechas hacia afuera tachadas → huesos celestes (HUESOS) y carne de sobra en rojo (DE SOBRA) → lupa con células
  con cara que se deshacen al llegar la señal (molécula violeta) → chispas de miles de células, la membrana se retira
  (MILES, HUECOS) → goma de borrar entre los dedos (SE BORRÓ) → pato, pata palmeada, molécula escudo que rebota la
  señal (MEMBRANA) → yema (YEMA, 3 PUNTOS, CHOCAN, TU HUELLA) → tres yemas distintas (ÚNICA) → gemelos = y huellas ≠
  → la mano con destellos y la paleta fantasma (ERA UNA PALETA) → primer cuadro.
- **Loop:** voz cortada en 50,23 s (silencio antes de "Esto"); desde el final de "paleta" el cierre es
  `d_apertura(t - TOTAL)`. Diferencia media primer/último cuadro: 0,03.
- **COLA:** 0,6 s. **Duración:** 50,8 s.
- **Salida:** `salidas/como_se_formaron_tus_dedos.mp4`, 1080×1920, 30 fps, −14,1 LUFS (pico −2,6 dBTP).
