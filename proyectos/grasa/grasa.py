"""Short "¿Adónde va la grasa cuando bajas de peso?" — animación procedural (armazón de ojos.py).

Estilo del canal: fondo azul con puntos, cosas con cara (la gotita de grasa, la nube de gas) y subtítulos palabra por
palabra. Vos sale solo en los primeros 4 segundos (pedido del usuario). El cierre vuelve al primer cuadro (la gotita
sola) para el loop.

Hilo que se repite: la gotita de grasa amarilla, que busca por dónde salir.

    python proyectos/grasa/grasa.py --hoja 0,3,6      # hoja de fotogramas -> proyectos/grasa/fotos/hoja.png
    python proyectos/grasa/grasa.py --probar
    python proyectos/grasa/grasa.py                   # render -> salidas/adonde_va_la_grasa.mp4
"""
import argparse
import functools
import io
import json
import math
import os
import random
import subprocess
import sys
import tempfile
from multiprocessing import Pool

import cairo
import cairosvg
import numpy as np
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(AQUI))
for _p in (ROOT, os.path.join(ROOT, "proyectos", "pantalla"), os.path.join(ROOT, "proyectos", "picante"),
           os.path.join(ROOT, "proyectos", "tierra"), os.path.join(ROOT, "proyectos", "bostezo")):
    sys.path.insert(0, _p)
import kit  # noqa: E402
import motor  # noqa: E402
import pantalla as P  # noqa: E402
import picante as K  # noqa: E402
from pantalla import (AMARILLO, BLANCO, INK, a_rgb, clamp, ease, hx, lerp, lienzo, pop, prog, rrect,  # noqa: E402
                      texto)
from picante import carita, fondo_azul  # noqa: E402
from tierra import (CREMA, ROJO, alfa, cruz_roja, destello, elipse, en, kartel, rellena, sale, sello,  # noqa: E402
                    signo, tilde, trazo, zoom)
from bostezo import PELOS, PIELES, cabeza, medidor  # noqa: E402

W, H, FPS, SR = 1080, 1920, 30, 48000
TAU = 2 * math.pi

NARRACION = [
    "Cuando tu grasa se consume al hacer ejercicio, ¿qué ocurre con ella?",                  # b0
    "Debería irse de tu cuerpo de alguna manera, ¿no?",                                     # b1
    "Quizás piensas que la desechas por el baño, pero no.",                                 # b2
    "Por ahí sale muy poquito.",                                                            # b3
    "Tampoco se convierte en músculo, ni se vuelve calor, como cree la mayoría de los médicos.",  # b4
    "Entonces, ¿por dónde se van esos kilos?",                                              # b5
    "Por un lugar que estás usando ahora mismo.",                                           # b6
    "Tu grasa está hecha de piezas, como un juguete de bloque.",                            # b7
    "Para usarla, tu cuerpo la desarma.",                                                   # b8
    "Con esas piezas arma un poco de agua y mucho gas.",                                    # b9
    "¿A dónde va ese gas?",                                                                 # b10
    "Sale por tu boca.",                                                                    # b11
    "Cada vez que exhalas, sueltas un pedacito de tu grasa.",                               # b12
    "¿Entonces, respirar rápido adelgaza?",                                                 # b13
    "No. Solo sueltas el gas que tu cuerpo ya fabricó.",                                    # b14
    "Si respiras de más, te mareas.",                                                       # b15
    "Para soltar más, tienes que moverte.",                                                 # b16
    "De cada 10 kilos que bajas, más de 8 los exhalas.",                                    # b17
    "Eso responde la pregunta que casi nadie se hace:",                                     # b18
]
WORDS = motor.align_times([{"texto": t} for t in NARRACION],
                          json.load(open(os.path.join(AQUI, "audio", "palabras.json"))))
COLA = 0.3
TOTAL = WORDS[-1][-1]["end"] + COLA
FLAT = [w for ws in WORDS for w in ws]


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
KF = 60 * round(14 * TOTAL / 60) / (14 * TOTAL)      # el fondo de puntos cierra justo en el loop
GRASA = hx(kit.P["amarillo"])
GRASA2 = hx("#F2B400")
GRASA3 = hx("#FFE27A")
AGUA = hx("#4FB6F5")
GAS = hx("#D5DCE8")
GAS2 = hx("#9AA6BA")
MADERA = hx("#8E4A1C")
MARCO = hx("#5A2E12")
PUERTA = {"bano": hx("#7CC8F5"), "musculo": hx("#FF8A80"), "calor": hx("#FFB347")}
INTERIOR = hx("#141A2E")
PIEL_V = hx(kit.P["piel"])
PIEL2_V = hx(kit.P["piel2"])
REMERA_V = hx(kit.P["remera"])
PANT_V = hx(kit.P["pantalon"])
LABIO = hx("#E0626F")
BOCA_OSC = hx(kit.P["boca"])
LENGUA = hx(kit.P["lengua"])
VERDE_R = hx("#46C281")
GRIS = hx("#C9D1DE")
BATA = hx("#F7F9FC")


def per(f):
    """Frecuencia angular parecida a f que da vueltas enteras en TOTAL (para que el loop cierre)."""
    return TAU * max(1, round(f * TOTAL / TAU)) / TOTAL


def fondo(ctx, t, oscuro=0.0):
    fondo_azul(ctx, t * KF)
    if oscuro > 0:
        ctx.set_source_rgba(0.027, 0.043, 0.11, oscuro)
        ctx.paint()


def hop(t, t0, d=0.45, alto=110):
    """Altura de un saltito (0 fuera del salto)."""
    if not (t0 <= t < t0 + d):
        return 0.0
    q = (t - t0) / d
    return alto * 4 * q * (1 - q)


def tramo(t, puntos):
    """Valor interpolado por tramos: puntos = [(t, v), ...] con ease entre cada par."""
    if t <= puntos[0][0]:
        return puntos[0][1]
    for (t0, v0), (t1, v1) in zip(puntos, puntos[1:]):
        if t < t1:
            q = ease((t - t0) / max(t1 - t0, 1e-6), "inout")
            if isinstance(v0, tuple):
                return tuple(lerp(a, c, q) for a, c in zip(v0, v1))
            return lerp(v0, v1, q)
    return puntos[-1][1]


def camara(ctx, z, cx, cy, sx=540, sy=860):
    ctx.translate(sx, sy)
    ctx.scale(z, z)
    ctx.translate(-cx, -cy)


# ------------------------------------------------------------------ la gotita de grasa
def gota_path(ctx, x, y, r):
    """Gota con la punta hacia arriba: punta en y - 1.8r, base en y + 1.15r."""
    ctx.move_to(x, y - r * 1.8)
    ctx.curve_to(x + r * 0.4, y - r * 1.0, x + r, y - r * 0.4, x + r, y + r * 0.15)
    ctx.arc(x, y + r * 0.15, r, 0, math.pi)
    ctx.curve_to(x - r, y - r * 0.4, x - r * 0.4, y - r * 1.0, x, y - r * 1.8)
    ctx.close_path()


def _bloques_base():
    """Celdas de la grilla de bloques que caen dentro de la gota (en unidades de r)."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10)
    c = cairo.Context(s)
    gota_path(c, 0, 0, 1.0)
    rnd = random.Random(7)
    cel = 0.42
    out = []
    for j in range(-6, 4):
        for i in range(-3, 4):
            x = (i + (0.5 if j % 2 else 0.0)) * cel
            y = j * cel + 0.2
            if c.in_fill(x, y) and c.in_fill(x - 0.12, y - 0.12) and c.in_fill(x + 0.12, y + 0.12):
                out.append((x, y, rnd.choice((0, 0, 1, 2)), rnd.uniform(0, TAU), rnd.uniform(0.75, 1.25),
                            rnd.uniform(-2.5, 2.5)))
    return out


BLOQUES = _bloques_base()
COL_BLOQ = (GRASA, GRASA2, GRASA3)


def bloque(ctx, x, y, s, col, rot=0.0, studs=0.0, a=1.0):
    """Bloquecito de juguete (lado s) con dos botoncitos arriba cuando studs > 0."""
    if a <= 0.01 or s <= 0.5:
        return
    with en(ctx, x, y, 1.0, rot), alfa(ctx, a):
        if studs > 0.01:
            for sx in (-0.22, 0.22):
                rrect(ctx, sx * s - 0.13 * s, -0.5 * s - 0.14 * s * studs, 0.26 * s, 0.2 * s, 0.05 * s)
                rellena(ctx, col, max(2, s * 0.06))
        rrect(ctx, -s / 2, -s / 2, s, s, s * 0.16)
        rellena(ctx, col, max(2.5, s * 0.07))
        ctx.move_to(-s * 0.3, -s * 0.28)
        ctx.line_to(-s * 0.3, s * 0.1)
        trazo(ctx, BLANCO, max(2, s * 0.06), 0.6)


def gotita(ctx, x, y, r, t=0.0, ojos="open", boca="smile", ceja=None, look=(0, 0), squash=0.0, a=1.0,
           bloques=0.0, studs=0.0, sudor=0.0, sin_cara=False):
    """La grasa hecha personaje: gota amarilla con cara. squash > 0 la aplasta (rebote).
    bloques = 0..1 muestra la grasa armada de bloquecitos (aparecen de arriba hacia abajo)."""
    if a <= 0.01 or r <= 1:
        return
    sy = 1 - 0.12 * squash
    sx = 1 + 0.1 * squash
    with alfa(ctx, a):
        ctx.save()
        ctx.translate(x, y + 1.15 * r)
        ctx.scale(sx, sy)
        ctx.translate(-x, -(y + 1.15 * r))
        gota_path(ctx, x, y, r)
        ctx.set_source_rgb(*GRASA)
        ctx.fill_preserve()
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(max(3, r * 0.06))
        ctx.stroke()
        if bloques > 0.001:
            ctx.save()
            gota_path(ctx, x, y, r)
            ctx.clip()
            for (bx, by, ci, *_r) in BLOQUES:
                q = clamp(bloques * 1.6 - (by + 1.8) / 3.0 * 0.6)
                if q <= 0:
                    continue
                bloque(ctx, x + bx * r, y + by * r, 0.4 * r * ease(q, "out"), COL_BLOQ[ci], studs=studs)
            ctx.restore()
            gota_path(ctx, x, y, r)
            trazo(ctx, INK, max(3, r * 0.06))
        else:
            # brillo
            ctx.move_to(x - 0.55 * r, y + 0.1 * r)
            ctx.curve_to(x - 0.58 * r, y - 0.25 * r, x - 0.4 * r, y - 0.6 * r, x - 0.22 * r, y - 0.85 * r)
            trazo(ctx, BLANCO, max(3, r * 0.1), 0.7)
        if not sin_cara:
            carita(ctx, x, y + 0.18 * r, 0.62 * r, r / 125, ojos=ojos, boca=boca, ceja=ceja, look=look)
        ctx.restore()
        if sudor > 0.01:
            for k, (dx, dy) in enumerate(((1.05, -0.55), (-1.1, -0.2))):
                q = ((t * 1.2 + k * 0.5) % 1)
                K.gota(ctx, x + dx * r, y + dy * r + q * 40, r * 0.13, AGUA, alpha=sudor * (1 - q))


def humo(ctx, x, y, t, t0, d=0.55, r=60):
    """Puf: bolitas blancas que se abren y se desvanecen."""
    if not (t0 <= t < t0 + d):
        return
    q = (t - t0) / d
    for k in range(7):
        ang = k * TAU / 7 + 0.4
        rr = r * (0.3 + 0.9 * ease(q, "out"))
        ctx.arc(x + math.cos(ang) * rr, y + math.sin(ang) * rr * 0.8, r * 0.38 * (1 - 0.6 * q), 0, TAU)
        rellena(ctx, BLANCO, 4, a=1 - q)


# ------------------------------------------------------------------ nube de gas y gota de agua
def nube_gas(ctx, x, y, r, t=0.0, ojos="open", boca="smile", look=(0, 0), a=1.0, bloquitos=False):
    """Nube gris con cara; (x, y) = centro; r = radio del bulto del medio."""
    if a <= 0.01 or r <= 1:
        return
    with alfa(ctx, a):
        bultos = [(-1.05, 0.15, 0.62), (-0.45, -0.35, 0.82), (0.4, -0.4, 0.9), (1.05, 0.12, 0.66), (0.0, 0.35, 0.8),
                  (-0.6, 0.45, 0.55), (0.65, 0.45, 0.58)]
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(1 + 0.03 * math.sin(t * 3.1), 1 + 0.03 * math.sin(t * 3.1 + 1.3))
        for bx, by, br in bultos:
            ctx.new_sub_path()
            ctx.arc(bx * r, by * r, br * r, 0, TAU)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(max(4, r * 0.12))
        ctx.stroke_preserve()
        ctx.set_source_rgb(*GAS)
        ctx.fill()
        if bloquitos:
            rnd = random.Random(3)
            for k in range(9):
                bx = rnd.uniform(-1.2, 1.2) * r
                by = rnd.uniform(-0.5, 0.75) * r
                if abs(bx) < 0.55 * r and -0.35 * r < by < 0.45 * r:
                    continue
                bloque(ctx, bx, by + 4 * math.sin(t * 2 + k), 0.2 * r, GAS2, rot=rnd.uniform(-0.5, 0.5), a=0.8)
        carita(ctx, 0, 0.02 * r, 0.6 * r, r / 125, ojos=ojos, boca=boca, look=look)
        ctx.restore()


def gota_agua(ctx, x, y, r, ojos="open", boca="smile", look=(0, 0), a=1.0):
    if a <= 0.01 or r <= 1:
        return
    K.gota(ctx, x, y, r, AGUA, alpha=a)
    with alfa(ctx, a):
        carita(ctx, x, y + 0.1 * r, 0.6 * r, r / 125, ojos=ojos, boca=boca, look=look)


def soplido(ctx, x, y, t, t0, d=0.9, dx=1.0, s=1.0, con_bloque=False, a=1.0):
    """Exhalación: tres arcos blancos y una nubecita que sale de (x, y) hacia el costado dx."""
    if not (t0 <= t < t0 + d) or a <= 0.01:
        return
    q = (t - t0) / d
    for j in range(3):
        qq = clamp(q * 1.4 - 0.15 * j)
        if qq <= 0 or qq >= 1:
            continue
        px = x + dx * (40 + 180 * qq) * s
        with en(ctx, px, y - 20 * qq * s, s, 0 if dx > 0 else math.pi):
            ctx.arc(-30, 0, 44 - 8 * j, -0.75, 0.75)
            trazo(ctx, INK, 14, a * (1 - qq))
            ctx.arc(-30, 0, 44 - 8 * j, -0.75, 0.75)
            trazo(ctx, BLANCO, 8, a * (1 - qq))
    cx = x + dx * (60 + 240 * ease(q, "out")) * s
    cy = y - 60 * q * s
    rr = (26 + 40 * ease(q, "out")) * s
    with alfa(ctx, a * (1 - q ** 2)):
        for k, (ox, oy, k_r) in enumerate(((-0.7, 0.1, 0.7), (0, -0.25, 1.0), (0.7, 0.1, 0.7))):
            ctx.new_sub_path()
            ctx.arc(cx + ox * rr, cy + oy * rr, k_r * rr, 0, TAU)
        rellena(ctx, BLANCO, 5)
        if con_bloque:
            bloque(ctx, cx, cy, rr * 0.7, GRASA, rot=q * 2)


# ------------------------------------------------------------------ Vos (solo en los primeros 4 s)
VOS_BOCAS = {"c": "smile", "m": "mid", "o": "o"}


@functools.lru_cache(maxsize=None)
def vos_cabeza_surface(lx, ly, boca="c", ojos="open"):
    body = kit.head(eyes=ojos, brows="neutral" if boca != "o" else "up", mouth_kind=VOS_BOCAS[boca],
                    look=(lx / 4, ly / 4))
    png = cairosvg.svg2png(bytestring=kit.svg(520, 520, body).encode(), output_width=1040, output_height=1040)
    return cairo.ImageSurface.create_from_png(io.BytesIO(png))


def vos_cabeza(ctx, x, y, k, look=(0.0, 0.0), boca="c", ojos="open", alpha=1.0):
    """Cabeza de Vos centrada en (x, y); k = 1 es el dibujo a 520."""
    if alpha <= 0.01:
        return
    lx = int(round(clamp(look[0], -1.5, 1.5) * 4))
    ly = int(round(clamp(look[1], -1.5, 1.5) * 4))
    s = vos_cabeza_surface(lx, ly, boca, ojos)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k / 2, k / 2)
    ctx.translate(-520, -540)
    ctx.set_source_surface(s, 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_GOOD)
    ctx.paint_with_alpha(alpha)
    ctx.restore()


def brazo(ctx, pts, ancho=28):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    trazo(ctx, INK, ancho + 14)
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    trazo(ctx, PIEL_V, ancho)
    ctx.arc(pts[-1][0], pts[-1][1], 25, 0, TAU)
    rellena(ctx, PIEL_V, kit.SW)


def vos_trotando(ctx, x, y, k, t, look=(0, 0), boca="c", s=1.0):
    """Vos de frente trotando en el lugar; (x, y) = centro de la cabeza; coordenadas del dibujo de kit.vos."""
    if s <= 0.01:
        return
    fase = t * per(8.0)
    bob = 9 * abs(math.sin(fase))
    with en(ctx, x, y - bob * k, s):
        ctx.save()
        ctx.scale(k, k)
        ctx.translate(-260, -270)
        # piernas: una sube y la otra baja
        for i, lx in enumerate((205, 269)):
            sube = max(0.0, math.sin(fase + i * math.pi)) * 46
            rrect(ctx, lx, 640, 46, 150 - sube, 20)
            rellena(ctx, PANT_V, kit.SW)
            elipse(ctx, lx + 23 + (-8 if i == 0 else 8), 794 - sube, 40, 21)
            ctx.set_source_rgb(*INK)
            ctx.fill()
        # remera
        rrect(ctx, 158, 452, 204, 228, 72)
        rellena(ctx, REMERA_V, kit.SW)
        ctx.move_to(224, 462)
        ctx.curve_to(240, 480, 280, 480, 296, 462)
        trazo(ctx, INK, 6)
        # brazos doblados que van y vienen
        for i, (sx, hx_) in enumerate(((182, -1), (338, 1))):
            sw = math.sin(fase + i * math.pi) * 34
            brazo(ctx, [(sx, 505), (sx + hx_ * 48, 590 + sw * 0.4), (sx + hx_ * 6, 545 - sw)])
        for sx in (186, 334):
            ctx.arc(sx, 500, 30, 0, TAU)
            rellena(ctx, REMERA_V, kit.SW)
        ctx.restore()
        vos_cabeza(ctx, 0, 0, k, look=look, boca=boca)
        # gotas de sudor
        for j, (dx, dy) in enumerate(((175, -120), (-185, -70))):
            q = ((t * 1.5 + j * 0.5) % 1)
            K.gota(ctx, dx * k, (dy + 60 * q) * k, 14 * k, AGUA, alpha=0.9 * (1 - q))


def vos_panza(x, y, k):
    """Punto de la panza de Vos (centro de la remera) cuando su cabeza está en (x, y)."""
    return x, y + (585 - 270) * k


# ------------------------------------------------------------------ 1. apertura: la gotita sola, después Vos trota
T_GRASA0 = b(0, "grasa")
T_EJERCICIO = b(0, "ejercicio")
T_QUE0 = b(0, "que")
T_ELLA = b(0, "ella")
G0 = (540, 830, 165)                # la gotita del primer cuadro (x, y, r)
VOS_IN = T_EJERCICIO - 0.3          # Vos entra
VK = 1.2
VX, VY = 540, 520                   # centro de la cabeza de Vos
T_PUF = T_QUE0 + 0.15


def gotita_idle(t):
    """Rebote de la gotita del primer cuadro (cierra en el loop)."""
    f = t * per(2.4)
    yy = -26 * abs(math.sin(f))
    sq = max(0.0, 1 - abs(math.sin(f)) * 6) * 0.9
    return yy, sq


def d_apertura(ctx, u):
    t = u % TOTAL
    fondo(ctx, t)
    gx, gy, gr = G0
    yy, sq = gotita_idle(t)
    if u < 0:
        # cierre: la gotita cae desde arriba y se pone a rebotar
        q = prog(u, -TOTAL + T_ESO, 0.55, "in")
        gy_c = lerp(-300, gy, q)
        if q < 1:
            gotita(ctx, gx, gy_c, gr, t, ojos="wide", boca="o", ceja="up")
        else:
            sq2 = sq + max(0.0, 1 - (u - (-TOTAL + T_ESO + 0.55)) / 0.35) * 1.2
            gotita(ctx, gx, gy + yy, gr, t, ojos="open", boca="flat", ceja="worried", squash=sq2, sudor=1.0)
        return
    # Vos entra trotando y la gotita salta a su panza
    v_in = pop(u, VOS_IN + 0.4, 0.35)
    vis = 1.0 - prog(u, 3.9, 0.08)          # Vos no pasa de los 4 s
    if v_in > 0.01 and vis > 0.01:
        mira = (0.0, 1.2) if u >= T_PUF else (0.0, 0.3)
        with alfa(ctx, vis):
            vos_trotando(ctx, VX, VY, VK, t, look=mira, boca="o" if u >= T_PUF else "c", s=v_in)
    q = prog(u, VOS_IN + 0.1, 0.45)
    px, py = vos_panza(VX, VY, VK)
    bob = 9 * abs(math.sin(t * per(8.0))) * VK
    x = lerp(gx, px, q)
    y = lerp(gy + yy, py - 10 - bob, q)
    r = lerp(gr, 80, q)
    if u < T_PUF:
        sudor = 1.0 - q
        gotita(ctx, x, y, r, t, ojos="open" if q < 1 else "wide", boca="flat" if q < 1 else "o",
               ceja="worried" if q < 1 else "up", squash=sq * (1 - q), sudor=sudor)
    else:
        # se consume: se achica y desaparece en un puf
        k = 1 - prog(u, T_PUF, 0.25, "in")
        if k > 0.01:
            gotita(ctx, x, y, r * k, t, ojos="wide", boca="o", ceja="up")
        humo(ctx, x, y, u, T_PUF + 0.12, 0.6, 85)
        destello(ctx, x, y, 110, u, T_PUF + 0.12, 0.4)
        signo(ctx, "?", x + 10, y - 20, 210, u, T_PUF + 0.35)


def d_cierre(ctx, t):
    d_apertura(ctx, t - TOTAL)
    signo(ctx, "?", 800, 500, 200, t, T_PREGUNTA, TOTAL - 0.35)


# ------------------------------------------------------------------ 2. las tres puertas
T_DEBERIA = b(1)
T_MANERA = b(1, "manera")
T_NO1 = b(1, "no")
T_QUIZAS = b(2)
T_DESECHAS = b(2, "desechas")
T_BANO = b(2, "bano")
T_PERO2 = b(2, "pero")
T_NO2 = b(2, "no")
T_POR3 = b(3)
T_SALE3 = b(3, "sale")
T_POQUITO = b(3, "poquito")
T_TAMPOCO = b(4)
T_CONVIERTE = b(4, "convierte")
T_MUSCULO = b(4, "musculo")
T_NI = b(4, "ni")
T_CALOR = b(4, "calor")
T_COMO4 = b(4, "como")
T_MAYORIA = b(4, "mayoria")
T_MEDICOS = b(4, "medicos")
T_ENTONCES5 = b(5)
T_DONDE5 = b(5, "donde")
T_KILOS5 = b(5, "kilos")
T_POR6 = b(6)
T_LUGAR = b(6, "lugar")
T_AHORA6 = b(6, "ahora")

PX = {"bano": 200, "musculo": 540, "calor": 880}
PY, PW, PH = 800, 240, 390            # centro, ancho y alto de cada puerta
PISO = 1000
ROTULO = {"bano": "BAÑO", "musculo": "MÚSCULO", "calor": "CALOR"}
P_IN = {"bano": T_DEBERIA + 0.1, "musculo": T_DEBERIA + 0.25, "calor": T_DEBERIA + 0.4}
P_CRUZ = {"bano": T_NO2 + 0.05, "musculo": T_MUSCULO + 0.35, "calor": T_CALOR + 0.3}
P_ABRE = {
    "bano": [(T_DESECHAS - 0.2, 0.0), (T_DESECHAS + 0.3, 0.75), (T_PERO2 + 0.05, 0.75), (T_PERO2 + 0.15, 0.0)],
    "musculo": [(T_CONVIERTE, 0.0), (T_CONVIERTE + 0.3, 0.55), (T_MUSCULO + 0.2, 0.55), (T_MUSCULO + 0.3, 0.0)],
    "calor": [(T_NI + 0.3, 0.0), (T_NI + 0.6, 0.55), (T_CALOR + 0.15, 0.55), (T_CALOR + 0.25, 0.0)],
}
GOTA_X = [(T_QUIZAS + 0.05, 540), (T_QUIZAS + 0.55, PX["bano"] + 30),
          (T_TAMPOCO, PX["bano"] + 30), (T_TAMPOCO + 0.45, PX["musculo"]),
          (T_NI - 0.05, PX["musculo"]), (T_NI + 0.4, PX["calor"] - 30),
          (T_ENTONCES5 + 0.1, PX["calor"] - 30), (T_ENTONCES5 + 0.6, 540)]
SALTOS = [T_QUIZAS + 0.05, T_TAMPOCO, T_NI - 0.05, T_ENTONCES5 + 0.1]
GY, GR = 1135, 78                     # la gotita parada adelante de las puertas
CAM = [(T_DEBERIA, (1.0, 540, 860)), (T_QUIZAS + 0.1, (1.0, 540, 860)), (T_QUIZAS + 0.7, (1.28, 330, 900)),
       (T_TAMPOCO, (1.28, 330, 900)), (T_TAMPOCO + 0.5, (1.28, 540, 900)),
       (T_NI - 0.05, (1.28, 540, 900)), (T_NI + 0.45, (1.28, 750, 900)),
       (T_COMO4, (1.28, 750, 900)), (T_COMO4 + 0.5, (1.0, 540, 860)),
       (T_POR6, (1.0, 540, 860)), (T_POR6 + 0.6, (1.06, 540, 820))]


def inodoro(ctx, x, y, s):
    with en(ctx, x, y, s):
        rrect(ctx, -38, -95, 76, 55, 10)
        rellena(ctx, BLANCO, 6)
        elipse(ctx, 0, -25, 62, 20)
        rellena(ctx, BLANCO, 6)
        ctx.move_to(-56, -22)
        ctx.curve_to(-52, 40, 52, 40, 56, -22)
        rellena(ctx, BLANCO, 6)
        rrect(ctx, -22, 30, 44, 30, 6)
        rellena(ctx, BLANCO, 6)


def biceps(ctx, x, y, s, t, no=0.0):
    """Brazo que saca músculo, con cara en el bíceps; no > 0 niega con la cabeza."""
    with en(ctx, x, y, s):
        ctx.move_to(-80, 60)
        ctx.line_to(30, 60)
        ctx.line_to(40, -60)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        trazo(ctx, INK, 64)
        ctx.move_to(-80, 60)
        ctx.line_to(30, 60)
        ctx.line_to(40, -60)
        trazo(ctx, PIEL_V, 50)
        ctx.arc(42, -78, 34, 0, TAU)
        rellena(ctx, PIEL_V, 6)
        elipse(ctx, -22, 32, 52, 40)
        rellena(ctx, PIEL_V, 6)
        look = (math.sin(t * 18) * no, 0)
        carita(ctx, -22, 26, 30, 0.42, ojos="open", boca="flat" if no > 0 else "smile", look=look)


def medico(ctx, x, y, R, i, t, apunta=0.0, s=1.0):
    """Médico genérico: cabeza, guardapolvo blanco y estetoscopio."""
    if s <= 0.01:
        return
    with en(ctx, x, y, s):
        rrect(ctx, -0.95 * R, 0.8 * R, 1.9 * R, 1.5 * R, 0.5 * R)
        rellena(ctx, BATA, 7)
        ctx.move_to(0, 0.85 * R)
        ctx.line_to(0, 2.25 * R)
        trazo(ctx, INK, 5)
        ctx.move_to(-0.45 * R, 0.85 * R)
        ctx.curve_to(-0.5 * R, 1.55 * R, 0.5 * R, 1.55 * R, 0.45 * R, 0.85 * R)
        trazo(ctx, GRIS, 9)
        ctx.arc(0.0, 1.47 * R, 0.13 * R, 0, TAU)
        rellena(ctx, GRIS, 5)
        if apunta > 0.01:
            # brazo que señala hacia la derecha (la puerta del calor)
            ang = lerp(1.2, -0.35, apunta)
            x0, y0 = 0.8 * R, 1.05 * R
            x1, y1 = x0 + math.cos(ang) * 1.1 * R, y0 + math.sin(ang) * 1.1 * R
            ctx.move_to(x0, y0)
            ctx.line_to(x1, y1)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            trazo(ctx, INK, 0.36 * R + 14)
            ctx.move_to(x0, y0)
            ctx.line_to(x1, y1)
            trazo(ctx, BATA, 0.36 * R)
            ctx.arc(x1, y1, 0.17 * R, 0, TAU)
            rellena(ctx, PIELES[i % 5], 6)
        cabeza(ctx, 0, 0, R, piel=PIELES[(i + 1) % 5], pelo=PELOS[(i + 2) % 5], lentes=(i == 1),
               ojos="open", boca="grin" if apunta > 0.5 else "smile", look=(0.6, 0))


def puerta(ctx, clave, x, y, t, abre, s=1.0, cruz=0.0):
    if s <= 0.01:
        return
    with en(ctx, x, y, s):
        w, h = PW, PH
        rrect(ctx, -w / 2 - 22, -h / 2 - 22, w + 44, h + 30, 14)
        rellena(ctx, MARCO, 7)
        ctx.rectangle(-w / 2, -h / 2, w, h)
        ctx.set_source_rgb(*INTERIOR)
        ctx.fill()
        if clave == "calor" and abre > 0.05:
            K.llama(ctx, 20, h / 2 - 70, 1.1 * abre, t)
            for j in range(3):
                q = ((t * 1.3 + j / 3) % 1)
                ctx.move_to(-60 + 50 * j, h / 2 - 140 - 160 * q)
                ctx.curve_to(-40 + 50 * j, h / 2 - 190 - 160 * q, -80 + 50 * j, h / 2 - 230 - 160 * q,
                             -60 + 50 * j, h / 2 - 270 - 160 * q)
                trazo(ctx, hx("#FF8A3D"), 8, abre * (1 - q))
        # la hoja de la puerta, con bisagra a la izquierda
        k = math.cos(abre * math.pi / 2 * 0.95)
        hw = w * k
        ctx.save()
        ctx.translate(-w / 2, 0)
        ctx.move_to(0, -h / 2)
        ctx.line_to(hw, -h / 2 + 18 * (1 - k))
        ctx.line_to(hw, h / 2 - 18 * (1 - k))
        ctx.line_to(0, h / 2)
        ctx.close_path()
        rellena(ctx, PUERTA[clave], 7)
        if k > 0.25:
            ctx.save()
            ctx.translate(hw / 2, 0)
            ctx.scale(k, 1)
            if clave == "bano":
                inodoro(ctx, 0, 20, 1.0)
            elif clave == "musculo":
                biceps(ctx, 0, 10, 0.8, t, no=1.0 if t > T_MUSCULO - 0.05 else 0.0)
            else:
                K.llama(ctx, 0, 40, 0.9, t)
            ctx.restore()
            ctx.arc(hw - 30 * k, 10, 13, 0, TAU)
            rellena(ctx, AMARILLO, 5)
        ctx.restore()
        P.cartel(ctx, ROTULO[clave], 0, -h / 2 - 70, 54, s=1.0)
        if cruz > 0.01:
            cruz_roja(ctx, 0, 0, 0.75 * cruz)


def d_puertas(ctx, t):
    fondo(ctx, t)
    ctx.save()
    z, cx, cy = tramo(t, CAM)
    camara(ctx, z, cx, cy)
    # piso
    sale_tres = prog(t, T_POR6, 0.5)
    ctx.rectangle(-400, PISO + 10, 1900, 600)
    ctx.set_source_rgba(0.06, 0.09, 0.2, 0.55)
    ctx.fill()
    ctx.move_to(-400, PISO + 10)
    ctx.line_to(1500, PISO + 10)
    trazo(ctx, INK, 6, 0.6)
    for clave in ("bano", "musculo", "calor"):
        s = pop(t, P_IN[clave]) * (1 - sale_tres)
        if s <= 0.01:
            continue
        abre = tramo(t, [(0, 0.0)] + P_ABRE[clave])
        cruz = pop(t, P_CRUZ[clave], 0.3)
        dx = (PX[clave] - 540) * 0.5 * sale_tres
        golpe = 1 + 0.04 * math.sin(clamp((t - (P_CRUZ[clave] - 0.1)) / 0.25) * math.pi)
        puerta(ctx, clave, PX[clave] + dx, PY, t, abre, s * golpe, cruz)
    # agüita que se escapa por debajo de la puerta del baño
    if T_SALE3 - 0.1 <= t < T_POR6 + 0.5:
        q = prog(t, T_SALE3 - 0.1, 0.9, "out")
        a = 1 - sale_tres
        gota_agua(ctx, PX["bano"] + 70 + 70 * q, PISO + 40, 28, a=a * min(1, q * 4))
        kartel(ctx, "MUY POQUITO", PX["bano"] + 190, PISO + 120, 46, t, T_POQUITO - 0.05, T_TAMPOCO - 0.1,
               box=CREMA)
    # cuarta puerta: sin cartel, respira
    s4 = pop(t, T_LUGAR - 0.1, 0.5)
    if s4 > 0.01:
        resp = 1 + 0.035 * math.sin((t - T_LUGAR) * 2.6)
        with en(ctx, 540, PY - 10, s4 * resp):
            for j in range(10):
                ang = j * TAU / 10 + t * 0.3
                ctx.move_to(math.cos(ang) * 230, math.sin(ang) * 300)
                ctx.line_to(math.cos(ang) * 330, math.sin(ang) * 420)
                trazo(ctx, AMARILLO, 10, 0.5)
            rrect(ctx, -PW / 2 - 30, -PH / 2 - 40, PW + 60, PH + 50, 16)
            rellena(ctx, MARCO, 7)
            ctx.rectangle(-PW / 2 - 8, -PH / 2 - 18, PW + 16, PH + 18)
            ctx.set_source_rgb(*hx("#FFF4C2"))
            ctx.fill()
            rrect(ctx, -PW / 2 + 10, -PH / 2 - 4, PW - 20, PH - 6, 10)
            rellena(ctx, hx("#B98CFF"), 7)
            texto(ctx, "?", 0, -10, 230, fill=AMARILLO, sw=12)
    # la gotita
    gx = tramo(t, [(0, 540)] + GOTA_X)
    alto = sum(hop(t, ts, 0.5, 120) for ts in SALTOS)
    rebote = sum(max(0.0, 1 - abs(t - (ts + 0.5)) / 0.12) for ts in SALTOS)
    golpe_bano = hop(t, T_PERO2 + 0.05, 0.3, 50)
    gx_b = gx - (60 * prog(t, T_PERO2 + 0.05, 0.3, "out") * (1 - prog(t, T_TAMPOCO - 0.3, 0.3)))
    if t < T_TAMPOCO:
        gx = gx_b
    if T_PERO2 <= t < T_TAMPOCO:
        cara = dict(ojos="wide", boca="o", ceja="up")
    elif T_MEDICOS <= t < T_ENTONCES5 + 0.6:
        cara = dict(ojos="open", boca="flat", ceja="worried")
    elif T_ENTONCES5 + 0.6 <= t:
        cara = dict(ojos="open", boca="wavy", ceja="worried")
    else:
        cara = dict(ojos="open", boca="smile")
    if t >= T_LUGAR:
        look = (0, -1)
    elif T_DONDE5 <= t < T_LUGAR:
        look = (math.sin((t - T_DONDE5) * 7) * 1.0, -0.2)
    elif T_MANERA <= t < T_QUIZAS:
        look = (math.sin((t - T_MANERA) * 6) * 1.0, -0.3)
    else:
        look = (0, -0.5)
    gotita(ctx, gx, GY - alto - golpe_bano, GR, t, look=look, squash=rebote * 0.8,
           sudor=1.0 if T_ENTONCES5 <= t < T_LUGAR else 0.0, **cara)
    signo(ctx, "?", gx + 95, GY - 190, 120, t, T_NO1 - 0.1, T_QUIZAS + 0.1)
    for j, (dx, dy) in enumerate(((-110, -200), (110, -230))):
        signo(ctx, "?", 540 + dx, GY + dy, 110, t, T_DONDE5 + 0.15 * j, T_LUGAR)
    ctx.restore()
    # los médicos (fuera de la cámara, abajo a la izquierda)
    sm = pop(t, T_COMO4 + 0.35) * sale(t, T_ENTONCES5 + 0.2, 0.3)
    if sm > 0.01:
        for i, mx in enumerate((150, 360, 570)):
            medico(ctx, mx, 1130, 88, i, t, apunta=prog(t, T_MAYORIA, 0.3), s=sm * pop(t, T_COMO4 + 0.35 + 0.1 * i))
        kartel(ctx, "¡SE VUELVE CALOR!", 360, 960, 56, t, T_MAYORIA + 0.05, T_ENTONCES5 + 0.2, box=BLANCO)
        sello(ctx, "ERROR", 860, 1300, 84, t, T_MEDICOS + 0.25, T_ENTONCES5 + 0.2)


# ------------------------------------------------------------------ 3. la grasa está hecha de bloques
T_TU7 = b(7)
T_PIEZAS7 = b(7, "piezas")
T_JUGUETE = b(7, "juguete")
T_PARA8 = b(8)
T_DESARMA = b(8, "desarma")
T_CON9 = b(9)
T_ARMA = b(9, "arma")
T_AGUA = b(9, "agua")
T_GAS9 = b(9, "gas")
T_A10 = b(10)
T_VA10 = b(10, "va")
GB = (540, 800, 235)
AGUA_POS = (300, 1010, 62)
GAS_POS = (690, 770, 165)
_rb = random.Random(11)
DESTINO = [(_rb.random() < 0.22) for _ in BLOQUES]     # True -> al agua; el resto al gas


def pos_bloque(t, i):
    """Posición, tamaño, rotación y alfa del bloque i después de desarmarse."""
    bx, by, ci, ang, dist, rot = BLOQUES[i]
    gx, gy, gr = GB
    x0, y0 = gx + bx * gr, gy + by * gr
    q = prog(t, T_DESARMA - 0.05, 0.6, "out")
    d = dist * 280 * q
    x1 = x0 + math.cos(ang) * d + 14 * math.sin(t * 2 + i)
    y1 = y0 + math.sin(ang) * d * 0.8 + 14 * math.cos(t * 1.7 + i)
    r1 = rot * q + 0.2 * math.sin(t * 1.5 + i) * q
    s = 0.4 * gr
    # se juntan en el agua o en el gas
    qa = prog(t, T_ARMA - 0.1 + 0.02 * (i % 10), 0.7, "inout")
    if qa > 0:
        if DESTINO[i]:
            tx, ty = AGUA_POS[0] + (i % 3 - 1) * 20, AGUA_POS[1] - 10
        else:
            tx = GAS_POS[0] + math.cos(i * 1.7) * 120
            ty = GAS_POS[1] + math.sin(i * 1.7) * 60
        x1, y1 = lerp(x1, tx, qa), lerp(y1, ty, qa)
        s = lerp(s, s * 0.45, qa)
    a = 1.0
    if DESTINO[i]:
        a = 1 - prog(t, T_AGUA - 0.15, 0.2)
    else:
        a = 1 - prog(t, T_GAS9 - 0.15, 0.2)
    return x1, y1, s, r1, a, COL_BLOQ[ci]


def d_bloques(ctx, t):
    fondo(ctx, t)
    gx, gy, gr = GB
    f = t * per(2.4)
    yy = -14 * abs(math.sin(f))
    if t < T_DESARMA - 0.05:
        bl = prog(t, T_PIEZAS7 - 0.1, 0.6)
        studs = prog(t, T_JUGUETE, 0.35)
        bump_ = 1 + 0.06 * math.sin(clamp((t - T_JUGUETE) / 0.3) * math.pi)
        temb = 4 * math.sin(t * 40) * prog(t, T_PARA8, 0.3)
        gotita(ctx, gx + temb, gy + yy, gr * bump_, t, bloques=bl, studs=studs,
               ojos="wide" if t >= T_PARA8 else "open", boca="o" if t >= T_PARA8 else "smile",
               ceja="up" if t >= T_PARA8 else None)
        destello(ctx, gx + 150, gy - 300, 90, t, T_JUGUETE, 0.45)
        return
    # se desarma
    humo(ctx, gx, gy, t, T_DESARMA - 0.05, 0.5, 140)
    for i in range(len(BLOQUES)):
        x, y, s, r, a, col = pos_bloque(t, i)
        bloque(ctx, x, y, s, col, rot=r, studs=1.0, a=a)
    # el agua y el gas
    sale_agua = prog(t, T_VA10 - 0.1, 0.6, "in")
    ga = pop(t, T_AGUA - 0.1, 0.4)
    gota_agua(ctx, AGUA_POS[0] - 80 * sale_agua, AGUA_POS[1] + 700 * sale_agua, AGUA_POS[2] * max(ga, 0.001),
              ojos="happy", boca="smile", a=1 - sale_agua)
    gs = pop(t, T_GAS9 - 0.1, 0.45)
    if gs > 0.01:
        sube = prog(t, T_VA10 + 0.2, 1.0, "in")
        x = lerp(GAS_POS[0], 540, prog(t, T_A10, 0.5))
        y = GAS_POS[1] - 900 * sube
        look = (math.sin((t - T_A10) * 6), -0.4) if T_A10 <= t else (0, 0)
        nube_gas(ctx, x, y, GAS_POS[2] * gs, t, look=look, boca="o" if t >= T_A10 else "smile")
        kartel(ctx, "CO2", x + 190, y + 150, 56, t, T_GAS9 + 0.15, T_A10 + 0.2, box=BLANCO)
        signo(ctx, "?", x - 210, y - 150, 150, t, T_A10 + 0.1)


# ------------------------------------------------------------------ 4. sale por tu boca (corte seco)
T_SALE11 = b(11)
T_BOCA11 = b(11, "boca")


def boca_grande(ctx, cx, cy, abre):
    """Primer plano de una boca (no es Vos): nariz arriba, labios y dientes."""
    ctx.set_source_rgb(*PIEL_V)
    ctx.paint()
    # nariz
    for sx in (-1, 1):
        elipse(ctx, cx + sx * 70, cy - 420, 38, 24)
        ctx.set_source_rgb(*PIEL2_V)
        ctx.fill()
    ctx.move_to(cx - 150, cy - 420)
    ctx.curve_to(cx - 150, cy - 520, cx + 150, cy - 520, cx + 150, cy - 420)
    trazo(ctx, INK, 8)
    # mejillas
    for sx in (-1, 1):
        elipse(ctx, cx + sx * 360, cy - 120, 90, 50)
        ctx.set_source_rgba(*hx("#FF8FA8"), 0.5)
        ctx.fill()
    ry = 60 + 150 * abre
    # labios
    elipse(ctx, cx, cy, 330, ry + 70)
    rellena(ctx, LABIO, 9)
    elipse(ctx, cx, cy, 270, ry)
    ctx.set_source_rgb(*BOCA_OSC)
    ctx.fill()
    ctx.save()
    elipse(ctx, cx, cy, 270, ry)
    ctx.clip()
    elipse(ctx, cx, cy + ry * 0.95, 190, ry * 0.5)
    ctx.set_source_rgb(*LENGUA)
    ctx.fill()
    for j in range(-3, 3):
        rrect(ctx, cx + j * 62 + 4, cy - ry - 8, 56, 62, 12)
        rellena(ctx, BLANCO, 5)
    ctx.restore()
    elipse(ctx, cx, cy, 270, ry)
    trazo(ctx, INK, 9)


def d_boca(ctx, t):
    cx, cy = 540, 900
    abre = prog(t, T_SALE11 - 0.05, 0.3, "out")
    boca_grande(ctx, cx, cy, abre)
    q = prog(t, T_SALE11 + 0.25, 0.9, "out")
    if q > 0:
        nube_gas(ctx, cx, cy - 40 - 120 * q, 60 + 230 * q, t, ojos="happy", boca="grin", a=min(1, q * 3))
    destello(ctx, cx, cy - 200, 260, t, T_BOCA11, 0.45)
    kartel(ctx, "CO2", 840, 470, 70, t, T_BOCA11 + 0.05, box=BLANCO)


# ------------------------------------------------------------------ 5. la persona que respira (no es Vos)
T_CADA12 = b(12)
T_EXHALAS12 = b(12, "exhalas")
T_PEDACITO = b(12, "pedacito")
T_GRASA12 = b(12, "grasa")
T_ENTONCES13 = b(13)
T_RAPIDO = b(13, "rapido")
T_ADELGAZA = b(13, "adelgaza")
T_NO14 = b(14)
T_SOLO14 = b(14, "solo")
T_GAS14 = b(14, "gas")
T_FABRICO = b(14, "fabrico")
T_SI15 = b(15)
T_MAREAS = b(15, "mareas")
T_PARA16 = b(16)
T_SOLTAR16 = b(16, "soltar")
T_MOVERTE = b(16, "moverte")

PER = (470, 610, 150)          # cabeza de la persona (x, y, R)
PIEL_P = PIELES[2]
PELO_P = PELOS[1]
REMERA_P = VERDE_R
BOCA_P = (PER[0], PER[1] + 0.08 * PER[2] + 0.4 * PER[2])     # dónde está la boca
PANZA = (PER[0], PER[1] + 2.75 * PER[2])
MED = (880, 820, 330)           # medidor de gas: x, y de arriba, alto

# exhalaciones: (t, lleva bloque)
EXH = ([(T_CADA12 - 0.25, False), (T_EXHALAS12 - 0.05, True), (T_PEDACITO - 0.15, True)]
       + [(T_ENTONCES13 + 0.25 + 0.3 * k, True) for k in range(7)]
       + [(T_NO14 + 0.05 + 0.3 * k, False) for k in range(10)]
       + [(T_SI15 + 0.1 + 0.3 * k, False) for k in range(4)]
       + [(T_SOLTAR16 - 0.2 + 0.45 * k, True) for k in range(4)])


def gas_nivel(t):
    """Cuánto gas fabricado hay para soltar (medidor)."""
    return tramo(t, [(T_ENTONCES13, 0.8), (T_NO14 + 0.1, 0.8), (T_FABRICO + 0.1, 0.0), (T_PARA16 + 0.2, 0.0),
                     (T_MOVERTE + 0.3, 0.9)])


def espiral(ctx, x, y, r, rot):
    ctx.arc(x, y, r, 0, TAU)
    rellena(ctx, BLANCO, 5)
    ctx.move_to(x, y)
    for k in range(1, 40):
        a = rot + k * 0.45
        rr = r * 0.9 * k / 40
        ctx.line_to(x + math.cos(a) * rr, y + math.sin(a) * rr)
    trazo(ctx, INK, 5)


def estrellita(ctx, x, y, r, rot):
    ctx.move_to(x + r * math.cos(rot), y + r * math.sin(rot))
    for k in range(1, 10):
        rr = r if k % 2 == 0 else r * 0.45
        a = rot + k * TAU / 10
        ctx.line_to(x + rr * math.cos(a), y + rr * math.sin(a))
    ctx.close_path()
    rellena(ctx, AMARILLO, 5)


def d_persona(ctx, t):
    fondo(ctx, t)
    hx_, hy, R = PER
    trota = prog(t, T_PARA16, 0.3)
    fase = t * per(8.0)
    bob = 12 * abs(math.sin(fase)) * trota
    mareo = prog(t, T_SI15, 0.3) * (1 - prog(t, T_PARA16, 0.3))
    rot = 0.12 * math.sin(t * 3.2) * mareo
    rapido = T_ENTONCES13 <= t < T_PARA16
    exh = [te for te, _ in EXH if te <= t < te + (0.25 if rapido and te < T_PARA16 else 0.5)]
    boca = "o" if exh else ("wavy" if mareo > 0.5 else "smile")
    ctx.save()
    ctx.translate(0, -bob)
    with en(ctx, hx_, hy + 2 * R, 1.0, rot):
        # cuerpo
        rrect(ctx, -1.25 * R, -1.15 * R, 2.5 * R, 2.6 * R, 0.55 * R)
        rellena(ctx, REMERA_P, 7)
        # brazos: quietos, o corriendo
        for sx in (-1, 1):
            sw = math.sin(fase + (sx > 0) * math.pi) * 40 * trota
            x0, y0 = sx * 1.15 * R, -0.85 * R
            pts = [(x0, y0), (x0 + sx * 0.35 * R, y0 + 0.75 * R + sw * 0.4),
                   (x0 + sx * (0.15 - 0.2 * trota) * R, y0 + (1.35 - 0.6 * trota) * R - sw)]
            ctx.move_to(*pts[0])
            for p in pts[1:]:
                ctx.line_to(*p)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            trazo(ctx, INK, 0.26 * R + 14)
            ctx.move_to(*pts[0])
            for p in pts[1:]:
                ctx.line_to(*p)
            trazo(ctx, REMERA_P if False else PIEL_P, 0.26 * R)
            ctx.arc(*pts[-1], 0.16 * R, 0, TAU)
            rellena(ctx, PIEL_P, 6)
        # la grasa de la panza: se achica con cada bloque que sale
        sueltos = sum(1 for te, con in EXH if con and te - 0.3 <= t)
        gr = 0.42 * R * (1 - 0.035 * sueltos)
        gotita(ctx, 0, 0.55 * R, gr, t, ojos="open", boca="smile" if not exh else "o")
    cabeza(ctx, hx_, hy, R, piel=PIEL_P, pelo=PELO_P, ojos="dot" if mareo > 0.5 else "open",
           boca=boca, look=(0.5, 0) if not mareo else (0, 0), rubor=True)
    if mareo > 0.5:
        for sx in (-1, 1):
            espiral(ctx, hx_ + sx * 0.3 * R, hy + 0.08 * R, 0.17 * R, t * 9 * sx)
        for k in range(4):
            a = t * 3 + k * TAU / 4
            estrellita(ctx, hx_ + math.cos(a) * 1.25 * R, hy - 0.95 * R + math.sin(a) * 0.28 * R, 30 * mareo,
                       t * 4 + k)
    if trota > 0.5:
        for j in range(3):
            q = ((t * 1.5 + j / 3) % 1)
            K.gota(ctx, hx_ + (1.15 if j % 2 else -1.1) * R, hy - 0.3 * R + 70 * q, 16, AGUA, alpha=1 - q)
    ctx.restore()
    # bloques que suben de la panza a la boca y salen con el aire
    for te, con in EXH:
        if not con:
            continue
        q = clamp((t - (te - 0.3)) / 0.3)
        if 0 < q < 1:
            x = lerp(PANZA[0], BOCA_P[0], q)
            y = lerp(PANZA[1], BOCA_P[1], ease(q, "inout")) - bob
            bloque(ctx, x, y, 34, GRASA, rot=q * 3)
    for te, con in EXH:
        d = 0.5 if not (T_ENTONCES13 <= te < T_PARA16) else 0.45
        soplido(ctx, BOCA_P[0] + 0.5 * PER[2], BOCA_P[1] - bob, t, te, d, dx=1.0,
                s=1.3 if T_ENTONCES13 <= te < T_PARA16 else 1.7, con_bloque=con)
    destello(ctx, BOCA_P[0] + 250, BOCA_P[1] - 40, 90, t, T_PEDACITO + 0.15, 0.45)
    # medidor de gas
    sm = pop(t, T_SOLO14 - 0.1) * sale(t, T_MOVERTE + 0.9)
    if sm > 0.01:
        medidor(ctx, MED[0], MED[1], MED[2], gas_nivel(t), GAS2, s=sm)
        kartel(ctx, "GAS", MED[0], MED[1] - 60, 54, t, T_SOLO14 - 0.1, T_MOVERTE + 0.9, box=BLANCO)
        sello(ctx, "VACÍO", MED[0], MED[1] + MED[2] / 2, 52, t, T_FABRICO + 0.2, T_PARA16 + 0.1, rot=-14)
    kartel(ctx, "¿ADELGAZA?", 540, 300, 76, t, T_ADELGAZA - 0.05, T_NO14 + 0.3)
    cruz_roja(ctx, 540, 300, 0.7 * pop(t, T_NO14, 0.25) * sale(t, T_SOLO14 + 0.6))
    kartel(ctx, "MAREO", 540, 300, 70, t, T_MAREAS, T_PARA16 + 0.1, box=BLANCO)
    if t >= T_MOVERTE:
        tilde(ctx, 220, 330, pop(t, T_MOVERTE + 0.05))


# ------------------------------------------------------------------ 6. de cada 10 kilos, más de 8 se exhalan
T_DE17 = b(17)
T_10 = b(17, "10")
T_KILOS17 = b(17, "kilos")
T_MAS17 = b(17, "mas")
T_8 = b(17, "8")
T_EXHALAS17 = b(17, "exhalas")
T_ESO = b(18)
T_PREGUNTA = b(18, "pregunta")
PESAS = [(170 + 185 * (k % 5), 720 + 250 * (k // 5)) for k in range(10)]


def pesa(ctx, x, y, s, t, a=1.0):
    """Pesa de 1 kilo de grasa (amarilla), con manija."""
    if s <= 0.01 or a <= 0.01:
        return
    with en(ctx, x, y, s), alfa(ctx, a):
        ctx.arc(0, -62, 34, math.pi, 0)
        trazo(ctx, INK, 28)
        ctx.arc(0, -62, 34, math.pi, 0)
        trazo(ctx, GRASA2, 14)
        rrect(ctx, -72, -55, 144, 120, 34)
        rellena(ctx, GRASA, 7)
        texto(ctx, "1 KG", 0, 8, 40, fill=INK, stroke=None)


def d_pesas(ctx, t):
    fondo(ctx, t)
    kartel(ctx, "10 KILOS", 540, 430, 80, t, T_10 - 0.05, T_MAS17)
    for k, (x, y) in enumerate(PESAS):
        s = pop(t, T_10 - 0.05 + 0.045 * k, 0.3)
        if k < 8:
            # se vuelve nube de gas y sube
            qc = prog(t, T_8 - 0.15 + 0.04 * k, 0.25)
            sube = prog(t, T_EXHALAS17 + 0.05 * k, 1.2, "in")
            pesa(ctx, x, y, s * (1 - qc), t)
            if qc > 0:
                nube_gas(ctx, x, y - 1300 * sube, 62 * qc, t + k, ojos="happy", boca="smile", bloquitos=False)
        else:
            qw = prog(t, T_8 - 0.15 + 0.04 * k, 0.25)
            pesa(ctx, x, y, s * (1 - qw), t)
            if qw > 0:
                gota_agua(ctx, x, y + 10, 46 * qw, ojos="open", boca="smile")
    kartel(ctx, "¡8,4 DE 10!", 540, 1260, 86, t, T_8 - 0.05)


# ------------------------------------------------------------------ escenas
ESCENAS = [
    (0.0, d_apertura),
    (T_DEBERIA, d_puertas),
    (T_TU7, d_bloques),
    (T_SALE11, d_boca),
    (T_CADA12, d_persona),
    (T_DE17, d_pesas),
    (T_ESO, d_cierre),
]
XF = 0.18
CORTES_SECOS = {T_SALE11}


def punch(t, t0, d=0.3, amp=0.05):
    return 1 + amp * (1 - ease(clamp((t - t0) / d), "out"))


def escena(t):
    return max(k for k, (t0, _) in enumerate(ESCENAS) if t >= t0)


def capa(ctx, fn, t):
    ctx.save()
    fn(ctx, t)
    ctx.restore()


def componer(ctx, t):
    i = escena(t)
    t0, fn = ESCENAS[i]
    dt = t - t0
    sin_punch = i == len(ESCENAS) - 1          # el cierre termina igual al inicio
    if i > 0 and dt < XF and t0 not in CORTES_SECOS:
        capa(ctx, ESCENAS[i - 1][1], t)
        ctx.save()
        ctx.push_group()
        if not sin_punch:
            zoom(ctx, punch(t, t0))
        fn(ctx, t)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(clamp(dt / XF))
        ctx.restore()
        return
    if i > 0 and not sin_punch:
        zoom(ctx, punch(t, t0))
    fn(ctx, t)


CAPS = motor.Captions(WORDS, {"size": 76, "y": 1500, "max_palabras": 3, "max_letras": 18})


def cuadro(t):
    s, ctx = lienzo()
    try:
        componer(ctx, min(t, TOTAL))
    except Exception as e:
        raise RuntimeError(f"falló el cuadro en t={t:.3f}: {e}") from e
    im = Image.fromarray(a_rgb(s))
    CAPS.draw(im, t)
    return im


# ------------------------------------------------------------------ sonido (solo golpes cortos)
def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    # apertura
    ev(VOS_IN, "whoosh", 0.3)
    ev(VOS_IN + 0.55, "plop", 0.35)
    ev(T_PUF + 0.12, "pop", 0.45)
    # puertas
    for clave in ("bano", "musculo", "calor"):
        ev(P_IN[clave], "pop", 0.3)
        ev(P_CRUZ[clave] - 0.1, "golpe", 0.45)
        ev(P_CRUZ[clave], "clunk", 0.35)
    for ts in SALTOS:
        ev(ts + 0.48, "plop", 0.25)
    ev(T_POQUITO - 0.05, "tick", 0.2, f=1400, d=0.04)
    ev(T_COMO4 + 0.35, "pop", 0.35)
    ev(T_MEDICOS + 0.25, "clunk", 0.45)
    ev(T_DONDE5, "pop", 0.3)
    ev(T_LUGAR - 0.1, "whoosh", 0.35)
    ev(T_LUGAR + 0.2, "ding", 0.3)
    # bloques
    for j in range(8):
        ev(T_PIEZAS7 - 0.1 + 0.07 * j, "tick", 0.13, f=900 + 70 * j, d=0.03)
    ev(T_JUGUETE, "ding", 0.3)
    ev(T_DESARMA - 0.05, "golpe", 0.45)
    ev(T_DESARMA, "whoosh", 0.35)
    ev(T_ARMA - 0.1, "whoosh", 0.3)
    ev(T_AGUA - 0.1, "plop", 0.4)
    ev(T_GAS9 - 0.1, "pop", 0.45)
    ev(T_A10 + 0.1, "pop", 0.3)
    # boca
    ev(T_SALE11, "golpe", 0.4)
    ev(T_SALE11 + 0.25, "whoosh", 0.45)
    ev(T_BOCA11, "ding", 0.3)
    # persona
    for te, con in EXH:
        ev(te, "whoosh", 0.12 if T_ENTONCES13 <= te < T_PARA16 else 0.22)
        if con:
            ev(te - 0.3, "tick", 0.12, f=1200, d=0.03)
    ev(T_ADELGAZA - 0.05, "pop", 0.35)
    ev(T_NO14, "golpe", 0.45)
    ev(T_FABRICO + 0.2, "clunk", 0.4)
    ev(T_MAREAS, "boing", 0.35)
    ev(T_MOVERTE + 0.05, "ding", 0.35)
    # pesas
    for k in range(10):
        ev(T_10 - 0.05 + 0.045 * k, "tick", 0.15, f=900 + 50 * k, d=0.03)
    for k in range(10):
        ev(T_8 - 0.15 + 0.04 * k, "pop", 0.18)
    ev(T_8 - 0.05, "ding", 0.3)
    ev(T_EXHALAS17, "whoosh", 0.35)
    # cierre
    ev(T_ESO + 0.5, "plop", 0.4)
    ev(T_PREGUNTA, "pop", 0.3)
    return E


def pista_efectos():
    n = int((TOTAL + 3) * SR)
    mix = np.zeros(n, np.float32)
    for t, k, v, kw in eventos():
        x = K.snd(k, **kw) * v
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
           str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(cuadro(f / FPS).tobytes())
    p.stdin.close()
    p.wait()
    return out


def render(salida, hilos=2):
    fb = int(math.ceil(TOTAL * FPS))
    tmp = tempfile.mkdtemp(prefix="render_", dir=AQUI)
    k = hilos * 3
    bounds = [round(fb * i / k) for i in range(k + 1)]
    segs = [(bounds[i], bounds[i + 1], os.path.join(tmp, f"seg{i:02d}.mp4")) for i in range(k)]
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
                    "-filter_complex", "[1:a][2:a]amix=inputs=2:normalize=0:duration=first,"
                    "alimiter=limit=0.89:level=false[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{TOTAL:.3f}",
                    salida], check=True)
    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))
    os.rmdir(tmp)


def hoja(tiempos, salida, cols=5):
    """Hoja de fotogramas: miniaturas con su segundo, para revisar antes del render."""
    tw, th = 270, 480
    filas = math.ceil(len(tiempos) / cols)
    im = Image.new("RGB", (cols * tw, filas * th), (0, 0, 0))
    d = ImageDraw.Draw(im)
    for k, t in enumerate(tiempos):
        x, y = (k % cols) * tw, (k // cols) * th
        im.paste(cuadro(t).resize((tw, th), Image.LANCZOS), (x, y))
        d.rectangle((x, y, x + 78, y + 24), fill=(0, 0, 0))
        d.text((x + 5, y + 5), f"{t:.2f}", fill=(255, 255, 0))
    im.save(salida)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fotos")
    ap.add_argument("--hoja", help="segundos separados por coma; arma una hoja de miniaturas")
    ap.add_argument("--dir", default=os.path.join(AQUI, "fotos"))
    ap.add_argument("--nombre", default="hoja.png")
    ap.add_argument("--salida", default=os.path.join(ROOT, "salidas", "adonde_va_la_grasa.mp4"))
    ap.add_argument("--hilos", type=int, default=2)
    ap.add_argument("--probar", action="store_true", help="dibuja 1 de cada 6 cuadros para cazar errores")
    a = ap.parse_args()
    if a.probar:
        for f in range(0, int(TOTAL * FPS), 6):
            cuadro(f / FPS)
        pista_efectos()
        print("sin errores")
        return
    if a.hoja:
        os.makedirs(a.dir, exist_ok=True)
        hoja([float(x) for x in a.hoja.split(",")], os.path.join(a.dir, a.nombre))
        print("hoja en", os.path.join(a.dir, a.nombre))
        return
    if a.fotos:
        os.makedirs(a.dir, exist_ok=True)
        for ts in a.fotos.split(","):
            t = float(ts)
            cuadro(t).save(os.path.join(a.dir, f"f_{t:06.2f}.png"))
        print("fotos en", a.dir)
        return
    os.makedirs(os.path.dirname(a.salida), exist_ok=True)
    render(a.salida, a.hilos)
    print("listo:", a.salida, f"{TOTAL:.1f}s")


if __name__ == "__main__":
    main()
