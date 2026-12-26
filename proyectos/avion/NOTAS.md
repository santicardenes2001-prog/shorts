# El misterio del jugo de tomate

- **Idea visual:** afiche de viajes de los años 60, avión cortado al medio, nariz en el desierto, rueda de sospechosos, consola de sabores y equipo de fútbol de los sabores.
- **Fuentes:** Lufthansa y Fraunhofer (Spence, Oxford; Time): bajan salado y dulce; Cornell 2015, 48 personas, 85 dB: baja lo dulce y sube el umami (Cornell Chronicle; Time).

- **Audio:** ElevenLabs, Agustín – Warm & Expressive (v4, s50), 26/12/2026. `procesar_voz.py --sin-eq --pausa 0.3` y `transcribir.py`.
- **Motor:** `proyectos/comun/escena.py` (personaje articulado y transiciones); escenarios propios de este video.
- **Loop:** la última escena dibuja la apertura en `t - TOTAL`. **COLA:** en `Corto(..., cola=)`.
- **Salida:** `salidas/el_misterio_del_jugo_de_tomate.mp4`, 1080x1920, 30 fps.
