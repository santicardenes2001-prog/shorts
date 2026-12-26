# Tápate un lado de la nariz

- **Idea visual:** cara enorme que hace la prueba con el dedo; la nariz es una obra vial con dos túneles y dos obreros que se turnan; globos que cierran el paso, moco en el túnel y cabeza que rueda de noche.
- **Fuentes:** ciclo nasal, registros de 24 horas y efecto de acostarse de lado (PMC5053491); humedad y descanso, explicación propuesta (UTMB; Cleveland Clinic).

- **Audio:** ElevenLabs, Agustín – Warm & Expressive (v4, s50), 26/12/2026. `procesar_voz.py --sin-eq --pausa 0.3` y `transcribir.py`.
- **Motor:** `proyectos/comun/escena.py` (personaje articulado y transiciones); escenarios propios de este video.
- **Loop:** la última escena dibuja la apertura en `t - TOTAL`. **COLA:** en `Corto(..., cola=)`.
- **Salida:** `salidas/tapate_un_lado_de_la_nariz.mp4`, 1080x1920, 30 fps.
