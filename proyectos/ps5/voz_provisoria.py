"""Voz provisoria (Piper es_MX-ald, offline) para armar y revisar el video antes de la voz de ElevenLabs.

Genera audio/voz.wav y audio/palabras.json (tiempos por palabra estimados dentro de cada frase,
con el inicio y el fin de cada frase exactos). Con la voz definitiva se reemplazan los dos archivos
con procesar_voz.py y transcribir.py, y el video se ajusta solo.

    python proyectos/ps5/voz_provisoria.py /ruta/al/modelo/vits-piper-es_MX-ald-medium
"""
import json
import os
import re
import sys
import wave

import numpy as np
import sherpa_onnx

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from guion import NARRACION, SECCION  # noqa: E402

DICCION = [("PlayStation 5", "pléisteishon cinco"), ("PS4", "pe ese cuatro"), ("4K", "cuatro ka"),
           ("Sony", "Sóni")]
PAUSA, PAUSA_SECCION = 0.24, 0.5


def peso(w):
    """Peso aproximado de una palabra al hablarla (letras + pausa si cierra con puntuación)."""
    p = len(re.sub(r"[^\wáéíóúñü]", "", w.lower())) + 1.5
    if w[-1] in ",:;":
        p += 4
    if w[-1] in ".?!":
        p += 5
    return p


def main(modelo):
    cfg = sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(
        vits=sherpa_onnx.OfflineTtsVitsModelConfig(
            model=f"{modelo}/es_MX-ald-medium.onnx", tokens=f"{modelo}/tokens.txt",
            data_dir=f"{modelo}/espeak-ng-data", length_scale=0.8),
        num_threads=4))
    tts = sherpa_onnx.OfflineTts(cfg)
    sr = None
    pistas, palabras, t = [], [], 0.0
    for i, frase in enumerate(NARRACION):
        dicho = frase
        for a, b in DICCION:
            dicho = dicho.replace(a, b)
        audio = tts.generate(dicho, sid=0, speed=1.0)
        sr = audio.sample_rate
        x = np.array(audio.samples, np.float32)
        # recortar silencio de los bordes
        env = np.abs(x) > 0.01
        i0 = max(0, int(np.argmax(env)) - int(0.02 * sr))
        i1 = min(len(x), len(x) - int(np.argmax(env[::-1])) + int(0.04 * sr))
        x = x[i0:i1]
        if i > 0:
            pausa = PAUSA_SECCION if i in SECCION else PAUSA
            pistas.append(np.zeros(int(pausa * sr), np.float32))
            t += pausa
        dur = len(x) / sr
        ws = frase.split()
        pesos = [peso(w) for w in ws]
        tot, acc = sum(pesos), 0.0
        for w, p in zip(ws, pesos):
            s0 = t + dur * acc / tot
            acc += p
            s1 = t + dur * acc / tot
            palabras.append({"word": w.strip(".,:;¿?¡!"), "start": round(s0, 3), "end": round(s1, 3)})
        pistas.append(x)
        t += dur
    y = np.concatenate(pistas)
    y = y / (np.abs(y).max() or 1) * 0.9
    with wave.open(os.path.join(AQUI, "audio", "voz.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((y * 32767).astype(np.int16).tobytes())
    json.dump(palabras, open(os.path.join(AQUI, "audio", "palabras.json"), "w"), ensure_ascii=False, indent=1)
    print(f"{len(palabras)} palabras, {t:.1f} s, {len(palabras) / t:.2f} pal/s")


if __name__ == "__main__":
    main(sys.argv[1])
