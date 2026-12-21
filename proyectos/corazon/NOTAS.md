# ¿Quién hace latir tu corazón? — notas

- **Referencia:** los 5 Shorts más vistos (Cerebro, Más alto, Hueso, Voz, Estómago), decisión del usuario del 21/12/2026:
  creencia rota en la primera frase, pregunta antes del segundo 8, respuesta por capas, segundo giro con un caso o un
  número, final abierto que empalma. Animación: Vos del kit en la apertura y el cierre (`proyectos/comun/comun.py`),
  órganos con cara, carteles y sellos por idea, último cuadro igual al primero.
- **Audio:** ElevenLabs, Agustín – Warm & Expressive (v4), generado por el usuario el 21/12/2026.
  `procesar_voz.py --sin-eq --pausa 0.3`, 16 kHz mono y `transcribir.py` → `audio/palabras.json`.
- **Fuentes:** el nodo sinusal es un grupito de células arriba de la aurícula derecha que genera los impulsos (Ohio State Wexner; Healthline); el corazón no necesita la orden del cerebro (Mayo Clinic News Network); Organ Care System: el corazón donado vuelve a latir en una caja durante el traslado (UCLA Health; MIT Technology Review).
- **Segundos clave:** pregunta a los 5.8 s; primera respuesta a los 7.8 s.
- **Escenas:** Vos con el corazón con cara en el pecho y el cerebro arriba a la izquierda, línea punteada tachada, cartel DESDE TU CABEZA 0, ? → corazón grande (ÉL MISMO), grupito de células arriba a la izquierda (aurícula derecha), BATERÍA que se carga y dispara → CHISPA que recorre de arriba abajo, BOMBEA, electro y contador 70 POR MINUTO → cerebro con perillas + y − (SOLO APURA O FRENA) → Vos asustado (¡BU!), electro rápido, interruptor ON tachado → caja con el corazón latiendo, SANGRE TIBIA, OXÍGENO, cerebro tachado, LATE SOLO → viaja al pecho de otra persona (silueta sin cara) → primer cuadro.
- **Loop:** `d_cierre` dibuja `d_apertura(t - TOTAL)`. **COLA:** 0,2 s.
- **Salida:** `salidas/quien_hace_latir_tu_corazon.mp4`, 1080×1920, 30 fps, −14 LUFS.
