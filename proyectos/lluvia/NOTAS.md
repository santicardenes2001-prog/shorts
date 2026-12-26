# Tu nariz contra un tiburón

- **Idea visual:** duelo nariz contra nariz bajo el agua, piscina desde el aire, patio antes de la tormenta, gota en cámara lenta y barrio de bacterias con cartel de neón.
- **Fuentes:** geosmina a 100 partes por billón contra una por millón del tiburón (John Innes Centre; Smithsonian); Streptomyces y colémbolos, más de 400 millones de años (Smithsonian). Cuenta de la piscina: 2.500 m3 x 100 ppt = 0,25 g, unas 5 gotas (cálculo propio).

- **Audio:** ElevenLabs, Agustín – Warm & Expressive (v4, s50), 26/12/2026. `procesar_voz.py --sin-eq --pausa 0.3` y `transcribir.py`.
- **Motor:** `proyectos/comun/escena.py` (personaje articulado y transiciones); escenarios propios de este video.
- **Loop:** la última escena dibuja la apertura en `t - TOTAL`. **COLA:** en `Corto(..., cola=)`.
- **Salida:** `salidas/tu_nariz_contra_un_tiburon.mp4`, 1080x1920, 30 fps.
