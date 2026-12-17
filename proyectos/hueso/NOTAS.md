# ¿Cómo se arregla un hueso roto? — notas

- **Formato:** narración natural (17/12/2026: el usuario descartó la "cadena de problemas" por mala y pidió una
  narración más natural). Armazón común en `proyectos/cadena/marco.py`.
- **Audio:** ElevenLabs, Agustín – Warm & Expressive (v4, similitud 75), generado por el usuario el 17/12/2026.
  `procesar_voz.py --sin-eq --pausa 0.3` (63,8 s → 57,8 s), 16 kHz mono y `transcribir.py` → `audio/palabras.json`.
  La transcripción coincide palabra por palabra con el guion (lee "10" en vez de "diez", sin efecto).
- **Guion (179 palabras):** cuando te rompes un hueso el médico no lo pega ni lo cose → yeso y listo → ¿quién lo
  arregla? tú → el hueso está vivo, corre sangre → la sangre llena el hueco → se cuaja como gelatina: el molde →
  células lo cambian por cartílago (como el de tu nariz) → a las dos semanas unidas, pero se dobla → para eso el yeso
  → calcio, se vuelve hueso → bulto → células que se comen tu hueso → durante años, el bulto casi desaparece, sin
  cicatriz → lo hacen siempre en todo el cuerpo → cada 10 años casi un esqueleto nuevo → tu cuerpo sabe rehacer sus
  huesos solo → "Por eso..." → el loop sigue con "cuando te rompes un hueso…".
- **Fuentes:** hematoma a las 6–8 h que sirve de armazón (NCBI StatPearls "Bone Fracture Healing"; Lumen/OpenStax
  "Fractures: Bone Repair"); callo blando en ~2 semanas, plástico y se deforma si no se sostiene, callo duro más débil
  que el hueso normal (Royal Children's Hospital Melbourne, "Fracture healing"); 3 a 12 semanas en adultos
  (Radiopaedia); remodelación de 3 a 5 años y bulto en el sitio curado (Wikipedia "Bone healing"; OpenStax); se cura
  con hueso, no con cicatriz (Queen's University, "Stages of fracture healing"); casi todo el esqueleto adulto se
  reemplaza cada ~10 años (NCBI NBK45504, Surgeon General 2004; PubMed 23781526).
- **Hueso:** vertical (`GIRO = 90`), cara en la punta de arriba, centro (540, 860), escala 1,12. Roto = dos mitades
  recortadas con un zigzag; el hueco se llena (sangre → gelatina → cartílago → calcio) y el callo es una elipse
  alrededor de la fractura (celeste → hueso) que después se achica.
- **Segundos clave:** pregunta ("¿quién lo arregla?") a los 5,1 s; "vivo" a los 9,9 s; primer dato fuerte ("esa
  gelatina es el molde") a los 19,2 s; "se comen tu hueso" a los 41,7 s; "cada 10 años" a los 52,2 s.
- **Escenas:** hueso entero → ¡CRAC! → pegamento y aguja tachados → yeso que baja (¿Y LISTO?) → rayos X, ?, TÚ, zetas
  → corte con canal de sangre (VIVO, SANGRE) → se abre el hueco y se llena (SE ESCAPA) → gelatina que tiembla (reloj,
  HORAS, MOLDE) → células azules y cartílago, nariz con el cartílago marcado → 2 SEMANAS, tilde, SE DOBLA → yeso
  transparente, tilde → células naranjas con calcio → BULTO, ! → comecélulas violetas (SE COMEN TU HUESO), AÑOS, el
  bulto se achica, SIN CICATRIZ → esqueleto con comecélulas (TODO TU CUERPO) → barrido de viejo a nuevo (10 AÑOS,
  NUEVO) → hueso entero = primer cuadro.
- **Loop:** `d_cierre` dibuja `d_apertura(t - TOTAL)` (hueso entero antes de romperse). Diferencia media
  primer/último cuadro: 0,17 (movimiento de un cuadro).
- **COLA:** 0,2 s. **Duración:** 57,8 s.
- **Salida:** `salidas/como_se_arregla_un_hueso.mp4`, 1080×1920, 30 fps, −14,2 LUFS (pico −2,6 dBFS).
