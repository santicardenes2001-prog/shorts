# El hombre que tuvo hipo 68 años

- **Idea visual:** campo de 1922 en sepia, contador de años, tira de una sola toma (comer, trabajar, dormir), garganta con puerta, panza, renacuajos, cocina de hoy. Cada hic mueve la imagen.
- **Fuentes:** Charles Osborne 1922-1990 (ScienceAlert); glotis y renacuajos, hipótesis (Dartmouth, LiveScience); hipo fetal (PMC3504071).

- **Audio:** ElevenLabs, Agustín – Warm & Expressive (v4, s50), 26/12/2026. `procesar_voz.py --sin-eq --pausa 0.3` y `transcribir.py`.
- **Motor:** `proyectos/comun/escena.py` (personaje articulado y transiciones); escenarios propios de este video.
- **Loop:** la última escena dibuja la apertura en `t - TOTAL`. **COLA:** en `Corto(..., cola=)`.
- **Salida:** `salidas/el_hombre_que_tuvo_hipo_68_anos.mp4`, 1080x1920, 30 fps.
