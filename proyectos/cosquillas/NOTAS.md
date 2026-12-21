# ¿Por qué no puedes hacerte cosquillas? — notas

- **Referencia:** los 5 Shorts más vistos (Cerebro, Más alto, Hueso, Voz, Estómago), decisión del usuario del 21/12/2026:
  creencia rota en la primera frase, pregunta antes del segundo 8, respuesta por capas, segundo giro con un caso o un
  número, final abierto que empalma. Animación: Vos del kit en la apertura y el cierre (`proyectos/comun/comun.py`),
  órganos con cara, carteles y sellos por idea, último cuadro igual al primero.
- **Audio:** ElevenLabs, Agustín – Warm & Expressive (v4), generado por el usuario el 21/12/2026.
  `procesar_voz.py --sin-eq --pausa 0.3`, 16 kHz mono y `transcribir.py` → `audio/palabras.json`.
- **Fuentes:** cerebelo que predice y atenúa lo que uno mismo genera (Blakemore, UCL; Scientific American; Neuroreport 2000); robot con demora: más cosquillas a mayor demora (Blakemore, Frith y Wolpert 1999).
- **Segundos clave:** pregunta a los 8.2 s; primera respuesta a los 10.2 s.
- **Escenas:** Vos aburrido con su propia mano (manga azul) y medidor de COSQUILLAS → mano ajena (manga roja), Vos se retuerce, JA → dos manos iguales, ¿QUIÉN LA MUEVE? → zoom al cerebro con el cerebelo con cara (PREDICE), chiste YA LO SABÍA → ESTO LO HAGO YO y perilla de volumen que baja → mano ajena, cerebelo con ?, ENTERA → LONDRES: palanca, robot y palma, DEMORA 0 s / 0,2 s, barra de cosquillas → Vos aburrido, SIN SORPRESA → primer cuadro.
- **Loop:** `d_cierre` dibuja `d_apertura(t - TOTAL)`. **COLA:** 0,2 s.
- **Salida:** `salidas/por_que_no_puedes_hacerte_cosquillas.mp4`, 1080×1920, 30 fps, −14 LUFS.
