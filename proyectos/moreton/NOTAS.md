# ¿Por qué los moretones cambian de color? — notas

- **Formato:** narración natural (como `hueso`). Armazón común en `proyectos/cadena/marco.py`.
- **Audio:** ElevenLabs, Agustín – Warm & Expressive (v4, similitud 75), generado por el usuario el 18/12/2026.
  `procesar_voz.py --sin-eq --pausa 0.3` (58,9 s → 53,5 s), 16 kHz mono y `transcribir.py` → `audio/palabras.json`.
  La transcripción coincide palabra por palabra con el guion.
- **Guion (169 palabras):** golpe → roja, violeta, verde, amarilla, desaparece → nadie la pintó → ¿de dónde salen
  los colores? → se rompen tubitos bajo la piel, la sangre queda atrapada → roja con oxígeno, violeta sin oxígeno →
  células que se comen la sangre, guardan el hierro para sangre nueva → lo que sobra verde → amarillo → hígado e
  intestino, las bacterias lo vuelven marrón → pasa todos los días con la sangre vieja → color de la orina y de la
  caca → la mancha se apaga → "Hasta que un día..." → el loop sigue con "Te golpeas…".
- **Fuentes:** sangre que pierde oxígeno y se ve azul o violeta (Discover, Michael Omori; ASH "The Blood Project",
  tarjeta 6); macrófagos que rompen la hemoglobina en hierro, monóxido de carbono y biliverdina verde, y biliverdina
  → bilirrubina amarilla que va al hígado (ASH, tarjeta 6); el hierro vuelve a la médula para fabricar glóbulos rojos
  (BYU-Idaho, Anatomía y Fisiología II); urobilina (orina amarilla) y estercobilina (caca marrón) por bacterias del
  intestino (Wikipedia "Bilirubin", "Stercobilin"); glóbulos rojos de ~120 días, ~2 millones nuevos por segundo
  (Compound Interest, "The Chemistry of Bodily Fluid Colours").
- **Ojo con:** no publicarlo seguido de `hueso` (los dos arrancan con un golpe y sangre que se escapa). El hígado está
  a la izquierda de la pantalla (lado derecho del cuerpo, visto de frente).
- **Segundos clave:** pregunta ("¿de dónde salen esos colores?") a los 9,5 s; "se rompen unos tubitos" a los 13,3 s;
  "se comen esa sangre" a los 27,3 s; orina a los 47,0 s; caca a los 48,4 s.
- **Escenas:** brazo en diagonal y esquina de mesa (¡PUM!) → mancha roja, violeta, verde, amarilla, con los cuatro
  colores arriba; pincel tachado y "?" → corte de la piel con dos tubitos (BAJO LA PIEL), el de arriba se rompe →
  charco de glóbulos (ATRAPADA) → burbujas de oxígeno que se van y glóbulos violetas (OXÍGENO / SIN OXÍGENO) →
  comecélulas celestes (SE COMEN LA SANGRE) → bolitas de hierro a una bolsa (HIERRO), glóbulos nuevos (NUEVA) →
  restos verdes → amarillos → silueta con hígado e intestino, bolitas amarillas que viajan y bacterias que las vuelven
  marrones → vaso con glóbulos viejos que se come una célula (NO SOLO LOS GOLPES, TODOS LOS DÍAS) → gota amarilla
  (ORINA) y caca con cara (CACA) → la mancha se apaga en el brazo → primer cuadro.
- **Loop:** `d_cierre` dibuja `d_apertura(t - TOTAL)` desde "Hasta que un día" (brazo sano; la mesa entra en los
  últimos 0,16 s). Diferencia media primer/último cuadro: 0,03.
- **COLA:** 0,2 s. **Duración:** 53,5 s.
- **Salida:** `salidas/por_que_los_moretones_cambian_de_color.mp4`, 1080×1920, 30 fps, −14,1 LUFS (pico −2,4 dBFS).
