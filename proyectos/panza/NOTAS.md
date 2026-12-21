# ¿Por qué te ruge la panza? — notas

- **Referencia:** los 5 Shorts más vistos (Cerebro, Más alto, Hueso, Voz, Estómago), decisión del usuario del 21/12/2026:
  creencia rota en la primera frase, pregunta antes del segundo 8, respuesta por capas, segundo giro con un caso o un
  número, final abierto que empalma. Animación: Vos del kit en la apertura y el cierre (`proyectos/comun/comun.py`),
  órganos con cara, carteles y sellos por idea, último cuadro igual al primero.
- **Audio:** ElevenLabs, Agustín – Warm & Expressive (v4), generado por el usuario el 21/12/2026.
  `procesar_voz.py --sin-eq --pausa 0.3`, 16 kHz mono y `transcribir.py` → `audio/palabras.json`.
- **Fuentes:** complejo motor migratorio: limpieza entre comidas, como barrenderos (TIME, Takahashi); se repite cada 1,5 a 2 h (Colorado State, VIVO Pathophysiology); suena más con el estómago vacío porque no hay contenido que lo amortigüe (Scientific American); unos 9 litros de líquido por día (WSU, Ask Dr. Universe).
- **Segundos clave:** pregunta a los 4.6 s; primera respuesta a los 6.8 s.
- **Escenas:** Vos con el cartel SILENCIO, la panza ruge (GRRR, ondas) → plato HAMBRE tachado y en silencio → ? → estómago con cara e intestinos: LIMPIEZA, 2 HORAS SIN COMER, la ola de apretones baja empujando RESTOS, BACTERIAS, BASURA, BARRENDERO (escoba con cara) → estómago grande VACÍO, AIRE Y LÍQUIDO, ondas, TAMBOR → plato = estómago vacío (AL MISMO TIEMPO) → reloj CADA 1,5 A 2 H, cae un sándwich, SE CORTA, el barrendero se va, OTRA FIESTA → 9 botellas que se llenan (9 LITROS POR DÍA) → primer cuadro.
- **Loop:** `d_cierre` dibuja `d_apertura(t - TOTAL)`. **COLA:** 0,2 s.
- **Salida:** `salidas/por_que_te_ruge_la_panza.mp4`, 1080×1920, 30 fps, −14 LUFS.
