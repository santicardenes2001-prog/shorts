"""Short "¿Cómo funciona la vista?" — formato "cómo" (armazón en cadena/marco.py).

Una caja con un agujero se convierte en el ojo: imagen dada vuelta → borrosa (córnea) → cerca/lejos (cristalino)
→ sensores (bastones y conos) → los cables salen por un punto (punto ciego, el cerebro rellena) → solo el centro es
nítido → saltos y apagones. Cierra en la caja del primer cuadro para el loop.

    python proyectos/vista/vista.py --escenas
    python proyectos/vista/vista.py --probar
    python proyectos/vista/vista.py                  # render -> salidas/como_funciona_la_vista.mp4
"""
import functools
import math
import os
import sys

import cairo

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "cadena"))
import marco  # noqa: E402
from marco import TAU  # noqa: E402
import pantalla as P  # noqa: E402
from pantalla import AMARILLO, BLANCO, INK, cartel, clamp, ease, flecha, hx, lerp, pop, prog, rrect, texto  # noqa: E402
from picante import carita  # noqa: E402
from tierra import (CREMA, ROJO, VERDE, alfa, cruz_roja, destello, elipse, en, kartel, rellena, sale, sello,  # noqa: E402
                    signo, tilde, trazo)

NARRACION = [
    "Esto es una caja con un agujero.",                                                     # b0
    "La luz entra y, en el fondo, dibuja lo que hay afuera.",                               # b1
    "Dado vuelta.",                                                                         # b2
    "Así empieza tu ojo.",                                                                  # b3
    "Primer problema: la imagen sale borrosa.",                                             # b4
    "Así que pones una lente adelante.",                                                    # b5
    "Pero enfoca a una sola distancia.",                                                    # b6
    "Así que agregas otra, blanda, que un músculo redondea cuando miras de cerca.",         # b7
    "Ahora cubres el fondo con más de cien millones de sensores.",                          # b8
    "Unos ven con poca luz, en blanco y negro.",                                            # b9
    "Otros ven colores.",                                                                   # b10
    "Nuevo problema: sus cables pasan por delante, y salen todos por el mismo punto.",      # b11
    "Ahí no hay sensores.",                                                                 # b12
    "Tienes un agujero en la imagen, y tu cerebro lo rellena.",                             # b13
    "Y solo ves nítido en un punto chiquito del centro.",                                   # b14
    "Así que el ojo salta, tres veces por segundo.",                                        # b15
    "En cada salto la imagen se mancha, y tu cerebro la apaga.",                            # b16
    "Quedas a ciegas un instante, y no te enteras.",                                        # b17
    "Lo que ves no es lo que entra por tus ojos.",                                          # b18
    "Es lo que tu cerebro arma.",                                                           # b19
    "Y todo empieza igual:",                                                                # b20 (el loop sigue con b0)
]
S = marco.Short(AQUI, NARRACION, cola=0.5, salida="como_funciona_la_vista.mp4")
b = S.b
TOTAL = S.TOTAL

CARTON = hx("#D9A066")
CARTON2 = hx("#B9783E")
CARTON_IN = hx("#4A3322")
TRONCO = hx("#8A5A2B")
COPA = hx("#3DBE5C")
COPA2 = hx("#2A9446")
LUZ = hx("#FFE27A")
ESCLERA = hx("#F4F7FB")
RETINA = hx("#FF8FA3")
IRIS = hx("#3D8BFF")
CORNEA = hx("#BFE6FF")
LENTE = hx("#DDF3FF")
MUSCULO = hx("#FF7A7A")
CABLE = hx("#FFD84D")
CIELO = hx("#8FD3FF")
PASTO = hx("#46C281")
PASTO2 = hx("#2E9E5E")
SOL = hx("#FFC933")
FLOR = hx("#FF5DA2")
BASTON = hx("#C9D1DE")
NEGRO = hx("#05070D")
CONOS = [hx("#FF4D4D"), hx("#3DDC6A"), hx("#3D8BFF")]


# ------------------------------------------------------------------ dibujos base
def arbol(ctx, x, y, s, a=1.0):
    """Árbol; (x, y) = centro (la copa arriba, el tronco abajo)."""
    with en(ctx, x, y, s), alfa(ctx, a):
        rrect(ctx, -22, 20, 44, 130, 10)
        rellena(ctx, TRONCO, 7)
        for (cx, cy, r) in ((0, -60, 95), (-60, -10, 70), (60, -10, 70)):
            ctx.arc(cx, cy, r, 0, TAU)
            rellena(ctx, COPA, 7)
        ctx.arc(-25, -85, 26, 0, TAU)
        ctx.set_source_rgba(1, 1, 1, 0.25)
        ctx.fill()


def flor(ctx, x, y, s, a=1.0):
    with en(ctx, x, y, s), alfa(ctx, a):
        ctx.move_to(0, 10)
        ctx.line_to(0, 150)
        trazo(ctx, INK, 16)
        ctx.move_to(0, 10)
        ctx.line_to(0, 150)
        trazo(ctx, PASTO2, 9)
        for k in range(6):
            ang = k * TAU / 6
            ctx.arc(math.cos(ang) * 40, -40 + math.sin(ang) * 40, 30, 0, TAU)
            rellena(ctx, FLOR, 6)
        ctx.arc(0, -40, 26, 0, TAU)
        rellena(ctx, AMARILLO, 6)


@functools.lru_cache(maxsize=None)
def objeto_surface(cual, blur):
    """El árbol (o la flor) dibujado en su propia superficie; blur > 1 lo achica y lo agranda (borroso)."""
    w, h = 300, 340
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(s)
    if cual == "arbol":
        arbol(c, 150, 170, 1.0)
    else:
        flor(c, 150, 150, 1.25)
    if blur <= 1:
        return s
    k = 1.0 / blur
    sw, sh = max(2, int(w * k)), max(2, int(h * k))
    peq = cairo.ImageSurface(cairo.FORMAT_ARGB32, sw, sh)
    c2 = cairo.Context(peq)
    c2.scale(k, k)
    c2.set_source_surface(s, 0, 0)
    c2.get_source().set_filter(cairo.FILTER_GOOD)
    c2.paint()
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c3 = cairo.Context(out)
    c3.scale(w / sw, h / sh)
    c3.set_source_surface(peq, 0, 0)
    c3.get_source().set_filter(cairo.FILTER_BILINEAR)
    c3.paint()
    return out


def imagen_objeto(ctx, cual, x, y, alto, invertida=True, blur=1, a=1.0, achata=1.0):
    """Dibuja la imagen proyectada (dada vuelta) centrada en (x, y) con ese alto."""
    blur = max(1, int(round(blur)))
    s = objeto_surface(cual, blur)
    k = alto / 340
    with en(ctx, x, y, 1.0):
        ctx.scale(k * achata, -k if invertida else k)
        ctx.set_source_surface(s, -150, -170)
        ctx.paint_with_alpha(a)


BUR = (885, 365, 135)        # burbuja que muestra la imagen del fondo


def burbuja_img(ctx, cual, blur=1, invertida=True, a=1.0, desde=None):
    """Lupa que muestra lo que se dibuja en el fondo (la imagen dada vuelta)."""
    if a <= 0.01:
        return
    x, y, r = BUR
    with alfa(ctx, a):
        if desde is not None:
            ctx.move_to(*desde)
            ctx.line_to(x - r * 0.5, y + r * 0.85)
            trazo(ctx, BLANCO, 5, 0.7)
        ctx.arc(x, y, r, 0, TAU)
        ctx.set_source_rgb(*hx("#1A2140"))
        ctx.fill()
        ctx.save()
        ctx.arc(x, y, r, 0, TAU)
        ctx.clip()
        imagen_objeto(ctx, cual, x, y, r * 1.55, invertida=invertida, blur=blur)
        ctx.restore()
        ctx.arc(x, y, r, 0, TAU)
        trazo(ctx, INK, 16)
        ctx.arc(x, y, r, 0, TAU)
        trazo(ctx, RETINA, 6)


def clip_ojo(ctx):
    """Los rayos se ven afuera (antes de la pupila) y adentro del ojo, no después del fondo."""
    ctx.rectangle(0, 0, AGUJERO[0] - 300 + 300, 1920)
    ctx.new_sub_path()
    ctx.arc(OJO_C[0], OJO_C[1], OJO_R - 20, 0, TAU)
    ctx.clip()


@functools.lru_cache(maxsize=None)
def paisaje_surface(blur=1):
    w, h = 760, 520
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, h)
    g.add_color_stop_rgb(0, *hx("#5EC8FF"))
    g.add_color_stop_rgb(1, *CIELO)
    c.rectangle(0, 0, w, h)
    c.set_source(g)
    c.fill()
    c.arc(600, 110, 60, 0, TAU)
    c.set_source_rgb(*SOL)
    c.fill()
    for (x0, x1, y0, col) in ((-50, 420, 300, hx("#7FA7D9")), (250, 820, 280, hx("#6B93C9"))):
        c.move_to(x0, h)
        c.line_to((x0 + x1) / 2, y0 - 150)
        c.line_to(x1, h)
        c.close_path()
        c.set_source_rgb(*col)
        c.fill()
    c.move_to(0, 380)
    c.curve_to(200, 330, 500, 420, 760, 360)
    c.line_to(760, h)
    c.line_to(0, h)
    c.close_path()
    c.set_source_rgb(*PASTO)
    c.fill()
    arbol(c, 170, 330, 0.55)
    # casita
    c.rectangle(470, 330, 110, 90)
    c.set_source_rgb(*hx("#FFE3B3"))
    c.fill()
    c.move_to(455, 335)
    c.line_to(525, 275)
    c.line_to(595, 335)
    c.close_path()
    c.set_source_rgb(*ROJO)
    c.fill()
    c.rectangle(510, 370, 30, 50)
    c.set_source_rgb(*hx("#8A5A2B"))
    c.fill()
    if blur <= 1:
        return s
    k = 1.0 / blur
    sw, sh = int(w * k), int(h * k)
    peq = cairo.ImageSurface(cairo.FORMAT_ARGB32, sw, sh)
    c2 = cairo.Context(peq)
    c2.scale(k, k)
    c2.set_source_surface(s, 0, 0)
    c2.get_source().set_filter(cairo.FILTER_GOOD)
    c2.paint()
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c3 = cairo.Context(out)
    c3.scale(w / sw, h / sh)
    c3.set_source_surface(peq, 0, 0)
    c3.get_source().set_filter(cairo.FILTER_BILINEAR)
    c3.paint()
    return out


PW, PH = 760, 520


def cuadro_paisaje(ctx, x, y, s=1.0, blur=1, nitido=None, agujero=0.0, relleno=0.0, mancha=0.0, negro=0.0,
                   invertida=False, a=1.0, marco_=True):
    """El paisaje ("la imagen") centrado en (x, y). nitido = (cx, cy, r) en coordenadas del cuadro."""
    with en(ctx, x, y, s), alfa(ctx, a):
        ctx.save()
        rrect(ctx, -PW / 2, -PH / 2, PW, PH, 30)
        ctx.clip()
        if invertida:
            ctx.scale(1, -1)
        if mancha > 0.01:
            for k in range(7):
                ctx.set_source_surface(paisaje_surface(2), -PW / 2 + (k - 3) * 26 * mancha, -PH / 2)
                ctx.paint_with_alpha(0.25)
        else:
            ctx.set_source_surface(paisaje_surface(int(blur)), -PW / 2, -PH / 2)
            ctx.paint()
        if nitido is not None:
            cx, cy, r = nitido
            ctx.save()
            ctx.arc(cx, cy, r, 0, TAU)
            ctx.clip()
            ctx.set_source_surface(paisaje_surface(1), -PW / 2, -PH / 2)
            ctx.paint()
            ctx.restore()
            ctx.arc(cx, cy, r, 0, TAU)
            trazo(ctx, AMARILLO, 7)
        if agujero > 0.01:
            ctx.arc(110, -40, 70 * agujero, 0, TAU)
            ctx.set_source_rgba(*NEGRO, 1 - relleno)
            ctx.fill()
        if negro > 0.01:
            ctx.set_source_rgba(*NEGRO, negro)
            ctx.paint()
        ctx.restore()
        if marco_:
            rrect(ctx, -PW / 2, -PH / 2, PW, PH, 30)
            trazo(ctx, INK, 12)


# ------------------------------------------------------------------ la caja y el ojo
OJO_C = (600, 790)
OJO_R = 300
AGUJERO = (380, 790)                 # agujero de la caja / pupila
OBJ = (120, 790)                     # el árbol afuera


def caja_ojo(ctx, m, t, pupila=34, cornea=0.0, lente=0.0, redondo=0.0, musculo=0.0, cables=0.0, nervio=None):
    """m = 0 caja, 1 ojo. La caja de costado se redondea hasta el globo del ojo."""
    x0 = lerp(380, OJO_C[0] - OJO_R, m)
    x1 = lerp(860, OJO_C[0] + OJO_R, m)
    y0 = lerp(530, OJO_C[1] - OJO_R, m)
    y1 = lerp(1050, OJO_C[1] + OJO_R, m)
    r = lerp(14, OJO_R, ease(m, "inout"))
    # cuerpo
    rrect(ctx, x0, y0, x1 - x0, y1 - y0, r)
    c = tuple(lerp(CARTON[k], ESCLERA[k], m) for k in range(3))
    rellena(ctx, c, 12)
    pared = lerp(26, 18, m)
    rrect(ctx, x0 + pared, y0 + pared, x1 - x0 - 2 * pared, y1 - y0 - 2 * pared, max(4, r - pared))
    ci = tuple(lerp(CARTON_IN[k], hx("#1A2140")[k], m) for k in range(3))
    ctx.set_source_rgb(*ci)
    ctx.fill()
    # retina (fondo)
    if m > 0.5:
        ctx.save()
        ctx.arc(OJO_C[0], OJO_C[1], OJO_R - 18, -1.25, 1.25)
        trazo(ctx, RETINA, 18, (m - 0.5) * 2)
        ctx.restore()
    # nervio óptico
    if nervio is not None and m > 0.9:
        ang = 0.22
        nx, ny = OJO_C[0] + OJO_R * math.cos(ang), OJO_C[1] + OJO_R * math.sin(ang)
        with alfa(ctx, nervio):
            ctx.move_to(nx - 10, ny - 26)
            ctx.curve_to(nx + 80, ny - 26, nx + 140, ny + 30, 1120, ny + 70)
            ctx.line_to(1120, ny + 130)
            ctx.curve_to(nx + 140, ny + 90, nx + 80, ny + 26, nx - 10, ny + 26)
            ctx.close_path()
            rellena(ctx, CABLE, 9)
            for k in (-12, 0, 12):
                ctx.move_to(nx + 20, ny + k * 0.8)
                ctx.curve_to(nx + 90, ny + k, nx + 140, ny + 50 + k, 1120, ny + 100 + k)
                trazo(ctx, hx("#E0A800"), 3)
    # agujero / pupila e iris
    ax = lerp(AGUJERO[0], OJO_C[0] - OJO_R, m)
    ctx.rectangle(ax - 30, AGUJERO[1] - pupila, 60, 2 * pupila)
    ctx.set_source_rgb(*ci)
    ctx.fill()
    if m > 0.5:
        a = (m - 0.5) * 2
        for sg in (-1, 1):
            rrect(ctx, ax - 10, AGUJERO[1] + sg * pupila - (90 if sg < 0 else 0), 26, 90, 10)
            ctx.set_source_rgba(*IRIS, a)
            ctx.fill_preserve()
            trazo(ctx, INK, 6, a)
    # córnea
    if cornea > 0.01:
        with alfa(ctx, cornea):
            ctx.save()
            ctx.translate(ax + 10, AGUJERO[1])
            ctx.scale(1, 1.0)
            ctx.arc(110, 0, 200, math.radians(140), math.radians(220))
            ctx.restore()
            ctx.set_source_rgba(*CORNEA, 0.45)
            ctx.fill_preserve()
            trazo(ctx, INK, 9)
    # cristalino
    if lente > 0.01:
        lx = ax + 70
        rx = lerp(26, 52, redondo)
        with alfa(ctx, lente):
            elipse(ctx, lx, AGUJERO[1], rx, 92)
            ctx.set_source_rgba(*LENTE, 0.85)
            ctx.fill_preserve()
            trazo(ctx, INK, 8)
            for sg in (-1, 1):
                my = AGUJERO[1] + sg * 128
                elipse(ctx, lx, my, 30 - 6 * musculo, 24 + 6 * musculo)
                rellena(ctx, MUSCULO, 6)
                ctx.move_to(lx, AGUJERO[1] + sg * 90)
                ctx.line_to(lx, my - sg * 22)
                trazo(ctx, INK, 4)
    # cables por delante de la retina
    if cables > 0.01:
        ang_n = 0.22
        nx = OJO_C[0] + (OJO_R - 30) * math.cos(ang_n)
        ny = OJO_C[1] + (OJO_R - 30) * math.sin(ang_n)
        for k in range(9):
            ang = -1.15 + k * 0.29
            if abs(ang - ang_n) < 0.1:
                continue
            px = OJO_C[0] + (OJO_R - 34) * math.cos(ang)
            py = OJO_C[1] + (OJO_R - 34) * math.sin(ang)
            f = clamp(cables * 1.6 - k * 0.07)
            if f <= 0.01:
                continue
            # arco por dentro hasta el punto de salida
            ctx.move_to(px, py)
            n = 16
            for j in range(1, int(n * f) + 1):
                q = j / n
                aa = lerp(ang, ang_n, q)
                rr = OJO_R - 50 - 30 * math.sin(q * math.pi)
                ctx.line_to(OJO_C[0] + rr * math.cos(aa), OJO_C[1] + rr * math.sin(aa))
            trazo(ctx, CABLE, 6, 0.95)
        ctx.arc(nx, ny, 16 * min(1, cables * 2), 0, TAU)
        rellena(ctx, CABLE, 5)


def rayos(ctx, src_top, src_bot, pivote, xpant, a=1.0, prog_=1.0, foco=None):
    """Dos rayos (de la punta y de la base del objeto) que cruzan en el pivote y llegan a la pantalla."""
    if a <= 0.01:
        return
    for (sx, sy) in (src_top, src_bot):
        px, py = pivote
        if foco is None:
            ex = xpant
            ey = py + (py - sy) * (xpant - px) / (px - sx)
        else:
            ex, ey = xpant, foco
        L1 = math.hypot(px - sx, py - sy)
        L2 = math.hypot(ex - px, ey - py)
        d = (L1 + L2) * prog_
        ctx.move_to(sx, sy)
        if d <= L1:
            ctx.line_to(lerp(sx, px, d / L1), lerp(sy, py, d / L1))
        else:
            ctx.line_to(px, py)
            q = (d - L1) / L2
            ctx.line_to(lerp(px, ex, q), lerp(py, ey, q))
        trazo(ctx, LUZ, 16, 0.25 * a)
        ctx.move_to(sx, sy)
        if d <= L1:
            ctx.line_to(lerp(sx, px, d / L1), lerp(sy, py, d / L1))
        else:
            ctx.line_to(px, py)
            ctx.line_to(lerp(px, ex, (d - L1) / L2), lerp(py, ey, (d - L1) / L2))
        trazo(ctx, LUZ, 6, a)


# ------------------------------------------------------------------ tiempos
T_LUZ = b(1, "luz")
T_FONDO1 = b(1, "fondo")
T_DIBUJA = b(1, "dibuja")
T_VUELTA = b(2, "vuelta")
T_OJO = b(3, "ojo")
T_PROB1 = b(4)
T_BORROSA = b(4, "borrosa")
T_LENTE5 = b(5, "lente")
T_SOLA = b(6, "sola")
T_DIST = b(6, "distancia")
T_OTRA = b(7, "otra")
T_BLANDA = b(7, "blanda")
T_MUSCULO = b(7, "musculo")
T_CERCA = b(7, "cerca")
T_CIEN = b(8, "cien")
T_SENSORES8 = b(8, "sensores")
T_POCA = b(9, "poca")
T_BLANCO = b(9, "blanco")
T_COLORES = b(10, "colores")
T_PROB2 = b(11)
T_CABLES = b(11, "cables")
T_DELANTE = b(11, "delante")
T_MISMO = b(11, "mismo")
T_AHI = b(12)
T_AGUJ13 = b(13, "agujero")
T_CEREBRO13 = b(13, "cerebro")
T_RELLENA = b(13, "rellena")
T_NITIDO = b(14, "nitido")
T_CENTRO = b(14, "centro")
T_SALTA = b(15, "salta")
T_TRES = b(15, "tres")
T_SALTO16 = b(16, "salto")
T_MANCHA = b(16, "mancha")
T_APAGA = b(16, "apaga")
T_CIEGAS = b(17, "ciegas")
T_ENTERAS = b(17, "enteras")
T_LOQUE = b(18)
T_ENTRA18 = b(18, "entra")
T_ARMA = b(19, "arma")
T_FIN = b(20, fin=True)

ARBOL_ALTO = 240
XPANT = 828
ALTO_IMG = ARBOL_ALTO * (XPANT - AGUJERO[0]) / (AGUJERO[0] - OBJ[0])


def puntas_arbol():
    return (OBJ[0], OBJ[1] - ARBOL_ALTO / 2), (OBJ[0], OBJ[1] + ARBOL_ALTO / 2)


# ------------------------------------------------------------------ escenas
def d_apertura(ctx, t):
    S.fondo(ctx, t)
    arbol(ctx, OBJ[0], OBJ[1], 0.8)
    caja_ojo(ctx, 0.0, t)
    top, bot = puntas_arbol()
    p = prog(t, T_LUZ - 0.1, 0.9, "out")
    if t >= T_LUZ - 0.1:
        rayos(ctx, top, bot, AGUJERO, XPANT, prog_=p)
    a_img = prog(t, T_DIBUJA - 0.1, 0.5)
    if a_img > 0.01:
        rrect(ctx, XPANT - 6, 790 - ALTO_IMG / 2, 10, ALTO_IMG, 5)
        ctx.set_source_rgba(*LUZ, 0.9 * a_img)
        ctx.fill()
        burbuja_img(ctx, "arbol", a=pop(t, T_DIBUJA - 0.1), desde=(XPANT, 640))
    if t >= T_VUELTA - 0.2:
        kartel(ctx, "DADO VUELTA", 420, 430, 72, t, T_VUELTA - 0.15, box=AMARILLO)
        # flechita circular
        q = prog(t, T_VUELTA - 0.1, 0.6, "inout")
        with en(ctx, BUR[0], BUR[1], 1.0):
            ctx.arc(0, 0, BUR[2] + 26, -math.pi / 2, -math.pi / 2 + 1.8 * math.pi * q)
            trazo(ctx, BLANCO, 10, 0.9)


def d_ojo(ctx, t):
    S.fondo(ctx, t)
    m = prog(t, b(3) - 0.05, 0.9, "inout")
    arbol(ctx, OBJ[0] - 40 * m, OBJ[1], lerp(0.8, 0.95, m))
    caja_ojo(ctx, m, t)
    kartel(ctx, "TU OJO", 600, 360, 84, t, T_OJO)


XR = OJO_C[0] + OJO_R - 36              # retina sobre el eje


def d_borrosa(ctx, t):
    S.fondo(ctx, t)
    arbol(ctx, OBJ[0] - 40, OBJ[1], 0.95)
    puple = 90
    caja_ojo(ctx, 1.0, t, pupila=puple)
    top, bot = (OBJ[0] - 40, OBJ[1] - 150), (OBJ[0] - 40, OBJ[1] + 150)
    ctx.save()
    clip_ojo(ctx)
    for dy in (-60, 0, 60):
        rayos(ctx, top, bot, (AGUJERO[0], AGUJERO[1] + dy), XR, a=0.6)
    ctx.restore()
    burbuja_img(ctx, "arbol", blur=22, desde=(XR, 700))
    kartel(ctx, "PROBLEMA 1", 600, 330, 60, t, T_PROB1, box=ROJO, fg=BLANCO)
    sello(ctx, "BORROSA", 600, 1200, 84, t, T_BORROSA)


def d_cornea(ctx, t):
    S.fondo(ctx, t)
    arbol(ctx, OBJ[0] - 40, OBJ[1], 0.95)
    c = prog(t, T_LENTE5 - 0.2, 0.4)
    caja_ojo(ctx, 1.0, t, pupila=90, cornea=c)
    top, bot = (OBJ[0] - 40, OBJ[1] - 150), (OBJ[0] - 40, OBJ[1] + 150)
    ctx.save()
    clip_ojo(ctx)
    if c < 1:
        for dy in (-60, 0, 60):
            rayos(ctx, top, bot, (AGUJERO[0], AGUJERO[1] + dy), XR, a=0.6 * (1 - c))
    if c > 0:
        for dy in (-60, 0, 60):
            for (sx, sy), ey in ((top, 790 + 170), (bot, 790 - 170)):
                ctx.move_to(sx, sy)
                ctx.line_to(AGUJERO[0] - 300 + 300, AGUJERO[1] + dy)
                ctx.line_to(XR, ey)
                trazo(ctx, LUZ, 5, 0.8 * c)
    ctx.restore()
    burbuja_img(ctx, "arbol", blur=lerp(22, 1, c), desde=(XR, 700))
    kartel(ctx, "LENTE", 300, 450, 70, t, T_LENTE5 - 0.1)
    if t > T_LENTE5 + 0.4:
        tilde(ctx, 600, 1190, 1.2 * pop(t, T_LENTE5 + 0.4))


def d_cerca(ctx, t):
    S.fondo(ctx, t)
    # la flor se acerca; el árbol sigue nítido pero la flor no
    q = prog(t, b(6), 0.7, "out")
    fx = lerp(-150, 170, q)
    flor(ctx, fx, 760, 1.0)
    caja_ojo(ctx, 1.0, t, pupila=90, cornea=1.0)
    burbuja_img(ctx, "flor", blur=lerp(1, 24, q), desde=(XR, 700))
    kartel(ctx, "CERCA", 220, 470, 70, t, T_DIST - 0.1)
    if t >= T_DIST:
        sello(ctx, "BORROSA", 600, 1200, 80, t, T_DIST + 0.1)


def d_cristalino(ctx, t):
    S.fondo(ctx, t)
    flor(ctx, 170, 760, 1.0)
    l = prog(t, T_OTRA - 0.15, 0.4)
    red = prog(t, T_MUSCULO - 0.1, max(0.4, T_CERCA - T_MUSCULO), "inout")
    caja_ojo(ctx, 1.0, t, pupila=90, cornea=1.0, lente=l, redondo=red, musculo=red)
    burbuja_img(ctx, "flor", blur=lerp(24, 1, red), desde=(XR, 700))
    kartel(ctx, "BLANDA", 420, 400, 66, t, T_BLANDA - 0.1, t1=T_MUSCULO - 0.15, box=hx("#DDF3FF"))
    kartel(ctx, "MÚSCULO", 420, 400, 66, t, T_MUSCULO - 0.1, box=MUSCULO)
    if t > T_CERCA + 0.3:
        tilde(ctx, 600, 1190, 1.2 * pop(t, T_CERCA + 0.3))


def mosaico(ctx, t, modo, ap):
    """Los sensores de la retina vistos de frente: bastones grises, conos de colores."""
    import random
    rnd = random.Random(5)
    r = 30
    dx = r * 2.1
    dy = r * 1.82
    n = 0
    for fila in range(-1, 18):
        for col in range(-1, 18):
            x = 40 + col * dx + (fila % 2) * dx / 2
            y = 300 + fila * dy
            if y > 1340:
                continue
            u = rnd.random()
            cono = u < 0.18
            orden = ((x - 540) ** 2 + (y - 820) ** 2) ** 0.5 / 900
            if orden > ap:
                continue
            n += 1
            if cono:
                col_c = CONOS[int(rnd.random() * 3)]
                on = 1.0 if modo == "conos" else (0.25 if modo == "bastones" else 0.8)
                ctx.arc(x, y, r * 0.8, 0, TAU)
                ctx.set_source_rgba(*col_c, on)
                ctx.fill_preserve()
                trazo(ctx, INK, 4)
            else:
                on = 1.0 if modo == "bastones" else (0.25 if modo == "conos" else 0.8)
                ctx.arc(x, y, r * 0.55, 0, TAU)
                c = BLANCO if modo == "bastones" else BASTON
                ctx.set_source_rgba(*c, on)
                ctx.fill_preserve()
                trazo(ctx, INK, 4)


def d_sensores(ctx, t):
    S.fondo(ctx, t)
    ap = prog(t, b(8), max(0.6, T_SENSORES8 - b(8) + 0.2), "out")
    modo = "todos"
    if t >= T_POCA - 0.2:
        modo = "bastones"
    if t >= T_COLORES - 0.25:
        modo = "conos"
    mosaico(ctx, t, modo, ap * 1.2)
    num = int(100_000_000 * prog(t, T_CIEN - 0.3, 0.8, "out"))
    if t >= T_CIEN - 0.3 and t < T_POCA - 0.2:
        cartel(ctx, f"{num:,}".replace(",", ".") + "+", 540, 270, 80, s=pop(t, T_CIEN - 0.3))
    if t >= T_POCA - 0.2:
        kartel(ctx, "BLANCO Y NEGRO", 540, 270, 72, t, T_POCA - 0.2, t1=T_COLORES - 0.3, box=BLANCO)
        # luna chiquita
        if t < T_COLORES - 0.25:
            with en(ctx, 880, 270, pop(t, T_POCA)):
                ctx.arc(0, 0, 46, 0, TAU)
                rellena(ctx, hx("#E9EDF3"), 6)
                ctx.arc(18, -10, 40, 0, TAU)
                ctx.set_source_rgb(*hx("#13204A"))
                ctx.fill()
    kartel(ctx, "COLORES", 540, 270, 80, t, T_COLORES - 0.2)


def d_cables(ctx, t):
    S.fondo(ctx, t)
    cab = prog(t, T_CABLES - 0.2, max(0.6, T_MISMO - T_CABLES + 0.3), "inout")
    nerv = prog(t, T_MISMO - 0.2, 0.5)
    caja_ojo(ctx, 1.0, t, pupila=60, cornea=1.0, lente=1.0, cables=cab, nervio=nerv)
    kartel(ctx, "PROBLEMA 2", 600, 330, 60, t, T_PROB2, box=ROJO, fg=BLANCO)
    ang_n = 0.22
    nx = OJO_C[0] + (OJO_R - 30) * math.cos(ang_n)
    ny = OJO_C[1] + (OJO_R - 30) * math.sin(ang_n)
    if t >= T_AHI - 0.15:
        s = pop(t, T_AHI - 0.15)
        ctx.arc(nx, ny, 60 * s, 0, TAU)
        trazo(ctx, ROJO, 10)
        sello(ctx, "SIN SENSORES", 600, 1210, 74, t, T_AHI + 0.1)


def cerebro_pincel(ctx, x, y, s, t, pinta=0.0):
    P.cerebro(ctx, x, y, s)
    carita(ctx, x - 10 * s, y - 10 * s, 50 * s, 1.2 * s, ojos="happy" if pinta > 0.5 else "open", boca="grin")
    ang = -0.6 + 0.5 * math.sin(pinta * 12)
    with en(ctx, x + 170 * s, y - 60 * s, s, ang):
        rrect(ctx, -10, -140, 20, 140, 8)
        rellena(ctx, hx("#B8662B"), 5)
        ctx.move_to(-16, -150)
        ctx.curve_to(-16, -190, 16, -190, 16, -150)
        ctx.close_path()
        rellena(ctx, hx("#46C281"), 5)


def d_agujero(ctx, t):
    S.fondo(ctx, t)
    rell = prog(t, T_RELLENA - 0.1, 0.6)
    cuadro_paisaje(ctx, 540, 640, 1.2, agujero=pop(t, T_AGUJ13 - 0.15), relleno=rell)
    s = pop(t, T_CEREBRO13 - 0.2)
    if s > 0.01:
        cerebro_pincel(ctx, 520, 1120, 0.75 * s, t, pinta=rell)
    if rell > 0.95:
        destello(ctx, 540 + 110 * 1.2, 640 - 40 * 1.2, 120, t, T_RELLENA + 0.5)


def d_nitido(ctx, t):
    S.fondo(ctx, t)
    r = 90 * pop(t, T_NITIDO - 0.15)
    cuadro_paisaje(ctx, 540, 700, 1.2, blur=10, nitido=(0, 0, max(1, r)))
    kartel(ctx, "NÍTIDO", 540, 330, 80, t, T_NITIDO - 0.1)
    if t >= T_CENTRO:
        flecha(ctx, 820, 330, 610, 650, t, color=AMARILLO, w=12)


SALTOS = [(-210, -60), (60, 90), (230, -110), (-120, 120), (150, 0), (-240, -120), (40, -40)]


def mirada(t):
    """Posición del punto nítido: salta 3 veces por segundo desde 'salta'."""
    if t < T_SALTA:
        return (0.0, 0.0), 1.0
    k = int((t - T_SALTA) * 3)
    q = ((t - T_SALTA) * 3) % 1
    p0 = (0.0, 0.0) if k == 0 else SALTOS[(k - 1) % len(SALTOS)]
    p1 = SALTOS[k % len(SALTOS)]
    f = clamp(q / 0.12)                      # el salto dura una fracción
    return (lerp(p0[0], p1[0], ease(f, "inout")), lerp(p0[1], p1[1], ease(f, "inout"))), f


def ojo_frente(ctx, x, y, s, look, parpado=0.0):
    with en(ctx, x, y, s):
        elipse(ctx, 0, 0, 200, 120)
        rellena(ctx, ESCLERA, 10)
        ctx.save()
        elipse(ctx, 0, 0, 200, 120)
        ctx.clip()
        lx, ly = look
        ctx.arc(lx * 0.4, ly * 0.4, 70, 0, TAU)
        rellena(ctx, IRIS, 6)
        ctx.arc(lx * 0.45, ly * 0.45, 32, 0, TAU)
        ctx.set_source_rgb(*NEGRO)
        ctx.fill()
        ctx.arc(lx * 0.45 - 14, ly * 0.45 - 16, 10, 0, TAU)
        ctx.set_source_rgb(*BLANCO)
        ctx.fill()
        ctx.restore()


def d_salta(ctx, t):
    S.fondo(ctx, t)
    (lx, ly), f = mirada(t)
    ojo_frente(ctx, 540, 380, 1.0, (lx, ly))
    cuadro_paisaje(ctx, 540, 930, 1.05, blur=10, nitido=(lx, ly, 80))
    kartel(ctx, "3 POR SEGUNDO", 540, 1300, 70, t, T_TRES - 0.1)


def interruptor(ctx, x, y, s, on):
    with en(ctx, x, y, s):
        rrect(ctx, -55, -85, 110, 170, 20)
        rellena(ctx, BLANCO, 7)
        rrect(ctx, -22, -55, 44, 110, 14)
        ctx.set_source_rgb(*hx("#C9D1DE"))
        ctx.fill()
        yy = -30 if on else 30
        rrect(ctx, -26, yy - 26, 52, 52, 12)
        rellena(ctx, VERDE if on else ROJO, 6)


def d_mancha(ctx, t):
    S.fondo(ctx, t)
    (lx, ly), f = mirada(t)
    saltando = 0.0 < f < 1.0
    apagado = t >= T_APAGA and saltando
    m = 1.0 if (saltando and t >= T_MANCHA - 0.2) else 0.0
    ojo_frente(ctx, 540, 360, 0.9, (lx, ly))
    cuadro_paisaje(ctx, 540, 860, 1.05, blur=10, nitido=None if m else (lx, ly, 80), mancha=m,
                   negro=1.0 if (apagado or (T_APAGA - 0.05 <= t < T_APAGA + 0.35)) else 0.0)
    s = pop(t, T_CEREBRO_16 - 0.2) if t >= T_CEREBRO_16 - 0.2 else 0
    if s > 0.01:
        P.cerebro(ctx, 260, 1260, 0.45 * s)
        carita(ctx, 255, 1255, 22, 0.55, ojos="open", boca="grin")
        interruptor(ctx, 420, 1250, 0.6 * s, not (T_APAGA - 0.05 <= t < T_APAGA + 0.35) and not apagado)
    if t >= T_CIEGAS - 0.1:
        kartel(ctx, "A CIEGAS", 700, 1250, 66, t, T_CIEGAS - 0.1, box=NEGRO, fg=BLANCO)
    if t >= T_ENTERAS - 0.1:
        signo(ctx, "?", 920, 300, 120, t, T_ENTERAS - 0.05)


def d_arma(ctx, t):
    S.fondo(ctx, t)
    # lo que entra (borroso, dado vuelta, con agujero) y lo que ves
    cuadro_paisaje(ctx, 290, 560, 0.6, blur=10, agujero=1.0, invertida=True)
    texto(ctx, "ENTRA", 290, 360, 54, sw=8)
    s = pop(t, T_ENTRA18 + 0.2)
    if s > 0.01:
        cuadro_paisaje(ctx, 790, 560, 0.6 * s)
        texto(ctx, "VES", 790, 360, 54, sw=8, fill=AMARILLO, alpha=s)
    texto(ctx, "≠", 540, 560, 120, fill=ROJO, sw=10, alpha=prog(t, T_ENTRA18 + 0.3, 0.3) * sale(t, T_ARMA - 0.3))
    c = pop(t, b(19) - 0.1)
    if c > 0.01:
        P.cerebro(ctx, 540, 1020, 0.85 * c, brillo=0.6 * prog(t, T_ARMA, 0.4))
        carita(ctx, 530, 1010, 40, 1.0, ojos="happy", boca="grin")
        if t > T_ARMA - 0.2:
            flecha(ctx, 330, 800, 450, 930, t, color=BLANCO, w=12)
            flecha(ctx, 640, 930, 760, 800, t, color=AMARILLO, w=12)
    sello(ctx, "LO ARMA", 540, 1290, 76, t, T_ARMA)


def d_cierre(ctx, t):
    if t >= T_FIN:
        d_apertura(ctx, t - TOTAL)        # la caja del primer cuadro; la voz sigue con "Esto es una caja…"
        return
    S.fondo(ctx, t)
    m = 1 - prog(t, b(20), max(0.5, T_FIN - b(20) - 0.05), "inout")
    arbol(ctx, OBJ[0] - 40 * m, OBJ[1], lerp(0.8, 0.95, m))
    caja_ojo(ctx, m, t)


T_CEREBRO_16 = b(16, "cerebro")

S.ESCENAS = [
    (0.0, d_apertura),
    (b(3) - 0.12, d_ojo),
    (T_PROB1 - 0.12, d_borrosa),
    (b(5) - 0.12, d_cornea),
    (b(6) - 0.12, d_cerca),
    (b(7) - 0.12, d_cristalino),
    (b(8) - 0.12, d_sensores),
    (T_PROB2 - 0.12, d_cables),
    (b(13) - 0.12, d_agujero),
    (b(14) - 0.12, d_nitido),
    (b(15) - 0.12, d_salta),
    (b(16) - 0.12, d_mancha),
    (T_LOQUE - 0.12, d_arma),
    (b(20) - 0.12, d_cierre),
]
S.SIN_PUNCH = {d_ojo, d_cerca, d_cristalino, d_salta, d_mancha}


def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    ev(T_LUZ - 0.1, "whoosh", 0.3)
    ev(T_DIBUJA - 0.1, "pop", 0.35)
    ev(T_VUELTA - 0.15, "boing", 0.3)
    ev(T_OJO, "pop", 0.4)
    ev(T_PROB1, "pop", 0.35)
    ev(T_BORROSA, "clunk", 0.45)
    ev(T_LENTE5 - 0.2, "pop", 0.4)
    ev(T_LENTE5 + 0.4, "ding", 0.35)
    ev(b(6), "whoosh", 0.3)
    ev(T_DIST + 0.1, "clunk", 0.4)
    ev(T_OTRA - 0.15, "pop", 0.35)
    ev(T_MUSCULO - 0.1, "boing", 0.25)
    ev(T_CERCA + 0.3, "ding", 0.35)
    for k in range(12):
        ev(T_CIEN - 0.3 + 0.07 * k, "tick", 0.12, f=1200 + 50 * k, d=0.03)
    ev(T_POCA - 0.2, "pop", 0.35)
    ev(T_COLORES - 0.2, "pop", 0.4)
    ev(T_PROB2, "pop", 0.35)
    ev(T_MISMO - 0.2, "whoosh", 0.3)
    ev(T_AHI + 0.1, "clunk", 0.45)
    ev(T_AGUJ13 - 0.15, "plop", 0.4)
    ev(T_CEREBRO13 - 0.2, "pop", 0.35)
    ev(T_RELLENA + 0.5, "ding", 0.3)
    ev(T_NITIDO - 0.15, "pop", 0.35)
    k = 0
    while T_SALTA + k / 3 < b(18):
        ev(T_SALTA + k / 3, "tick", 0.16, f=1400, d=0.03)
        k += 1
    ev(T_TRES - 0.1, "pop", 0.35)
    ev(T_APAGA - 0.05, "clic", 0.6)
    ev(T_CIEGAS - 0.1, "golpe", 0.4)
    ev(T_ENTERAS - 0.05, "pop", 0.3)
    ev(T_ENTRA18 + 0.2, "pop", 0.35)
    ev(b(19) - 0.1, "pop", 0.4)
    ev(T_ARMA, "clunk", 0.45)
    ev(b(20), "whoosh", 0.3)
    return E


S.eventos = eventos

if __name__ == "__main__":
    S.main()
