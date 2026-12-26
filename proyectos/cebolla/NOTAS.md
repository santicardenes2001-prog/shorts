# La cebolla te está atacando

- **Idea visual:** película de vaqueros en la cocina; cebolla forajida con pistolas de agua, bomba por dentro, laboratorio en cámara lenta, carrera de la gota contra un auto y bolsa con cinco pares de ojos.
- **Fuentes:** Cornell, PNAS 2025: gotas de 5 a 40 m/s (hasta 144 km/h), filo y corte lento reducen la nube, enfriar no ayuda (Cornell Chronicle; ScienceAlert; Physics World).

- **Audio:** ElevenLabs, Agustín – Warm & Expressive (v4, s50), 26/12/2026. `procesar_voz.py --sin-eq --pausa 0.3` y `transcribir.py`.
- **Motor:** `proyectos/comun/escena.py` (personaje articulado y transiciones); escenarios propios de este video.
- **Loop:** la última escena dibuja la apertura en `t - TOTAL`. **COLA:** en `Corto(..., cola=)`.
- **Salida:** `salidas/la_cebolla_te_esta_atacando.mp4`, 1080x1920, 30 fps.
