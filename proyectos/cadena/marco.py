"""Armazón común de los Shorts "cómo" en cadena de problemas (cable, mano, vista).

Mismo esqueleto que ojos.py: NARRACION atada a audio/palabras.json, escenas con fundido corto y "punch",
subtítulos palabra por palabra, efectos cortos al 40% y render en paralelo. Cada proyecto arma un `Short`,
le pasa sus escenas y sus eventos de sonido, y llama a `main()`.

Voz provisoria (antes de tener la de ElevenLabs): tiempos repartidos por peso de cada palabra.
    python proyectos/cadena/marco.py provisoria proyectos/cable 51
"""
import argparse
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from multiprocessing import Pool

import cairo
import numpy as np
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(AQUI))
for _p in (ROOT, os.path.join(ROOT, "proyectos", "pantalla"), os.path.join(ROOT, "proyectos", "picante"),
           os.path.join(ROOT, "proyectos", "tierra")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import motor  # noqa: E402
import pantalla as P  # noqa: E402
import picante as K  # noqa: E402
from pantalla import a_rgb, clamp, ease, lienzo  # noqa: E402
from picante import fondo_azul  # noqa: E402
from tierra import zoom  # noqa: E402

W, H, FPS, SR = 1080, 1920, 30, 48000
TAU = 2 * math.pi


class Short:
    def __init__(self, aqui, narracion, cola, salida, xf=0.28):
        self.aqui = aqui
        self.narracion = narracion
        pal = json.load(open(os.path.join(aqui, "audio", "palabras.json")))
        self.WORDS = motor.align_times([{"texto": t} for t in narracion], pal)
        self.FLAT = [w for ws in self.WORDS for w in ws]
        self.COLA = cola
        self.TOTAL = self.WORDS[-1][-1]["end"] + cola
        self.KF = 60 * round(14 * self.TOTAL / 60) / (14 * self.TOTAL)   # el fondo de puntos cierra en el loop
        self.salida = salida
        self.XF = xf
        self.ESCENAS = []
        self.CORTES = set()
        self.SIN_PUNCH = set()
        self.CAPS = motor.Captions(self.WORDS, {"size": 76, "y": 1500, "max_palabras": 3, "max_letras": 18})
        self.eventos = lambda: []

    # ---------------------------------------------------------- tiempos
    def b(self, i, palabra=None, fin=False, n=0):
        ws = self.WORDS[i]
        if palabra is None:
            return ws[-1]["end"] if fin else ws[0]["start"]
        obj = motor.norm(palabra)
        cand = [w for w in ws if w["n"] == obj] or [w for w in ws if w["n"].startswith(obj)]
        if not cand:
            raise ValueError(f"no está {palabra!r} en b{i}: {[w['n'] for w in ws]}")
        w = cand[min(n, len(cand) - 1)]
        return w["end"] if fin else w["start"]

    def per(self, f):
        """Frecuencia angular parecida a f que da vueltas enteras en TOTAL (para que el loop cierre)."""
        return TAU * max(1, round(f * self.TOTAL / TAU)) / self.TOTAL

    def fondo(self, ctx, t, oscuro=0.0):
        fondo_azul(ctx, t * self.KF)
        if oscuro > 0:
            ctx.set_source_rgba(0.02, 0.03, 0.08, oscuro)
            ctx.paint()

    # ---------------------------------------------------------- composición
    def escena(self, t):
        return max(k for k, (t0, *_) in enumerate(self.ESCENAS) if t >= t0)

    @staticmethod
    def _capa(ctx, fn, t):
        ctx.save()
        fn(ctx, t)
        ctx.restore()

    @staticmethod
    def punch(t, t0, d=0.3, amp=0.04):
        return 1 + amp * (1 - ease(clamp((t - t0) / d), "out"))

    def componer(self, ctx, t):
        i = self.escena(t)
        t0, fn = self.ESCENAS[i]
        dt = t - t0
        sin_punch = i == len(self.ESCENAS) - 1 or fn in self.SIN_PUNCH
        if i > 0 and dt < self.XF and t0 not in self.CORTES:
            self._capa(ctx, self.ESCENAS[i - 1][1], t)
            ctx.save()
            ctx.push_group()
            if not sin_punch:
                zoom(ctx, self.punch(t, t0))
            fn(ctx, t)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp(dt / self.XF))
            ctx.restore()
            return
        ctx.save()
        if i > 0 and not sin_punch:
            zoom(ctx, self.punch(t, t0))
        fn(ctx, t)
        ctx.restore()

    def cuadro(self, t, subs=True):
        s, ctx = lienzo()
        try:
            self.componer(ctx, min(t, self.TOTAL))
        except Exception as e:
            raise RuntimeError(f"falló el cuadro en t={t:.3f}: {e}") from e
        im = Image.fromarray(a_rgb(s))
        if subs:
            self.CAPS.draw(im, t)
        return im

    # ---------------------------------------------------------- sonido
    def pista_efectos(self):
        n = int((self.TOTAL + 3) * SR)
        mix = np.zeros(n, np.float32)
        for t, k, v, kw in self.eventos():
            x = (K.sonido_picante(k, **kw) if k == "zap" else K.snd(k, **kw)) * v
            i0 = int(max(0.0, t) * SR)
            i1 = min(n, i0 + len(x))
            if 0 <= i0 < n:
                mix[i0:i1] += x[:i1 - i0]
        mix = mix[:int(self.TOTAL * SR)]
        fade = int(0.08 * SR)
        mix[-fade:] *= np.linspace(1, 0, fade)
        mix *= 0.4 / (np.abs(mix).max() or 1)
        return mix

    # ---------------------------------------------------------- render
    def _seg(self, args):
        f0, f1, out = args
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r",
               str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
               out]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for f in range(f0, f1):
            p.stdin.write(self.cuadro(f / FPS).tobytes())
        p.stdin.close()
        p.wait()
        return out

    def render(self, salida, hilos=2):
        fb = int(math.ceil(self.TOTAL * FPS))
        tmp = tempfile.mkdtemp(prefix="render_", dir=self.aqui)
        k = hilos * 3
        bounds = [round(fb * i / k) for i in range(k + 1)]
        segs = [(bounds[i], bounds[i + 1], os.path.join(tmp, f"seg{i:02d}.mp4")) for i in range(k)]
        global _ACTIVO
        _ACTIVO = self
        with Pool(hilos) as pool:                 # fork: los hijos heredan _ACTIVO
            files = pool.map(_seg_activo, segs, chunksize=1)
        lst = os.path.join(tmp, "lista.txt")
        with open(lst, "w") as f:
            f.writelines(f"file '{x}'\n" for x in files)
        video = os.path.join(tmp, "video.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy",
                        video], check=True)
        sfx = os.path.join(tmp, "efectos.wav")
        P.escribir_wav(sfx, self.pista_efectos())
        voz = os.path.join(self.aqui, "audio", "voz.wav")
        if os.path.exists(voz):
            filtro = ("[1:a][2:a]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.89:level=false[a]")
            entradas = ["-i", voz, "-i", sfx]
        else:                                   # sin voz todavía: solo efectos
            filtro = "[1:a]alimiter=limit=0.89:level=false[a]"
            entradas = ["-i", sfx]
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, *entradas, "-filter_complex", filtro,
                        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t",
                        f"{self.TOTAL:.3f}", salida], check=True)
        for f in os.listdir(tmp):
            os.remove(os.path.join(tmp, f))
        os.rmdir(tmp)

    def hoja(self, tiempos, salida, cols=5):
        tw, th = 270, 480
        filas = math.ceil(len(tiempos) / cols)
        im = Image.new("RGB", (cols * tw, filas * th), (0, 0, 0))
        d = ImageDraw.Draw(im)
        for k, t in enumerate(tiempos):
            x, y = (k % cols) * tw, (k // cols) * th
            im.paste(self.cuadro(t).resize((tw, th), Image.LANCZOS), (x, y))
            d.rectangle((x, y, x + 78, y + 24), fill=(0, 0, 0))
            d.text((x + 5, y + 5), f"{t:.2f}", fill=(255, 255, 0))
        im.save(salida)

    def main(self):
        ap = argparse.ArgumentParser()
        ap.add_argument("--hoja", help="segundos separados por coma")
        ap.add_argument("--escenas", action="store_true", help="hoja con el medio de cada escena")
        ap.add_argument("--fotos")
        ap.add_argument("--dir", default=os.path.join(self.aqui, "fotos"))
        ap.add_argument("--nombre", default="hoja.png")
        ap.add_argument("--salida", default=os.path.join(ROOT, "salidas", self.salida))
        ap.add_argument("--hilos", type=int, default=2)
        ap.add_argument("--probar", action="store_true")
        ap.add_argument("--loop", action="store_true", help="diferencia entre el primer y el último cuadro")
        a = ap.parse_args()
        os.makedirs(a.dir, exist_ok=True)
        if a.probar:
            for f in range(0, int(self.TOTAL * FPS), 6):
                self.cuadro(f / FPS)
            self.pista_efectos()
            print("sin errores", f"{self.TOTAL:.2f}s")
            return
        if a.loop:
            x0 = np.asarray(self.cuadro(0.0, subs=False)).astype(float)
            x1 = np.asarray(self.cuadro(self.TOTAL - 1 / FPS, subs=False)).astype(float)
            print("diferencia media primer/último cuadro:", round(float(np.abs(x0 - x1).mean()), 2))
            return
        if a.escenas or a.hoja:
            if a.escenas:
                ts = []
                for k, (t0, *_) in enumerate(self.ESCENAS):
                    t1 = self.ESCENAS[k + 1][0] if k + 1 < len(self.ESCENAS) else self.TOTAL
                    ts += [t0 + 0.35, (t0 + t1) / 2, max(t0, t1 - 0.1)]
            else:
                ts = [float(x) for x in a.hoja.split(",")]
            p = os.path.join(a.dir, a.nombre)
            self.hoja(ts, p)
            print("hoja en", p)
            return
        if a.fotos:
            for ts in a.fotos.split(","):
                self.cuadro(float(ts)).save(os.path.join(a.dir, f"f_{float(ts):06.2f}.png"))
            print("fotos en", a.dir)
            return
        os.makedirs(os.path.dirname(a.salida), exist_ok=True)
        self.render(a.salida, a.hilos)
        print("listo:", a.salida, f"{self.TOTAL:.1f}s")


_ACTIVO = None


def _seg_activo(args):
    return _ACTIVO._seg(args)


# ------------------------------------------------------------------ voz provisoria (solo tiempos)
def _peso(w):
    p = len(re.sub(r"[^\wáéíóúñü]", "", w.lower())) + 1.5
    if w[-1] in ",:;":
        p += 4
    return p


def provisoria(proyecto, segundos, pausa=0.3):
    """Escribe audio/palabras.json con tiempos repartidos por peso (sin voz.wav). Lee NARRACION del script."""
    nombre = os.path.basename(os.path.normpath(proyecto))
    src = open(os.path.join(proyecto, f"{nombre}.py"), encoding="utf-8").read()
    m = re.search(r"NARRACION = \[(.*?)\n\]", src, re.S)
    frases = re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(1))
    palabras = [f.split() for f in frases]
    habla = segundos - pausa * (len(frases) - 1)
    tot = sum(_peso(w) for ws in palabras for w in ws)
    t, out = 0.0, []
    for i, ws in enumerate(palabras):
        if i:
            t += pausa
        for w in ws:
            d = habla * _peso(w) / tot
            out.append({"word": re.sub(r"[¿?¡!.,:;]", "", w), "start": round(t, 3), "end": round(t + d * 0.92, 3)})
            t += d
    os.makedirs(os.path.join(proyecto, "audio"), exist_ok=True)
    json.dump(out, open(os.path.join(proyecto, "audio", "palabras.json"), "w"), ensure_ascii=False, indent=0)
    print(f"{len(out)} palabras, {t:.1f} s")


if __name__ == "__main__":
    if len(sys.argv) >= 4 and sys.argv[1] == "provisoria":
        provisoria(sys.argv[2], float(sys.argv[3]))
