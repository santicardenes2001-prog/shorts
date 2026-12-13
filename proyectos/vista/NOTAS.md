# vista — notas

Formato "cómo" en cadena de problemas, versión Short (unos 50 a 56 s). Armazón común en `proyectos/cadena/marco.py`.

- **Estado:** animación terminada con **tiempos provisorios** (`audio/palabras.json` repartido por peso con
  `python3 proyectos/cadena/marco.py provisoria proyectos/vista <segundos>`). Falta la voz de ElevenLabs (Agustín – Warm &
  Expressive, Eleven v4, toma 1, generada el 13/12/2026): `procesar_voz.py original.mp3 voz.wav --sin-eq --pausa 0.3`,
  pasar a 16 kHz mono, `transcribir.py` → `audio/palabras.json`, y volver a renderizar (todo está atado a palabras
  con `b()`).
