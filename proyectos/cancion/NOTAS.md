# La canción que no se va

- **Idea visual:** teatro de variedades de los 70 adentro de una cabeza con tapa; cerebro cantante, disco que salta, videojuego de plataformas, tele que se corta y chicle.
- **Música:** melodía original de 16 pasos, sintetizada en el script (función melodia); se corta siempre antes de resolver y solo resuelve en la frase 'hasta el final'.
- **Fuentes:** fragmentos de 15 a 30 s (Cleveland Clinic); canto interno y memoria de trabajo (PMC10585939); canción incompleta, efecto Zeigarnik, hipótesis (Hyman, Western Washington; BPS); chicle (Beaman, Reading; Scientific American).

- **Audio:** ElevenLabs, Agustín – Warm & Expressive (v4, s50), 26/12/2026. `procesar_voz.py --sin-eq --pausa 0.3` y `transcribir.py`.
- **Motor:** `proyectos/comun/escena.py` (personaje articulado y transiciones); escenarios propios de este video.
- **Loop:** la última escena dibuja la apertura en `t - TOTAL`. **COLA:** en `Corto(..., cola=)`.
- **Salida:** `salidas/la_cancion_que_no_se_va.mp4`, 1080x1920, 30 fps.
