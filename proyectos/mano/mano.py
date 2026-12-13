"""Short "¿Cómo se formaron tus dedos?" — formato "cómo" (armazón en cadena/marco.py).

Una sola mano que se transforma: paleta (5 semanas) → cinco líneas (huesos) → las células del medio se destruyen
→ dedos libres. Después los patos (la señal bloqueada) y la yema: tres frentes de surcos que chocan y dibujan la
huella (campo de fase con mínimo entre tres ondas; donde se encuentran, el dibujo se dobla).

    python proyectos/mano/mano.py --escenas
    python proyectos/mano/mano.py --probar
    python proyectos/mano/mano.py                    # render -> salidas/como_se_formaron_tus_dedos.mp4
"""
import math
import os
import sys

import cairo
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "cadena"))
import marco  # noqa: E402
from marco import TAU  # noqa: E402
from pantalla import AMARILLO, BLANCO, INK, cartel, clamp, ease, flecha, hx, lerp, pop, prog, rrect, texto  # noqa: E402
from picante import carita  # noqa: E402
from tierra import (CREMA, ROJO, VERDE, alfa, cruz_roja, destello, elipse, en, kartel, rellena, sale, sello,  # noqa: E402
                    signo, tilde, trazo)

NARRACION = [
    "Esto es tu mano.",                                                                       # b0
    "Pero dentro de la panza, al principio, no tenías dedos.",                                # b1
    "A las cinco semanas, tu mano era una paleta redonda.",                                   # b2
    "Lisa, sin un solo dedo.",                                                                # b3
    "Entonces, ¿de dónde salieron cinco?",                                                    # b4
    "No crecieron hacia afuera.",                                                             # b5
    "Adentro de la paleta aparecieron cinco líneas: los futuros huesos.",                     # b6
    "Y entre línea y línea, quedaba carne de sobra.",                                         # b7
    "Esas células recibieron una señal química, y se destruyeron a sí mismas.",              # b8
    "Miles, a propósito.",                                                                    # b9
    "Donde estaban, se abrieron huecos.",                                                     # b10
    "Tus dedos se separaron porque se borró lo que había en el medio.",                       # b11
    "Los patos reciben la misma señal.",                                                      # b12
    "Pero en sus patas, otra molécula la bloquea.",                                           # b13
    "Por eso tienen membrana.",                                                               # b14
    "Después, la piel de cada yema se plegó en surcos, que avanzaron como olas desde tres puntos.",  # b15
    "Donde las olas chocaron, se dibujó tu huella.",                                          # b16
    "Por eso no la tiene nadie más.",                                                         # b17
    "Ni siquiera un gemelo idéntico.",                                                        # b18
    "Mira tus dedos.",                                                                        # b19
    "Antes eran una paleta.",                                                                 # b20
    "Esto es tu mano.",                                                                       # b21
]
S = marco.Short(AQUI, NARRACION, cola=0.4, salida="como_se_formaron_tus_dedos.mp4")
b = S.b
TOTAL = S.TOTAL

PIEL = hx("#F6B98F")
PIEL2 = hx("#E3956A")
PIEL_SOMBRA = hx("#D9825A")
ROSA = hx("#FF8FA3")
CELULA = hx("#FF6B6B")
CELULA2 = hx("#C93A3A")
HUESO = hx("#8FE3FF")
SENAL = hx("#B07CFF")
ESCUDO = hx("#3DD6A0")
PATO = hx("#FF9F1C")
PATO2 = hx("#E07B00")
SURCO = hx("#B5664A")
PANZA = hx("#FF9DB8")

# ------------------------------------------------------------------ geometría de la mano
# dedo: base (x, y), ángulo (grados desde la vertical, + hacia la derecha), largo, ancho
DEDOS = [(-118, -30, -16, 168, 58), (-50, -72, -5, 222, 62), (20, -84, 2, 246, 64), (90, -68, 11, 220, 62),
         (128, 78, 52, 168, 72)]
PALMA = (8, 72, 150, 168)


def eje(d, f, k_largo=1.0):
    """Punto a la fracción f del dedo d (0 = base, 1 = punta)."""
    x, y, ang, L, _ = DEDOS[d]
    a = math.radians(ang)
    L = L * k_largo
    return x + math.sin(a) * L * f, y - math.cos(a) * L * f


def largo_k(k):
    return lerp(0.62, 1.0, ease(k, "inout"))


def forma_mano(ctx, k, web=None):
    """Arma los caminos de la mano (palma, dedos y membranas); k = 0 paleta, 1 mano."""
    kl = largo_k(k)
    web = (1 - k) if web is None else web
    caminos = []
    # palma
    caminos.append(("elipse", PALMA))
    # disco de la paleta: redondea el contorno y se achica dentro de la palma
    q = ease(clamp(k / 0.55), "inout")
    caminos.append(("elipse", (lerp(14, 8, q), lerp(-42, 72, q), lerp(238, 128, q), lerp(238, 128, q))))
    # dedos
    for d in range(5):
        x0, y0 = eje(d, 0.0, kl)
        x1, y1 = eje(d, 1.0, kl)
        caminos.append(("capsula", (x0, y0, x1, y1, DEDOS[d][4] / 2)))
    # membranas entre dedos vecinos (incluye pulgar-índice)
    for d in range(4):
        e = d + 1
        h = lerp(0.18, 1.0, web)
        abomba = lerp(-55, 60, web)
        caminos.append(("web", (d, e, h, abomba, kl)))
    return caminos


def _camino(ctx, c):
    tipo, p = c
    if tipo == "elipse":
        elipse(ctx, *p)
    elif tipo == "capsula":
        x0, y0, x1, y1, r = p
        ang = math.atan2(y1 - y0, x1 - x0)
        ctx.new_sub_path()
        ctx.arc(x1, y1, r, ang - math.pi / 2, ang + math.pi / 2)
        ctx.arc(x0, y0, r, ang + math.pi / 2, ang + 3 * math.pi / 2)
        ctx.close_path()
    elif tipo == "web":
        d, e, h, abomba, kl = p
        ad = eje(d, h, kl)
        ae = eje(e, h, kl)
        bd = eje(d, 0.0, kl)
        be = eje(e, 0.0, kl)
        mx, my = (ad[0] + ae[0]) / 2, (ad[1] + ae[1]) / 2
        # normal hacia afuera (lejos de la palma)
        nx, ny = mx - PALMA[0], my - PALMA[1]
        nl = math.hypot(nx, ny) or 1
        cx, cy = mx + nx / nl * abomba, my + ny / nl * abomba
        ctx.move_to(*bd)
        ctx.line_to(*ad)
        ctx.curve_to(cx, cy, cx, cy, *ae)
        ctx.line_to(*be)
        ctx.close_path()


def mano(ctx, x, y, s, k, t=0.0, huesos=0.0, rojo=0.0, web=None, a=1.0, fantasma=False, brazo=True):
    caminos = forma_mano(ctx, k, web)
    with en(ctx, x, y, s), alfa(ctx, a):
        if fantasma:
            ctx.set_dash([18, 14])
            for c in caminos:
                _camino(ctx, c)
            trazo(ctx, BLANCO, 6, 0.5)
            ctx.set_dash([])
            return
        if brazo:
            rrect(ctx, -105, 150, 210, 700, 80)
        for c in caminos:
            _camino(ctx, c)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(22 / max(s, 0.3))
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke_preserve()
        ctx.set_source_rgb(*PIEL)
        ctx.fill()
        # carne de sobra en rojo
        if rojo > 0.01:
            ctx.save()
            for c in caminos:
                if c[0] == "web":
                    _camino(ctx, c)
            ctx.clip()
            ctx.set_source_rgba(*CELULA, 0.55 * rojo)
            ctx.paint()
            for (cx, cy, r, *_r) in CELULAS:
                ctx.arc(cx, cy, r, 0, TAU)
                ctx.set_source_rgba(*CELULA2, 0.55 * rojo)
                ctx.set_line_width(3)
                ctx.stroke()
            ctx.restore()
        # huesos (líneas)
        if huesos > 0.01:
            kl = largo_k(k)
            for d in range(5):
                x0, y0 = eje(d, -0.25, kl)
                x1, y1 = eje(d, 0.82, kl)
                f = clamp(huesos * 1.4 - d * 0.1)
                xm, ym = lerp(x0, x1, f), lerp(y0, y1, f)
                if f > 0.01:
                    ctx.move_to(x0, y0)
                    ctx.line_to(xm, ym)
                    trazo(ctx, HUESO, 24, 0.85 * min(1, huesos * 2))
                    ctx.move_to(x0, y0)
                    ctx.line_to(xm, ym)
                    trazo(ctx, BLANCO, 8, 0.6 * min(1, huesos * 2))
        # pliegues de la palma (solo mano formada)
        if k > 0.85:
            q = (k - 0.85) / 0.15
            ctx.move_to(-110, 40)
            ctx.curve_to(-40, 20, 40, 30, 110, -5)
            trazo(ctx, PIEL2, 7, q)
            ctx.move_to(-100, 100)
            ctx.curve_to(-20, 70, 30, 60, 90, 50)
            trazo(ctx, PIEL2, 7, q)
            ctx.move_to(60, 200)
            ctx.curve_to(40, 140, 60, 90, 120, 60)
            trazo(ctx, PIEL2, 7, q)


def _celulas():
    """Células de la carne de sobra: dentro de cada membrana, entre la altura final y la de la paleta."""
    rng = np.random.default_rng(7)
    out = []
    for d in range(4):
        e = d + 1
        for _ in range(26):
            h = rng.uniform(0.22, 0.95)
            u = rng.uniform(0.15, 0.85)
            pd, pe = eje(d, h, 0.75), eje(e, h, 0.75)
            x = lerp(pd[0], pe[0], u)
            y = lerp(pd[1], pe[1], u)
            out.append((x, y, rng.uniform(7, 11), h, rng.uniform(0, 1)))
    return out


CELULAS = _celulas()

# ------------------------------------------------------------------ tiempos clave
T_PANZA = b(1, "panza")
T_DEDOS1 = b(1, "dedos")
T_CINCO2 = b(2, "cinco")
T_PALETA2 = b(2, "paleta")
T_LISA = b(3)
T_SOLO = b(3, "solo")
T_ENTONCES = b(4)
T_CINCO4 = b(4, "cinco")
T_NO5 = b(5)
T_AFUERA = b(5, "afuera")
T_LINEAS = b(6, "lineas")
T_HUESOS = b(6, "huesos")
T_CARNE = b(7, "carne")
T_SOBRA = b(7, "sobra")
T_SENAL8 = b(8, "senal")
T_DESTRU = b(8, "destruyeron")
T_MILES = b(9)
T_PROPOSITO = b(9, "proposito")
T_HUECOS = b(10, "huecos")
T_TUS11 = b(11)
T_BORRO = b(11, "borro")
T_MEDIO = b(11, "medio")
T_PATOS = b(12, "patos")
T_SENAL12 = b(12, "senal")
T_MOLECULA = b(13, "molecula")
T_BLOQUEA = b(13, "bloquea")
T_MEMBRANA = b(14, "membrana")
T_PIEL = b(15, "piel")
T_YEMA = b(15, "yema")
T_SURCOS = b(15, "surcos")
T_OLAS = b(15, "olas")
T_TRES = b(15, "tres")
T_CHOCARON = b(16, "chocaron")
T_HUELLA = b(16, "huella")
T_NADIE = b(17, "nadie")
T_GEMELO = b(18, "gemelo")
T_MIRA = b(19)
T_ANTES = b(20)
T_PALETA20 = b(20, "paleta")

MX, MY, MS = 540, 830, 1.42        # mano del primer cuadro


# ------------------------------------------------------------------ escenas
def d_apertura(ctx, t):
    S.fondo(ctx, t)
    mano(ctx, MX, MY, MS, 1.0, t)
    # brillito en las yemas, quieto en el primer cuadro
    for d in range(5):
        px, py = eje(d, 0.93)
        ctx.arc(MX + px * MS, MY + py * MS, 7, 0, TAU)
        ctx.set_source_rgba(1, 1, 1, 0.55)
        ctx.fill()


def rebobinar(ctx, x, y, s, a=1.0):
    with en(ctx, x, y, s), alfa(ctx, a):
        rrect(ctx, -90, -60, 180, 120, 30)
        rellena(ctx, BLANCO, 7)
        for dx in (-40, 18):
            ctx.move_to(dx + 30, -34)
            ctx.line_to(dx - 18, 0)
            ctx.line_to(dx + 30, 34)
            ctx.close_path()
            ctx.set_source_rgb(*INK)
            ctx.fill()


def k_paleta(t):
    """De mano a paleta durante b1."""
    return 1 - prog(t, T_PANZA - 0.1, max(0.6, T_DEDOS1 - T_PANZA + 0.3), "inout")


def d_panza(ctx, t):
    S.fondo(ctx, t)
    ap = prog(t, b(1), 0.6)
    g = cairo.RadialGradient(540, 820, 60, 540, 820, 560)
    g.add_color_stop_rgba(0, *PANZA, 0.35 * ap)
    g.add_color_stop_rgba(1, *PANZA, 0.0)
    ctx.set_source(g)
    ctx.arc(540, 820, 560, 0, TAU)
    ctx.fill()
    k = k_paleta(t)
    s = lerp(MS, 1.25, 1 - k)
    mano(ctx, MX, MY + (1 - k) * 40, s, k, t)
    rebobinar(ctx, 540, 300, pop(t, b(1)) * sale(t, b(2)))
    if t >= T_DEDOS1:
        sello(ctx, "SIN DEDOS", 540, 330, 80, t, T_DEDOS1 + 0.05)


def d_paleta(ctx, t):
    S.fondo(ctx, t)
    mano(ctx, MX, MY + 40, 1.25, 0.0, t)
    kartel(ctx, "5 SEMANAS", 540, 300, 84, t, T_CINCO2 - 0.15, t1=T_ENTONCES - 0.25)
    if t >= T_LISA:
        sello(ctx, "0 DEDOS", 800, 1130, 70, t, T_SOLO, rot=8)
    if t >= T_ENTONCES - 0.1:
        # cinco dedos fantasma arriba de la paleta
        with alfa(ctx, prog(t, T_CINCO4 - 0.2, 0.3)):
            mano(ctx, MX, MY + 40, 1.25, 1.0, t, fantasma=True)
        signo(ctx, "?", 840, 340, 170, t, T_ENTONCES)
        kartel(ctx, "5", 250, 340, 110, t, T_CINCO4 - 0.05)


def d_afuera(ctx, t):
    S.fondo(ctx, t)
    mano(ctx, MX, MY + 40, 1.25, 0.0, t)
    for d in range(5):
        px, py = eje(d, 0.62)
        ang = math.atan2(py - PALMA[1], px - PALMA[0])
        x0 = MX + (px + math.cos(ang) * 70) * 1.25
        y0 = MY + 40 + (py + math.sin(ang) * 70) * 1.25
        f = prog(t, T_NO5 + d * 0.06, 0.35)
        if f > 0.01:
            flecha(ctx, x0, y0, x0 + math.cos(ang) * 150 * f + 0.01, y0 + math.sin(ang) * 150 * f + 0.01, t,
                   color=BLANCO, w=12, curva=0.0, alpha=0.9)
    cruz_roja(ctx, 540, 440, 0.9 * pop(t, T_AFUERA - 0.1))


def d_huesos(ctx, t):
    S.fondo(ctx, t)
    h = prog(t, T_LINEAS - 0.15, 0.9, "out")
    rojo = prog(t, T_CARNE - 0.15, 0.5)
    mano(ctx, MX, MY + 40, 1.25, 0.0, t, huesos=h, rojo=rojo)
    kartel(ctx, "HUESOS", 540, 300, 80, t, T_HUESOS - 0.1, t1=b(7), box=HUESO)
    kartel(ctx, "DE SOBRA", 540, 300, 80, t, T_SOBRA - 0.1, box=CELULA, fg=BLANCO)


def molecula(ctx, x, y, s, t, col=SENAL, cara=("open", "smile"), ceja=None, a=1.0, picos=6):
    if s <= 0.01:
        return
    with en(ctx, x, y, s, 0.4 * math.sin(t * 3)), alfa(ctx, a):
        for k in range(picos):
            ang = k * TAU / picos
            ctx.arc(math.cos(ang) * 46, math.sin(ang) * 46, 18, 0, TAU)
            rellena(ctx, col, 5)
        ctx.arc(0, 0, 48, 0, TAU)
        rellena(ctx, col, 6)
        carita(ctx, 0, 4, 22, 0.62, ojos=cara[0], boca=cara[1], ceja=ceja)


def celula_grande(ctx, x, y, r, t, muerte, sorpresa=False):
    """Célula con cara que se destruye (se encoge en partículas) en t = muerte."""
    if t < muerte:
        ctx.arc(x, y, r, 0, TAU)
        rellena(ctx, CELULA, 6)
        ctx.arc(x + r * 0.25, y - r * 0.2, r * 0.28, 0, TAU)
        ctx.set_source_rgba(*CELULA2, 0.7)
        ctx.fill()
        carita(ctx, x - r * 0.05, y + r * 0.1, r * 0.32, r / 75, ojos="wide" if sorpresa else "open",
               boca="o" if sorpresa else "smile")
        return
    q = (t - muerte) / 0.45
    if q < 1:
        for k in range(8):
            ang = k * TAU / 8 + 0.3
            rr = r * (0.2 + 1.2 * q)
            ctx.arc(x + math.cos(ang) * rr, y + math.sin(ang) * rr, r * 0.22 * (1 - q), 0, TAU)
            ctx.set_source_rgba(*CELULA, 1 - q)
            ctx.fill()


LUPA = (790, 520, 210)                       # lupa de las células


def d_senal(ctx, t):
    S.fondo(ctx, t)
    # la mano chica a la izquierda con las membranas rojas
    mano(ctx, 360, 900, 1.0, 0.0, t, huesos=1.0, rojo=1.0)
    # la señal entra
    q = prog(t, T_SENAL8 - 0.4, 0.8, "out")
    molecula(ctx, lerp(1150, 900, q), lerp(1150, 980, q), 0.9 * pop(t, T_SENAL8 - 0.4), t)
    # lupa
    lx, ly, lr = LUPA
    s = pop(t, b(8) - 0.05)
    if s > 0.01:
        with en(ctx, lx, ly, s):
            ctx.arc(0, 0, lr, 0, TAU)
            ctx.set_source_rgb(*hx("#FFD9C8"))
            ctx.fill()
            ctx.save()
            ctx.arc(0, 0, lr, 0, TAU)
            ctx.clip()
            pos = [(-95, -70), (0, -95), (95, -60), (-110, 45), (-10, 20), (90, 60), (-45, 130), (55, 150)]
            for j, (cx, cy) in enumerate(pos):
                muerte = T_DESTRU + 0.12 * j
                celula_grande(ctx, cx, cy, 52, t, muerte, sorpresa=t > T_SENAL8 + 0.4)
            # ondas de la señal
            if t > T_SENAL8:
                for j in range(3):
                    qq = ((t - T_SENAL8) * 1.2 + j / 3) % 1
                    ctx.arc(0, 0, 40 + qq * 220, 0, TAU)
                    trazo(ctx, SENAL, 8, 0.6 * (1 - qq))
            ctx.restore()
            ctx.arc(0, 0, lr, 0, TAU)
            trazo(ctx, INK, 14)
        ctx.move_to(560, 760)
        ctx.line_to(lx - lr * 0.75, ly + lr * 0.7)
        trazo(ctx, BLANCO, 6, 0.6 * s)


def d_miles(ctx, t):
    S.fondo(ctx, t)
    # la paleta grande; las células mueren de a miles y la membrana se va
    kq = prog(t, T_HUECOS - 0.35, max(0.6, T_TUS11 - T_HUECOS + 0.3), "inout")
    mano(ctx, MX, MY + 40, 1.25, kq, t, huesos=1.0 - kq, rojo=1.0 - kq)
    # chispitas de células que se destruyen
    for (cx, cy, r, h, z) in CELULAS:
        tm = T_MILES - 0.1 + z * max(0.6, T_HUECOS - T_MILES)
        q = (t - tm) / 0.4
        if 0 <= q < 1:
            x, y = MX + cx * 1.25, MY + 40 + cy * 1.25
            for j in range(5):
                ang = j * TAU / 5 + z * 6
                ctx.arc(x + math.cos(ang) * 30 * q, y + math.sin(ang) * 30 * q, 6 * (1 - q), 0, TAU)
                ctx.set_source_rgba(*AMARILLO, 1 - q)
                ctx.fill()
    kartel(ctx, "MILES", 540, 300, 90, t, T_MILES - 0.05, t1=T_HUECOS - 0.2, box=CELULA, fg=BLANCO)
    kartel(ctx, "HUECOS", 540, 300, 90, t, T_HUECOS - 0.05)


def goma(ctx, x, y, s, rot):
    with en(ctx, x, y, s, rot):
        rrect(ctx, -70, -38, 140, 76, 16)
        rellena(ctx, ROSA, 7)
        rrect(ctx, 10, -38, 60, 76, 12)
        rellena(ctx, hx("#4DA3FF"), 7)


def d_borro(ctx, t):
    S.fondo(ctx, t)
    mano(ctx, MX, MY, MS, 1.0, t)
    # la goma pasa entre los dedos
    q = prog(t, T_BORRO - 0.5, 0.9, "inout")
    if 0 < q < 1:
        xs = [eje(d, 0.35) for d in range(5)]
        gaps = [((xs[i][0] + xs[i + 1][0]) / 2, (xs[i][1] + xs[i + 1][1]) / 2) for i in range(4)]
        pos = q * 3
        i = min(2, int(pos))
        f = pos - i
        gx = lerp(gaps[i][0], gaps[i + 1][0], f)
        gy = lerp(gaps[i][1], gaps[i + 1][1], f) - 40 * math.sin(f * math.pi)
        goma(ctx, MX + gx * MS, MY + gy * MS - 60, 1.0, 0.3 * math.sin(t * 20))
    kartel(ctx, "SE BORRÓ", 540, 280, 84, t, T_BORRO - 0.1, box=ROSA)


def pata(ctx, x, y, s, t=0.0):
    """Pata de pato vista desde abajo: tres dedos abiertos con membrana festoneada. (x, y) = tobillo."""
    dedos = [(-42, 300), (0, 340), (42, 300)]
    tips = [(math.sin(math.radians(a)) * L, -math.cos(math.radians(a)) * L) for a, L in dedos]
    with en(ctx, x, y, s):
        def contorno():
            ctx.move_to(-30, 40)
            ctx.line_to(-30, 0)
            ctx.line_to(*tips[0])
            for p1, p2 in zip(tips, tips[1:]):
                mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2 + 150
                ctx.curve_to(p1[0] + 10, p1[1] + 70, mx - 50, my, mx, my)
                ctx.curve_to(mx + 50, my, p2[0] - 10, p2[1] + 70, p2[0], p2[1])
            ctx.line_to(30, 0)
            ctx.line_to(30, 40)
            ctx.close_path()
        ctx.move_to(-34, 40)
        ctx.line_to(-34, 150)
        ctx.line_to(34, 150)
        ctx.line_to(34, 40)
        ctx.close_path()
        rellena(ctx, PATO, 9)
        contorno()
        rellena(ctx, PATO, 9)
        for (tx, ty) in tips:
            ctx.move_to(tx * 0.12, ty * 0.12)
            ctx.line_to(tx * 0.9, ty * 0.9)
            trazo(ctx, PATO2, 14)
            ctx.arc(tx, ty, 14, 0, TAU)
            rellena(ctx, hx("#5A3A22"), 5)


def pato(ctx, x, y, s, t):
    with en(ctx, x, y, s, 0.06 * math.sin(t * 4)):
        elipse(ctx, 0, 40, 130, 80)
        rellena(ctx, hx("#FFE066"), 8)
        ctx.move_to(-40, 20)
        ctx.curve_to(-20, -10, 40, -10, 60, 30)
        trazo(ctx, hx("#F2C94C"), 8)
        ctx.arc(90, -60, 70, 0, TAU)
        rellena(ctx, hx("#FFE066"), 8)
        ctx.move_to(145, -70)
        ctx.curve_to(200, -80, 225, -55, 215, -40)
        ctx.curve_to(195, -26, 160, -30, 145, -40)
        ctx.close_path()
        rellena(ctx, PATO, 6)
        carita(ctx, 95, -66, 26, 0.7, ojos="open", boca=None if False else "smile", look=(0.6, 0))


def d_patos(ctx, t):
    S.fondo(ctx, t)
    pata(ctx, 540, 1130, 1.55, t=t)
    pato(ctx, 270, 380, 0.95 * pop(t, b(12) - 0.1), t)
    # la señal llega
    q = prog(t, T_SENAL12 - 0.3, 0.7, "out")
    sx_, sy_ = lerp(1150, 700, q), lerp(500, 760, q)
    bloqueo = t >= T_BLOQUEA
    if bloqueo:
        r = prog(t, T_BLOQUEA, 0.5, "out")
        sx_, sy_ = lerp(700, 960, r), lerp(760, 520, r)
    molecula(ctx, sx_, sy_, 0.85 * pop(t, T_SENAL12 - 0.3), t,
             cara=("wide", "o") if bloqueo else ("open", "smile"))
    # la otra molécula: escudo
    s = pop(t, T_MOLECULA - 0.15)
    if s > 0.01:
        molecula(ctx, 600, 820, 1.0 * s, t, col=ESCUDO, cara=("open", "grin"), ceja="angry", picos=0)
        with en(ctx, 600, 820, s):
            ctx.arc(0, 0, 90, -1.2, 1.2)
            trazo(ctx, ESCUDO, 14, 0.8)
        if bloqueo:
            cruz_roja(ctx, 760, 700, 0.35 * pop(t, T_BLOQUEA))
    if t >= T_MEMBRANA - 0.2:
        kartel(ctx, "MEMBRANA", 540, 1340, 76, t, T_MEMBRANA - 0.1, box=PATO)


# ------------------------------------------------------------------ huella
YX, YY = 540, 800                  # centro de la yema
YRX, YRY = 300, 390
HW, HH = 640, 820                  # tamaño del campo
_gy, _gx = np.mgrid[0:HH, 0:HW].astype(np.float32)
_gx -= HW / 2
_gy -= HH / 2
_dentro = ((_gx / YRX) ** 2 + (_gy / YRY) ** 2) <= 1.0


def _fase(puntos, atrasos):
    """Distancia efectiva desde cada punto de inicio (más tarde = más lejos); el mínimo arma el dibujo."""
    ds = []
    for (px, py, ex), at in zip(puntos, atrasos):
        dx, dy = _gx - px, (_gy - py) / ex
        ang = np.arctan2(dy, dx)
        ds.append(np.sqrt(dx * dx + dy * dy) * (1 + 0.06 * np.sin(3 * ang + px * 0.01)) + at)
    D = np.stack(ds)
    return D.min(0), D.argmin(0)


PUNTOS = [(0, -330, 1.0), (-20, -10, 1.25), (0, 360, 1.0)]   # bajo la uña, centro de la yema, pliegue
ATRASOS = [40, 0, 70]
FASE, ORIGEN = _fase(PUNTOS, ATRASOS)
LAMBDA = 26.0


def huella_surface(R, fase=FASE, origen=ORIGEN, col=SURCO, fondo=PIEL, seam=0.0):
    """Imagen de la yema con los surcos hasta el radio R (frentes que avanzan)."""
    cresta = 0.5 + 0.5 * np.cos(2 * np.pi * fase / LAMBDA)
    m = (fase <= R) & _dentro
    borde = np.clip((R - fase) / 18, 0, 1)
    v = np.where(m, (cresta > 0.55).astype(np.float32) * borde, 0).astype(np.float32)
    rgb = np.empty((HH, HW, 4), np.uint8)
    for c in range(3):
        rgb[..., 2 - c] = (fondo[c] * (1 - v) + col[c] * v) * 255
    rgb[..., 3] = np.where(_dentro, 255, 0)
    if seam > 0:
        # costuras donde chocan los frentes
        o = origen
        cambio = np.zeros_like(_dentro)
        cambio[1:, :] |= o[1:, :] != o[:-1, :]
        cambio[:, 1:] |= o[:, 1:] != o[:, :-1]
        cambio &= m
        rgb[cambio, 0] = 0
        rgb[cambio, 1] = int(214 * seam)
        rgb[cambio, 2] = 255
    rgb[..., :3] = (rgb[..., :3].astype(np.uint16) * rgb[..., 3:4] // 255).astype(np.uint8)
    s = cairo.ImageSurface.create_for_data(rgb, cairo.FORMAT_ARGB32, HW, HH, HW * 4)
    return s, rgb


def yema(ctx, x, y, sc, R, t, puntos=0.0, seam=0.0, fase=FASE, origen=ORIGEN):
    s, _keep = huella_surface(R, fase, origen, seam=seam)
    with en(ctx, x, y, sc):
        # dedo que sigue para abajo
        ctx.save()
        ctx.scale(1, YRY / YRX)
        ctx.arc(0, 0, YRX, math.pi, 2 * math.pi)
        ctx.restore()
        ctx.line_to(YRX, 760)
        ctx.line_to(-YRX, 760)
        ctx.close_path()
        rellena(ctx, PIEL, 14)
        ctx.set_source_surface(s, -HW / 2, -HH / 2)
        ctx.paint()
        ctx.save()
        ctx.scale(1, YRY / YRX)
        ctx.arc(0, 0, YRX, math.pi, 2 * math.pi)
        ctx.restore()
        ctx.line_to(YRX, 760)
        ctx.move_to(-YRX, 760)
        ctx.line_to(-YRX, 0)
        trazo(ctx, INK, 14)
        if puntos > 0.01:
            for (px, py, _), col in zip(PUNTOS, (AMARILLO, AMARILLO, AMARILLO)):
                pul = 1 + 0.15 * math.sin(t * 10)
                ctx.arc(px, py, 22 * puntos * pul, 0, TAU)
                rellena(ctx, col, 6)
    del _keep


def d_yema(ctx, t):
    S.fondo(ctx, t)
    # radio de los frentes: arrancan en "tres puntos" y llenan la yema hasta "huella"
    R = lerp(0, 560, prog(t, T_SURCOS - 0.1, max(0.8, T_CHOCARON - T_SURCOS + 0.4), "inout"))
    puntos = prog(t, T_SURCOS - 0.3, 0.3) * (1 - prog(t, T_HUELLA, 0.4))
    puntos = max(puntos, 0.6 * pop(t, T_TRES - 0.1) * (1 - prog(t, T_HUELLA, 0.4)))
    seam = prog(t, T_CHOCARON - 0.1, 0.3) * (1 - prog(t, T_HUELLA + 0.3, 0.5))
    zoom_in = prog(t, b(15) - 0.15, 0.8, "out")
    sc = lerp(0.55, 1.0, zoom_in)
    yema(ctx, YX, lerp(1000, YY, zoom_in), sc, R, t, puntos=puntos, seam=seam)
    kartel(ctx, "YEMA", 540, 270, 80, t, T_YEMA - 0.1, t1=T_TRES - 0.25, box=PIEL)
    kartel(ctx, "3 PUNTOS", 540, 270, 80, t, T_TRES - 0.1, t1=T_CHOCARON - 0.2)
    kartel(ctx, "CHOCAN", 540, 270, 80, t, T_CHOCARON - 0.1, t1=T_HUELLA - 0.15, box=hx("#00D6FF"))
    kartel(ctx, "TU HUELLA", 540, 270, 84, t, T_HUELLA - 0.05)


# variantes para "nadie más"
def _variante(seed):
    r = np.random.default_rng(seed)
    pts = [(r.uniform(-60, 60), -330 + r.uniform(-30, 60), 1.0), (r.uniform(-90, 90), r.uniform(-80, 80),
                                                                    r.uniform(1.0, 1.5)),
           (r.uniform(-80, 80), 360 + r.uniform(-60, 20), 1.0)]
    at = [r.uniform(0, 90), r.uniform(0, 30), r.uniform(20, 120)]
    return _fase(pts, at)


VARIANTES = [_variante(s) for s in (3, 11, 29, 42)]


def d_nadie(ctx, t):
    S.fondo(ctx, t)
    xs = [210, 540, 870]
    for j, x in enumerate(xs):
        f, o = (FASE, ORIGEN) if j == 1 else VARIANTES[j]
        s = pop(t, b(17) - 0.1 + 0.12 * j)
        if s > 0.01:
            yema(ctx, x, 760, 0.42 * s, 600, t, fase=f, origen=o)
    for x in (375, 705):
        texto(ctx, "≠", x, 770, 120, fill=AMARILLO, sw=10, alpha=prog(t, T_NADIE, 0.3))
    kartel(ctx, "ÚNICA", 540, 330, 90, t, T_NADIE)


def gemelo(ctx, x, y, s, t):
    with en(ctx, x, y, s, 0.05 * math.sin(t * 3 + x)):
        rrect(ctx, -90, 60, 180, 200, 70)
        rellena(ctx, hx("#4DA3FF"), 7)
        ctx.arc(0, -20, 95, 0, TAU)
        rellena(ctx, PIEL, 7)
        ctx.move_to(-95, -40)
        ctx.curve_to(-90, -120, 90, -130, 95, -40)
        ctx.curve_to(50, -80, -50, -80, -95, -40)
        rellena(ctx, hx("#5A3A22"), 6)
        carita(ctx, 0, -6, 36, 0.9, ojos="open", boca="smile")


def d_gemelos(ctx, t):
    S.fondo(ctx, t)
    for j, x in enumerate((300, 780)):
        gemelo(ctx, x, 480, 0.95 * pop(t, b(18) - 0.15 + 0.08 * j), t)
        f, o = (FASE, ORIGEN) if j == 0 else VARIANTES[3]
        yema(ctx, x, 980, 0.4 * pop(t, T_GEMELO + 0.05 * j), 600, t, fase=f, origen=o)
    texto(ctx, "=", 540, 470, 120, fill=VERDE, sw=10, alpha=prog(t, b(18), 0.3))
    texto(ctx, "≠", 540, 990, 120, fill=ROJO, sw=10, alpha=prog(t, T_GEMELO + 0.2, 0.3))
    kartel(ctx, "GEMELOS", 540, 250, 80, t, T_GEMELO - 0.1)


def d_mira(ctx, t):
    S.fondo(ctx, t)
    k = 1.0
    mano(ctx, MX, MY, MS, k, t)
    if t >= T_ANTES - 0.1:
        g = prog(t, T_ANTES - 0.1, 0.4) * (1 - prog(t, b(21) - 0.6, 0.4))
        with alfa(ctx, g):
            mano(ctx, MX, MY + 40, 1.25, 0.0, t, fantasma=True)
    for d in range(5):
        px, py = eje(d, 0.93)
        destello(ctx, MX + px * MS, MY + py * MS, 60, t, T_MIRA + 0.1 * d)
    kartel(ctx, "ERA UNA PALETA", 540, 260, 70, t, T_PALETA20 - 0.1, t1=b(21) - 0.3)


def d_cierre(ctx, t):
    d_apertura(ctx, t - TOTAL)


S.ESCENAS = [
    (0.0, d_apertura),
    (b(1) - 0.12, d_panza),
    (b(2) - 0.12, d_paleta),
    (T_NO5 - 0.12, d_afuera),
    (b(6) - 0.12, d_huesos),
    (b(8) - 0.12, d_senal),
    (T_MILES - 0.12, d_miles),
    (T_TUS11 - 0.12, d_borro),
    (b(12) - 0.12, d_patos),
    (b(15) - 0.12, d_yema),
    (b(17) - 0.12, d_nadie),
    (b(18) - 0.12, d_gemelos),
    (T_MIRA - 0.12, d_mira),
    (b(21) - 0.15, d_cierre),
]
S.SIN_PUNCH = {d_panza, d_miles}


def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    ev(b(1), "whoosh", 0.3)
    ev(T_DEDOS1 + 0.05, "clunk", 0.45)
    ev(T_CINCO2 - 0.15, "pop", 0.4)
    ev(T_SOLO, "clunk", 0.4)
    ev(T_ENTONCES, "pop", 0.35)
    ev(T_CINCO4 - 0.05, "pop", 0.35)
    for d in range(5):
        ev(T_NO5 + d * 0.06, "tick", 0.15, f=1200 + 80 * d, d=0.03)
    ev(T_AFUERA - 0.1, "clunk", 0.45)
    ev(T_LINEAS - 0.15, "subida", 0.3, d=0.8)
    ev(T_HUESOS - 0.1, "pop", 0.35)
    ev(T_SOBRA - 0.1, "pop", 0.35)
    ev(T_SENAL8 - 0.4, "whoosh", 0.3)
    for j in range(8):
        ev(T_DESTRU + 0.12 * j, "plop", 0.25)
    ev(T_MILES - 0.05, "pop", 0.4)
    for j in range(14):
        ev(T_MILES + 0.08 * j, "tick", 0.1, f=1500 + 40 * j, d=0.03)
    ev(T_HUECOS - 0.05, "pop", 0.4)
    ev(T_BORRO - 0.5, "whoosh", 0.3)
    ev(T_BORRO - 0.1, "pop", 0.35)
    ev(b(12) - 0.1, "boing", 0.3)
    ev(T_SENAL12 - 0.3, "whoosh", 0.25)
    ev(T_MOLECULA - 0.15, "pop", 0.4)
    ev(T_BLOQUEA, "golpe", 0.45)
    ev(T_MEMBRANA - 0.1, "pop", 0.35)
    ev(T_TRES - 0.25, "ding", 0.3)
    ev(T_OLAS - 0.2, "subida", 0.25, d=1.2)
    ev(T_CHOCARON - 0.1, "clunk", 0.35)
    ev(T_HUELLA - 0.05, "ding", 0.4)
    for j in range(3):
        ev(b(17) - 0.1 + 0.12 * j, "pop", 0.3)
    ev(T_GEMELO - 0.1, "pop", 0.35)
    ev(T_GEMELO + 0.2, "clunk", 0.35)
    for d in range(5):
        ev(T_MIRA + 0.1 * d, "tick", 0.15, f=1800 + 60 * d, d=0.03)
    ev(T_PALETA20 - 0.1, "pop", 0.35)
    return E


S.eventos = eventos

if __name__ == "__main__":
    S.main()
