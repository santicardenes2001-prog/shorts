"""Video "¿Cómo funciona una PS5?" — formato cadena de problemas (cómo se arma), unos 4 min 30 s.

Un solo hilo: una calculadora que se convierte en chip, y el chip va sumando piezas en su lugar real
(memoria en círculo, SSD, descompresor, fuente, reguladores, disipador, metal líquido, ventilador,
atrapa-polvo, antena, salida de video, lectora, paneles). Cada pieza entra como solución al problema
que dejó la anterior. El cierre vuelve a la calculadora del primer cuadro (loop).

    python proyectos/ps5/ps5.py --hoja 0,5,10      # hoja de fotogramas -> proyectos/ps5/fotos/hoja.png
    python proyectos/ps5/ps5.py --probar
    python proyectos/ps5/ps5.py                    # render -> salidas/como_funciona_ps5.mp4
"""
import argparse
import json
import math
import os
import random
import subprocess
import sys
import tempfile
from multiprocessing import Pool

import cairo
import numpy as np
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(AQUI))
for _p in (ROOT, AQUI, os.path.join(ROOT, "proyectos", "pantalla"), os.path.join(ROOT, "proyectos", "picante")):
    sys.path.insert(0, _p)
import motor  # noqa: E402
import pantalla as P  # noqa: E402
import picante as K  # noqa: E402
from guion import NARRACION  # noqa: E402
from pantalla import a_rgb, clamp, hx, lerp, lienzo, rrect  # noqa: E402

W, H, FPS, SR = 1080, 1920, 30, 48000
TAU = 2 * math.pi

WORDS = motor.align_times([{"texto": t} for t in NARRACION],
                          json.load(open(os.path.join(AQUI, "audio", "palabras.json"))))
COLA = 0.4
TOTAL = WORDS[-1][-1]["end"] + COLA


def b(i, palabra=None, fin=False, n=0):
    ws = WORDS[i]
    if palabra is None:
        return ws[-1]["end"] if fin else ws[0]["start"]
    obj = motor.norm(palabra)
    cand = [w for w in ws if w["n"] == obj] or [w for w in ws if w["n"].startswith(obj)]
    if not cand:
        raise ValueError(f"no está {palabra!r} en b{i}")
    w = cand[min(n, len(cand) - 1)]
    return w["end"] if fin else w["start"]


# ------------------------------------------------------------------ colores
FONDO = hx("#0E1730")
GRILLA = hx("#18264A")
INK = hx("#0A0F1F")
BLANCO = (1, 1, 1)
GRIS = hx("#8A94AD")
GRIS_C = hx("#C9D1E0")
PCB = hx("#1E6B4F")
PCB2 = hx("#16523C")
COBRE = hx("#E39A4C")
PLATA = hx("#CDD3DD")
PLATA2 = hx("#A3ABBA")
NEGRO_C = hx("#262B38")
CPU = hx("#45A3FF")
GPU = hx("#FF9B3D")
MEM = hx("#2E3445")
SSD = hx("#9B7BFF")
ROJO = hx("#FF4D4D")
VERDE = hx("#3DDC84")
AMARILLO = hx("#FFD43B")
CIAN = hx("#5FD8F5")
CALOR = hx("#FF6A3D")
PANTALLA = hx("#BFE6C4")


# ------------------------------------------------------------------ utilidades
def ease(p, kind="inout"):
    return P.ease(clamp(p), kind)


def k(t, t0, d=0.4, kind="inout"):
    return ease((t - t0) / max(d, 1e-6), kind)


def popk(t, t0, d=0.35):
    return max(P.pop(t, t0, d), 0.001)


def vis(t, t0, t1=None, d=0.3):
    """0..1 para aparecer en t0 y desaparecer en t1."""
    a = k(t, t0, d)
    if t1 is not None:
        a *= 1 - k(t, t1, d)
    return a


def tramo(t, puntos):
    if t <= puntos[0][0]:
        return puntos[0][1]
    for (t0, v0), (t1, v1) in zip(puntos, puntos[1:]):
        if t < t1:
            q = ease((t - t0) / max(t1 - t0, 1e-6))
            if isinstance(v0, tuple):
                return tuple(lerp(a, c, q) for a, c in zip(v0, v1))
            return lerp(v0, v1, q)
    return puntos[-1][1]


def col_a(ctx, c, a=1.0):
    ctx.set_source_rgba(c[0], c[1], c[2], a)


def mezcla(c1, c2, q):
    return tuple(lerp(a, b_, q) for a, b_ in zip(c1, c2))


def caja(ctx, x, y, w, h, r, fill, borde=INK, lw=6, a=1.0):
    rrect(ctx, x, y, w, h, r)
    col_a(ctx, fill, a)
    if borde is not None and lw > 0:
        ctx.fill_preserve()
        col_a(ctx, borde, a)
        ctx.set_line_width(lw)
        ctx.stroke()
    else:
        ctx.fill()


def circ(ctx, x, y, r, fill=None, borde=None, lw=5, a=1.0):
    ctx.new_path()
    ctx.arc(x, y, max(r, 0.01), 0, TAU)
    if fill is not None:
        col_a(ctx, fill, a)
        if borde is not None:
            ctx.fill_preserve()
        else:
            ctx.fill()
    if borde is not None:
        col_a(ctx, borde, a)
        ctx.set_line_width(lw)
        ctx.stroke()


def linea(ctx, pts, col, lw=6, a=1.0, cap=cairo.LINE_CAP_ROUND, dash=None):
    ctx.new_path()
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    col_a(ctx, col, a)
    ctx.set_line_width(lw)
    ctx.set_line_cap(cap)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    if dash:
        ctx.set_dash(dash)
    ctx.stroke()
    ctx.set_dash([])


def txt(ctx, s, x, y, size, fill=BLANCO, stroke=INK, sw=8, a=1.0, ax=0.5):
    if a <= 0.01:
        return
    P.texto(ctx, s, x, y, size, fill=fill, stroke=stroke, sw=sw, alpha=a, ax=ax)


def cartel(ctx, s, x, y, size, t, t0, t1=None, fill=BLANCO, s2=None, fill2=None, gap=1.05):
    """Cartel grande con pop de entrada y salida suave. s2 = segunda línea (otro color)."""
    if t < t0 or (t1 is not None and t > t1 + 0.3):
        return
    sc = popk(t, t0)
    a = 1 - (k(t, t1, 0.25) if t1 is not None else 0)
    if sc <= 0.01 or a <= 0.01:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(sc, sc)
    if s2 is None:
        txt(ctx, s, 0, 0, size, fill=fill, sw=size * 0.12, a=a)
    else:
        txt(ctx, s, 0, -size * gap / 2, size, fill=fill, sw=size * 0.12, a=a)
        txt(ctx, s2, 0, size * gap / 2, size, fill=fill2 or AMARILLO, sw=size * 0.12, a=a)
    ctx.restore()


def sello(ctx, s, x, y, size, t, t0, t1=None, col=ROJO, rot=-7):
    if t < t0 or (t1 is not None and t > t1 + 0.3):
        return
    q = clamp((t - t0) / 0.22)
    sc = lerp(2.0, 1.0, ease(q, "out"))
    a = q * (1 - (k(t, t1, 0.25) if t1 is not None else 0))
    if a <= 0.01:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(math.radians(rot))
    ctx.scale(sc, sc)
    P.fuente(ctx, P.LILITA, size)
    xa = ctx.text_extents(s)[4]
    caja(ctx, -xa / 2 - 26, -size * 0.72, xa + 52, size * 1.44, 18, BLANCO, col, 10, a=a * 0.95)
    txt(ctx, s, 0, 0, size, fill=col, stroke=None, sw=0, a=a)
    ctx.restore()


def cruz(ctx, x, y, s, a=1.0):
    for d in (1, -1):
        linea(ctx, [(x - s, y - s * d), (x + s, y + s * d)], INK, s * 0.55, a)
        linea(ctx, [(x - s, y - s * d), (x + s, y + s * d)], ROJO, s * 0.36, a)


def tilde(ctx, x, y, s, a=1.0):
    pts = [(x - s, y), (x - s * 0.3, y + s * 0.7), (x + s, y - s * 0.8)]
    linea(ctx, pts, INK, s * 0.5, a)
    linea(ctx, pts, VERDE, s * 0.32, a)


def flecha(ctx, x0, y0, x1, y1, col, lw=10, a=1.0, cabeza=26):
    ang = math.atan2(y1 - y0, x1 - x0)
    xe, ye = x1 - math.cos(ang) * cabeza * 0.6, y1 - math.sin(ang) * cabeza * 0.6
    linea(ctx, [(x0, y0), (xe, ye)], col, lw, a)
    ctx.new_path()
    ctx.move_to(x1, y1)
    ctx.line_to(x1 - math.cos(ang - 0.5) * cabeza, y1 - math.sin(ang - 0.5) * cabeza)
    ctx.line_to(x1 - math.cos(ang + 0.5) * cabeza, y1 - math.sin(ang + 0.5) * cabeza)
    ctx.close_path()
    col_a(ctx, col, a)
    ctx.fill()


def punto_en(pts, q):
    """Punto a la fracción q (0..1) del largo de una polilínea."""
    segs = [math.dist(a, c) for a, c in zip(pts, pts[1:])]
    tot = sum(segs) or 1
    d = (q % 1.0) * tot
    for (a, c), s in zip(zip(pts, pts[1:]), segs):
        if d <= s:
            u = d / (s or 1)
            return (lerp(a[0], c[0], u), lerp(a[1], c[1], u))
        d -= s
    return pts[-1]


def flujo(ctx, pts, t, vel=0.5, n=4, col=CIAN, r=9, a=1.0, fase=0.0, cuadrado=False):
    """Paquetes que viajan por una polilínea (vel = vueltas por segundo)."""
    if a <= 0.01:
        return
    for i in range(n):
        q = (t * vel + fase + i / n) % 1.0
        x, y = punto_en(pts, q)
        fade = min(1, q * 8, (1 - q) * 8)
        if cuadrado:
            caja(ctx, x - r, y - r, 2 * r, 2 * r, r * 0.3, col, INK, 3, a=a * fade)
        else:
            circ(ctx, x, y, r, col, INK, 3, a=a * fade)


def sacudida(t, t0, d=0.5, amp=10, f=38):
    if not (t0 <= t < t0 + d):
        return 0.0
    q = (t - t0) / d
    return amp * (1 - q) * math.sin(f * (t - t0))


def fondo(ctx):
    col_a(ctx, FONDO)
    ctx.paint()
    col_a(ctx, GRILLA)
    ctx.set_line_width(2)
    for x in range(0, W + 1, 60):
        ctx.move_to(x, 0)
        ctx.line_to(x, H)
    for y in range(0, H + 1, 60):
        ctx.move_to(0, y)
        ctx.line_to(W, y)
    ctx.stroke()
    g = cairo.RadialGradient(540, 900, 200, 540, 900, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0.01, 0.02, 0.06, 0.65)
    ctx.set_source(g)
    ctx.paint()


def camara(ctx, z, cx, cy, sx=540, sy=1000):
    ctx.translate(sx, sy)
    ctx.scale(z, z)
    ctx.translate(-cx, -cy)


def monitor(ctx, x, y, w, h, a=1.0, titulo=None):
    """Recuadro tipo pantalla (en coordenadas de pantalla) para los ejemplos."""
    caja(ctx, x - w / 2 - 14, y - h / 2 - 14, w + 28, h + 28, 26, NEGRO_C, INK, 7, a=a)
    caja(ctx, x - w / 2, y - h / 2, w, h, 14, hx("#14213F"), None, 0, a=a)
    if titulo:
        txt(ctx, titulo, x, y - h / 2 - 14, 34, fill=AMARILLO, sw=6, a=a)


# ------------------------------------------------------------------ tiempos clave
T = {i: b(i) for i in range(len(NARRACION))}


# ================================================================== 0) calculadora
CALC_X, CALC_Y = 540, 900
TECLAS = ["7", "8", "9", "÷", "4", "5", "6", "×", "1", "2", "3", "−", "0", ".", "=", "+"]


def calculadora(ctx, x, y, s, t, pantalla_txt="0", tecla=None, rayos=0.0, xray=0.0, a=1.0, sw_t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    w, h = 470, 720
    caja(ctx, -w / 2 + 10, -h / 2 + 16, w, h, 54, INK, None, 0, a=a * 0.5)
    caja(ctx, -w / 2, -h / 2, w, h, 54, mezcla(hx("#3A4258"), FONDO, xray * 0.6), INK, 9, a=a)
    # pantalla
    caja(ctx, -w / 2 + 40, -h / 2 + 45, w - 80, 150, 22, mezcla(PANTALLA, hx("#22304F"), xray), INK, 7, a=a)
    if xray < 0.95:
        txt(ctx, pantalla_txt, w / 2 - 66, -h / 2 + 120, 84, fill=hx("#1D3324"), stroke=None, sw=0,
            a=a * (1 - xray), ax=1.0)
    # teclas
    for i, lab in enumerate(TECLAS):
        cx = -w / 2 + 72 + (i % 4) * 109
        cy = -h / 2 + 285 + (i // 4) * 108
        apre = tecla == lab
        base = ROJO if lab in "÷×−+=" else hx("#5B6580")
        if lab == "=":
            base = AMARILLO
        caja(ctx, cx - 44, cy - 40 + (6 if apre else 0), 88, 80, 20, mezcla(base, INK, 0.35 if apre else 0),
             INK, 6, a=a * (1 - xray * 0.8))
        txt(ctx, lab, cx, cy + (6 if apre else 0), 46, fill=BLANCO, stroke=None, sw=0, a=a * (1 - xray * 0.8))
    # interior: interruptores
    if xray > 0.02:
        rnd = random.Random(4)
        for j in range(6):
            for i in range(5):
                sx_ = -w / 2 + 80 + i * 78
                sy_ = -h / 2 + 260 + j * 70
                fase = rnd.random() * 3
                on = math.sin(sw_t * 7 + fase * 5) > 0 if sw_t > 0 else (i + j) % 2 == 0
                caja(ctx, sx_ - 28, sy_ - 16, 56, 32, 16, hx("#1B2540"), CIAN, 4, a=a * xray)
                kx = sx_ + (12 if on else -12)
                circ(ctx, kx, sy_, 11, AMARILLO if on else GRIS, INK, 3, a=a * xray)
    ctx.restore()


def tap(ctx, x, y, t, t0, d=0.45):
    if not (t0 <= t < t0 + d):
        return
    q = (t - t0) / d
    circ(ctx, x, y, 30 + 70 * q, None, BLANCO, 8 * (1 - q), a=1 - q)


CALC_TECLA = {"2": (CALC_X - 470 / 2 + 72 + 1 * 109, CALC_Y - 360 + 285 + 2 * 108)}


def d_calc(ctx, t):
    """Calculadora: botón, interruptores, cuentas, el pedido imposible."""
    fondo(ctx)
    ts = T[1]
    tb = b(1, "boton")
    tc = b(1, "cuenta")
    pant = "0"
    tecla = None
    if t >= tb:
        pant = "2+2"
        if tb <= t < tb + 0.25:
            tecla = "2"
    if t >= tc:
        pant = "4"
        if tc <= t < tc + 0.25:
            tecla = "="
    t2, t3, t4, t5 = T[2], T[3], T[4], T[5]
    xray = k(t, t2 + 0.3, 0.6) * (1 - k(t, t4 - 0.3, 0.5))
    if t >= t3:
        pant = "7×8"
    if t >= b(3, "suma"):
        pant = "+"
    if t >= b(3, "resta"):
        pant = "−"
    if t >= b(3, "multiplica"):
        pant = "×"
    if t >= t4:
        pant = "ERROR" if t >= t5 else "..."
    dx = sacudida(t, t5, 1.2, 14) + (sacudida(t, t4 + 1.5, 2.5, 4, 60) if t < t5 else 0)
    s = 1.0 - 0.12 * k(t, t4, 0.6)
    y = CALC_Y + 60 * k(t, t4, 0.6)
    calculadora(ctx, CALC_X + dx, y, s, t, pant, tecla, xray=xray, sw_t=(t - t2) if t > b(2, "prendidos") else 0)
    if ts <= t < t2:
        x_, y_ = CALC_TECLA["2"]
        tap(ctx, x_, y_, t, tb)
        tap(ctx, CALC_X - 470 / 2 + 72 + 2 * 109, CALC_Y - 360 + 285 + 3 * 108, t, tc)
    # interruptor grande: prendido / apagado
    if t2 <= t < t4:
        a = vis(t, b(2, "interruptores"), t3 + 1.2)
        on = t >= b(2, "prendidos") and not (b(2, "apagados") <= t < b(2, "apagados") + 0.9)
        ctx.save()
        ctx.translate(540, 300)
        sc = popk(t, b(2, "interruptores"))
        ctx.scale(sc, sc)
        caja(ctx, -140, -60, 280, 120, 60, hx("#1B2540"), CIAN, 8, a=a)
        circ(ctx, 60 if on else -60, 0, 46, AMARILLO if on else GRIS, INK, 6, a=a)
        txt(ctx, "1" if on else "0", 60 if on else -60, 2, 52, fill=INK, stroke=None, sw=0, a=a)
        ctx.restore()
        txt(ctx, "PRENDIDO" if on else "APAGADO", 540, 420, 56, fill=AMARILLO if on else GRIS_C, sw=7,
            a=a * k(t, b(2, "prendidos"), 0.2))
    # contador de cuentas por segundo
    if t >= b(4, "diez") - 0.15:
        q = k(t, b(4, "diez"), 1.6, "out")
        v = int(10 ** (13 * q)) if q > 0 else 1
        v = min(v, 10 ** 13)
        s_num = f"{v:,}".replace(",", ".")
        a = vis(t, b(4, "diez") - 0.15)
        sc = popk(t, b(4, "diez") - 0.15)
        ctx.save()
        ctx.translate(540, 250)
        ctx.scale(sc, sc)
        txt(ctx, s_num, 0, 0, 84 if v >= 10 ** 12 else 96, fill=AMARILLO, sw=10, a=a)
        txt(ctx, "CUENTAS POR SEGUNDO", 0, 90, 50, fill=BLANCO, sw=7, a=a)
        ctx.restore()
    if t >= t5:
        for i in range(5):
            q = ((t - t5) * 0.8 + i * 0.2) % 1.0
            circ(ctx, CALC_X - 120 + i * 60 + 30 * math.sin(q * 6 + i), CALC_Y - 380 - q * 200, 30 + 40 * q,
                 GRIS_C, None, a=0.55 * (1 - q) * k(t, t5, 0.3))
        sello(ctx, "NO LLEGA", 540, 1000, 96, t, b(5, "llega"))


# ================================================================== 1-4, 7-8) la placa
CX, CY = 600, 860            # centro del chip (mundo)
CH = 110                     # medio lado del chip
BX0, BY0, BX1, BY1 = 190, 470, 1010, 1290
R_MEM = 285
MEM_POS = [(CX + R_MEM * math.cos(a), CY + R_MEM * math.sin(a)) for a in [i * TAU / 8 - TAU / 4 for i in range(8)]]
SSD_POS = [(380 + i * 88, 1238) for i in range(6)]
DESC_X, DESC_Y = CX, CY + CH + 36
VRM_POS = [(415, 760), (400, 860), (415, 960)]
CAP_POS = [(468, 700), (452, 1020)]
ANT_X, ANT_Y = 930, 520
HDMI_X, HDMI_Y = 820, 470
PSU = (30, 560, 135, 600)    # x, y, w, h

# núcleos (CPU, mitad izquierda) y unidades (GPU, mitad derecha) en coordenadas del chip
CORES = [(CX - CH + 30 + (i % 2) * 44, CY - CH + 26 + (i // 2) * 52) for i in range(8)]
GPU_CELLS = [(CX + 8 + (i % 10) * 9.8, CY - CH + 12 + (i // 10) * 9.8) for i in range(220)]


def placa_base(ctx, a=1.0):
    caja(ctx, BX0 + 12, BY0 + 16, BX1 - BX0, BY1 - BY0, 40, INK, None, 0, a=a * 0.5)
    caja(ctx, BX0, BY0, BX1 - BX0, BY1 - BY0, 40, PCB, INK, 8, a=a)
    # pistas decorativas finas
    rnd = random.Random(11)
    col_a(ctx, PCB2, a)
    ctx.set_line_width(4)
    for _ in range(26):
        x = rnd.uniform(BX0 + 40, BX1 - 40)
        y = rnd.uniform(BY0 + 40, BY1 - 40)
        if abs(x - CX) < 330 and abs(y - CY) < 330:
            continue
        ctx.move_to(x, y)
        ctx.line_to(x + rnd.choice([-1, 1]) * 60, y)
        ctx.line_to(x + rnd.choice([-1, 1]) * 60, y + rnd.choice([-1, 1]) * 60)
    ctx.stroke()
    # agujeros de tornillos
    for (x, y) in [(BX0 + 40, BY0 + 40), (BX1 - 40, BY0 + 40), (BX0 + 40, BY1 - 40), (BX1 - 40, BY1 - 40)]:
        circ(ctx, x, y, 14, hx("#C9B27A"), INK, 4, a=a)
        circ(ctx, x, y, 6, INK, None, a=a)


def chip(ctx, t, split=0.0, calor=0.0, brillo_cpu=0.0, brillo_gpu=0.0, s=1.0, a=1.0, detalle=0.0,
         cores_on=None, gpu_wave=None, glitch=False):
    ctx.save()
    ctx.translate(CX, CY)
    ctx.scale(s, s)
    ctx.translate(-CX, -CY)
    caja(ctx, CX - CH - 18, CY - CH - 18, 2 * CH + 36, 2 * CH + 36, 18, hx("#3E7C5E"), INK, 6, a=a)
    base = mezcla(PLATA, CALOR, calor)
    caja(ctx, CX - CH, CY - CH, 2 * CH, 2 * CH, 14, base, INK, 7, a=a)
    if split > 0:
        ca = mezcla(base, CPU, 0.75)
        cg = mezcla(base, GPU, 0.75)
        caja(ctx, CX - CH + 6, CY - CH + 6, CH - 10, 2 * CH - 12, 10, mezcla(ca, BLANCO, brillo_cpu * 0.4), None, 0,
             a=a * split)
        caja(ctx, CX + 4, CY - CH + 6, CH - 10, 2 * CH - 12, 10, mezcla(cg, BLANCO, brillo_gpu * 0.4), None, 0,
             a=a * split)
        linea(ctx, [(CX, CY - CH + 4), (CX, CY + CH - 4)], INK, 5, a * split)
    if detalle > 0:
        for i, (x, y) in enumerate(CORES):
            on = cores_on(i) if cores_on else 0.0
            caja(ctx, x - 16, y - 20, 32, 40, 6, mezcla(hx("#1A4E86"), AMARILLO, on), INK, 2.5, a=a * detalle)
        for i, (x, y) in enumerate(GPU_CELLS):
            on = gpu_wave(i) if gpu_wave else 0.0
            ctx.rectangle(x, y, 7.6, 7.6)
            col_a(ctx, mezcla(hx("#8A4A12"), AMARILLO, on), a * detalle)
            ctx.fill()
    if glitch:
        caja(ctx, CX - 90, CY - 34, 180, 68, 12, BLANCO, ROJO, 5, a=a)
        txt(ctx, "2+2=5", CX, CY, 46, fill=ROJO, stroke=None, sw=0, a=a)
    ctx.restore()


def mem_chip(ctx, x, y, s=1.0, fill=0.0, a=1.0, label=False, glow=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    caja(ctx, -46, -32, 92, 64, 8, mezcla(MEM, CPU, glow * 0.5), INK, 5, a=a)
    if fill > 0:
        caja(ctx, -38, 24 - 48 * fill, 76, 48 * fill, 4, VERDE, None, 0, a=a * 0.85)
    for i in range(5):
        for sgn in (-1, 1):
            ctx.rectangle(-36 + i * 17, sgn * 32 - (4 if sgn > 0 else 0), 8, 4)
            col_a(ctx, PLATA2, a)
            ctx.fill()
    ctx.restore()


def traza_mem(i):
    """Caminos de cobre del chip al chip de memoria i (3 pistas)."""
    mx, my = MEM_POS[i]
    ang = math.atan2(my - CY, mx - CX)
    out = []
    for off in (-14, 0, 14):
        px, py = -math.sin(ang) * off, math.cos(ang) * off
        x0, y0 = CX + math.cos(ang) * (CH + 22) + px, CY + math.sin(ang) * (CH + 22) + py
        x1, y1 = mx - math.cos(ang) * 50 + px, my - math.sin(ang) * 40 + py
        out.append([(x0, y0), (x1, y1)])
    return out


def traza_parcial(pts, q):
    if q <= 0:
        return None
    if q >= 1:
        return pts
    return [pts[0], punto_en(pts, q)]


def ssd_chip(ctx, x, y, s=1.0, a=1.0, glow=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    caja(ctx, -34, -26, 68, 52, 6, mezcla(hx("#3C2F73"), SSD, 0.3 + glow * 0.5), INK, 4, a=a)
    circ(ctx, -22, -14, 4, PLATA2, None, a=a)
    ctx.restore()


def lanes_ssd():
    """12 carriles del grupo de SSD al chip."""
    out = []
    for i in range(12):
        x0 = 360 + i * 40
        out.append([(x0, 1210), (x0, 1150), (lerp(x0, CX, 0.8), 1060), (CX - 55 + i * 10, DESC_Y + 22)])
    return out


def hdd(ctx, x, y, t, s=1.0, a=1.0, brazo=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    caja(ctx, -150, -110, 300, 220, 22, hx("#6E7891"), INK, 7, a=a)
    circ(ctx, -20, 0, 92, PLATA, INK, 6, a=a)
    for r in (70, 50, 30):
        circ(ctx, -20, 0, r, None, PLATA2, 3, a=a)
    ang = t * 9
    linea(ctx, [(-20, 0), (-20 + 85 * math.cos(ang), 85 * math.sin(ang))], PLATA2, 6, a)
    circ(ctx, -20, 0, 14, NEGRO_C, INK, 4, a=a)
    # brazo con cabezal
    ba = -0.4 + 0.75 * brazo
    bx, by = 110, 80
    ex, ey = bx + 150 * math.cos(math.pi + ba + 0.5), by + 150 * math.sin(math.pi + ba + 0.5)
    linea(ctx, [(bx, by), (ex, ey)], AMARILLO, 12, a)
    circ(ctx, bx, by, 16, NEGRO_C, INK, 4, a=a)
    circ(ctx, ex, ey, 9, ROJO, INK, 3, a=a)
    ctx.restore()


def psu(ctx, a=1.0, glow=0.0):
    x, y, w, h = PSU
    caja(ctx, x, y, w, h, 18, mezcla(hx("#3A3F4F"), AMARILLO, glow * 0.25), INK, 7, a=a)
    for i in range(9):
        linea(ctx, [(x + 20, y + 60 + i * 52), (x + w - 20, y + 60 + i * 52)], hx("#23273A"), 8, a)
    txt(ctx, "350 W", x + w / 2, y + 34, 32, fill=AMARILLO, sw=5, a=a)


def vrm(ctx, a=1.0, s=1.0):
    for (x, y) in VRM_POS:
        caja(ctx, x - 20 * s, y - 20 * s, 40 * s, 40 * s, 6, NEGRO_C, INK, 4, a=a)
    for (x, y) in CAP_POS:
        circ(ctx, x, y, 17 * s, hx("#8D96AA"), INK, 4, a=a)
        circ(ctx, x, y, 8 * s, hx("#5B6378"), None, a=a)


def antena(ctx, a=1.0, glow=0.0):
    caja(ctx, ANT_X - 50, ANT_Y - 30, 100, 60, 10, mezcla(hx("#D8DCE6"), CIAN, glow), INK, 5, a=a)
    linea(ctx, [(ANT_X + 30, ANT_Y - 28), (ANT_X + 30, ANT_Y - 90)], INK, 6, a)
    circ(ctx, ANT_X + 30, ANT_Y - 96, 9, ROJO, INK, 3, a=a)


def descompresor(ctx, a=1.0, s=1.0, glow=0.0):
    ctx.save()
    ctx.translate(DESC_X, DESC_Y)
    ctx.scale(s, s)
    caja(ctx, -70, -22, 140, 44, 10, mezcla(hx("#2A7D74"), VERDE, glow * 0.6), INK, 5, a=a)
    txt(ctx, "DESCOMP.", 0, 2, 24, fill=BLANCO, sw=4, a=a)
    ctx.restore()


def ruta_cpu_mem(i):
    mx, my = MEM_POS[i]
    return [(mx, my), (CX - 40, CY)]


def onda(ctx, x, y, w, h, t, ruido, a=1.0, col=AMARILLO, titulo=None):
    """Mini osciloscopio: línea de voltaje con ruido 0..1."""
    monitor(ctx, x, y, w, h, a, titulo)
    pts = []
    for i in range(80):
        u = i / 79
        yy = y + 20 * math.sin(u * 6 + t * 3) * 0.15
        yy += ruido * (math.sin(u * 47 + t * 23) * 28 + math.sin(u * 91 - t * 31) * 18)
        pts.append((x - w / 2 + 20 + u * (w - 40), yy))
    linea(ctx, pts, col, 7, a)


def mundo_mini(ctx, x, y, w, h, t, a=1.0, modo="reglas", prog_=1.0):
    """Recuadro con un mundo de juego simple (piso, personaje, enemigo, caja que cae)."""
    monitor(ctx, x, y, w, h, a)
    ctx.save()
    rrect(ctx, x - w / 2, y - h / 2, w, h, 14)
    ctx.clip()
    piso = y + h / 2 - 50
    caja(ctx, x - w / 2 - 10, piso, w + 20, 60, 0, hx("#2F7A4A"), INK, 5, a=a)
    if modo == "carga":
        # el mundo aparece justo delante del personaje
        off = (t * 160) % 120
        for i in range(-1, 8):
            tx = x - w / 2 + i * 120 - off
            vis_ = clamp((x + w / 2 - 40 - tx) / 120)
            caja(ctx, tx + 10, piso - 70, 90, 70, 10, hx("#8F6BD8"), INK, 4, a=a * (1 - vis_ * 0.0))
            if tx > x + 80:
                caja(ctx, tx + 10, piso - 70, 90, 70, 10, FONDO, None, 0, a=a * 0.85)
                txt(ctx, "?", tx + 55, piso - 35, 40, fill=GRIS, sw=4, a=a)
        px = x - 120
        circ(ctx, px, piso - 105, 30, AMARILLO, INK, 5, a=a)
    else:
        px = x - w / 2 + 110
        salto = 0.0
        if modo == "salto":
            salto = 90 * math.sin(math.pi * clamp(prog_))
        caja(ctx, px - 30, piso - 90 - salto, 60, 90, 14, AMARILLO, INK, 5, a=a)
        circ(ctx, px + 10, piso - 66 - salto, 6, INK, None, a=a)
        if modo == "reglas":
            ex = x + 60 - 30 * math.sin(t * 2)
            caja(ctx, ex - 32, piso - 64, 64, 64, 18, ROJO, INK, 5, a=a)
            cy_ = y - h / 2 + 30 + ((t * 120) % (h - 120))
            caja(ctx, x + w / 2 - 120, cy_, 60, 60, 6, hx("#C58A4A"), INK, 5, a=a)
    ctx.restore()


def malla(ctx, x, y, w, h, t, q_tri, q_pix, a=1.0):
    """Montaña hecha de triángulos que después se pinta de puntos."""
    monitor(ctx, x, y, w, h, a)
    ctx.save()
    rrect(ctx, x - w / 2, y - h / 2, w, h, 14)
    ctx.clip()
    base = y + h / 2 - 20
    cols, filas = 8, 4
    pts = {}
    for i in range(cols + 1):
        for j in range(filas + 1):
            u = i / cols
            altura = math.sin(u * math.pi) * (h - 70) * (1 - j / filas)
            px = x - w / 2 + 20 + u * (w - 40)
            py = base - altura * (1 - 0.0) + j * 0
            py = base - (math.sin(u * math.pi) ** 1.2) * (h - 80) * (j / filas)
            pts[(i, j)] = (px, py)
    tris = []
    for i in range(cols):
        for j in range(filas):
            a_, b_, c_, d_ = pts[(i, j)], pts[(i + 1, j)], pts[(i, j + 1)], pts[(i + 1, j + 1)]
            tris += [(a_, b_, d_), (a_, d_, c_)]
    n_vis = int(len(tris) * clamp(q_tri))
    for idx, tri in enumerate(tris[:n_vis]):
        ctx.new_path()
        ctx.move_to(*tri[0])
        ctx.line_to(*tri[1])
        ctx.line_to(*tri[2])
        ctx.close_path()
        if q_pix > 0:
            shade = 0.5 + 0.5 * math.sin(idx * 1.7)
            col_a(ctx, mezcla(hx("#3E9E5B"), hx("#C8E6A0"), shade * 0.5), a * q_pix)
            ctx.fill_preserve()
        col_a(ctx, CIAN, a * (1 - q_pix * 0.7))
        ctx.set_line_width(3)
        ctx.stroke()
    if q_pix > 0:
        # cuadrícula de puntos (píxeles) que se pintan
        n = int(30 * q_pix)
        for i in range(n):
            gx = x - w / 2 + i * (w / 30)
            linea(ctx, [(gx, y - h / 2), (gx, y + h / 2)], INK, 1.5, a * 0.35)
    ctx.restore()


def tele(ctx, x, y, w, h, t, a=1.0, contenido=None, prog_=0.0):
    caja(ctx, x - w / 2 - 16, y - h / 2 - 16, w + 32, h + 32, 20, NEGRO_C, INK, 7, a=a)
    caja(ctx, x - 20, y + h / 2 + 16, 40, 40, 4, NEGRO_C, INK, 5, a=a)
    caja(ctx, x - 90, y + h / 2 + 50, 180, 16, 8, NEGRO_C, INK, 5, a=a)
    caja(ctx, x - w / 2, y - h / 2, w, h, 8, hx("#0B1226"), None, 0, a=a)
    if contenido == "pixeles":
        n = 24
        for i in range(n):
            for j in range(int(n * h / w)):
                hue = 0.5 + 0.5 * math.sin(i * 0.5 + j * 0.3 + t * 3)
                ctx.rectangle(x - w / 2 + i * w / n + 1, y - h / 2 + j * w / n + 1, w / n - 2, w / n - 2)
                col_a(ctx, mezcla(CPU, GPU, hue), a * clamp(prog_ * n * 2 - i - j * 0.5))
                ctx.fill()
    elif contenido == "juego":
        mundo_mini(ctx, x, y, w - 4, h - 4, t, a, "salto", prog_)


def mando(ctx, x, y, s, t, boton=0.0, a=1.0):
    """Control genérico (sin diseño de marca)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.new_path()
    ctx.move_to(-150, -40)
    ctx.curve_to(-150, -90, 150, -90, 150, -40)
    ctx.curve_to(190, 60, 170, 120, 120, 110)
    ctx.curve_to(80, 100, 60, 40, 0, 40)
    ctx.curve_to(-60, 40, -80, 100, -120, 110)
    ctx.curve_to(-170, 120, -190, 60, -150, -40)
    ctx.close_path()
    col_a(ctx, hx("#E9EDF4"), a)
    ctx.fill_preserve()
    col_a(ctx, INK, a)
    ctx.set_line_width(8)
    ctx.stroke()
    for dx, dy in [(-95, -20), (-95, 20), (-115, 0), (-75, 0)]:
        circ(ctx, dx, dy, 13, NEGRO_C, INK, 3, a=a)
    for i, (dx, dy) in enumerate([(95, -26), (95, 26), (69, 0), (121, 0)]):
        on = boton if i == 1 else 0.0
        circ(ctx, dx, dy + 3 * on, 15, mezcla(NEGRO_C, CIAN, on), INK, 3, a=a)
    ctx.restore()


def lectora(ctx, x, y, s, t, a=1.0, capas=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    caja(ctx, -170, -100, 340, 200, 20, hx("#E1E5EE"), INK, 7, a=a)
    caja(ctx, -150, -82, 300, 164, 14, hx("#BCC4D4"), INK, 4, a=a * capas)
    caja(ctx, -130, -64, 260, 128, 10, hx("#3A4258"), INK, 4, a=a)
    circ(ctx, 0, 0, 58, hx("#D9E6F7"), INK, 4, a=a)
    ang = t * 10
    linea(ctx, [(0, 0), (58 * math.cos(ang), 58 * math.sin(ang))], CIAN, 4, a)
    circ(ctx, 0, 0, 12, INK, None, a=a)
    ctx.restore()


def paneles(ctx, q, a=1.0):
    """Dos paneles blancos que se deslizan desde los costados (en pantalla)."""
    if q <= 0:
        return
    w = 470
    xl = lerp(-w - 40, 540 - w + 40, q)
    xr = lerp(W + 40, 540 - 40, q)
    for x, lado in ((xl, -1), (xr, 1)):
        ctx.new_path()
        y0, y1 = 360, 1430
        ctx.move_to(x, y0 + 60)
        ctx.curve_to(x, y0, x + w * 0.5, y0 - 40 if lado < 0 else y0 + 40, x + w, y0 + 20)
        ctx.line_to(x + w, y1 - 20)
        ctx.curve_to(x + w * 0.5, y1 + 40 if lado < 0 else y1 - 40, x, y1, x, y1 - 60)
        ctx.close_path()
        col_a(ctx, hx("#F4F6FA"), a)
        ctx.fill_preserve()
        col_a(ctx, INK, a)
        ctx.set_line_width(9)
        ctx.stroke()


def consola_cerrando(ctx, x, y, s, q):
    """Los dos paneles llegan desde los costados y se cierran sobre el centro oscuro."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    caja(ctx, -110, -520, 220, 1040, 50, NEGRO_C, INK, 8)
    for lado in (-1, 1):
        ctx.save()
        ctx.translate(lado * 700 * (1 - ease(q, "out")), 0)
        ctx.new_path()
        ctx.move_to(lado * 60, -560)
        ctx.curve_to(lado * 300, -500, lado * 330, -300, lado * 300, 0)
        ctx.curve_to(lado * 330, 300, lado * 300, 500, lado * 60, 560)
        ctx.curve_to(lado * 120, 300, lado * 120, -300, lado * 60, -560)
        ctx.close_path()
        col_a(ctx, hx("#F4F6FA"))
        ctx.fill_preserve()
        col_a(ctx, INK)
        ctx.set_line_width(9)
        ctx.stroke()
        ctx.restore()
    ctx.restore()


def consola(ctx, x, y, s, a=1.0, luz=0.0):
    """Consola cerrada: dos paneles blancos y el centro oscuro (genérica, sin logos)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    caja(ctx, -110, -520, 220, 1040, 50, NEGRO_C, INK, 8, a=a)
    linea(ctx, [(0, -480), (0, 480)], mezcla(hx("#3B4CCF"), CIAN, luz), 10, a * (0.4 + 0.6 * luz))
    for lado in (-1, 1):
        ctx.new_path()
        ctx.move_to(lado * 60, -560)
        ctx.curve_to(lado * 300, -500, lado * 330, -300, lado * 300, 0)
        ctx.curve_to(lado * 330, 300, lado * 300, 500, lado * 60, 560)
        ctx.curve_to(lado * 120, 300, lado * 120, -300, lado * 60, -560)
        ctx.close_path()
        col_a(ctx, hx("#F4F6FA"), a)
        ctx.fill_preserve()
        col_a(ctx, INK, a)
        ctx.set_line_width(9)
        ctx.stroke()
    ctx.restore()


# ---------- cámara de la placa por tiempos
def cam_placa(t):
    pts = [
        (T[6] - 0.1, (1.25, CX, CY)),
        (T[6] + 1.4, (1.12, 600, 880)),
        (T[7] + 0.8, (1.12, 600, 880)),
        (T[8] - 0.2, (2.2, CX - 30, CY - 20)),
        (T[10] - 0.4, (2.2, CX - 30, CY - 20)),
        (T[10] + 0.2, (2.2, CX + 40, CY - 20)),
        (T[14] - 0.3, (2.2, CX + 40, CY - 20)),
        (T[14] + 0.2, (2.0, CX, CY)),
        (T[15] + 0.6, (1.1, CX, CY)),
        (T[17], (1.12, 600, 880)),
        (T[20] - 0.2, (1.12, 600, 880)),
        (T[22], (0.82, 600, 960)),
        (T[26] - 0.1, (0.82, 600, 960)),
        (T[26] + 0.6, (1.5, CX, 1000)),
        (T[30] - 0.3, (1.5, CX, 1000)),
        (T[30] + 0.4, (1.12, 600, 880)),
        (T[32], (0.8, 520, 900)),
        (T[36], (0.8, 520, 900)),
        (T[36] + 0.6, (1.7, 470, 860)),
        (T[38] - 0.1, (1.7, 470, 860)),
    ]
    if t >= T[56] - 1:
        pts = [(T[56] - 1, (0.78, 600, 880)), (T[62] - 0.3, (0.78, 600, 880)), (T[63], (0.78, 600, 880))]
    return tramo(t, pts)


def d_placa(ctx, t):
    fondo(ctx)
    z, cx, cy = cam_placa(t)
    ctx.save()
    camara(ctx, z, cx, cy)
    sec2 = t >= T[56] - 1      # segunda pasada: entrada/salida y recorrido (todo armado)

    # -------- estado de cada pieza
    a_placa = 1.0 if sec2 else k(t, T[6] + 0.2, 0.6)
    split = 1.0 if sec2 else k(t, b(7, "dos", n=1), 0.5)
    detalle = 1.0 if sec2 else (k(t, T[8] - 0.3, 0.4) * (1 - k(t, T[15] + 0.3, 0.4)) + vis(t, T[27] - 0.3, T[29] + 0.3))
    q_mem = 1.0 if sec2 else k(t, b(17, "memoria"), 0.8)
    q_traza = 1.0 if sec2 else k(t, b(17, "caminos"), 0.9)
    a_hdd = 0.0 if sec2 else vis(t, T[22] - 0.1, b(24, "sacas") + 0.3)
    q_ssd = 1.0 if sec2 else k(t, b(24, "sueldas"), 0.7)
    q_lanes = 1.0 if sec2 else k(t, b(25, "doce"), 0.6)
    q_desc = 1.0 if sec2 else k(t, b(29, "pieza"), 0.4)
    q_psu = 1.0 if sec2 else k(t, b(34, "fuente"), 0.5)
    q_vrm = 1.0 if sec2 else k(t, b(36, "reguladores"), 0.5)
    q_ant = 1.0 if sec2 else 0.0

    if a_placa > 0:
        placa_base(ctx, a_placa)
    # memoria + pistas
    for i in range(8):
        qi = clamp(q_mem * 8 - i)
        if qi <= 0:
            continue
        if q_traza > 0:
            for pts in traza_mem(i):
                pp = traza_parcial(pts, clamp(q_traza * 1.6 - i * 0.08))
                if pp:
                    linea(ctx, pp, COBRE, 6)
    # flujo de datos memoria <-> chip
    if q_traza >= 1:
        vel = 0.6
        if not sec2:
            vel = lerp(0.6, 2.4, k(t, T[19], 0.8))
        a_fl = 1.0 if sec2 else vis(t, b(18, "mesa"), T[20] + 1.0)
        if sec2:
            a_fl = vis(t, b(66, "mesa"), T[67] + 0.6)
        for i in range(8):
            mid = traza_mem(i)[1]
            flujo(ctx, mid, t, vel, 2, CPU if i % 2 else GPU, 9, a_fl, fase=i * 0.13)
    for i in range(8):
        qi = clamp(q_mem * 8 - i)
        if qi > 0:
            fill_ = 0.0
            if not sec2:
                fill_ = k(t, b(30, "llena"), 1.6) * (1 - k(t, T[32], 0.5))
            mem_chip(ctx, *MEM_POS[i], s=popk(t, b(17, "memoria") + i * 0.1) if not sec2 else 1.0, fill=fill_)
    # SSD y carriles
    if q_lanes > 0:
        for i, pts in enumerate(lanes_ssd()):
            pp = traza_parcial(pts, clamp(q_lanes * 1.3 - i * 0.03))
            if pp:
                linea(ctx, pp, SSD, 4, 0.9)
        a_fl = 1.0 if sec2 else vis(t, b(25, "carriles"), T[32] - 0.5)
        if sec2:
            a_fl = vis(t, b(66, "falta"), T[67] + 0.4) + vis(t, b(61, "copia"), T[62])
        compr = (not sec2) and T[26] - 0.3 <= t
        for i, pts in enumerate(lanes_ssd()):
            flujo(ctx, pts, t, 1.1, 2, SSD if not compr else hx("#E05BFF"), 8 if not compr else 7, a_fl,
                  fase=i * 0.17, cuadrado=compr)
    for i, (x, y) in enumerate(SSD_POS):
        qi = clamp(q_ssd * 6 - i)
        if qi > 0:
            ssd_chip(ctx, x, y, popk(t, b(24, "sueldas") + i * 0.1) if not sec2 else 1.0)
            if not sec2 and b(24, "sueldas") + i * 0.1 <= t < b(24, "sueldas") + i * 0.1 + 0.35:
                q = (t - b(24, "sueldas") - i * 0.1) / 0.35
                for j in range(6):
                    ang = j * TAU / 6
                    linea(ctx, [(x + math.cos(ang) * 30 * q, y + math.sin(ang) * 30 * q),
                                (x + math.cos(ang) * 55 * q, y + math.sin(ang) * 55 * q)], AMARILLO, 5, 1 - q)
    # disco rígido (PS4)
    if a_hdd > 0:
        dx = 700 * k(t, b(24, "sacas"), 0.6)
        brazo = 0.5 + 0.5 * math.sin(t * 1.3)
        hdd(ctx, 600 + dx, 1440, t, 1.25, a_hdd, brazo)
        cable = [(600 + dx, 1305), (600, 1180), (CX, CY + CH + 20)]
        linea(ctx, cable, GRIS, 5, a_hdd)
        flujo(ctx, cable, t, 0.18, 1, CIAN, 9, a_hdd * vis(t, T[22] + 1.0))
    # descompresor
    if q_desc > 0:
        descompresor(ctx, s=popk(t, b(29, "pieza")) if not sec2 else 1.0,
                     glow=0.5 + 0.5 * math.sin(t * 9) if (not sec2 and t < T[32]) else 0.2)
    # fuente de energía y enchufe
    a_enchufe = 0.0 if sec2 else vis(t, b(33, "enchufe") - 0.1, T[38] - 0.4)
    if a_enchufe > 0:
        ex, ey = 90, 420
        caja(ctx, ex - 50, ey - 60, 100, 120, 16, hx("#E9EDF4"), INK, 6, a=a_enchufe)
        for dx_ in (-18, 18):
            caja(ctx, ex + dx_ - 6, ey - 22, 12, 30, 4, INK, None, 0, a=a_enchufe)
        if t < b(34, "fuente") + 0.2:
            # rayo directo al chip: demasiada fuerza
            q = k(t, b(33, "fuerza"), 0.25)
            if q > 0:
                pts = [(ex + 40, ey + 40)]
                for j in range(1, 9):
                    u = j / 8
                    pts.append((lerp(ex + 40, CX - CH, u) + (22 if j % 2 else -22),
                                lerp(ey + 40, CY - CH, u) + (math.sin(t * 40 + j) * 18)))
                linea(ctx, pts[:max(2, int(9 * q))], AMARILLO, 12, a_enchufe)
    if q_psu > 0:
        psu(ctx, a=q_psu, glow=0.5 + 0.5 * math.sin(t * 4) if sec2 and t >= b(70, "fuente") else 0.0)
        if not sec2:
            linea(ctx, [(90, 480), (90, PSU[1])], NEGRO_C, 9, q_psu)
        x, y, w, h = PSU
        cable = [(x + w, y + h * 0.5), (BX0 + 30, y + h * 0.5), (CX - CH - 140, CY - 40)]
        linea(ctx, traza_parcial(cable, q_psu) or cable[:1] * 2, AMARILLO, 7, 0.9)
        a_cor = 1.0 if (sec2 and t >= b(70, "fuente")) else (vis(t, b(34, "corriente"), T[38]) if not sec2 else 0.0)
        flujo(ctx, cable, t, 0.9, 3, AMARILLO, 9, a_cor)
    if q_vrm > 0:
        vrm(ctx, q_vrm, popk(t, b(36, "reguladores")) if not sec2 else 1.0)
    if q_ant > 0:
        antena(ctx, q_ant, glow=vis(t, b(58, "antena"), T[59]) + vis(t, b(64, "antena"), T[65]))

    # chip
    calc_morph = (not sec2) and t < T[6] + 0.6
    if calc_morph:
        q = k(t, T[6] - 0.1, 0.6)
        if q < 1:
            calculadora(ctx, CX, CY, lerp(1.15, 0.33, q), t, "ERROR", a=1 - q)
    if t >= T[6] + 0.1 or sec2:
        cores_on = None
        gpu_wave = None
        brillo_cpu = brillo_gpu = 0.0
        if not sec2:
            if T[8] <= t < T[15]:
                tb_ = b(8, "ocho")
                cores_on = lambda i: k(t, tb_ + i * 0.08, 0.15) * (0.6 + 0.4 * math.sin(t * 6 + i))  # noqa: E731
            if T[11] <= t < T[15]:
                tw = b(11, "mismo")
                gpu_wave = lambda i: clamp(0.5 + 0.5 * math.sin(t * 9 - (i % 10) * 0.6 - (i // 10) * 0.35)) * k(t, tw - 0.6, 0.4)  # noqa: E731,E501
            if T[27] <= t < T[29]:
                cores_on = lambda i: 1.0  # noqa: E731
        else:
            if b(65, "piensa") <= t < T[67]:
                brillo_cpu = 1.0
                cores_on = lambda i: 0.8  # noqa: E731
            if T[67] <= t < T[68]:
                brillo_gpu = 1.0
                gpu_wave = lambda i: clamp(0.5 + 0.5 * math.sin(t * 12 - (i % 10) * 0.6))  # noqa: E731
        sc = popk(t, T[6] + 0.1) if not sec2 else 1.0
        calor = 0.0 if sec2 else k(t, T[38] - 0.6, 0.5)
        glitch = (not sec2) and b(37, "equivoca") <= t < T[38] - 0.2
        chip(ctx, t, split=split, s=sc, detalle=detalle, cores_on=cores_on, gpu_wave=gpu_wave,
             brillo_cpu=brillo_cpu, brillo_gpu=brillo_gpu, calor=calor, glitch=glitch)
        # novena pieza que falta
    # lista del que piensa al que dibuja
    if (not sec2 and T[14] <= t < T[15] + 0.2) or (sec2 and T[67] - 0.2 <= t < T[67] + 1.4):
        t0 = T[14] if not sec2 else T[67] - 0.2
        q = k(t, t0 + 0.4, 1.2)
        x = lerp(CX - 60, CX + 60, q)
        y = CY - 20 - 40 * math.sin(math.pi * q)
        caja(ctx, x - 26, y - 34, 52, 68, 6, BLANCO, INK, 4, a=vis(t, t0, t0 + 2.6 if not sec2 else t0 + 1.2))
        for j in range(4):
            linea(ctx, [(x - 14, y - 18 + j * 12), (x + 14, y - 18 + j * 12)], GRIS, 3,
                  vis(t, t0, t0 + 2.6 if not sec2 else t0 + 1.2))
    # señal de radio: antena -> CPU
    if sec2:
        for (t0, t1) in ((b(58, "pasa"), T[59]), (b(64, "antena") + 0.3, T[65] + 0.4)):
            a_ = vis(t, t0, t1)
            if a_ > 0:
                ruta = [(ANT_X - 50, ANT_Y), (CX + CH + 60, ANT_Y), (CX - 40, CY - 40)]
                linea(ctx, ruta, CIAN, 9, a_ * 0.7, dash=[18, 12])
                flujo(ctx, ruta, t, 1.0, 2, CIAN, 16, a_)
        # salida de video: GPU -> conector -> cable (sube a la tele)
        for (t0, t1) in ((b(59, "imagen"), T[60]), (T[68], T[69] + 0.5)):
            a_ = vis(t, t0, t1)
            if a_ > 0:
                ruta = [(CX + 40, CY - 20), (HDMI_X, CY - 20), (HDMI_X, HDMI_Y), (HDMI_X, 200)]
                linea(ctx, ruta[:3], GPU, 10, a_ * 0.7)
                linea(ctx, ruta[2:], NEGRO_C, 18, a_)
                flujo(ctx, ruta, t, 1.2, 3, GPU, 16, a_)
        caja(ctx, HDMI_X - 34, HDMI_Y - 16, 68, 32, 6, PLATA2, INK, 4)
    ctx.restore()

    # -------- capas en pantalla (carteles y recuadros)
    if not sec2:
        _carteles_placa(ctx, t)
    else:
        _carteles_es(ctx, t)


def _carteles_placa(ctx, t):
    # interruptores del chip
    if T[6] <= t < T[7]:
        a = vis(t, b(6, "diez"), T[7] - 0.2)
        cartel(ctx, "10.600.000.000", 540, 210, 92, t, b(6, "diez"), T[7] - 0.3, fill=AMARILLO,
               s2="INTERRUPTORES", fill2=BLANCO)
        if a > 0:
            # lupa
            x, y, r = 830, 520, 150
            circ(ctx, x, y, r + 10, INK, None, a=a)
            ctx.save()
            ctx.new_path()
            ctx.arc(x, y, r, 0, TAU)
            ctx.clip()
            col_a(ctx, hx("#1B2540"), a)
            ctx.paint()
            for i in range(-6, 7):
                for j in range(-6, 7):
                    on = math.sin(t * 8 + i * 1.3 + j * 2.1) > 0
                    caja(ctx, x + i * 26 - 9, y + j * 26 - 9, 18, 18, 4, AMARILLO if on else GRIS, None, 0, a=a)
            ctx.restore()
            circ(ctx, x, y, r, None, PLATA, 10, a=a)
    if T[7] <= t < T[8] + 0.5:
        cartel(ctx, "UN CEREBRO", 540, 230, 84, t, b(7, "solo"), b(7, "dos", n=1) - 0.2,
               s2="NO ALCANZA", fill2=ROJO)
        cartel(ctx, "DOS CEREBROS", 540, 230, 90, t, b(7, "dos", n=1), T[8] + 0.2, s2="EN UN CHIP", fill2=AMARILLO)
    # piensa
    if T[8] <= t < T[10]:
        cartel(ctx, "PIENSA", 540, 190, 110, t, b(8, "piensa"), T[10] - 0.2, fill=CPU)
        cartel(ctx, "8 NÚCLEOS", 540, 285, 64, t, b(8, "ocho"), T[9] - 0.1)
        a = vis(t, T[9], T[10] - 0.2)
        if a > 0:
            mundo_mini(ctx, 540, 500, 620, 280, t, a, "reglas")
            for (pal, lab, x, y) in (("enemigo", "ENEMIGO", 640, 400), ("cae", "CAE", 860, 400),
                                     ("chocan", "¡CHOCAN!", 540, 670)):
                cartel(ctx, lab, x, y, 46, t, b(9, pal), T[10] - 0.2, fill=AMARILLO)
    # dibuja
    if T[10] <= t < T[14]:
        cartel(ctx, "DIBUJA", 540, 190, 110, t, b(10, "dibuja"), T[14] - 0.2, fill=GPU)
        cartel(ctx, "+2.000 CALCULADORAS", 540, 285, 58, t, b(11, "dos"), T[12] - 0.2)
        a = vis(t, T[12], T[13] - 0.1)
        if a > 0:
            malla(ctx, 540, 500, 620, 280, t, k(t, b(12, "triangulos") - 0.3, 1.4), k(t, b(12, "pinta"), 0.9), a)
        a = vis(t, T[13], T[14] - 0.1)
        if a > 0:
            tele(ctx, 540, 500, 520, 290, t, a, "pixeles", k(t, T[13], 2.0))
            cartel(ctx, "8.294.400 PUNTOS", 540, 285, 58, t, b(13, "ocho"), T[14] - 0.2, fill=AMARILLO)
            cartel(ctx, "DECENAS DE VECES POR SEGUNDO", 540, 720, 46, t, b(13, "decenas"), T[14] - 0.2)
    if T[14] <= t < T[15]:
        cartel(ctx, "LA LISTA", 540, 230, 96, t, b(14, "lista"), T[15] - 0.1, fill=AMARILLO)
    # memoria
    if T[15] <= t < T[17]:
        cartel(ctx, "NO PUEDEN", 540, 230, 96, t, b(15, "no"), b(16, "mano") - 0.15, s2="ESPERAR", fill2=ROJO)
        cartel(ctx, "A MANO", 540, 240, 96, t, b(16, "mano"), T[17] - 0.1, fill=AMARILLO)
    if T[17] <= t < T[20]:
        cartel(ctx, "MEMORIA", 540, 200, 100, t, b(17, "memoria"), b(18, "mesa") - 0.2, fill=CPU,
               s2="8 CHIPS EN CÍRCULO", fill2=BLANCO)
        cartel(ctx, "MESA DE TRABAJO", 540, 200, 84, t, b(18, "mesa"), T[19] - 0.1, s2="COMPARTIDA",
               fill2=AMARILLO)
        cartel(ctx, "448 GB", 540, 210, 120, t, b(19, "cuatrocientos"), T[20] - 0.1, fill=AMARILLO,
               s2="POR SEGUNDO", fill2=BLANCO)
    # almacenamiento
    if T[20] <= t < T[22]:
        cartel(ctx, "MESA: 16 GB", 540, 200, 90, t, b(20, "mesa"), T[22] - 0.1, fill=CPU)
        q = k(t, b(20, "juego"), 0.4)
        if q > 0:
            a = vis(t, b(20, "juego"), T[22] - 0.2)
            a = a * (1 - k(t, T[21], 0.3))
            y = lerp(-200, 470, ease(q, "out")) + sacudida(t, b(20, "juego") + 0.5, 0.6, 18)
            caja(ctx, 300, y - 120, 480, 240, 28, hx("#8F6BD8"), INK, 9, a=a)
            txt(ctx, "JUEGO", 540, y - 20, 96, fill=BLANCO, sw=10, a=a)
            txt(ctx, "MUCHÍSIMO MÁS", 540, y + 70, 46, fill=AMARILLO, sw=6, a=a)
            sello(ctx, "NO ENTRA", 540, 700, 80, t, b(20, "mas") + 0.1, T[21])
        cartel(ctx, "¿DÓNDE ESPERA?", 540, 330, 80, t, T[21] + 0.3, T[22] - 0.1, fill=AMARILLO)
    if T[22] <= t < T[24]:
        cartel(ctx, "PS4: DISCO", 540, 200, 96, t, T[22], T[24] - 0.1, s2="QUE GIRA", fill2=GRIS_C)
        a = vis(t, T[23], T[24] - 0.1)
        if a > 0:
            caja(ctx, 240, 330, 600, 60, 30, NEGRO_C, INK, 7, a=a)
            caja(ctx, 250, 340, 580 * (0.08 + 0.07 * k(t, T[23], 3.0)), 40, 20, VERDE, None, 0, a=a)
            txt(ctx, "CARGANDO...", 540, 440, 54, a=a)
            sello(ctx, "LENTO", 540, 560, 96, t, b(23, "lento"), T[24] - 0.2)
    if T[24] <= t < T[26]:
        cartel(ctx, "MEMORIA SOLDADA", 540, 200, 66, t, b(24, "sueldas"), T[26] - 0.1, fill=SSD,
               s2="SIN PARTES QUE SE MUEVAN", fill2=BLANCO, gap=1.0)
        cartel(ctx, "12 CARRILES", 540, 360, 80, t, b(25, "doce"), T[26] - 0.1, fill=AMARILLO)
    if T[26] <= t < T[30]:
        cartel(ctx, "COMPRIMIDOS", 540, 200, 96, t, b(26, "comprimidos"), T[27] - 0.1, fill=hx("#E05BFF"))
        cartel(ctx, "NECESITA 9 NÚCLEOS", 540, 200, 76, t, b(27, "nueve"), b(28, "ocho") - 0.1, fill=AMARILLO)
        cartel(ctx, "TIENE 8", 540, 200, 110, t, b(28, "ocho"), T[29] - 0.1, fill=ROJO)
        a9 = vis(t, b(27, "nueve"), T[29] - 0.1)
        if a9 > 0:
            for i in range(9):
                x = 540 + (i - 4) * 84
                if i < 8:
                    on = 1.0 if t >= b(28, "ocho") else k(t, b(27, "nueve") + i * 0.07, 0.15)
                    caja(ctx, x - 30, 300, 60, 76, 10, mezcla(hx("#1A4E86"), AMARILLO, on), INK, 5, a=a9)
                else:
                    caja(ctx, x - 30, 300, 60, 76, 10, FONDO, ROJO, 5, a=a9)
                    txt(ctx, "?", x, 338, 50, fill=ROJO, sw=4, a=a9)
                    if t >= b(28, "ocho"):
                        cruz(ctx, x, 338, 28, a9 * k(t, b(28, "ocho"), 0.2))
        cartel(ctx, "DESCOMPRESOR", 540, 200, 96, t, b(29, "pieza"), T[30] - 0.1, fill=VERDE,
               s2="SOLO HACE ESO", fill2=BLANCO)
    if T[30] <= t < T[32]:
        cartel(ctx, "MESA LLENA", 540, 200, 90, t, b(30, "llena"), T[31] - 0.1, s2="EN 2 SEGUNDOS",
               fill2=AMARILLO)
        a = vis(t, T[31], T[32] - 0.1)
        if a > 0:
            mundo_mini(ctx, 540, 400, 640, 300, t, a, "carga")
            cartel(ctx, "JUSTO ANTES DE VERLO", 540, 620, 54, t, b(31, "justo"), T[32] - 0.2, fill=AMARILLO)
    # energía
    if T[32] <= t < T[38]:
        cartel(ctx, "ENERGÍA", 540, 190, 110, t, T[32], b(33, "enchufe") - 0.1, fill=AMARILLO)
        sello(ctx, "DEMASIADA FUERZA", 600, 320, 66, t, b(33, "fuerza") + 0.2, b(34, "fuente") - 0.1)
        cartel(ctx, "FUENTE", 540, 190, 110, t, b(34, "fuente"), b(35, "chip") - 0.1, fill=AMARILLO,
               s2="350 W", fill2=BLANCO)
        cartel(ctx, "≈ 1 VOLTIO", 540, 200, 110, t, b(35, "voltio") - 0.2, T[36] - 0.1, fill=AMARILLO)
        cartel(ctx, "REGULADORES", 540, 180, 80, t, b(36, "reguladores"), T[37] - 0.1, fill=BLANCO,
               s2="Y CAPACITORES", fill2=AMARILLO)
        a = vis(t, b(36, "estable") - 0.6, T[38] - 0.2)
        if a > 0:
            ruido = 1 - k(t, b(36, "estable"), 0.5)
            if t >= b(37, "tiembla"):
                ruido = k(t, b(37, "tiembla"), 0.2) * (1 - k(t, b(37, "equivoca") + 0.6, 0.3))
            onda(ctx, 540, 400, 600, 200, t, ruido, a, AMARILLO if ruido < 0.5 else ROJO, "VOLTAJE")


def _carteles_es(ctx, t):
    # control y tele (en pantalla)
    a_mando = vis(t, T[56] + 0.3, T[59] - 0.2) + vis(t, T[63], T[65])
    if a_mando > 0:
        boton = 1.0 if (b(57, "aprietas") <= t < b(57, "aprietas") + 0.4 or b(63, "saltar") <= t < b(63, "saltar") + 0.5) else 0.0  # noqa: E501
        mando(ctx, 250, 1380, 0.95, t, boton, min(1, a_mando))
        for (t0, t1) in ((b(57, "senal"), T[58] + 0.4), (T[64], T[64] + 1.6)):
            a_ = vis(t, t0, t1)
            if a_ > 0:
                for j in range(3):
                    q = ((t - t0) * 1.2 + j / 3) % 1.0
                    ctx.new_path()
                    ctx.arc(330, 1300, 40 + 260 * q, -1.4, -0.4)
                    col_a(ctx, CIAN, a_ * (1 - q))
                    ctx.set_line_width(9)
                    ctx.stroke()
    cartel(ctx, "QUE TE ESCUCHE", 540, 200, 90, t, T[56], T[57] - 0.1, fill=CIAN)
    cartel(ctx, "SEÑAL DE RADIO", 540, 200, 90, t, b(57, "senal"), T[58] - 0.1, fill=CIAN)
    cartel(ctx, "ANTENA", 540, 200, 110, t, b(58, "antena"), T[59] - 0.1, fill=CIAN)
    a_tele = vis(t, b(59, "imagen") + 0.2, T[60] - 0.2) + vis(t, T[68] + 0.2, T[70])
    if a_tele > 0:
        prog_ = k(t, T[68] + 0.4, 1.2) if t >= T[68] else k(t, b(59, "tele"), 1.0)
        tele(ctx, 540, 290, 500, 260, t, min(1, a_tele), "juego", prog_)
    cartel(ctx, "QUE SE VEA", 540, 640, 80, t, T[59], b(59, "imagen"), fill=GPU)
    # lectora
    a_lec = vis(t, T[60], T[62] - 0.1)
    if a_lec > 0:
        lectora(ctx, 780, 1390, 0.85, t, a_lec, capas=k(t, b(60, "capas"), 0.4))
        cartel(ctx, "2 CAPAS", 780, 1250, 56, t, b(60, "capas"), T[61], fill=AMARILLO)
        if t >= T[61]:
            ruta = [(700, 1330), (560, 1270), (560, 1200)]
            flujo(ctx, ruta, t, 1.1, 3, SSD, 10, vis(t, T[61], T[62] - 0.2))
    cartel(ctx, "LECTORA", 540, 200, 110, t, T[60], T[62] - 0.1, fill=BLANCO)
    q = k(t, b(62, "paneles") - 0.3, 0.9)
    a_p = 1.0 - k(t, T[63] - 0.35, 0.35)
    if q > 0 and a_p > 0:
        ctx.save()
        ctx.push_group()
        col_a(ctx, FONDO, q * 0.85)
        ctx.paint()
        consola_cerrando(ctx, 540, 960, 1.15, q)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a_p)
        ctx.restore()
    cartel(ctx, "SIN HERRAMIENTAS", 540, 200, 80, t, b(62, "herramientas"), T[63] - 0.2, fill=AMARILLO)
    # recorrido
    cartel(ctx, "APRETAS SALTAR", 540, 190, 86, t, T[63] + 0.1, T[64] - 0.1, fill=AMARILLO)
    cartel(ctx, "RADIO → ANTENA", 540, 190, 76, t, T[64], T[65] - 0.1, fill=CIAN)
    cartel(ctx, "PIENSA: ¡SALTA!", 540, 190, 86, t, T[65], T[66] - 0.1, fill=CPU)
    cartel(ctx, "BUSCA EN LA MESA", 540, 190, 80, t, T[66], T[67] - 0.1, fill=BLANCO)
    cartel(ctx, "DIBUJA", 540, 190, 110, t, T[67], T[68] - 0.1, fill=GPU)
    cartel(ctx, "UNA FRACCIÓN DE SEGUNDO", 540, 590, 62, t, T[69], T[70] - 0.1, fill=AMARILLO)
    # mientras tanto: fuente, calor y ventilador trabajando
    a_m = vis(t, T[70], T[71] - 0.1)
    if a_m > 0:
        for i in range(4):
            q = (t * 0.9 + i / 4) % 1.0
            flecha(ctx, 500 + i * 28, 930 - q * 160, 500 + i * 28, 880 - q * 160, CALOR, 12, a_m * (1 - q))
        ctx.save()
        ctx.translate(900, 560)
        circ(ctx, 0, 0, 86, NEGRO_C, INK, 6, a=a_m)
        for j in range(7):
            ctx.save()
            ctx.rotate(t * 12 + j * TAU / 7)
            caja(ctx, 14, -12, 62, 24, 12, hx("#5A6684"), INK, 3, a=a_m)
            ctx.restore()
        circ(ctx, 0, 0, 22, GRIS_C, INK, 4, a=a_m)
        ctx.restore()
        for i in range(3):
            q = (t * 1.1 + i / 3) % 1.0
            circ(ctx, 990 + q * 80, 540 + i * 20, 10, CALOR, INK, 2, a=a_m * (1 - q))
        cartel(ctx, "FUENTE · CALOR · AIRE", 540, 200, 70, t, T[70], T[71] - 0.1, fill=AMARILLO)


# ================================================================== 5) calor
BASE_Y = 1240          # placa (vista de costado)


def d_calor(ctx, t):
    fondo(ctx)
    t38, t40 = T[38], T[40]
    zp = tramo(t, [(t38, (1.3, 540, 1000)), (b(41, "tubo") - 0.2, (1.3, 540, 1000)),
                   (b(41, "liquido"), (1.9, 380, 900)), (T[44] - 0.4, (1.9, 380, 900)),
                   (T[44], (1.3, 540, 1000))])
    a_mundo = 1 - vis(t, T[44] + 0.1, T[45] - 0.1) * 0.85
    ctx.push_group()
    ctx.save()
    camara(ctx, zp[0], zp[1], zp[2], 540, 1000)
    # placa y chip de costado
    caja(ctx, 120, BASE_Y, 840, 46, 10, PCB, INK, 7)
    calor = k(t, t38 + 0.2, 1.0) * (1 - 0.6 * k(t, b(43, "lejos"), 0.8))
    caja(ctx, 420, BASE_Y - 70, 240, 70, 10, mezcla(PLATA, CALOR, calor), INK, 7)
    # ondas de calor
    if calor > 0.05 and t < t40 + 0.6:
        for j in range(4):
            q = ((t - t38) * 0.9 + j / 4) % 1.0
            pts = [(450 + j * 60 + 14 * math.sin(q * 8 + u), BASE_Y - 80 - q * 220 - u * 30) for u in range(5)]
            linea(ctx, pts, CALOR, 8, calor * (1 - q))
    # disipador
    q_dis = k(t, b(40, "bloque"), 0.7)
    if q_dis > 0:
        dy = lerp(-900, 0, ease(q_dis, "out"))
        ctx.save()
        ctx.translate(0, dy)
        caja(ctx, 300, BASE_Y - 130, 480, 60, 8, mezcla(PLATA2, COBRE, 0.25), INK, 7)
        for i in range(17):
            x = 312 + i * 27.5
            caja(ctx, x, BASE_Y - 640, 16, 510, 4, PLATA, INK, 3)
        # tubos de cobre
        q_tub = k(t, b(40, "tubos"), 0.6)
        if q_tub > 0:
            for j, x in enumerate((360, 470, 610, 720)):
                pts = [(540 + (x - 540) * 0.3, BASE_Y - 100), (x, BASE_Y - 220), (x, BASE_Y - 620)]
                linea(ctx, pts, INK, 26, q_tub)
                linea(ctx, pts, COBRE, 18, q_tub)
        ctx.restore()
        if t < b(40, "bloque") + 0.9:
            pass
    # funcionamiento del tubo: líquido -> vapor -> vuelve
    a_tub = vis(t, b(41, "liquido"), T[44] - 0.2)
    if a_tub > 0:
        x = 360
        top, bot = BASE_Y - 600, BASE_Y - 140
        rrect(ctx, x - 30, top, 60, bot - top, 30)
        col_a(ctx, hx("#2A1A12"), a_tub)
        ctx.fill_preserve()
        col_a(ctx, COBRE, a_tub)
        ctx.set_line_width(10)
        ctx.stroke()
        ev = k(t, b(42, "evapora"), 0.4)
        for i in range(14):
            fase = i / 14
            if t < b(42, "evapora"):
                y = bot - 20 - (i % 4) * 16
                circ(ctx, x - 12 + (i // 4) * 10, y, 8, CIAN, INK, 2, a=a_tub)
            else:
                q = ((t - b(42, "evapora")) * 0.45 + fase) % 1.0
                if q < 0.5:   # sube como vapor por el centro
                    y = lerp(bot - 20, top + 30, q * 2)
                    circ(ctx, x + 6 * math.sin(q * 30), y, lerp(8, 13, q * 2), mezcla(CALOR, BLANCO, 0.5), None,
                         a=a_tub * 0.85 * ev)
                else:         # baja como líquido por la pared
                    y = lerp(top + 30, bot - 20, (q - 0.5) * 2)
                    circ(ctx, x - 20, y, 7, CIAN, INK, 2, a=a_tub * ev)
        # aletas frías arriba
        linea(ctx, [(x + 40, top + 40), (x + 90, top + 40)], CIAN, 8, a_tub * ev)
    ctx.restore()
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a_mundo)

    # termómetro / frenado
    a_t = vis(t, t38 + 0.3, t40 + 0.5)
    if a_t > 0:
        nivel = k(t, t38 + 0.5, 1.6) * (1 - 0.5 * k(t, b(40, "bloque") + 0.4, 0.8))
        caja(ctx, 880, 520, 60, 380, 30, BLANCO, INK, 7, a=a_t)
        circ(ctx, 910, 930, 52, BLANCO, INK, 7, a=a_t)
        circ(ctx, 910, 930, 38, ROJO, None, a=a_t)
        caja(ctx, 896, 900 - 360 * nivel, 28, 360 * nivel + 10, 14, ROJO, None, 0, a=a_t)
    cartel(ctx, "TODO TERMINA", 540, 190, 84, t, b(38, "electricidad"), T[39] - 0.1, s2="EN CALOR", fill2=CALOR)
    cartel(ctx, "SE FRENA", 540, 200, 110, t, b(39, "frenarse") - 0.3, T[40] - 0.1, fill=ROJO)
    cartel(ctx, "DISIPADOR", 540, 180, 76, t, b(40, "bloque"), T[41] - 0.1, fill=PLATA,
           s2="ALETAS + TUBOS DE COBRE", fill2=COBRE, gap=1.1)
    cartel(ctx, "SE EVAPORA Y SUBE", 540, 190, 76, t, b(42, "evapora"), b(42, "enfria") - 0.1, fill=CALOR)
    cartel(ctx, "SE ENFRÍA Y VUELVE", 540, 190, 76, t, b(42, "enfria"), T[43] - 0.1, fill=CIAN)
    cartel(ctx, "SIN MOTOR", 540, 190, 110, t, b(43, "motor") - 0.2, T[44] - 0.1, fill=AMARILLO)
    # la consola de costado: el bloque ocupa casi la mitad
    a_c = vis(t, T[44] + 0.1, T[45] - 0.1)
    if a_c > 0:
        caja(ctx, 250, 380, 580, 1150, 110, hx("#162246"), BLANCO, 9, a=a_c)
        q = k(t, T[44] + 0.2, 0.8)
        for i in range(20):
            caja(ctx, 300 + i * 24.5, 960 + (1 - q) * 520, 14, 520 * q, 3, PLATA, INK, 2.5, a=a_c)
        caja(ctx, 290, 1470 - 0, 500, 0.01 + 0 * q, 1, PLATA, None, 0, a=0)
        linea(ctx, [(270, 955), (810, 955)], AMARILLO, 6, a_c * q, dash=[18, 12])
        txt(ctx, "DISIPADOR", 540, 1240, 64, fill=BLANCO, sw=8, a=a_c * q)
        cartel(ctx, "CASI LA MITAD", 540, 200, 96, t, b(44, "mitad") - 0.3, T[45] - 0.1, fill=AMARILLO)
    # microscopio: huequitos de aire, pasta, metal líquido, gota, esponja
    if t >= T[45]:
        _lupa_interfaz(ctx, t)


def _lupa_interfaz(ctx, t):
    a = vis(t, T[45] + 0.2, T[51] - 0.3)
    if a <= 0:
        return
    x, y, r = 540, 860, 360
    sc = popk(t, T[45] + 0.2)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(sc, sc)
    circ(ctx, 0, 0, r + 14, INK, None, a=a)
    ctx.save()
    ctx.new_path()
    ctx.arc(0, 0, r, 0, TAU)
    ctx.clip()
    col_a(ctx, hx("#1B2540"), a)
    ctx.paint()
    sep = 70
    # disipador (arriba) y chip (abajo) con caras rugosas
    rnd = random.Random(7)
    sup = [(-r + i * 40, -sep / 2 + rnd.uniform(-22, 22)) for i in range(int(2 * r / 40) + 2)]
    inf = [(-r + i * 40, sep / 2 + rnd.uniform(-22, 22)) for i in range(int(2 * r / 40) + 2)]
    q_pasta = k(t, b(47, "pasta"), 0.5)
    q_metal = k(t, b(48, "metal"), 0.6)
    relleno = None
    if q_metal > 0:
        relleno = mezcla(hx("#9AA3B5"), hx("#E8EEF8"), 0.5 + 0.5 * math.sin(t * 3))
    elif q_pasta > 0:
        relleno = hx("#7A7F8C")
    # hueco entre caras
    ctx.new_path()
    ctx.move_to(*sup[0])
    for p in sup[1:]:
        ctx.line_to(*p)
    for p in reversed(inf):
        ctx.line_to(*p)
    ctx.close_path()
    if relleno is not None:
        col_a(ctx, relleno, a)
    else:
        col_a(ctx, hx("#D9F2FF"), a * 0.35)
    ctx.fill()
    if relleno is None:
        for i in range(9):
            circ(ctx, -r + 60 + i * 80, 4 * math.sin(i * 2.1), 14, BLANCO, None, a=a * 0.6)
    # caras
    ctx.new_path()
    ctx.move_to(-r, -r)
    for p in sup:
        ctx.line_to(*p)
    ctx.line_to(r, -r)
    ctx.close_path()
    col_a(ctx, PLATA2, a)
    ctx.fill_preserve()
    col_a(ctx, INK, a)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.new_path()
    ctx.move_to(-r, r)
    for p in inf:
        ctx.line_to(*p)
    ctx.line_to(r, r)
    ctx.close_path()
    col_a(ctx, mezcla(PLATA, CALOR, 0.5), a)
    ctx.fill_preserve()
    col_a(ctx, INK, a)
    ctx.stroke()
    # flechas de calor que suben
    fuerza = 0.25 + 0.25 * (q_pasta > 0) + 0.5 * q_metal
    for i in range(5):
        xx = -220 + i * 110
        q = ((t * (0.4 + fuerza)) + i * 0.2) % 1.0
        y0 = 200 - q * 120
        bloqueada = relleno is None and q > 0.55
        if bloqueada:
            y0 = 200 - 0.55 * 120
        flecha(ctx, xx, y0 + 60, xx, y0, CALOR, 12, a * (1 - q * 0.3) * (0.5 + fuerza * 0.5))
        if relleno is not None and q_metal > 0.5:
            flecha(ctx, xx, -60 - q * 100 + 30, xx, -60 - q * 100 - 30, CALOR, 12, a * (1 - q))
    ctx.restore()
    circ(ctx, 0, 0, r, None, PLATA, 14, a=a)
    ctx.restore()
    cartel(ctx, "NO ES LISA", 540, 330, 86, t, b(46, "lisa") - 0.2, b(46, "aire") - 0.1, fill=BLANCO)
    cartel(ctx, "AIRE", 540, 330, 110, t, b(46, "aire"), T[47] - 0.1, fill=CIAN, s2="FRENA EL CALOR",
           fill2=BLANCO)
    cartel(ctx, "PASTA", 540, 330, 110, t, b(47, "pasta"), b(47, "alcanza") - 0.1, fill=GRIS_C)
    sello(ctx, "NO ALCANZA", 540, 1300, 80, t, b(47, "alcanza"), T[48] - 0.1)
    cartel(ctx, "METAL LÍQUIDO", 540, 330, 96, t, b(48, "metal"), T[49] - 0.1, fill=PLATA)
    # gota que se escapa / anillo
    if t >= T[49]:
        ag = vis(t, b(49, "gota") - 0.2, T[50] + 0.2)
        q = k(t, b(49, "gota"), 1.0)
        gx, gy = 540 + 300 + 120 * q, 860 + 380 * q * q
        circ(ctx, gx, gy, 22, PLATA, INK, 5, a=ag)
        if t >= b(49, "arruina"):
            for j in range(8):
                ang = j * TAU / 8 + t * 2
                linea(ctx, [(gx + math.cos(ang) * 30, gy + math.sin(ang) * 30),
                            (gx + math.cos(ang) * 70, gy + math.sin(ang) * 70)], AMARILLO, 8, ag)
        cartel(ctx, "CONDUCE ELECTRICIDAD", 540, 330, 66, t, b(49, "conduce"), b(49, "gota") - 0.1, fill=AMARILLO)
        sello(ctx, "¡LA ARRUINA!", 540, 1330, 80, t, b(49, "arruina"), T[50] - 0.1)
        q_an = k(t, b(50, "anillo"), 0.6)
        if q_an > 0:
            ag2 = vis(t, b(50, "anillo"), T[51] - 0.3)
            for sx_ in (-1, 1):
                xx = 540 + sx_ * lerp(520, 300, ease(q_an, "out"))
                caja(ctx, xx - 34, 860 - 62, 68, 124, 20, hx("#FFB0C8"), INK, 6, a=ag2)
        cartel(ctx, "ANILLO DE ESPONJA", 540, 330, 76, t, b(50, "anillo"), b(50, "dos") - 0.1, fill=hx("#FFB0C8"))
        cartel(ctx, "2 AÑOS", 540, 330, 130, t, b(50, "dos"), T[51] - 0.2, fill=AMARILLO)


# ================================================================== 6) aire y polvo
FAN_X, FAN_Y, FAN_R = 400, 760, 165


def d_aire(ctx, t):
    fondo(ctx)
    a = 1.0
    # consola de costado (corte): adelante a la izquierda, atrás a la derecha
    caja(ctx, 180, 470, 720, 1020, 90, hx("#162246"), BLANCO, 8, a=a)
    txt(ctx, "ADELANTE", 230, 1540, 40, fill=GRIS_C, sw=5, ax=0.0)
    txt(ctx, "ATRÁS", 850, 1540, 40, fill=GRIS_C, sw=5, ax=1.0)
    # aletas del disipador
    polvo = k(t, b(54, "tapa"), 1.2) * (1 - k(t, b(55, "aspiradora"), 0.8))
    for i in range(11):
        x = 620 + i * 22
        caja(ctx, x, 560, 12, 820, 3, mezcla(PLATA, hx("#6B6458"), polvo), INK, 2.5)
    # ventilador (de frente)
    giro = t * 14
    circ(ctx, FAN_X, FAN_Y, FAN_R + 16, NEGRO_C, INK, 7)
    for j in range(11):
        ang = giro + j * TAU / 11
        ctx.save()
        ctx.translate(FAN_X, FAN_Y)
        ctx.rotate(ang)
        ctx.new_path()
        ctx.move_to(40, -10)
        ctx.curve_to(90, -40, 140, -20, FAN_R - 6, 10)
        ctx.line_to(FAN_R - 10, 34)
        ctx.curve_to(120, 20, 80, 20, 40, 18)
        ctx.close_path()
        col_a(ctx, hx("#3B4660"))
        ctx.fill_preserve()
        col_a(ctx, INK)
        ctx.set_line_width(3)
        ctx.stroke()
        ctx.restore()
    circ(ctx, FAN_X, FAN_Y, 48, hx("#DDE3EE"), INK, 5)
    # aire: entra al centro del ventilador, sale por el conducto a las aletas y atrás
    a_air = vis(t, b(52, "chupa") - 0.4)
    for i in range(18):
        q = (t * 0.35 + i / 18) % 1.0
        ang = i * 2.39
        if q < 0.35:      # entra en espiral al centro (desde el panel)
            u = q / 0.35
            rr = lerp(FAN_R * 1.3, 10, u)
            x, y = FAN_X + rr * math.cos(ang + u * 3), FAN_Y + rr * math.sin(ang + u * 3)
            col = CIAN
        elif q < 0.6:     # empujado hacia abajo, al conducto
            u = (q - 0.35) / 0.25
            x, y = lerp(FAN_X, 520, u), lerp(FAN_Y + 60, 1300, u)
            col = CIAN
        else:             # cruza las aletas y sale atrás, caliente
            u = (q - 0.6) / 0.4
            x, y = lerp(520, 960, u), lerp(1300, 900 - 300 * math.sin(i), u) if u > 0.5 else lerp(1300, 1000, u)
            col = mezcla(CIAN, CALOR, clamp((x - 600) / 260))
        circ(ctx, x, y, 11, col, INK, 2.5, a=a_air)
        # polvo
        if i % 3 == 0 and polvo > 0 and t < b(55, "agujeros"):
            circ(ctx, x + 14, y + 10, 7, hx("#9C9283"), None, a=a_air * k(t, T[54], 0.4))
    # vista de arriba: aire por los dos lados
    a_top = vis(t, b(52, "dos"), T[53] + 0.4)
    if a_top > 0:
        monitor(ctx, 540, 290, 560, 220, a_top, "VISTA DE ARRIBA")
        caja(ctx, 470, 230, 140, 120, 16, NEGRO_C, INK, 5, a=a_top)
        for s_ in (-1, 1):
            q = (t * 1.2) % 1.0
            flecha(ctx, 540 + s_ * (260 - 120 * q), 290, 540 + s_ * (150 - 120 * q), 290, CIAN, 12, a_top)
        txt(ctx, "PANEL", 330, 380, 30, fill=GRIS_C, sw=4, a=a_top)
        txt(ctx, "PANEL", 750, 380, 30, fill=GRIS_C, sw=4, a=a_top)
    # atrapa-polvo
    q_ag = k(t, b(55, "agujeros"), 0.5)
    if q_ag > 0:
        for hx_ in (300, 460):
            circ(ctx, hx_, 1100, 34 * popk(t, b(55, "agujeros")), INK, AMARILLO, 6)
            for j in range(4):
                q = ((t - b(55, "agujeros")) * 0.8 + j / 4) % 1.0
                circ(ctx, hx_ + 18 * math.sin(j * 3), lerp(980, 1100, q), 8, hx("#9C9283"), None, a=q_ag * (1 - q))
        if t >= b(55, "aspiradora"):
            q = k(t, b(55, "aspiradora"), 0.5)
            ctx.save()
            ctx.translate(lerp(-200, 380, q), 1260)
            caja(ctx, -260, -30, 260, 60, 20, ROJO, INK, 6)
            caja(ctx, -20, -60, 60, 120, 16, hx("#E9EDF4"), INK, 6)
            ctx.restore()
    cartel(ctx, "NECESITAN AIRE", 540, 200, 96, t, T[51], T[52] - 0.1, fill=CIAN)
    cartel(ctx, "VENTILADOR", 540, 160, 90, t, b(52, "ventilador"), b(52, "dos") - 0.2, fill=BLANCO)
    cartel(ctx, "FRÍO → CALIENTE", 540, 1650 - 1250, 1, t, 99999)   # (sin uso)
    sello(ctx, "EL POLVO TAPA", 540, 400, 84, t, b(54, "tapa") - 0.2, T[55] - 0.1)
    cartel(ctx, "ATRAPA-POLVO", 540, 200, 96, t, b(55, "agujeros"), T[56] - 0.2, fill=AMARILLO)


# ================================================================== 9) final
def d_final(ctx, t):
    fondo(ctx)
    t71, t72 = T[71], T[72]
    q_out = k(t, b(72, "esto") - 0.9, 0.9)
    if q_out < 1:
        s = lerp(1.0, 0.6, q_out)
        consola(ctx, 540, 960, s, 1 - q_out, luz=0.5 + 0.5 * math.sin(t * 3))
        # confeti
        if t < t72:
            rnd = random.Random(3)
            for i in range(60):
                x = rnd.uniform(0, W)
                v = rnd.uniform(300, 600)
                y = -50 + (t - t71) * v + rnd.uniform(-300, 0)
                if 0 < y < H:
                    caja(ctx, x, y, 18, 30, 4, rnd.choice([CPU, GPU, AMARILLO, VERDE, ROJO, SSD]), None, 0,
                         a=1 - k(t, t72 - 0.4, 0.4))
        cartel(ctx, "FELICITACIONES", 540, 220, 100, t, b(71, "felicitaciones"), T[72] - 0.2, fill=AMARILLO,
               s2="ARMASTE UNA PS5", fill2=BLANCO)
        cartel(ctx, "SOLO HACE CUENTAS", 540, 220, 80, t, b(72, "cuentas") - 0.2, b(72, "esto") - 0.2,
               fill=AMARILLO)
    if q_out > 0:
        # vuelve la calculadora exactamente como en el primer cuadro
        ctx.save()
        ctx.push_group()
        d_calc(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(q_out)
        ctx.restore()


def d_es_recorrido(ctx, t):
    d_placa(ctx, t)


# ================================================================== escenas
ESCENAS = [
    (0.0, d_calc),
    (T[6] - 0.1, d_placa),
    (T[38] - 0.2, d_calor),
    (T[51] - 0.2, d_aire),
    (T[56] - 0.25, d_placa),
    (T[71] - 0.2, d_final),
]
XF = 0.35
CORTES_SECOS = {T[6] - 0.1}


def escena(t):
    i = 0
    for j, (t0, _) in enumerate(ESCENAS):
        if t >= t0:
            i = j
    return i


def componer(ctx, t):
    i = escena(t)
    t0, fn = ESCENAS[i]
    if i > 0 and t - t0 < XF and t0 not in CORTES_SECOS:
        ESCENAS[i - 1][1](ctx, t)
        ctx.push_group()
        fn(ctx, t)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(ease((t - t0) / XF))
    else:
        fn(ctx, t)


CAPS = motor.Captions(WORDS, {"size": 70, "y": 1640, "max_palabras": 4, "max_letras": 22})


def cuadro(t):
    s, ctx = lienzo()
    try:
        componer(ctx, min(t, TOTAL))
    except Exception as e:
        raise RuntimeError(f"falló el cuadro en t={t:.3f}: {e}") from e
    im = Image.fromarray(a_rgb(s))
    if t < TOTAL - COLA:
        CAPS.draw(im, t)
    return im


# ------------------------------------------------------------------ sonido
def eventos():
    E = []

    def ev(t, kind, v=0.4, **kw):
        E.append((t, kind, v, kw))

    ev(b(1, "boton"), "tick", 0.3, f=1500, d=0.04)
    ev(b(1, "cuenta"), "tick", 0.3, f=1800, d=0.04)
    for i in range(14):
        ev(b(4, "diez") + i * 0.11, "tick", 0.12, f=700 + 60 * i, d=0.03)
    ev(b(5, "llega"), "golpe", 0.5)
    ev(T[6] + 0.1, "whoosh", 0.4)
    ev(b(7, "dos", n=1), "pop", 0.4)
    ev(b(17, "memoria"), "pop", 0.35)
    ev(b(20, "mas") + 0.1, "golpe", 0.45)
    ev(b(23, "lento"), "golpe", 0.45)
    ev(b(24, "sueldas"), "chispa", 0.3)
    ev(b(28, "ocho"), "golpe", 0.4)
    ev(b(29, "pieza"), "pop", 0.4)
    ev(b(33, "fuerza"), "zumbido", 0.3)
    ev(b(34, "fuente"), "clunk", 0.4)
    ev(b(37, "equivoca"), "beep", 0.3)
    ev(b(40, "bloque") + 0.4, "clunk", 0.5)
    ev(b(47, "alcanza"), "golpe", 0.4)
    ev(b(49, "arruina"), "chispa", 0.4)
    ev(b(50, "dos"), "ding", 0.35)
    ev(b(54, "tapa") - 0.2, "golpe", 0.4)
    ev(b(55, "aspiradora"), "whoosh", 0.4)
    ev(b(57, "aprietas"), "tick", 0.3, f=1600, d=0.04)
    ev(b(62, "paneles"), "whoosh", 0.4)
    ev(b(63, "saltar"), "tick", 0.3, f=1600, d=0.04)
    ev(T[68] + 0.4, "boing", 0.35)
    ev(b(71, "felicitaciones"), "ding", 0.4)
    return E


def pista_efectos():
    n = int((TOTAL + 3) * SR)
    mix = np.zeros(n, np.float32)
    for t, kind, v, kw in eventos():
        try:
            x = K.snd(kind, **kw) * v
        except Exception:
            continue
        i0 = int(t * SR)
        i1 = min(n, i0 + len(x))
        if 0 <= i0 < n:
            mix[i0:i1] += x[:i1 - i0]
    mix = mix[:int(TOTAL * SR)]
    fade = int(0.08 * SR)
    mix[-fade:] *= np.linspace(1, 0, fade)
    mix *= 0.4 / (np.abs(mix).max() or 1)
    return mix


# ------------------------------------------------------------------ render
def _seg(args):
    f0, f1, out = args
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r",
           str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(cuadro(f / FPS).tobytes())
    p.stdin.close()
    p.wait()
    return out


def render(salida, hilos=4):
    fb = int(math.ceil(TOTAL * FPS))
    tmp = tempfile.mkdtemp(prefix="render_", dir=AQUI)
    k_ = hilos * 4
    bounds = [round(fb * i / k_) for i in range(k_ + 1)]
    segs = [(bounds[i], bounds[i + 1], os.path.join(tmp, f"seg{i:02d}.mp4")) for i in range(k_)]
    with Pool(hilos) as pool:
        files = pool.map(_seg, segs, chunksize=1)
    lst = os.path.join(tmp, "lista.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{x}'\n" for x in files)
    video = os.path.join(tmp, "video.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", video],
                   check=True)
    sfx = os.path.join(tmp, "efectos.wav")
    P.escribir_wav(sfx, pista_efectos())
    voz = os.path.join(AQUI, "audio", "voz.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", voz, "-i", sfx,
                    "-filter_complex", "[1:a]aresample=48000,loudnorm=I=-15:TP=-2[v];[v][2:a]amix=inputs=2:"
                    "normalize=0:duration=first,alimiter=limit=0.89:level=false[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{TOTAL:.3f}",
                    salida], check=True)
    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))
    os.rmdir(tmp)


def hoja(tiempos, salida, cols=5):
    tw, th = 270, 480
    filas = math.ceil(len(tiempos) / cols)
    im = Image.new("RGB", (cols * tw, filas * th), (0, 0, 0))
    d = ImageDraw.Draw(im)
    for kk, t in enumerate(tiempos):
        x, y = (kk % cols) * tw, (kk // cols) * th
        im.paste(cuadro(t).resize((tw, th), Image.LANCZOS), (x, y))
        d.rectangle((x, y, x + 78, y + 24), fill=(0, 0, 0))
        d.text((x + 5, y + 5), f"{t:.2f}", fill=(255, 255, 0))
    im.save(salida)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hoja")
    ap.add_argument("--bloques", help="hoja con un cuadro a mitad de cada bloque del guion (desde:hasta)")
    ap.add_argument("--dir", default=os.path.join(AQUI, "fotos"))
    ap.add_argument("--nombre", default="hoja.png")
    ap.add_argument("--salida", default=os.path.join(ROOT, "salidas", "como_funciona_ps5.mp4"))
    ap.add_argument("--hilos", type=int, default=4)
    ap.add_argument("--probar", action="store_true")
    a = ap.parse_args()
    if a.probar:
        for f in range(0, int(TOTAL * FPS), 9):
            cuadro(f / FPS)
        pista_efectos()
        print("sin errores")
        return
    if a.hoja or a.bloques:
        os.makedirs(a.dir, exist_ok=True)
        if a.bloques:
            i0, i1 = (int(x) for x in a.bloques.split(":"))
            ts = []
            for i in range(i0, i1):
                ws = WORDS[i]
                ts.append(round((ws[0]["start"] + ws[-1]["end"]) / 2, 2))
        else:
            ts = [float(x) for x in a.hoja.split(",")]
        hoja(ts, os.path.join(a.dir, a.nombre))
        print("hoja en", os.path.join(a.dir, a.nombre))
        return
    os.makedirs(os.path.dirname(a.salida), exist_ok=True)
    render(a.salida, a.hilos)
    print("listo:", a.salida, f"{TOTAL:.1f}s")


if __name__ == "__main__":
    main()
