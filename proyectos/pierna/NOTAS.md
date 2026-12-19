# ¿Por qué se te duerme la pierna? — notas

- **Formato:** narración natural (como `hueso` y `moreton`). Armazón común en `proyectos/cadena/marco.py`.
- **Audio:** ElevenLabs, Agustín – Warm & Expressive (v4, similitud 75), generado por el usuario el 18/12/2026.
  `procesar_voz.py --sin-eq --pausa 0.3` (56,9 s → 50,9 s), 16 kHz mono y `transcribir.py` → `audio/palabras.json`.
  La transcripción coincide palabra por palabra con el guion (escribe "aún así").
- **Guion (161 palabras):** sentado con las piernas cruzadas → te levantas y el pie no está → lo ves pero no lo
  sientes → vuelve con agujitas → nunca se durmió → nervios como cables que avisan al cerebro → uno pasa al costado de
  la rodilla, pegado a la piel → al cruzar se aplasta y se queda sin sangre → deja de mandar señales, para el cerebro
  el pie no existe → al moverte vuelve, desordenado, con señales mezcladas → el cerebro las traduce como pinchazos →
  es una alarma, el nervio se podría lastimar → te pincha hasta que te mueves → "Y aun así, ahora mismo..." → el loop
  sigue con "Estás sentado con las piernas cruzadas".
- **Fuentes:** el nervio peroneo, al costado de la rodilla, se aprieta al cruzar las piernas y está cerca de la piel
  (Fox News / Consumer Reports, Orly Avitzur); tiene más que ver con los nervios que con la sangre de los músculos
  (IFLScience); perder y recuperar el riego desordena al nervio, y la compresión es la causa principal (The Scientist,
  Andrew Shepherd, MD Anderson); sin señales el cerebro lo interpreta como adormecimiento y al volver hormiguea
  (BayCare); señales mezcladas que el cerebro interpreta como pinchazos y te avisan que muevas el pie (NBC News, Robert
  Daroff); apretar los nervios mucho tiempo puede dañarlos y el hormigueo los protege (WSU, Ask Dr. Universe).
- **Personaje:** descalzo, remera verde y jean, de costado. Corregido el 18/12 a pedido del usuario ("cuerpo demasiado
  desproporcionado"): muslo y canilla del mismo largo (330 px), torso más ancho (240 px) con cuello, pie al 0,7 y
  cabeza de radio 108; de pie se dibuja con las mismas medidas, achicado a 0,85. La pierna dormida es la de arriba (la cruzada), y el
  nervio aplastado está debajo de su rodilla, sobre la rodilla de abajo.
- **Segundos clave:** "Pero tu pie nunca se durmió" a los 9,0 s; nervios a los 11,8 s; "lo aplastas" a los 21,8 s;
  pinchazos a los 40,8 s; alarma a los 42,8 s.
- **Escenas:** sentado con las piernas cruzadas y un reloj que avanza → parado, el pie punteado y "?" → pie grande
  gris (LO VES, NO LO SIENTES) → vuelve con alfileres (AGUJITAS) → zetas tachadas (NUNCA SE DURMIÓ) → pierna recta en
  rayos X con el nervio que se dibuja (CABLES), cerebro y pluma que toca el pie → zoom a la rodilla, círculo punteado
  (RODILLA, PEGADO A LA PIEL) → sentado en rayos X: el nervio se aplasta (APLASTADO) y la vena se apaga (SIN SANGRE) →
  señales que se frenan (SIN SEÑAL), globo con el pie que se borra → pierna recta: el nervio vuelve (VUELVE) y las
  señales salen de colores y desordenadas (DESORDENADO, MEZCLADAS) → cerebro confundido, alfileres (PINCHAZOS) → pie
  grande con sirena (ALARMA), cable con grietas (¡CUIDADO!) → el pie se mueve y se caen los alfileres → primer cuadro.
- **Loop:** `d_cierre` es `d_apertura(t - TOTAL)` durante "Y aun así, ahora mismo...". Diferencia media
  primer/último cuadro: 0,05.
- **COLA:** 0,2 s. **Duración:** 50,9 s.
- **Salida:** `salidas/por_que_se_te_duerme_la_pierna.mp4`, 1080×1920, 30 fps, −14,2 LUFS (pico −0,7 dBFS).
