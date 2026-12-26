# El celular que vibra solo

- **Idea visual:** historieta pop con tramas, viñetas y onomatopeyas; bolsillo de jean en primer plano y la oficina de correo del cerebro.
- **Fuentes:** 68% de 169 trabajadores de un hospital, 13% a diario (BMJ 2010, PubMed 21159761); causa no confirmada, interpretación de señales de la piel como hipótesis (Rothberg; Mental Floss).

- **Audio:** ElevenLabs, Agustín – Warm & Expressive (v4, s50), 26/12/2026. `procesar_voz.py --sin-eq --pausa 0.3` y `transcribir.py`.
- **Motor:** `proyectos/comun/escena.py` (personaje articulado y transiciones); escenarios propios de este video.
- **Loop:** la última escena dibuja la apertura en `t - TOTAL`. **COLA:** en `Corto(..., cola=)`.
- **Salida:** `salidas/el_celular_que_vibra_solo.mp4`, 1080x1920, 30 fps.
