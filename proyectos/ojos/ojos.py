"""Short "¿Por qué nunca ves tus ojos moverse?" — animación procedural (armazón de voz.py).

Estilo del canal: fondo azul con puntos, cosas con cara (el cerebro, el sol) y subtítulos palabra por palabra.
Vos sale solo en la apertura (en el espejo) y el cierre vuelve al primer cuadro para el loop.

Hilo que se repite: el negro. Cada vez que los ojos se mueven, la imagen se corta.

    python proyectos/ojos/ojos.py --hoja 0,3,6      # hoja de fotogramas -> proyectos/ojos/fotos/hoja.png
    python proyectos/ojos/ojos.py --probar
    python proyectos/ojos/ojos.py                   # render -> salidas/por_que_nunca_ves_tus_ojos_moverse.mp4
"""
import argparse
import functools
import io
import json
import math
import os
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
from pantalla import (AMARILLO, BLANCO, INK, a_rgb, cartel, clamp, ease, hx, lerp, lienzo,  # noqa: E402
                      pop, prog, rrect, texto)
from picante import carita, fondo_azul  # noqa: E402
from tierra import (CREMA, ROJO, VERDE, alfa, cruz_roja, destello, elipse, en, kartel, rellena, sale, sello,  # noqa: E402
                    signo, sol, tilde, trazo, velo, zoom)
from bostezo import PELOS, PIELES, cabeza, torso  # noqa: E402

W, H, FPS, SR = 1080, 1920, 30, 48000
TAU = 2 * math.pi

NARRACION = [
    "Nunca en tu vida viste tus propios ojos moverse.",            # b0
    "Mírate al espejo y pasa de un ojo al otro.",                  # b1
    "En el reflejo, siguen clavados.",                             # b2
    "Pero quien te mira, sí los ve moverse.",                      # b3
    "No pasa solo en el espejo.",                                  # b4
    "Te está pasando ahora, mientras miras este video.",           # b5
    "Mira este punto.",                                            # b6
    "Ahora este.",                                                 # b7
    "Ese es uno de los movimientos más rápidos de tu cuerpo.",     # b8
    "Lo haces unas 3 veces por segundo.",                          # b9
    "Si lo vieras, sería un manchón, como una foto movida.",       # b10
    "Tu cerebro no te deja verlo.",                                # b11
    "Corta la imagen.",                                            # b12
    "Por un instante, estás ciego.",                               # b13
    "Desde que empezó este video, ya te pasó decenas de veces.",   # b14
    "Por eso no ves tus ojos moverse.",                            # b15
    "Justo en ese momento, no ves nada.",                          # b16
    "Pero entonces, ¿por qué no ves todo con agujeros negros?",    # b17
    "Porque tu cerebro rellena el hueco.",                         # b18
    "Agarra lo que ves al llegar y lo pega hacia atrás.",          # b19
    "Te muestra algo antes de haberlo visto.",                     # b20
    "Con los parpadeos, el apagón es más largo.",                  # b21
    "Parpadeas unas 15 veces por minuto y nunca ves el negro.",    # b22
    "Sumándolos, pasas una de cada 10 horas despierto a oscuras.", # b23
    "Te quedas ciego todo el día, y por eso",                      # b24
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


def hablando(t, desde=0.0, hasta=1e9):
    if not (desde <= t < hasta):
        return 0
    for k, w in enumerate(FLAT):
        if w["start"] + 0.03 <= t < w["end"] - 0.03:
            return 1 + (k % 2)
    return 0


# ------------------------------------------------------------------ colores
KF = 60 * round(14 * TOTAL / 60) / (14 * TOTAL)      # el fondo de puntos cierra justo en el loop
MADERA = hx("#B8662B")
MADERA2 = hx("#8E4A1C")
VIDRIO = hx("#BFE6FF")
VIDRIO2 = hx("#86C8F0")
IRIS = hx("#3D8BFF")
IRIS2 = hx("#1F5FCC")
PIEL_V = hx(kit.P["piel"])
PIEL_A = PIELES[2]
NEGRO = hx("#05070D")
ROJO_YT = hx("#FF2D2D")
GRIS = hx("#C9D1DE")
GRIS2 = hx("#8D97A8")
CIELO = hx("#8FD3FF")
PASTO = hx("#46C281")
PASTO2 = hx("#2E9E5E")
PUNTO_R = hx("#FF3B3B")
PUNTO_A = hx("#3D8BFF")
PELICULA = hx("#1E1E26")


def per(f):
    """Frecuencia angular parecida a f que da vueltas enteras en TOTAL (para que el loop cierre)."""
    return TAU * max(1, round(f * TOTAL / TAU)) / TOTAL


def fondo(ctx, t, oscuro=0.0):
    fondo_azul(ctx, t * KF)
    if oscuro > 0:
        ctx.set_source_rgba(0.027, 0.043, 0.11, oscuro)
        ctx.paint()


def negro(ctx, a=1.0):
    if a > 0.001:
        ctx.set_source_rgba(*NEGRO, a)
        ctx.paint()


def deriva(ctx, t, t0, t1, z0=1.0, z1=1.07, cx=540, cy=860):
    zoom(ctx, lerp(z0, z1, ease(clamp((t - t0) / max(t1 - t0, 1e-3)), "inout")), cx, cy)


def jitter(t, amp, f=37.0, seed=0.0):
    return amp * (math.sin(t * f + seed) + 0.6 * math.sin(t * f * 1.7 + 2 * seed))


def mirada(t, saltos, d=0.07):
    """Posición de la mirada: saltos = [(t, valor), ...]; cada cambio dura d (rapidísimo)."""
    v = saltos[0][1]
    moviendo = 0.0
    for k in range(1, len(saltos)):
        tk, vk = saltos[k]
        if t < tk:
            break
        q = clamp((t - tk) / d)
        prev = saltos[k - 1][1]
        if isinstance(v, tuple):
            v = tuple(lerp(a, c, ease(q, "inout")) for a, c in zip(prev, vk))
        else:
            v = lerp(prev, vk, ease(q, "inout"))
        moviendo = 1.0 if q < 1 else 0.0
    return v, moviendo


# ------------------------------------------------------------------ Vos (solo la cabeza, en el espejo)
VOS_BOCAS = {"c": "smile", "m": "mid", "o": "o"}


@functools.lru_cache(maxsize=None)
def vos_cabeza_surface(lq, boca="c"):
    body = kit.head(eyes="open", brows="neutral", mouth_kind=VOS_BOCAS[boca], look=(lq / 4, 0))
    png = cairosvg.svg2png(bytestring=kit.svg(520, 520, body).encode(), output_width=1040, output_height=1040)
    return cairo.ImageSurface.create_from_png(io.BytesIO(png))


def vos_cabeza(ctx, x, y, k, look=0.0, boca="c", alpha=1.0, rot=0.0):
    """Cabeza de Vos centrada en (x, y); k = 1 es el dibujo a 520 (radio de la cara 172)."""
    if alpha <= 0.01:
        return
    lq = int(round(clamp(look, -1.5, 1.5) * 4))
    s = vos_cabeza_surface(lq, boca)
    ctx.save()
    ctx.translate(x, y)
    if rot:
        ctx.rotate(rot)
    ctx.scale(k / 2, k / 2)
    ctx.translate(-520, -540)
    ctx.set_source_surface(s, 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_GOOD)
    ctx.paint_with_alpha(alpha)
    ctx.restore()


def vos_ojo(x, y, k, lado):
    """Centro de un ojo de Vos (lado -1 izquierdo, 1 derecho) en la pantalla."""
    ex = kit.EYE_L if lado < 0 else kit.EYE_R
    return x + (ex - 260) * k, y + (kit.EYE_Y - 270) * k


# ------------------------------------------------------------------ espejo
def espejo(ctx, x, y, rx, ry, contenido=None, oscuro=0.0, brillo_t=0.0):
    """Espejo ovalado de pared con marco de madera. contenido(ctx) dibuja el reflejo (clip al vidrio)."""
    # adorno de arriba
    ctx.arc(x, y - ry - 34, 34, 0, TAU)
    rellena(ctx, MADERA, 8)
    ctx.arc(x, y - ry - 34, 14, 0, TAU)
    rellena(ctx, AMARILLO, 5)
    # marco
    elipse(ctx, x, y, rx + 42, ry + 42)
    rellena(ctx, MADERA, 9)
    elipse(ctx, x, y, rx + 24, ry + 24)
    trazo(ctx, MADERA2, 6)
    # vidrio
    ctx.save()
    elipse(ctx, x, y, rx, ry)
    ctx.clip()
    g = cairo.LinearGradient(x - rx, y - ry, x + rx, y + ry)
    g.add_color_stop_rgb(0, *VIDRIO)
    g.add_color_stop_rgb(1, *VIDRIO2)
    ctx.set_source(g)
    ctx.paint()
    if contenido:
        ctx.save()
        contenido(ctx)
        ctx.restore()
    # brillos diagonales
    off = (brillo_t * per(0.25 * TAU) / TAU) % 1.0
    for k, (dx, w) in enumerate(((-0.55, 46), (-0.3, 20))):
        cx = x + rx * (dx + 0.15 * math.sin(off * TAU))
        ctx.move_to(cx - 260, y + ry)
        ctx.line_to(cx - 260 + w, y + ry)
        ctx.line_to(cx + 260 + w, y - ry)
        ctx.line_to(cx + 260, y - ry)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.28)
        ctx.fill()
    if oscuro > 0:
        negro(ctx, oscuro)
    ctx.restore()
    elipse(ctx, x, y, rx, ry)
    trazo(ctx, INK, 9)


# ------------------------------------------------------------------ el ojo grande
def ojo_path(ctx, hw=230, hh=150):
    ctx.move_to(-hw, 0)
    ctx.curve_to(-hw * 0.52, -hh * 1.13, hw * 0.52, -hh * 1.13, hw, 0)
    ctx.curve_to(hw * 0.52, hh * 1.13, -hw * 0.52, hh * 1.13, -hw, 0)
    ctx.close_path()


def ojo(ctx, x, y, s=1.0, look=(0.0, 0.0), parpado=0.0, moviendo=0.0, desde=None, ceja=0.0, a=1.0, piel=PIEL_V,
        mancha=0.0):
    """Ojo grande con pestañas. look en -1..1; parpado 0 abierto, 1 cerrado; moviendo dibuja la estela."""
    if s <= 0.01 or a <= 0.01:
        return
    lx, ly = look
    with en(ctx, x, y, s), alfa(ctx, a):
        # piel alrededor
        elipse(ctx, 0, 0, 300, 215)
        rellena(ctx, piel, 9)
        # ceja
        ctx.move_to(-190, -205 - 30 * ceja)
        ctx.curve_to(-90, -265 - 30 * ceja, 90, -265 - 30 * ceja, 190, -215 - 10 * ceja)
        trazo(ctx, INK, 30)
        ojo_path(ctx)
        rellena(ctx, BLANCO, 11)
        ctx.save()
        ojo_path(ctx)
        ctx.clip()
        ix, iy = lx * 118, ly * 52
        if moviendo > 0 and desde is not None:
            fx, fy = desde[0] * 118, desde[1] * 52
            for j in range(6):
                q = j / 6
                ctx.arc(lerp(fx, ix, q), lerp(fy, iy, q), 92, 0, TAU)
                ctx.set_source_rgba(*IRIS, 0.12 * moviendo)
                ctx.fill()
        if mancha > 0:
            for j in range(9):
                dx = (j - 4) * 34 * mancha
                ctx.arc(ix + dx, iy, 92, 0, TAU)
                ctx.set_source_rgba(*IRIS, 0.16)
                ctx.fill()
        else:
            ctx.arc(ix, iy, 92, 0, TAU)
            g = cairo.RadialGradient(ix - 20, iy - 25, 10, ix, iy, 92)
            g.add_color_stop_rgb(0, *hx("#6FB0FF"))
            g.add_color_stop_rgb(1, *IRIS2)
            ctx.set_source(g)
            ctx.fill_preserve()
            trazo(ctx, INK, 6)
            ctx.arc(ix, iy, 44, 0, TAU)
            ctx.set_source_rgb(*INK)
            ctx.fill()
            ctx.arc(ix - 28, iy - 30, 18, 0, TAU)
            ctx.set_source_rgb(*BLANCO)
            ctx.fill()
        # párpado
        if parpado > 0.01:
            yb = lerp(-180, 175, parpado)
            ctx.rectangle(-260, -200, 520, yb + 200)
            ctx.set_source_rgb(*piel)
            ctx.fill()
            ctx.move_to(-240, yb - 60)
            ctx.curve_to(-120, yb + 10, 120, yb + 10, 240, yb - 60)
            trazo(ctx, INK, 10)
        ctx.restore()
        ojo_path(ctx)
        trazo(ctx, INK, 11)
        # pestañas sobre el borde del párpado
        yb = lerp(-150, 150, parpado) if parpado > 0.01 else None
        for j in range(5):
            u = -0.6 + 0.3 * j
            px = 230 * u
            if yb is None:
                py = -150 * 1.13 * 0.75 * (1 - u * u) - 10
            else:
                py = yb - 20 + 30 * u * u
            ctx.move_to(px, py)
            ctx.line_to(px * 1.18, py - 48)
            trazo(ctx, INK, 11)


# ------------------------------------------------------------------ cerebro con cara
def cerebrito(ctx, x, y, s, t, ojos="open", boca="grin", ceja="angry", look=(0, 0), brillo=0.0):
    if s <= 0.01:
        return
    P.cerebro(ctx, x, y, s, brillo=brillo)
    carita(ctx, x - 10 * s, y - 10 * s, 120 * s, 1.5 * s, ojos=ojos, boca=boca, ceja=ceja, look=look, rubor=True)


def bracito(ctx, x0, y0, x1, y1, s=1.0, mano=True):
    mx, my = (x0 + x1) / 2, min(y0, y1) - 40 * s
    ctx.move_to(x0, y0)
    ctx.curve_to(mx, my, mx, my, x1, y1)
    trazo(ctx, INK, 26 * s)
    ctx.move_to(x0, y0)
    ctx.curve_to(mx, my, mx, my, x1, y1)
    trazo(ctx, hx("#FF9EBB"), 15 * s)
    if mano:
        ctx.arc(x1, y1, 22 * s, 0, TAU)
        rellena(ctx, hx("#FF9EBB"), 7 * s)


def interruptor(ctx, x, y, s, on):
    """Interruptor de luz: on 1 = arriba (verde), 0 = abajo (rojo)."""
    with en(ctx, x, y, s):
        rrect(ctx, -95, -150, 190, 300, 34)
        rellena(ctx, CREMA, 9)
        rrect(ctx, -42, -95, 84, 190, 20)
        rellena(ctx, hx("#D9CDB4"), 6)
        ang = lerp(0.45, -0.45, on)
        col = (lerp(ROJO[0], VERDE[0], on), lerp(ROJO[1], VERDE[1], on), lerp(ROJO[2], VERDE[2], on))
        with en(ctx, 0, 0, 1.0, 0):
            yy = -70 * math.sin(-ang) * 1.0
            rrect(ctx, -32, -12 - 60 * (on - 0.5) * 2 - 30, 64, 84, 18)
            rellena(ctx, col, 7)
        for sy in (-1, 1):
            ctx.arc(0, sy * 122, 9, 0, TAU)
            rellena(ctx, GRIS2, 4)


# ------------------------------------------------------------------ paisajito (para la foto movida y los agujeros)
def paisaje_dibujo(ctx, w, h, t=0.0):
    ctx.rectangle(0, 0, w, h)
    g = cairo.LinearGradient(0, 0, 0, h)
    g.add_color_stop_rgb(0, *hx("#6CC4FF"))
    g.add_color_stop_rgb(1, *hx("#CDEFFF"))
    ctx.set_source(g)
    ctx.fill()
    sol(ctx, w * 0.78, h * 0.25, h * 0.13, t)
    elipse(ctx, w * 0.25, h * 0.92, w * 0.62, h * 0.42)
    rellena(ctx, PASTO, 7)
    elipse(ctx, w * 0.85, h * 0.98, w * 0.55, h * 0.36)
    rellena(ctx, PASTO2, 7)
    # casita
    hx0, hy0, hw, hh = w * 0.14, h * 0.5, w * 0.24, h * 0.24
    rrect(ctx, hx0, hy0, hw, hh, 10)
    rellena(ctx, hx("#FFE3B3"), 7)
    ctx.move_to(hx0 - 22, hy0 + 4)
    ctx.line_to(hx0 + hw / 2, hy0 - hh * 0.62)
    ctx.line_to(hx0 + hw + 22, hy0 + 4)
    ctx.close_path()
    rellena(ctx, ROJO, 7)
    rrect(ctx, hx0 + hw * 0.38, hy0 + hh * 0.45, hw * 0.24, hh * 0.55, 6)
    rellena(ctx, MADERA, 6)
    # árbol
    tx, ty = w * 0.6, h * 0.66
    rrect(ctx, tx - 16, ty - 10, 32, h * 0.2, 8)
    rellena(ctx, MADERA, 6)
    for dx, dy, r in ((-40, -60, 62), (40, -60, 62), (0, -110, 70)):
        ctx.arc(tx + dx, ty + dy, r, 0, TAU)
        rellena(ctx, PASTO2, 7)


@functools.lru_cache(maxsize=None)
def paisaje_surface(w, h):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(s)
    paisaje_dibujo(c, w, h, 0.0)
    return s


def paisaje(ctx, x, y, w, h, mancha=0.0, r=30):
    """Paisaje en un recuadro de w x h centrado en (x, y); mancha = barrido horizontal (foto movida)."""
    s = paisaje_surface(int(w), int(h))
    ctx.save()
    rrect(ctx, x - w / 2, y - h / 2, w, h, r)
    ctx.clip()
    if mancha <= 0.01:
        ctx.set_source_surface(s, x - w / 2, y - h / 2)
        ctx.paint()
    else:
        n = 14
        ctx.set_source_surface(s, x - w / 2, y - h / 2)
        ctx.paint()
        for j in range(n):
            dx = (j / (n - 1) - 0.5) * 2 * 150 * mancha
            ctx.set_source_surface(s, x - w / 2 + dx, y - h / 2)
            ctx.paint_with_alpha(0.22)
    ctx.restore()
    rrect(ctx, x - w / 2, y - h / 2, w, h, r)
    trazo(ctx, INK, 9)


# ------------------------------------------------------------------ 1. apertura: el espejo y Vos
T_MIRATE = b(1)
T_PASA = b(1, "pasa")
T_OTRO = b(1, "otro")
T_REFLEJO = b(2, "reflejo")
T_CLAVADOS = b(2, "clavados")
EX, EY, ERX, ERY = 540, 830, 330, 440       # espejo
VK = 1.45                                   # escala de Vos en el espejo
VCX, VCY = 540, 850


def d_apertura(ctx, u):
    t = u % TOTAL
    fondo(ctx, t)
    hab = hablando(t, 0, T_MIRATE) if u >= 0 else 0
    bob = 8 * math.sin(t * per(2.2))

    def reflejo(c):
        vos_cabeza(c, VCX, VCY + bob, VK, look=0.0, boca="c" if hab == 0 else ("m" if hab == 1 else "o"),
                   rot=0.02 * math.sin(t * per(1.7)))

    espejo(ctx, EX, EY, ERX, ERY, reflejo, brillo_t=t)
    # "?" del primer cuadro (también en el cierre)
    q_out = sale(u, T_PASA - 0.2, 0.25) if u >= 0 else 1.0
    if q_out > 0.01:
        with alfa(ctx, q_out):
            signo(ctx, "?", EX + ERX + 20, EY - ERY + 60, 230, t * per(6) / 6, -10)
    if u >= 0:
        # la mira que salta de un ojo al otro (lo que hacés vos), los ojos del reflejo quedan clavados
        if T_PASA - 0.1 <= u:
            lado = -1 if int((u - T_PASA) / 0.55) % 2 == 0 else 1
            ox, oy = vos_ojo(VCX, VCY + bob, VK, lado)
            a = pop(u, T_PASA - 0.1, 0.25)
            ctx.arc(ox, oy, 82, 0, TAU)
            trazo(ctx, AMARILLO, 12, a)
            ctx.arc(ox, oy, 82, 0, TAU)
            ctx.set_dash([18, 14])
            trazo(ctx, INK, 4, a)
            ctx.set_dash([])
        if u >= T_CLAVADOS - 0.05:
            for lado in (-1, 1):
                ox, oy = vos_ojo(VCX, VCY + bob, VK, lado)
                # chinches clavadas arriba de cada ojo
                s_ = pop(u, T_CLAVADOS - 0.05 + 0.08 * (lado > 0), 0.25)
                with en(ctx, ox + 40, oy - 90, s_):
                    ctx.move_to(0, 0)
                    ctx.line_to(-28, 42)
                    trazo(ctx, GRIS2, 8)
                    ctx.arc(0, 0, 26, 0, TAU)
                    rellena(ctx, ROJO, 6)
            sello(ctx, "CLAVADOS", 540, 1345, 92, u, T_CLAVADOS)


def d_cierre(ctx, t):
    d_apertura(ctx, t - TOTAL)


# ------------------------------------------------------------------ 2. quien te mira sí los ve moverse
T_PERO3 = b(3)
T_QUIEN = b(3, "quien")
T_SI3 = b(3, "si")
T_MOVERSE3 = b(3, "moverse")
SALTOS_VOS = [(0, -1.4)] + [(T_SI3 - 0.3 + 0.42 * k, 1.4 if k % 2 == 0 else -1.4) for k in range(12)]


def d_amigo(ctx, t):
    fondo(ctx, t)
    q = prog(t, T_PERO3, 0.45)
    # el espejo se va a la izquierda y queda chico, con los ojos clavados
    x = lerp(EX, 250, q)
    y = lerp(EY, 560, q)
    k = lerp(1.0, 0.42, q)
    bob = 8 * math.sin(t * 2.2)

    def reflejo(c):
        with en(c, x, y, k):
            vos_cabeza(c, (VCX - EX), (VCY - EY) + bob, VK, look=0.0)

    with en(ctx, x, y, 1.0):
        pass
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    ctx.translate(-EX, -EY)
    espejo(ctx, EX, EY, ERX, ERY, lambda c: vos_cabeza(c, VCX, VCY + bob, VK, look=0.0), brillo_t=t)
    ctx.restore()
    # Vos de verdad, de frente, con los ojos que se mueven rapidísimo
    lv, mov = mirada(t, SALTOS_VOS, d=0.08)
    vx, vy, vk = 640, 1010, 1.05
    s_v = pop(t, T_PERO3 + 0.1, 0.35)
    if s_v > 0.01:
        vos_cabeza(ctx, vx, vy, vk * s_v, look=lv)
        if mov and t >= T_SI3 - 0.3:
            for lado in (-1, 1):
                ox, oy = vos_ojo(vx, vy, vk, lado)
                P.texto  # noqa
                for j in range(3):
                    yy = oy - 26 + 26 * j
                    ctx.move_to(ox - 60, yy)
                    ctx.line_to(ox + 60, yy)
                    trazo(ctx, BLANCO, 6, 0.8)
    # el amigo que mira, abajo a la derecha
    s_a = pop(t, T_QUIEN - 0.1, 0.35)
    if s_a > 0.01:
        ax, ay = lerp(1250, 900, ease(clamp((t - T_QUIEN + 0.1) / 0.35), "out")), 1240
        torso(ctx, ax, ay, 130, hx("#7A5CFF"))
        cabeza(ctx, ax, ay, 130, piel=PIEL_A, pelo=PELOS[1], look=(-0.8 + 0.3 * lv / 1.4, -0.3),
               ojos="wide" if t >= T_SI3 else "open", boca="o" if t >= T_SI3 else "smile")
    signo(ctx, "!", 900, 1030, 170, t, T_SI3 - 0.05)
    if t >= T_MOVERSE3 - 0.1:
        tilde(ctx, 250 + 180, 560 + 200, pop(t, T_MOVERSE3 + 0.25, 0.3) * 0.0)
        cruz_roja(ctx, 250, 560 + ERY * 0.42 + 70, pop(t, T_MOVERSE3, 0.3) * 0.9)
        tilde(ctx, 640, 1010 - 290, pop(t, T_MOVERSE3, 0.3) * 1.1)


# ------------------------------------------------------------------ 3. no pasa solo en el espejo: te pasa ahora
T_NO4 = b(4)
T_TE5 = b(5)
T_AHORA5 = b(5, "ahora")
T_MIRAS = b(5, "miras")
TEL = (540, 1020, 0.42)
# la mirada va de palabra en palabra de los subtítulos del celular
SALTOS_TEL = [(0, (0.0, 0.0))] + [(T_TE5 + 0.34 * k, ((-0.9, 0.7), (0.0, 0.75), (0.9, 0.7))[k % 3])
                                  for k in range(14)]


def mini_video(c, t):
    """Lo que se ve en el celular: este mismo video (el espejo, la barra y los subtítulos)."""
    fondo_azul(c, t * KF)
    espejo(c, 540, 760, 260, 340, lambda cc: vos_cabeza(cc, 540, 780, 1.1), brillo_t=t)
    rrect(c, 120, 1330, 840, 120, 30)
    rellena(c, BLANCO, 8)
    texto(c, "ESTE VIDEO", 540, 1392, 80, fill=INK, stroke=None)
    # barra de progreso
    frac = clamp(t / TOTAL)
    rrect(c, 60, 1800, 960, 22, 11)
    c.set_source_rgba(1, 1, 1, 0.35)
    c.fill()
    rrect(c, 60, 1800, 960 * frac, 22, 11)
    c.set_source_rgb(*ROJO_YT)
    c.fill()
    c.arc(60 + 960 * frac, 1811, 22, 0, TAU)
    c.set_source_rgb(*ROJO_YT)
    c.fill()


def d_ahora(ctx, t):
    fondo(ctx, t)
    # el espejo chico se tacha y se va
    q = prog(t, T_NO4, 0.3)
    s_e = 0.42 * (1 - prog(t, T_TE5 - 0.1, 0.3, "in"))
    if s_e > 0.01:
        ctx.save()
        ctx.translate(lerp(250, 540, q), lerp(560, 820, q))
        ctx.scale(s_e * lerp(1, 1.5, q), s_e * lerp(1, 1.5, q))
        ctx.translate(-EX, -EY)
        espejo(ctx, EX, EY, ERX, ERY, lambda c: vos_cabeza(c, VCX, VCY, VK), brillo_t=t)
        ctx.restore()
        if t >= b(4, "solo"):
            cruz_roja(ctx, 540, 820 + 330, pop(t, b(4, "solo"), 0.3) * 1.2 * s_e / 0.42)
    # el celular con este video, y tus ojos que lo leen
    s_t = pop(t, T_TE5 - 0.1, 0.4)
    if s_t > 0.01:
        cx, cy, s = TEL
        y_in = lerp(1900, cy, ease(clamp((t - T_TE5 + 0.1) / 0.4), "out"))
        P.telefono(ctx, cx, y_in, s, lambda c: mini_video(c, t), t)
        look, mov = mirada(t, SALTOS_TEL, d=0.06)
        for sx in (-1, 1):
            ojo(ctx, 540 + sx * 205, 330, 0.62, look=look)
        kartel(ctx, "AHORA", 540, 548, 80, t, T_AHORA5 - 0.05, box=AMARILLO, rot=-4)


# ------------------------------------------------------------------ 4. mira este punto. ahora este.
T_MIRA6 = b(6)
T_PUNTO6 = b(6, "punto")
T_AHORA7 = b(7)
T_ESTE7 = b(7, "este")
PR = (250, 820)
PA = (830, 820)


def punto(ctx, x, y, col, s, t):
    if s <= 0.01:
        return
    for k in range(2):
        ph = ((t * 1.3) + 0.5 * k) % 1.0
        ctx.arc(x, y, (90 + 120 * ph) * s, 0, TAU)
        trazo(ctx, col, 8, (1 - ph) * 0.7)
    ctx.arc(x, y, 80 * s, 0, TAU)
    rellena(ctx, col, 10)
    ctx.arc(x - 24 * s, y - 26 * s, 20 * s, 0, TAU)
    ctx.set_source_rgba(1, 1, 1, 0.6)
    ctx.fill()


def d_puntos(ctx, t):
    fondo(ctx, t, oscuro=0.55)
    rojo_s = pop(t, T_MIRA6, 0.3) * (0.0 if t >= T_ESTE7 else 1.0)
    punto(ctx, *PR, PUNTO_R, rojo_s, t)
    if t >= T_ESTE7:
        punto(ctx, *PA, PUNTO_A, pop(t, T_ESTE7, 0.12), t)


# ------------------------------------------------------------------ 5. uno de los movimientos más rápidos
T_ESE8 = b(8)
T_MOVS = b(8, "movimientos")
T_RAPIDOS = b(8, "rapidos")
T_CUERPO8 = b(8, "cuerpo")
SALTOS_8 = [(0, (-1.0, 0.0)), (T_ESE8 + 0.15, (1.0, 0.0)), (T_MOVS + 0.1, (-1.0, 0.0)), (T_RAPIDOS - 0.05, (1.0, 0.0)),
            (T_CUERPO8 + 0.05, (-1.0, 0.0)), (T_CUERPO8 + 0.5, (1.0, 0.0))]
OJ = (540, 650, 1.35)


def d_rapido(ctx, t):
    fondo(ctx, t)
    deriva(ctx, t, T_ESE8, b(9), 1.0, 1.05, 540, 800)
    (lx, ly), mov = mirada(t, SALTOS_8, d=0.08)
    prev = (-lx, 0)
    x, y, s = OJ
    ojo(ctx, x, y, s * pop(t, T_ESE8 - 0.05, 0.3), look=(lx, ly), moviendo=mov, desde=prev)
    if mov:
        P.texto(ctx, "", 0, 0, 10)
        from tierra import lineas_velocidad
        lineas_velocidad(ctx, x + 120 * lx * s, y, 200, t, n=4, sep=40, a=0.9, ang=0 if lx > 0 else math.pi)
    frac = lerp(0.1, 1.02, prog(t, T_MOVS, T_RAPIDOS - T_MOVS + 0.2, "out"))
    velo(ctx, 540, 1230, 210, frac, "MÁX" if t >= T_RAPIDOS - 0.05 else "", s=pop(t, T_MOVS - 0.15, 0.3),
         temblor=prog(t, T_RAPIDOS, 0.2), t=t, unidad="VELOCIDAD", rojo=prog(t, T_RAPIDOS, 0.2))


# ------------------------------------------------------------------ 6. tres veces por segundo
T_LO9 = b(9)
T_3 = b(9, "3")
T_SEGUNDO9 = b(9, "segundo")
POS3 = [(-1.0, -0.2), (1.0, 0.25), (0.1, -0.5)]
SALTOS_9 = [(0, (1.0, 0.0))] + [(T_LO9 + 0.2 + k / 3, POS3[k % 3]) for k in range(int((b(10) - T_LO9) * 3) + 2)]


def d_tres(ctx, t):
    fondo(ctx, t)
    (lx, ly), mov = mirada(t, SALTOS_9, d=0.06)
    x, y, s = OJ
    ojo(ctx, x, y, s, look=(lx, ly), moviendo=mov, desde=(0, 0))
    # contador de saltos con tres rayitas por segundo
    if t >= T_3 - 0.05:
        kartel(ctx, "3 POR SEGUNDO", 540, 1180, 96, t, T_3 - 0.05, box=AMARILLO, rot=-3)
        n_salto = int((t - (T_LO9 + 0.2)) * 3)
        for j in range(3):
            on = (n_salto % 3) >= j
            ctx.arc(540 + (j - 1) * 120, 1340, 34, 0, TAU)
            rellena(ctx, AMARILLO if on else GRIS2, 7)


# ------------------------------------------------------------------ 7. un manchón, como una foto movida
T_SI10 = b(10)
T_MANCHON = b(10, "manchon")
T_FOTO = b(10, "foto")
T_MOVIDA = b(10, "movida")
FX, FY, FW, FH = 540, 820, 760, 560


def polaroid(ctx, x, y, w, h, mancha, rot, rotulo, t):
    with en(ctx, x, y, 1.0, rot):
        rrect(ctx, -w / 2 - 40, -h / 2 - 40, w + 80, h + 190, 18)
        rellena(ctx, CREMA, 9)
        paisaje(ctx, 0, 0, w, h, mancha=mancha, r=8)
        if rotulo > 0.01:
            texto(ctx, "FOTO MOVIDA", 0, h / 2 + 80, 70, fill=ROJO, stroke=None, alpha=rotulo)


def d_mancha(ctx, t):
    fondo(ctx, t)
    m = prog(t, T_MANCHON - 0.15, 0.35)
    rot = math.radians(lerp(0, -6, prog(t, T_FOTO - 0.1, 0.4)))
    polaroid(ctx, FX, FY, FW, FH, m, rot, prog(t, T_MOVIDA - 0.05, 0.3), t)
    # el ojo chiquito arriba, que se mueve justo cuando la foto se mancha
    (lx, ly), mov = mirada(t, [(0, (-1.0, 0)), (T_MANCHON - 0.15, (1.0, 0))], d=0.3)
    ojo(ctx, 540, 330, 0.5, look=(lx, ly), moviendo=mov, desde=(-1, 0))


# ------------------------------------------------------------------ 8. tu cerebro no te deja verlo; corta la imagen
T_TU11 = b(11)
T_DEJA = b(11, "deja")
T_CORTA = b(12)
T_IMAGEN = b(12, "imagen")
T_POR13 = b(13)
T_CIEGO13 = b(13, "ciego")
CB = (420, 760, 1.25)
SW_ = (850, 820, 0.9)


def d_cerebro(ctx, t):
    fondo(ctx, t)
    cx, cy, s = CB
    sx, sy, ss = SW_
    on = 1.0 - prog(t, T_CORTA + 0.1, 0.12, "in")
    # el paisaje chico arriba: lo que estás viendo
    s_p = pop(t, T_TU11, 0.3)
    paisaje(ctx, 540, 300, 520 * s_p + 1, 300 * s_p + 1, r=20)
    kartel(ctx, "VISTA", sx, sy - 220, 56, t, T_TU11 + 0.2, box=BLANCO)
    interruptor(ctx, sx, sy, ss * pop(t, T_TU11 + 0.1, 0.3), on)
    # brazo del cerebro hacia el interruptor
    reach = prog(t, T_DEJA, 0.4)
    hx1 = lerp(cx + 150 * s, sx - 10, reach)
    hy1 = lerp(cy + 40 * s, sy + lerp(-60, 60, 1 - on) * ss, reach)
    bracito(ctx, cx + 170 * s, cy + 20 * s, hx1, hy1, s=1.0)
    cerebrito(ctx, cx, cy + 6 * math.sin(t * 3), s, t, ojos="open", boca="grin", ceja="angry",
              look=(0.6, 0.1) if t < T_CORTA else (0.0, 0.0))
    # se corta la imagen: negro total
    negro(ctx, prog(t, T_IMAGEN - 0.05, 0.12))


def d_ciego(ctx, t):
    negro(ctx, 1.0)
    # apenas un brillito de los ojos que se cierran, nada más
    a = 0.35 * (1 - prog(t, T_POR13 + 0.3, 0.6))
    if a > 0.01:
        for sx in (-1, 1):
            elipse(ctx, 540 + sx * 160, 820, 70, 8)
            ctx.set_source_rgba(1, 1, 1, a)
            ctx.fill()


# ------------------------------------------------------------------ 9. desde que empezó este video, decenas de veces
T_DESDE = b(14)
T_YA14 = b(14, "ya")
T_DECENAS = b(14, "decenas")
BAR = (90, 990, 880)          # x0, x1, y


def d_barra(ctx, t):
    fondo(ctx, t)
    x0, x1, y = BAR
    frac = clamp(t / TOTAL)
    s_in = pop(t, T_DESDE - 0.1, 0.35)
    with en(ctx, 540, y, s_in):
        ctx.translate(-540, -y)
        rrect(ctx, x0, y - 22, x1 - x0, 44, 22)
        rellena(ctx, hx("#3A4266"), 8)
        rrect(ctx, x0, y - 22, (x1 - x0) * frac, 44, 22)
        ctx.set_source_rgb(*ROJO_YT)
        ctx.fill()
        # cada corte de imagen: una rayita negra en la barra (unas tres por segundo)
        q = prog(t, T_YA14, T_DECENAS - T_YA14 + 0.3, "inout")
        n = int(q * frac * TOTAL * 3)
        for k in range(n):
            xx = x0 + (x1 - x0) * frac * (k + 0.5) / max(1, frac * TOTAL * 3)
            ctx.move_to(xx, y - 22)
            ctx.line_to(xx, y + 22)
            trazo(ctx, NEGRO, 2.6)
        ctx.arc(x0 + (x1 - x0) * frac, y, 34, 0, TAU)
        rellena(ctx, ROJO_YT, 7)
        mm = int(t // 60)
        ss = int(t % 60)
        texto(ctx, f"{mm}:{ss:02d}", x0 + (x1 - x0) * frac, y - 90, 64, fill=BLANCO, sw=10)
        texto(ctx, "0:00", x0 + 10, y + 90, 50, fill=GRIS, stroke=None, ax=0.0)
    # el ojo arriba que parpadea a negro en cada corte
    ph = ((t - T_YA14) * 3) % 1.0 if t >= T_YA14 else 1.0
    look = (math.sin(t * 7.3) * 0.9, 0.2)
    ojo(ctx, 540, 450, 0.75 * s_in, look=look)
    if ph < 0.12:
        rrect(ctx, 540 - 240, 450 - 170, 480, 340, 40)
        ctx.set_source_rgba(*NEGRO, 0.92)
        ctx.fill()
    kartel(ctx, "DECENAS DE VECES", 540, 1150, 82, t, T_DECENAS - 0.05, box=AMARILLO, rot=-3)


# ------------------------------------------------------------------ 10. por eso no ves tus ojos moverse
T_POR15 = b(15)
T_JUSTO = b(16)
T_NADA = b(16, "nada")
SALTOS_15 = [(0, -1.2)] + [(T_POR15 + 0.35 + 0.62 * k, 1.2 if k % 2 == 0 else -1.2) for k in range(10)]


def ojos_cara(c, x, y, k, look):
    """Primer plano de unos ojos (banda de piel con dos ojos y cejas), para el reflejo."""
    rrect(c, x - 420 * k, y - 210 * k, 840 * k, 420 * k, 120 * k)
    rellena(c, PIEL_V, 8 * k)
    for sx in (-1, 1):
        ox = x + sx * 190 * k
        c.move_to(ox - 110 * k, y - 130 * k)
        c.curve_to(ox - 40 * k, y - 175 * k, ox + 40 * k, y - 175 * k, ox + 110 * k, y - 140 * k)
        trazo(c, INK, 22 * k)
        elipse(c, ox, y, 110 * k, 80 * k)
        rellena(c, BLANCO, 8 * k)
        c.save()
        elipse(c, ox, y, 110 * k, 80 * k)
        c.clip()
        c.arc(ox + look * 55 * k, y + 6 * k, 46 * k, 0, TAU)
        rellena(c, IRIS, 6 * k)
        c.arc(ox + look * 55 * k, y + 6 * k, 22 * k, 0, TAU)
        c.set_source_rgb(*INK)
        c.fill()
        c.arc(ox + look * 55 * k - 14 * k, y - 8 * k, 9 * k, 0, TAU)
        c.set_source_rgb(*BLANCO)
        c.fill()
        c.restore()


def d_espejo_negro(ctx, t):
    fondo(ctx, t)
    deriva(ctx, t, T_POR15, b(17), 1.0, 1.06, 540, 820)
    # en el espejo los ojos cambian de lugar, pero justo mientras se mueven el vidrio queda negro
    look, mov = mirada(t, SALTOS_15, d=0.12)
    osc = 0.0
    for tk, _ in SALTOS_15[1:]:
        if tk - 0.02 <= t < tk + 0.12:
            osc = 1.0
    espejo(ctx, EX, EY, ERX, ERY, lambda c: ojos_cara(c, EX, EY, 0.72, look), oscuro=osc, brillo_t=t)
    if t >= T_NADA - 0.1:
        sello(ctx, "NO VES NADA", 540, 1360, 80, t, T_NADA - 0.05)


# ------------------------------------------------------------------ 11. ¿por qué no ves todo con agujeros negros?
T_PERO17 = b(17)
T_QUE17 = b(17, "que")
T_AGUJEROS = b(17, "agujeros")
HOYOS = [(0.22, 0.30), (0.7, 0.22), (0.45, 0.6), (0.82, 0.7), (0.15, 0.75), (0.58, 0.38), (0.33, 0.88),
         (0.9, 0.45), (0.05, 0.5), (0.65, 0.85)]


def d_agujeros(ctx, t):
    fondo(ctx, t)
    w, h = 880, 1060
    x, y = 540, 820
    paisaje(ctx, x, y, w, h, r=40)
    if t >= T_AGUJEROS - 0.2:
        ctx.save()
        rrect(ctx, x - w / 2, y - h / 2, w, h, 40)
        ctx.clip()
        for k, (fx, fy) in enumerate(HOYOS):
            t0 = T_AGUJEROS - 0.2 + 0.07 * k
            on = ((t - t0) * 3 + 0.37 * k) % 1.0 < 0.55
            s_ = pop(t, t0, 0.2)
            if s_ > 0.01 and on:
                elipse(ctx, x - w / 2 + fx * w, y - h / 2 + fy * h, 95 * s_, 80 * s_)
                ctx.set_source_rgb(*NEGRO)
                ctx.fill()
        ctx.restore()
    signo(ctx, "?", 870, 330, 260, t, T_QUE17 - 0.1)


# ------------------------------------------------------------------ 12. rellena el hueco: lo pega hacia atrás
T_PORQUE = b(18)
T_RELLENA = b(18, "rellena")
T_HUECO = b(18, "hueco")
T_AGARRA = b(19)
T_LLEGAR = b(19, "llegar")
T_PEGA = b(19, "pega")
T_ATRAS = b(19, "atras")
T_TE20 = b(20)
T_ANTES = b(20, "antes")
T_VISTO = b(20, "visto")
CINTA_Y = 980
CU = [(220, "A"), (540, "H"), (860, "B")]     # cuadros de la cinta
CW, CH = 280, 330


def cuadro_cinta(ctx, x, y, kind, a=1.0):
    rrect(ctx, x - CW / 2, y - CH / 2, CW, CH, 18)
    if kind == "H":
        ctx.set_source_rgb(*NEGRO)
        ctx.fill()
        return
    ctx.set_source_rgb(*hx("#EAF6FF"))
    ctx.fill()
    col = PUNTO_R if kind == "A" else PUNTO_A
    ctx.arc(x, y, 70, 0, TAU)
    rellena(ctx, col, 8, a=a)


def d_cinta(ctx, t):
    fondo(ctx, t)
    # la cinta de película
    rrect(ctx, -40, CINTA_Y - 250, 1160, 500, 0)
    rellena(ctx, PELICULA, 8)
    for k in range(14):
        for sy in (-1, 1):
            rrect(ctx, -10 + k * 82, CINTA_Y + sy * 212 - 16, 44, 32, 8)
            ctx.set_source_rgb(*hx("#D9DEE8"))
            ctx.fill()
    for x, kind in CU:
        cuadro_cinta(ctx, x, CINTA_Y, kind)
    # etiquetas
    kartel(ctx, "SALIDA", 220, CINTA_Y + 330, 52, t, T_PORQUE + 0.1, box=BLANCO)
    kartel(ctx, "VIAJE", 540, CINTA_Y + 330, 52, t, T_PORQUE + 0.25, box=GRIS)
    kartel(ctx, "LLEGADA", 860, CINTA_Y + 330, 52, t, T_LLEGAR - 0.05, box=AMARILLO)
    if T_HUECO - 0.1 <= t < T_PEGA:
        signo(ctx, "?", 540, CINTA_Y - 20, 180, t, T_HUECO - 0.1, col=AMARILLO)
    # el cerebro arriba con dos bracitos: agarra el cuadro de la derecha y lo estira hacia atrás
    cx, cy, s = 540, 380, 0.8
    q = prog(t, T_PEGA - 0.1, T_ATRAS - T_PEGA + 0.4, "inout")
    agarra = prog(t, T_AGARRA, 0.4)
    # la copia del cuadro B que viaja hacia el hueco
    if agarra > 0.01:
        bx = lerp(860, 540, q)
        by = CINTA_Y - lerp(0, 40, agarra) * (1 - q)
        cuadro_cinta(ctx, bx, by, "B")
        rrect(ctx, bx - CW / 2, by - CH / 2, CW, CH, 18)
        trazo(ctx, AMARILLO, 10, agarra)
        suelta = 1 - prog(t, T_ATRAS + 0.3, 0.3)
        if suelta > 0.01:
            with alfa(ctx, suelta):
                bracito(ctx, cx + 120 * s, cy + 60 * s, bx + 40, by - CH / 2 + 10, s=1.0)
        if 0.05 < q < 0.98:
            P.flecha(ctx, bx + 160, CINTA_Y - 230, bx - 120, CINTA_Y - 230, t, color=BLANCO, w=14, curva=0.0)
    cerebrito(ctx, cx, cy + 5 * math.sin(t * 3), s, t, ojos="open", boca="smile" if q > 0.95 else "grin",
              ceja=None if q > 0.95 else "angry", look=(0.7, 0.4) if q < 0.5 else (-0.4, 0.5))
    # te muestra algo antes de haberlo visto: el ojo recién llega, y la imagen ya estaba
    if t >= T_TE20 - 0.1:
        s_o = pop(t, T_TE20 - 0.1, 0.3)
        ox = lerp(220, 860, prog(t, T_ANTES - 0.1, 0.9, "inout"))
        ojo(ctx, ox, CINTA_Y - 345, 0.3 * s_o, look=(1.0, 0.0))
        sello(ctx, "¡YA ESTABA!", 540, CINTA_Y + 40, 64, t, T_VISTO - 0.05, rot=-6)


# ------------------------------------------------------------------ 13. con los parpadeos, el apagón es más largo
T_CON21 = b(21)
T_PARPADEOS = b(21, "parpadeos")
T_APAGON = b(21, "apagon")
T_LARGO = b(21, "largo")


def parpadeo_k(t, t0, d=0.32):
    if not (t0 <= t < t0 + d):
        return 0.0
    q = (t - t0) / d
    return math.sin(math.pi * q) ** 0.6


def d_parpadeo(ctx, t):
    fondo(ctx, t)
    k = parpadeo_k(t, T_PARPADEOS + 0.1, 0.4) + parpadeo_k(t, T_LARGO + 0.1, 0.5)
    ojo(ctx, 540, 560, 1.15, look=(0.0, 0.1), parpado=min(1.0, k))
    # dos barras negras: el corte del movimiento y el del parpadeo
    for j, (lab, largo, t0) in enumerate((("MOVIMIENTO", 0.12, T_APAGON - 0.05), ("PARPADEO", 0.62, T_APAGON + 0.15))):
        y = 1080 + j * 190
        a = pop(t, t0, 0.3)
        if a <= 0.01:
            continue
        texto(ctx, lab, 110, y - 62, 52, fill=BLANCO, sw=9, ax=0.0, alpha=a)
        crece = prog(t, t0 + (0.0 if j == 0 else T_LARGO - T_APAGON - 0.15), 0.4, "out")
        rrect(ctx, 110, y - 30, 860, 60, 16)
        rellena(ctx, hx("#3A4266"), 6, a=a)
        if crece > 0.01:
            rrect(ctx, 110, y - 30, max(30, 860 * largo * crece), 60, 16)
            ctx.set_source_rgba(*NEGRO, a)
            ctx.fill()


# ------------------------------------------------------------------ 14. 15 veces por minuto y nunca ves el negro
T_PARPADEAS = b(22)
T_15 = b(22, "15")
T_NUNCA22 = b(22, "nunca")
T_NEGRO22 = b(22, "negro")


def d_quince(ctx, t):
    fondo(ctx, t)
    # el ojo parpadea varias veces
    k = 0.0
    for j in range(6):
        k = max(k, parpadeo_k(t, T_PARPADEAS + 0.1 + 0.55 * j, 0.3))
    ojo(ctx, 540, 440, 0.85, look=(0.3 * math.sin(t * 2), 0.1), parpado=k)
    kartel(ctx, "15 POR MINUTO", 540, 775, 86, t, T_15 - 0.05, box=AMARILLO, rot=-3)
    # los negros que el cerebro borra
    if t >= T_NUNCA22 - 0.2:
        cx, cy = 540, 1010
        for j in range(5):
            x = 150 + j * 195
            a = pop(t, T_NUNCA22 - 0.2 + 0.08 * j, 0.25)
            borrado = prog(t, T_NEGRO22 + 0.05 + 0.07 * j, 0.25)
            if a > 0.01 and borrado < 0.99:
                rrect(ctx, x - 70, cy - 90, 140, 180, 16)
                ctx.set_source_rgba(*NEGRO, a * (1 - borrado))
                ctx.fill()
            if borrado > 0.01:
                destello(ctx, x, cy, 90, t, T_NEGRO22 + 0.05 + 0.07 * j, 0.45)
        cerebrito(ctx, 540, 1265, 0.5 * pop(t, T_NUNCA22 - 0.1, 0.3), t,
                  ojos="happy" if t >= T_NEGRO22 else "open", boca="smile", ceja=None, look=(0, -0.6))


# ------------------------------------------------------------------ 15. una de cada 10 horas despierto a oscuras
T_SUMANDO = b(23)
T_UNA23 = b(23, "una")
T_10 = b(23, "10")
T_OSCURAS = b(23, "oscuras")


def relojito(ctx, x, y, r, oscuro, t):
    ctx.arc(x, y, r, 0, TAU)
    rellena(ctx, BLANCO if oscuro < 0.5 else NEGRO, 8)
    if oscuro < 0.5:
        for k in range(12):
            a_ = TAU * k / 12
            ctx.move_to(x + 0.78 * r * math.cos(a_), y + 0.78 * r * math.sin(a_))
            ctx.line_to(x + 0.9 * r * math.cos(a_), y + 0.9 * r * math.sin(a_))
            trazo(ctx, INK, 4)
        ang = t * 2.0
        ctx.move_to(x, y)
        ctx.line_to(x + 0.55 * r * math.cos(ang - math.pi / 2), y + 0.55 * r * math.sin(ang - math.pi / 2))
        trazo(ctx, INK, 8)
        ctx.move_to(x, y)
        ctx.line_to(x + 0.75 * r * math.cos(ang * 12 - math.pi / 2), y + 0.75 * r * math.sin(ang * 12 - math.pi / 2))
        trazo(ctx, ROJO, 5)
    else:
        # ojos cerrados
        for sx in (-1, 1):
            ctx.move_to(x + sx * 0.35 * r - 0.18 * r, y)
            ctx.curve_to(x + sx * 0.35 * r - 0.1 * r, y + 0.12 * r, x + sx * 0.35 * r + 0.1 * r, y + 0.12 * r,
                         x + sx * 0.35 * r + 0.18 * r, y)
            trazo(ctx, BLANCO, 6)


def d_horas(ctx, t):
    fondo(ctx, t)
    r = 78
    for j in range(10):
        x = 160 + (j % 5) * 190
        y = 680 + (j // 5) * 220
        s_ = pop(t, T_SUMANDO + 0.06 * j, 0.25)
        if s_ <= 0.01:
            continue
        osc = 1.0 if (j == 9 and t >= T_OSCURAS - 0.05) else 0.0
        with en(ctx, x, y, s_):
            relojito(ctx, 0, 0, r, osc, t + j)
        if j == 9 and t >= T_OSCURAS - 0.05:
            destello(ctx, x, y, 140, t, T_OSCURAS - 0.05, 0.5)
    kartel(ctx, "1 DE CADA 10 HORAS", 540, 1230, 78, t, T_10 - 0.05, box=AMARILLO, rot=-3)
    sello(ctx, "A OSCURAS", 540, 380, 96, t, T_OSCURAS)


# ------------------------------------------------------------------ escenas
ESCENAS = [
    (0.0, d_apertura),
    (T_PERO3, d_amigo),
    (T_NO4, d_ahora),
    (T_MIRA6, d_puntos),
    (T_ESE8, d_rapido),
    (T_LO9, d_tres),
    (T_SI10, d_mancha),
    (T_TU11, d_cerebro),
    (T_POR13, d_ciego),
    (T_DESDE, d_barra),
    (T_POR15, d_espejo_negro),
    (T_PERO17, d_agujeros),
    (T_PORQUE, d_cinta),
    (T_CON21, d_parpadeo),
    (T_PARPADEAS, d_quince),
    (T_SUMANDO, d_horas),
    (b(24), d_cierre),
]
XF = 0.18
CORTES_SECOS = {T_MIRA6, T_ESE8, T_POR13, T_DESDE}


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
    sin_punch = i == len(ESCENAS) - 1 or fn is d_ciego          # el cierre termina igual al inicio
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

    # 1. apertura
    ev(T_PASA - 0.1, "pop", 0.3)
    ev(T_PASA + 0.45, "tick", 0.15, f=900, d=0.04)
    ev(T_CLAVADOS - 0.05, "clunk", 0.4)
    ev(T_CLAVADOS + 0.03, "clunk", 0.3)
    # 2. amigo
    ev(T_PERO3, "whoosh", 0.3)
    ev(T_QUIEN - 0.1, "pop", 0.35)
    ev(T_SI3 - 0.05, "pop", 0.4)
    ev(T_MOVERSE3, "ding", 0.3)
    # 3. ahora
    ev(b(4, "solo"), "clic", 0.35)
    ev(T_TE5 - 0.1, "whoosh", 0.3)
    ev(T_AHORA5 - 0.05, "pop", 0.4)
    # 4. puntos
    ev(T_MIRA6, "pop", 0.45)
    ev(T_ESTE7, "pop", 0.5)
    # 5. rápido
    for tk, _ in SALTOS_8[1:]:
        ev(tk, "whoosh", 0.18)
    ev(T_RAPIDOS - 0.05, "golpe", 0.4)
    # 6. tres por segundo
    for tk, _ in SALTOS_9[1:]:
        if T_3 - 0.05 <= tk < b(10):
            ev(tk, "tick", 0.2, f=1200, d=0.03)
    ev(T_3 - 0.05, "pop", 0.4)
    # 7. mancha
    ev(T_MANCHON - 0.15, "whoosh", 0.35)
    ev(T_MOVIDA - 0.05, "pop", 0.3)
    # 8. cerebro
    ev(T_TU11, "pop", 0.35)
    ev(T_CORTA + 0.1, "clic", 0.6)
    ev(T_IMAGEN - 0.05, "golpe", 0.5)
    # 9. barra
    ev(T_DESDE - 0.1, "pop", 0.35)
    for j in range(10):
        ev(T_YA14 + 0.12 * j, "tick", 0.12, f=1000 + 60 * j, d=0.03)
    ev(T_DECENAS - 0.05, "pop", 0.4)
    # 10. espejo negro
    for tk, _ in SALTOS_15[1:]:
        if tk < b(17):
            ev(tk, "clic", 0.2)
    ev(T_NADA - 0.05, "clunk", 0.45)
    # 11. agujeros
    ev(T_AGUJEROS - 0.2, "plop", 0.3)
    ev(T_QUE17 - 0.1, "pop", 0.4)
    # 12. cinta
    ev(T_PORQUE, "whoosh", 0.3)
    ev(T_AGARRA + 0.1, "pop", 0.35)
    ev(T_PEGA - 0.1, "whoosh", 0.3)
    ev(T_ATRAS + 0.2, "clunk", 0.4)
    ev(T_VISTO - 0.05, "clunk", 0.45)
    # 13-14. parpadeos
    ev(T_APAGON - 0.05, "pop", 0.3)
    ev(T_APAGON + 0.15, "pop", 0.3)
    ev(T_15 - 0.05, "pop", 0.4)
    for j in range(5):
        ev(T_NEGRO22 + 0.05 + 0.07 * j, "tick", 0.2, f=1500 + 80 * j, d=0.03)
    # 15. horas
    for j in range(10):
        ev(T_SUMANDO + 0.06 * j, "tick", 0.13, f=900 + 50 * j, d=0.03)
    ev(T_10 - 0.05, "pop", 0.35)
    ev(T_OSCURAS - 0.05, "golpe", 0.5)
    ev(T_OSCURAS, "clunk", 0.4)
    # cierre
    ev(b(24), "whoosh", 0.3)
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
    ap.add_argument("--salida", default=os.path.join(ROOT, "salidas", "por_que_nunca_ves_tus_ojos_moverse.mp4"))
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
