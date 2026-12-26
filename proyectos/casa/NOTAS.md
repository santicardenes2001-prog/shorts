# ¿A qué huele tu casa?

- **Idea visual:** casa de muñecas cálida; el olor es un personaje de color que el dueño no ve. Sala, casa del amigo, cabina de control de la nariz, ascensor, viaje y regreso.
- **Fuentes:** adaptación olfativa, Pamela Dalton, Monell (CBS News: baja cerca de 50% en el primer minuto; Discover).

- **Audio:** ElevenLabs, Agustín – Warm & Expressive (v4, s50), 26/12/2026. `procesar_voz.py --sin-eq --pausa 0.3` y `transcribir.py`.
- **Motor:** `proyectos/comun/escena.py` (personaje articulado y transiciones); escenarios propios de este video.
- **Loop:** la última escena dibuja la apertura en `t - TOTAL`. **COLA:** en `Corto(..., cola=)`.
- **Salida:** `salidas/el_hombre_que_tuvo_hipo_68_anos.mp4`, 1080x1920, 30 fps.
