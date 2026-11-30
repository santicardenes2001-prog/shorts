# ¿Adónde va la grasa cuando bajas de peso? — notas

Animación procedural (`grasa.py`), armazón de `ojos.py`; usa `pantalla.py` (carteles, texto), `picante.py` (fondo,
caritas, gotas, llama, sonidos), `tierra.py` (carteles, sellos, signos, cruces, tildes) y `bostezo.py` (cabezas
genéricas y medidor). Vos se arma con `kit.head` y un cuerpo trotando dibujado en `vos_trotando`.

- **Guion:** chat del 30/11/2026 ("armar guion nuevo sobre el cuerpo humano"). La primera versión revelaba la
  respuesta en el gancho; el usuario la hizo rehacer como narración de curiosidad: preguntas al principio, descartar
  baño, músculo y calor, y recién después la respuesta. Frases del usuario adaptadas a "tú"; "la desechas por la
  orina, pero no" se cambió por "por el baño, pero no. Por ahí sale muy poquito" (parte del agua sí sale por la
  orina). Fuentes: Meerman y Brown, "When somebody loses weight, where does the fat go?", BMJ 2014;349:g7257 (el 84%
  de la grasa sale como CO2 por los pulmones y el 16% como agua; 10 kg de grasa -> 8,4 kg exhalados); encuesta a 150
  médicos, nutricionistas y entrenadores: la respuesta más común fue "se vuelve energía o calor" (WBUR, 17/12/2014);
  hiperventilar saca más CO2 del que el cuerpo produce y marea (Meerman; WebMD).
- **Audio:** ElevenLabs (Agustín – Warm, Expressive), `procesar_voz.py --sin-eq --pausa 0.3`: 56,2 s -> 50,2 s,
  −14,1 LUFS. 160 palabras en 50,1 s: 3,19 palabras por segundo. Dice el guion entero salvo "bloques": dice "bloque"
  (transcribiendo el tramo solo también sale "bloque" y no hay energía de "s" al final); los subtítulos siguen al
  audio. "¿Adónde" sale como "¿A dónde"; "10" y "8" en cifra en `NARRACION`. La última frase ("…que casi nadie se
  hace:") parece cerrar con tono bajo: conviene escucharla por el loop.
- **Segundos clave:** pregunta a los 0,0 s ("Cuando tu grasa se consume…, ¿qué ocurre con ella?", el "¿qué" a los
  2,6 s); se renueva a los 3,8 s, 15,4 s ("¿por dónde se van esos kilos?") y 28,6 s ("¿A dónde va ese gas?"); primer
  dato fuerte a los 8,5 s ("pero no"); médicos a los 13,5 s; respuesta a los 29,8 s ("Sale por tu boca").
- **Primer cuadro (G2):** la gotita de grasa amarilla sola en el centro, preocupada, rebotando y sudando.
- **Escenas:** apertura (la gotita sola; en "ejercicio" se achica y se pega a la panza de Vos, que aparece trotando;
  en "ocurre" se consume en un puf y queda un "?") → tres puertas BAÑO (inodoro), MÚSCULO (bíceps con cara) y CALOR
  (llama); la gotita salta a cada una, la puerta se abre y se cierra de un golpe y cae una cruz roja; por debajo de la
  del baño se escapa una gotita de agua (MUY POQUITO); tres médicos genéricos señalan CALOR ("¡SE VUELVE CALOR!") y
  cae el sello ERROR; las tres cerradas y "?" → aparece una cuarta puerta sin cartel, con luz, que "respira" → la
  gotita grande se llena de bloquecitos; en "juguete" les salen botoncitos; en "desarma" explota en bloques → los
  bloques se juntan: un poco a la gota de agua y la mayoría a la nube de gas (cartel CO2) → la nube busca con "?" y
  sube → corte seco a un primer plano de una boca (no es Vos) de donde sale la nube → una persona genérica (no es Vos)
  respira: con cada exhalación un bloquecito sube de la gotita de la panza a la boca y sale en el aire; jadea rápido
  (¿ADELGAZA?), cruz; medidor GAS que se vacía (VACÍO) y el aire sale sin bloques; mareo (ojos en espiral, estrellitas,
  MAREO); trota y el medidor se vuelve a llenar, tilde → 10 pesas de 1 KG; en "8" ocho se vuelven nubes y dos gotas
  de agua, cartel ¡8,4 DE 10!; las nubes suben → cierre.
- **Loop (F4):** "Eso responde la pregunta que casi nadie se hace:" -> "Cuando tu grasa se consume al hacer
  ejercicio, ¿qué ocurre con ella?". El cierre es la apertura con el tiempo corrido (`d_apertura(t - TOTAL)`): la
  gotita cae desde arriba, se pone a rebotar como en el primer cuadro y un "?" aparece en "pregunta" y se va antes del
  final. El rebote, el sudor y el fondo usan frecuencias que dan vueltas enteras en `TOTAL` (`per()`, `KF`).
  Diferencia media entre el primer cuadro y el último sin subtítulos: 0,8 (sobre 255).
- **Vos (V2, pedido del usuario: solo en los primeros 4 segundos):** de 1,9 a 3,9 s, trotando con la gotita en la
  panza. No vuelve en el cierre: el último cuadro es igual al primero porque los dos son la gotita sola.
- **Sonido:** solo golpes cortos (pop, tick, clic, clunk, plop, golpe, ding, whoosh, boing), efectos al 40%.
- **COLA:** 0,3 s.
- **Duración (D1):** 50,4 s.
- **Salida:** `salidas/adonde_va_la_grasa.mp4`, 1080×1920, 30 fps, 50,4 s, −14,0 LUFS medidos en el MP4 final
  (pico −2,5 dBFS).
- **Revisión:** hojas de fotogramas de cada escena y de antes y después de cada corte. Se corrigió: la gotita pasaba
  por delante de la cara de Vos al ir a la panza (ahora Vos aparece cuando la gotita ya se achicó) y Vos quedaba
  chico; el cartel CO₂ salía sin el 2 (la fuente no tiene el subíndice: quedó CO2); los bloquecitos grises de la nube
  ensuciaban la cara; la gotita de agua del baño quedaba fuera de cuadro; MUY POQUITO pisaba a la gotita; los médicos
  quedaban chicos; las exhalaciones eran chicas.
- **Publicación:** título "¿Adónde va la grasa cuando bajas de peso?". Descripción: "Cuando quemas grasa, no se va
  por el baño ni se vuelve calor. Casi toda sale por tu boca. Fuente: Meerman R. y Brown A. J., 'When somebody loses
  weight, where does the fat go?', BMJ 2014; 349:g7257. #curiosidades #ciencia #sabiasque #cuerpohumano #grasa
  #bajardepeso". Comentario para fijar: "¿Tú por dónde pensabas que se iba la grasa: por el baño, por el sudor o que
  se quemaba?"
