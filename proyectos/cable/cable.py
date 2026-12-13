"""Short "¿Cómo cruza internet el océano?" — formato "cómo" en cadena de problemas (armazón en cadena/marco.py).

Hilo: una luz que se prende y se apaga tiene que cruzar 6.000 km de mar. Cada solución trae el problema siguiente:
se abre (fibra) → se apaga (repetidores) → sin enchufes (cobre desde la costa) → anclas (gancho y empalme).
El cierre vuelve a la linterna del primer cuadro para el loop.

    python proyectos/cable/cable.py --escenas        # hoja con cada escena -> proyectos/cable/fotos/hoja.png
    python proyectos/cable/cable.py --probar
    python proyectos/cable/cable.py                  # render -> salidas/como_cruza_internet_el_oceano.mp4
"""
import math
import os
import sys

import cairo

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "cadena"))
import marco  # noqa: E402
from marco import TAU  # noqa: E402
from pantalla import AMARILLO, BLANCO, INK, cartel, clamp, ease, flecha, hx, lerp, pop, prog, rrect, texto  # noqa: E402
from picante import carita  # noqa: E402
from tierra import (CREMA, ROJO, VERDE, alfa, cruz_roja, destello, elipse, en, kartel, rellena, sale, sello,  # noqa: E402
                    signo, tilde, trazo)

NARRACION = [
    "Esto es una linterna.",                                                          # b0
    "Prendida, es un uno.",                                                           # b1
    "Apagada, un cero.",                                                              # b2
    "Con eso se escribe cualquier mensaje.",                                          # b3
    "Ahora, haz que ese mensaje cruce el océano Atlántico.",                          # b4
    "Primer problema: la luz se abre y se pierde.",                                   # b5
    "Así que la metes en un hilo de vidrio, fino como un pelo.",                      # b6
    "Rebota adentro y no se escapa.",                                                 # b7
    "Pero el vidrio se come la luz.",                                                 # b8
    "A los setenta kilómetros, casi no queda nada.",                                  # b9
    "Así que pones una caja que la vuelve a encender.",                               # b10
    "Para cruzar el océano, necesitas unas cien.",                                    # b11
    "Nuevo problema: en el fondo del mar no hay enchufes.",                           # b12
    "Así que, desde la costa, mandas diez mil voltios por un tubo de cobre dentro del cable.",  # b13
    "Y si un ancla lo corta, un barco baja un gancho enorme, lo pesca del fondo y lo vuelve a unir.",  # b14
    "Así cruza casi todo lo que viaja entre continentes.",                            # b15
    "Este video también.",                                                            # b16
    "Y todo empieza con una luz que se prende y se apaga.",                           # b17
    "Esto es una linterna.",                                                          # b18
]
S = marco.Short(AQUI, NARRACION, cola=0.4, salida="como_cruza_internet_el_oceano.mp4")
b = S.b
TOTAL = S.TOTAL

# ------------------------------------------------------------------ colores
NARANJA = hx("#FF8A1F")
NARANJA2 = hx("#D9640A")
CABEZA = hx("#3A3F55")
LUZ = hx("#FFE27A")
LUZ2 = hx("#FFF7CF")
LENTE_OFF = hx("#9FB3C8")
VIDRIO = hx("#BFF1FF")
VIDRIO2 = hx("#7FD7F2")
MAR = hx("#1C6DB5")
MAR2 = hx("#0A2B63")
ARENA = hx("#D7B36F")
ARENA2 = hx("#B08A48")
TIERRA = hx("#5CC46A")
TIERRA2 = hx("#3C9A4B")
COBRE = hx("#E8893A")
COBRE2 = hx("#B8601E")
ACERO = hx("#B9C2D0")
ACERO2 = hx("#7D8798")
PLASTICO = hx("#2B2F3D")
CAJA = hx("#C9D1DE")
CASCO = hx("#E5383B")
CASCO2 = hx("#2B2F3D")
CABINA = hx("#F6EEDC")
RAYO = hx("#FFE600")
PELO = hx("#7A4A22")


def per(f):
    return S.per(f)


# ------------------------------------------------------------------ piezas
def linterna(ctx, x, y, s, on, t, cara="smile", ojos="open", look=(0.4, 0), brillo=1.0):
    """Linterna de costado que apunta a la derecha; (x, y) = centro del cuerpo."""
    with en(ctx, x, y, s):
        if on > 0.01:
            g = cairo.RadialGradient(205, 0, 10, 205, 0, 260)
            g.add_color_stop_rgba(0, *LUZ2, 0.85 * on * brillo)
            g.add_color_stop_rgba(1, *LUZ, 0)
            ctx.set_source(g)
            ctx.arc(205, 0, 260, 0, TAU)
            ctx.fill()
        # cuerpo
        rrect(ctx, -210, -58, 335, 116, 34)
        rellena(ctx, NARANJA, 8)
        for gx in (-170, -145, -120):
            ctx.move_to(gx, -38)
            ctx.line_to(gx, 38)
            trazo(ctx, NARANJA2, 7)
        # botón
        bh = 14 if on > 0.5 else 22
        rrect(ctx, -10, -58 - bh, 54, bh + 8, 8)
        rellena(ctx, hx("#E5252A"), 6)
        # cabeza
        ctx.move_to(118, -58)
        ctx.line_to(200, -88)
        ctx.line_to(200, 88)
        ctx.line_to(118, 58)
        ctx.close_path()
        rellena(ctx, CABEZA, 8)
        elipse(ctx, 204, 0, 16, 84)
        c = tuple(lerp(LENTE_OFF[k], LUZ2[k], on) for k in range(3))
        rellena(ctx, c, 7)
        carita(ctx, -20, 6, 46, 1.05, ojos=ojos, boca=cara, look=look)


def haz(ctx, L, abre, a, x0=212, y0=0, h0=72):
    """Cono de luz desde la lente: L de largo; abre = ensanche al final."""
    if a <= 0.01 or L <= 1:
        return
    g = cairo.LinearGradient(x0, 0, x0 + L, 0)
    g.add_color_stop_rgba(0, *LUZ2, 0.95 * a)
    g.add_color_stop_rgba(0.55, *LUZ, 0.55 * a)
    g.add_color_stop_rgba(1, *LUZ, 0)
    ctx.move_to(x0, y0 - h0)
    ctx.line_to(x0 + L, y0 - h0 - abre)
    ctx.line_to(x0 + L, y0 + h0 + abre)
    ctx.line_to(x0, y0 + h0)
    ctx.close_path()
    ctx.set_source(g)
    ctx.fill()


def bolita_luz(ctx, x, y, r, a=1.0, cara="smile", ojos="open", look=(0.5, 0), sudor=False, t=0.0):
    if a <= 0.01 or r <= 1:
        return
    g = cairo.RadialGradient(x, y, r * 0.3, x, y, r * 2.6)
    g.add_color_stop_rgba(0, *LUZ2, 0.8 * a)
    g.add_color_stop_rgba(1, *LUZ, 0)
    ctx.set_source(g)
    ctx.arc(x, y, r * 2.6, 0, TAU)
    ctx.fill()
    with alfa(ctx, a):
        ctx.arc(x, y, r, 0, TAU)
        rellena(ctx, LUZ, max(3, r * 0.08))
        k = r / 60
        carita(ctx, x, y + 4 * k, 26 * k, 0.75 * k, ojos=ojos, boca=cara, look=look,
               ceja="worried" if sudor else None)
        if sudor:
            yy = y - r * 0.5 + (t * 60) % 30
            ctx.move_to(x + r * 0.7, yy)
            ctx.curve_to(x + r * 0.62, yy + 14 * k, x + r * 0.78, yy + 22 * k, x + r * 0.86, yy + 12 * k)
            ctx.close_path()
            rellena(ctx, hx("#8FD3FF"), 3)


def burbuja(ctx, x, y, s, txt="¡HOLA!"):
    if s <= 0.01:
        return
    with en(ctx, x, y, s):
        rrect(ctx, -150, -70, 300, 120, 40)
        ctx.move_to(-90, 46)
        ctx.line_to(-120, 96)
        ctx.line_to(-40, 50)
        ctx.close_path()
        rellena(ctx, BLANCO, 8)
        rrect(ctx, -150, -70, 300, 120, 40)
        ctx.set_source_rgb(*BLANCO)
        ctx.fill()
        texto(ctx, txt, 0, -10, 64, fill=INK, stroke=None)


def digito(ctx, d, x, y, size, a=1.0, col=LUZ):
    if a > 0.01:
        texto(ctx, d, x, y, size, fill=col, sw=9, alpha=a)


SUP = 600          # superficie del mar
FONDO = 1250       # fondo del mar


def oceano(ctx, t, sup=SUP, fondo=FONDO, costas=True, etiquetas=True, cielo=True):
    """Corte del Atlántico de costa a costa."""
    if cielo:
        g = cairo.LinearGradient(0, sup - 260, 0, sup)
        g.add_color_stop_rgba(0, 0.55, 0.82, 1.0, 0.0)
        g.add_color_stop_rgba(1, 0.55, 0.82, 1.0, 0.28)
        ctx.rectangle(0, sup - 260, 1080, 260)
        ctx.set_source(g)
        ctx.fill()
    # agua
    ctx.move_to(0, sup)
    for i in range(0, 1081, 20):
        ctx.line_to(i, sup + 9 * math.sin(i * 0.035 + t * per(2.4)))
    ctx.line_to(1080, fondo + 40)
    ctx.line_to(0, fondo + 40)
    ctx.close_path()
    g = cairo.LinearGradient(0, sup, 0, fondo)
    g.add_color_stop_rgb(0, *MAR)
    g.add_color_stop_rgb(1, *MAR2)
    ctx.set_source(g)
    ctx.fill_preserve()
    trazo(ctx, INK, 7)
    # rayitos de luz en el agua
    for k in range(5):
        x = 140 + k * 200 + 30 * math.sin(t * per(0.6) + k)
        ctx.move_to(x, sup + 20)
        ctx.line_to(x - 70, sup + 360)
        trazo(ctx, BLANCO, 16, 0.05)
    # fondo
    ctx.move_to(0, fondo)
    for i in range(0, 1081, 30):
        ctx.line_to(i, fondo + 14 * math.sin(i * 0.013) + 8 * math.sin(i * 0.05))
    ctx.line_to(1080, 1400)
    ctx.line_to(0, 1400)
    ctx.close_path()
    rellena(ctx, ARENA, 7)
    if costas:
        for lado in (0, 1):
            with en(ctx, 0 if lado == 0 else 1080, 0):
                sx = 1 if lado == 0 else -1
                # talud de arena hasta el fondo
                ctx.move_to(0, sup - 100)
                ctx.line_to(sx * 70, sup - 104)
                ctx.curve_to(sx * 92, sup - 70, sx * 98, sup - 10, sx * 104, sup + 20)
                ctx.curve_to(sx * 112, sup + 300, sx * 120, fondo - 160, sx * 175, fondo + 10)
                ctx.line_to(0, fondo + 60)
                ctx.close_path()
                rellena(ctx, ARENA2, 7)
                # tierra firme
                ctx.move_to(0, sup - 100)
                ctx.line_to(sx * 70, sup - 104)
                ctx.curve_to(sx * 92, sup - 70, sx * 98, sup - 10, sx * 104, sup + 20)
                ctx.line_to(0, sup + 20)
                ctx.close_path()
                rellena(ctx, TIERRA, 7)
        if etiquetas:
            texto(ctx, "AMÉRICA", 95, sup - 150, 34, sw=7)
            texto(ctx, "EUROPA", 988, sup - 150, 34, sw=7)


def y_fondo(x):
    return FONDO + 14 * math.sin(x * 0.013) + 8 * math.sin(x * 0.05) - 10


def cable_fondo(ctx, x0, x1, a=1.0, w=14, col=PLASTICO):
    ctx.move_to(x0, y_fondo(x0))
    for x in range(int(x0), int(x1) + 1, 20):
        ctx.line_to(x, y_fondo(x))
    trazo(ctx, INK, w + 8, a)
    ctx.move_to(x0, y_fondo(x0))
    for x in range(int(x0), int(x1) + 1, 20):
        ctx.line_to(x, y_fondo(x))
    trazo(ctx, col, w, a)


def repetidor(ctx, x, y, s, luz=0.0, cara="smile", ojos="open", ceja=None, look=(0, 0)):
    with en(ctx, x, y, s):
        if luz > 0.01:
            g = cairo.RadialGradient(0, 0, 20, 0, 0, 200)
            g.add_color_stop_rgba(0, *LUZ2, 0.8 * luz)
            g.add_color_stop_rgba(1, *LUZ, 0)
            ctx.set_source(g)
            ctx.arc(0, 0, 200, 0, TAU)
            ctx.fill()
        for sx in (-1, 1):
            ctx.move_to(sx * 95, -20)
            ctx.line_to(sx * 150, -10)
            ctx.line_to(sx * 150, 10)
            ctx.line_to(sx * 95, 20)
            ctx.close_path()
            rellena(ctx, ACERO2, 6)
        rrect(ctx, -110, -62, 220, 124, 58)
        rellena(ctx, CAJA, 8)
        for sx in (-62, 62):
            ctx.move_to(sx, -58)
            ctx.line_to(sx, 58)
            trazo(ctx, ACERO2, 6)
        carita(ctx, 0, 4, 30, 0.8, ojos=ojos, boca=cara, ceja=ceja, look=look)


def mini_repetidor(ctx, x, y, s, luz=0.0):
    with en(ctx, x, y, s):
        if luz > 0.01:
            g = cairo.RadialGradient(0, 0, 4, 0, 0, 70)
            g.add_color_stop_rgba(0, *LUZ2, 0.9 * luz)
            g.add_color_stop_rgba(1, *LUZ, 0)
            ctx.set_source(g)
            ctx.arc(0, 0, 70, 0, TAU)
            ctx.fill()
        rrect(ctx, -26, -15, 52, 30, 14)
        c = tuple(lerp(CAJA[k], LUZ[k], luz) for k in range(3))
        rellena(ctx, c, 5)


def barco(ctx, x, y, s, t, cable=False):
    """Barco de costado sobre la superficie; (x, y) = línea de flotación al centro."""
    bam = 6 * math.sin(t * per(1.6))
    with en(ctx, x, y + bam, s, math.radians(1.5 * math.sin(t * per(1.1)))):
        ctx.move_to(-170, -46)
        ctx.line_to(170, -46)
        ctx.line_to(130, 30)
        ctx.line_to(-140, 30)
        ctx.close_path()
        rellena(ctx, CASCO, 7)
        ctx.move_to(-152, -6)
        ctx.line_to(152, -6)
        trazo(ctx, CASCO2, 9)
        rrect(ctx, -60 if not cable else -130, -120, 130, 76, 12)
        rellena(ctx, CABINA, 7)
        for k in range(3):
            rrect(ctx, (-46 if not cable else -116) + k * 38, -102, 24, 22, 5)
            rellena(ctx, hx("#8FD3FF"), 4)
        rrect(ctx, 30 if not cable else -40, -170, 26, 54, 6)
        rellena(ctx, CASCO2, 6)
        if cable:   # pórtico de popa
            ctx.move_to(70, -46)
            ctx.line_to(120, -150)
            ctx.line_to(170, -46)
            trazo(ctx, INK, 16)
            ctx.move_to(70, -46)
            ctx.line_to(120, -150)
            ctx.line_to(170, -46)
            trazo(ctx, AMARILLO, 9)


def ancla(ctx, x, y, s, rot=0.0):
    with en(ctx, x, y, s, rot):
        ctx.move_to(0, -70)
        ctx.line_to(0, 60)
        trazo(ctx, INK, 22)
        ctx.move_to(-28, -40)
        ctx.line_to(28, -40)
        trazo(ctx, INK, 18)
        ctx.arc(0, -84, 16, 0, TAU)
        trazo(ctx, INK, 12)
        ctx.move_to(-62, 22)
        ctx.curve_to(-50, 70, 50, 70, 62, 22)
        trazo(ctx, INK, 22)
        for sx in (-1, 1):
            ctx.move_to(sx * 62, 22)
            ctx.line_to(sx * 76, 4)
            trazo(ctx, INK, 18)
        for col, w in ((ACERO2, 12),):
            ctx.move_to(0, -70)
            ctx.line_to(0, 60)
            trazo(ctx, col, w)
            ctx.move_to(-62, 22)
            ctx.curve_to(-50, 70, 50, 70, 62, 22)
            trazo(ctx, col, w)


def gancho(ctx, x, y, s):
    """Rezón de varios dientes (grapnel)."""
    with en(ctx, x, y, s):
        ctx.move_to(0, -60)
        ctx.line_to(0, 40)
        trazo(ctx, INK, 22)
        ctx.move_to(0, -60)
        ctx.line_to(0, 40)
        trazo(ctx, AMARILLO, 12)
        for sx in (-1, 1):
            for col, w in ((INK, 20), (AMARILLO, 10)):
                ctx.move_to(0, 34)
                ctx.curve_to(sx * 30, 60, sx * 62, 40, sx * 60, 0)
                trazo(ctx, col, w)


def corte_cable(ctx, x, y, R, t, cobre=0.0, a=1.0):
    """Sección del cable: fibras en un tubo de acero, cobre, plástico."""
    with en(ctx, x, y, 1.0), alfa(ctx, a):
        ctx.arc(0, 0, R, 0, TAU)
        rellena(ctx, PLASTICO, 8)
        ctx.arc(0, 0, R * 0.62, 0, TAU)
        c = tuple(lerp(COBRE[k], hx("#FFC27A")[k], cobre * (0.5 + 0.5 * math.sin(t * 14))) for k in range(3))
        rellena(ctx, c, 6)
        ctx.arc(0, 0, R * 0.42, 0, TAU)
        rellena(ctx, ACERO, 6)
        ctx.arc(0, 0, R * 0.28, 0, TAU)
        rellena(ctx, hx("#FFF3B0"), 4)
        for k in range(8):
            ang = k * TAU / 8
            ctx.arc(R * 0.15 * math.cos(ang), R * 0.15 * math.sin(ang), R * 0.055, 0, TAU)
            rellena(ctx, VIDRIO, 3)


def rayito(ctx, x, y, s, a=1.0):
    with en(ctx, x, y, s), alfa(ctx, a):
        ctx.move_to(10, -50)
        ctx.line_to(-24, 6)
        ctx.line_to(2, 6)
        ctx.line_to(-12, 50)
        ctx.line_to(26, -10)
        ctx.line_to(0, -10)
        ctx.close_path()
        rellena(ctx, RAYO, 6)


def enchufe(ctx, x, y, s):
    with en(ctx, x, y, s):
        rrect(ctx, -80, -80, 160, 160, 30)
        rellena(ctx, BLANCO, 8)
        ctx.arc(0, 0, 54, 0, TAU)
        rellena(ctx, hx("#E9EDF3"), 6)
        for sx in (-1, 1):
            ctx.arc(sx * 20, 0, 9, 0, TAU)
            ctx.set_source_rgb(*INK)
            ctx.fill()


def pez(ctx, x, y, s, t, col=hx("#FF9F43")):
    with en(ctx, x, y, s):
        cola = 10 * math.sin(t * 9)
        ctx.move_to(-40, 0)
        ctx.line_to(-70, -24 + cola)
        ctx.line_to(-70, 24 + cola)
        ctx.close_path()
        rellena(ctx, col, 5)
        elipse(ctx, 0, 0, 46, 28)
        rellena(ctx, col, 5)
        ctx.arc(22, -6, 6, 0, TAU)
        ctx.set_source_rgb(*INK)
        ctx.fill()


def estacion(ctx, x, y, s):
    """Estación de amarre en la costa."""
    with en(ctx, x, y, s):
        rrect(ctx, -70, -110, 140, 110, 10)
        rellena(ctx, CABINA, 7)
        ctx.move_to(-82, -110)
        ctx.line_to(0, -160)
        ctx.line_to(82, -110)
        ctx.close_path()
        rellena(ctx, ROJO, 7)
        rrect(ctx, -20, -56, 40, 56, 6)
        rellena(ctx, CABEZA, 5)


def telefono_mini(ctx, x, y, s, t):
    with en(ctx, x, y, s):
        rrect(ctx, -70, -130, 140, 260, 26)
        rellena(ctx, CABEZA, 8)
        rrect(ctx, -56, -110, 112, 220, 14)
        ctx.set_source_rgb(*hx("#13204A"))
        ctx.fill()
        linterna(ctx, -6, -10, 0.2, 0.5 + 0.5 * math.sin(t * 12), t)
        rrect(ctx, -46, 82, 92, 8, 4)
        ctx.set_source_rgba(1, 1, 1, 0.35)
        ctx.fill()
        rrect(ctx, -46, 82, 92 * ((t * 0.3) % 1), 8, 4)
        ctx.set_source_rgb(*hx("#FF2D2D"))
        ctx.fill()


# ------------------------------------------------------------------ tiempos clave
T_PREND = b(1, "prendida")
T_UNO = b(1, "uno")
T_APAG = b(2, "apagada")
T_CERO = b(2, "cero")
T_ESCRIBE = b(3, "escribe")
T_MENSAJE = b(3, "mensaje")
T_AHORA = b(4)
T_CRUCE = b(4, "cruce")
T_ATLANT = b(4, "atlantico")
T_PROB1 = b(5)
T_ABRE = b(5, "abre")
T_PIERDE = b(5, "pierde")
T_METES = b(6, "metes")
T_HILO = b(6, "hilo")
T_PELO = b(6, "pelo")
T_REBOTA = b(7)
T_ESCAPA = b(7, "escapa")
T_COME = b(8, "come")
T_SETENTA = b(9, "setenta")
T_NADA = b(9, "nada")
T_CAJA = b(10, "caja")
T_ENCENDER = b(10, "encender")
T_CRUZAR = b(11)
T_CIEN = b(11, "cien")
T_PROB2 = b(12)
T_ENCHUFES = b(12, "enchufes")
T_COSTA = b(13, "costa")
T_VOLTIOS = b(13, "voltios")
T_COBRE = b(13, "cobre")
T_CABLE13 = b(13, "cable")
T_ANCLA = b(14, "ancla")
T_CORTA = b(14, "corta")
T_BARCO = b(14, "barco")
T_GANCHO = b(14, "gancho")
T_PESCA = b(14, "pesca")
T_UNIR = b(14, "unir")
T_CASI = b(15, "casi")
T_CONT = b(15, "continentes")
T_VIDEO = b(16)
T_PRENDE = b(17, "prende")
T_APAGA = b(17, "apaga")

LX, LY = 330, 760          # linterna del primer cuadro
LS = 1.2


# ------------------------------------------------------------------ escenas
def estado_lint(t):
    """Prendida/apagada de la linterna en la apertura (t puede ser negativo en el cierre)."""
    if t < T_PREND:
        return 0.0
    if t < T_APAG:
        return 1.0
    if t < T_ESCRIBE:
        return 0.0
    # morse: parpadea mientras escribe el mensaje
    if t < T_MENSAJE + 0.2:
        return 1.0 if int((t - T_ESCRIBE) * 7) % 3 != 2 else 0.0
    return 1.0


def d_apertura(ctx, t):
    S.fondo(ctx, t)
    on = estado_lint(t)
    with en(ctx, LX, LY, LS):
        haz(ctx, 470 * on, 110, on)
    linterna(ctx, LX, LY, LS, on, t, cara="grin" if on > 0.5 else "smile",
             ojos="happy" if (T_UNO < t < T_APAG) else "open")
    # el 1 y el 0
    if T_PREND - 0.05 <= t < T_ESCRIBE + 0.3:
        s1 = pop(t, T_UNO - 0.1) * sale(t, T_APAG)
        if s1 > 0.01:
            with en(ctx, LX + 560, LY, s1):
                digito(ctx, "1", 0, 0, 260)
        s0 = pop(t, T_CERO - 0.1) * sale(t, T_ESCRIBE + 0.1)
        if s0 > 0.01:
            with en(ctx, LX + 560, LY, s0):
                digito(ctx, "0", 0, 0, 260, col=hx("#9FB3C8"))
    # chorro de unos y ceros que arma el mensaje
    if t >= T_ESCRIBE:
        seq = "1011001110100101"
        for k, ch in enumerate(seq):
            tk = T_ESCRIBE + k * 0.09
            q = (t - tk) / 0.9
            if 0 <= q < 1:
                x = LX + 280 + q * 400
                y = LY - 40 * math.sin(q * 3 + k)
                digito(ctx, ch, x, y, 70, a=1 - max(0, q - 0.7) / 0.3)
        burbuja(ctx, LX + 420, LY - 330, 1.15 * pop(t, T_MENSAJE - 0.05))


def d_oceano(ctx, t):
    S.fondo(ctx, t)
    oceano(ctx, t, etiquetas=False)
    texto(ctx, "AMÉRICA", 120, SUP - 225, 34, sw=7)
    texto(ctx, "EUROPA", 985, SUP - 150, 34, sw=7)
    # linterna chiquita en la costa izquierda
    lx, ly = 52, SUP - 132
    on = 1.0 if t >= T_PROB1 - 0.1 else 0.0
    if on:
        L = 120 + 900 * prog(t, T_ABRE - 0.25, 0.9, "out")
        with en(ctx, lx, ly, 0.36):
            haz(ctx, L / 0.36, L / 0.36 * 0.9, 1.0 - 0.7 * prog(t, T_PIERDE - 0.2, 0.6))
    linterna(ctx, lx, ly, 0.36, on, t, ojos="open" if t < T_PIERDE else "wide",
             cara="smile" if t < T_PIERDE else "o")
    burbuja(ctx, lx + 200, ly - 70, 0.5 * pop(t, T_AHORA - 0.3) * sale(t, T_PROB1))
    # 6.000 km
    s = pop(t, T_CRUCE) * sale(t, T_PROB1 - 0.1)
    if s > 0.01:
        with alfa(ctx, s):
            ctx.move_to(200, 330)
            ctx.line_to(880, 330)
            trazo(ctx, INK, 18)
            ctx.move_to(200, 330)
            ctx.line_to(880, 330)
            trazo(ctx, BLANCO, 8)
            for sx, x0 in ((1, 200), (-1, 880)):
                ctx.move_to(x0 + sx * 40, 300)
                ctx.line_to(x0, 330)
                ctx.line_to(x0 + sx * 40, 360)
                trazo(ctx, BLANCO, 8)
        cartel(ctx, "6.000 KM", 540, 245, 76, s=s)
    if t >= T_PROB1:
        kartel(ctx, "PROBLEMA 1", 540, 280, 60, t, T_PROB1, box=ROJO, fg=BLANCO)
        sello(ctx, "SE PIERDE", 640, 860, 84, t, T_PIERDE)
        signo(ctx, "?", 470, 680, 130, t, T_PIERDE + 0.25)


def hebra(ctx, x0, y0, x1, y1, w, col, glow=0.0):
    if glow > 0:
        ctx.move_to(x0, y0)
        ctx.line_to(x1, y1)
        trazo(ctx, LUZ, w * 5, 0.25 * glow)
    ctx.move_to(x0, y0)
    ctx.line_to(x1, y1)
    trazo(ctx, INK, w + 6)
    ctx.move_to(x0, y0)
    ctx.line_to(x1, y1)
    trazo(ctx, col, w)


def d_pelo(ctx, t):
    S.fondo(ctx, t)
    # la linterna mete la luz en el hilo
    on = 1.0
    linterna(ctx, 230, 420, 0.55, on, t, cara="grin")
    p = prog(t, T_METES - 0.1, 0.5, "out")
    x1 = lerp(370, 1100, p)
    hebra(ctx, 352, 420, x1, 420, 10, VIDRIO, glow=1.0)
    if p > 0.05:
        # pulso que viaja
        q = ((t - T_METES) * 0.9) % 1
        xx = lerp(352, x1, q)
        bolita_luz(ctx, xx, 420, 16)
    # lupa: pelo y fibra
    s = pop(t, T_PELO - 0.35)
    if s > 0.01:
        with en(ctx, 540, 900, s):
            ctx.arc(0, 0, 300, 0, TAU)
            ctx.set_source_rgb(*hx("#DDEFFF"))
            ctx.fill_preserve()
            ctx.save()
            ctx.clip()
            # un pelo (ondulado) y la fibra, del mismo grosor
            ctx.move_to(-320, -90)
            for x in range(-320, 330, 20):
                ctx.line_to(x, -90 + 18 * math.sin(x * 0.02))
            trazo(ctx, INK, 52)
            ctx.move_to(-320, -90)
            for x in range(-320, 330, 20):
                ctx.line_to(x, -90 + 18 * math.sin(x * 0.02))
            trazo(ctx, PELO, 40)
            ctx.move_to(-320, 90)
            ctx.line_to(320, 90)
            trazo(ctx, LUZ, 110, 0.35)
            ctx.move_to(-320, 90)
            ctx.line_to(320, 90)
            trazo(ctx, INK, 52)
            ctx.move_to(-320, 90)
            ctx.line_to(320, 90)
            trazo(ctx, VIDRIO, 40)
            ctx.restore()
            ctx.arc(0, 0, 300, 0, TAU)
            trazo(ctx, INK, 16)
            ctx.move_to(212, 212)
            ctx.line_to(330, 330)
            trazo(ctx, INK, 46)
            ctx.move_to(212, 212)
            ctx.line_to(330, 330)
            trazo(ctx, hx("#8E6A3D"), 30)
            texto(ctx, "PELO", 0, -170, 56, sw=8)
            texto(ctx, "FIBRA", 0, 175, 56, fill=VIDRIO, sw=8)


def tubo_y(x, t):
    return 830 + 150 * math.sin(x * 0.0068 + 0.5)


def d_rebota(ctx, t):
    S.fondo(ctx, t)
    R = 95
    xs = list(range(-40, 1121, 12))
    top = [(x, tubo_y(x, t) - R) for x in xs]
    bot = [(x, tubo_y(x, t) + R) for x in xs]
    # vidrio
    ctx.move_to(*top[0])
    for p in top[1:]:
        ctx.line_to(*p)
    for p in reversed(bot):
        ctx.line_to(*p)
    ctx.close_path()
    ctx.set_source_rgba(*VIDRIO, 0.35)
    ctx.fill()
    for edge in (top, bot):
        ctx.move_to(*edge[0])
        for p in edge[1:]:
            ctx.line_to(*p)
        trazo(ctx, INK, 16)
        ctx.move_to(*edge[0])
        for p in edge[1:]:
            ctx.line_to(*p)
        trazo(ctx, VIDRIO2, 7)
    # rayo en zigzag: rebota de pared a pared siguiendo la curva
    pts = []
    paso = 120
    for k, x in enumerate(range(-40, 1200, paso)):
        sg = 1 if k % 2 else -1
        pts.append((x, tubo_y(x, t) + sg * (R - 12)))
    avance = (t - T_REBOTA + 0.3) * 900
    rec = []
    acc = 0.0
    for i in range(len(pts) - 1):
        (xa, ya), (xb, yb) = pts[i], pts[i + 1]
        L = math.hypot(xb - xa, yb - ya)
        if acc + L <= avance:
            rec.append(((xa, ya), (xb, yb), 1.0))
        elif acc < avance:
            f = (avance - acc) / L
            rec.append(((xa, ya), (lerp(xa, xb, f), lerp(ya, yb, f)), 1.0))
        acc += L
    for (pa, pb, _) in rec:
        ctx.move_to(*pa)
        ctx.line_to(*pb)
        trazo(ctx, LUZ, 30, 0.35)
        ctx.move_to(*pa)
        ctx.line_to(*pb)
        trazo(ctx, LUZ2, 10)
    if rec:
        hx_, hy_ = rec[-1][1]
        bolita_luz(ctx, hx_, hy_, 26, ojos="happy")
        # destellos en cada rebote
        for (pa, _, _) in rec[1:]:
            ctx.arc(pa[0], pa[1], 9, 0, TAU)
            ctx.set_source_rgba(*BLANCO, 0.8)
            ctx.fill()
    kartel(ctx, "REBOTA", 270, 420, 64, t, T_REBOTA + 0.2)
    if t >= T_ESCAPA:
        tilde(ctx, 860, 430, pop(t, T_ESCAPA))
        kartel(ctx, "NO SE ESCAPA", 780, 1200, 58, t, T_ESCAPA + 0.1, box=VERDE)


FY = 780                 # fibra recta
FX0, FX1 = 90, 990


def fibra_recta(ctx, t, a=1.0, x0=FX0, x1=FX1, w=34):
    ctx.move_to(x0, FY)
    ctx.line_to(x1, FY)
    trazo(ctx, INK, w + 14, a)
    ctx.move_to(x0, FY)
    ctx.line_to(x1, FY)
    trazo(ctx, VIDRIO, w, a)
    ctx.move_to(x0, FY - w * 0.25)
    ctx.line_to(x1, FY - w * 0.25)
    trazo(ctx, BLANCO, 5, 0.6 * a)


def d_come(ctx, t):
    S.fondo(ctx, t)
    fibra_recta(ctx, t)
    # regla de kilómetros
    for k in range(8):
        x = lerp(FX0 + 40, FX1 - 40, k / 7)
        ctx.move_to(x, FY + 60)
        ctx.line_to(x, FY + 90)
        trazo(ctx, BLANCO, 6, 0.8)
        texto(ctx, str(k * 10), x, FY + 130, 40, sw=6)
    texto(ctx, "KM", FX1 - 10, FY + 190, 40, sw=6, fill=AMARILLO)
    # la luz viaja y se gasta
    p = prog(t, T_COME - 0.4, max(0.5, T_NADA - T_COME + 0.2), "inout")
    x = lerp(FX0 + 40, FX1 - 40, p)
    r = lerp(70, 18, p)
    a = lerp(1.0, 0.45, p)
    # estela que se apaga
    g = cairo.LinearGradient(FX0, 0, x, 0)
    g.add_color_stop_rgba(0, *LUZ, 0.0)
    g.add_color_stop_rgba(1, *LUZ, 0.5 * a)
    ctx.move_to(FX0, FY)
    ctx.line_to(x, FY)
    ctx.set_source(g)
    ctx.set_line_width(26)
    ctx.stroke()
    bolita_luz(ctx, x, FY - r - 24, r, a=a, cara="smile" if p < 0.4 else "wavy",
               ojos="open" if p < 0.7 else "closed", sudor=p > 0.4, t=t)
    # contador
    km = int(round(70 * p))
    cartel(ctx, f"{km} KM", 540, 420, 90, s=pop(t, T_COME - 0.4))
    if t >= T_NADA:
        kartel(ctx, "CASI NADA", 540, 1180, 66, t, T_NADA - 0.05, box=ROJO, fg=BLANCO)


def d_caja(ctx, t):
    S.fondo(ctx, t)
    fibra_recta(ctx, t)
    s_rep = pop(t, T_CAJA - 0.2)
    luz_rep = 0.0
    # la luz cansada entra y sale nueva
    t_in = T_CAJA + 0.25
    t_out = T_ENCENDER
    if t < t_in:
        x = lerp(160, 360, prog(t, b(10), t_in - b(10)))
        bolita_luz(ctx, x, FY, 22, a=0.5, cara="wavy", ojos="closed")
    elif t < t_out:
        luz_rep = prog(t, t_in, t_out - t_in)
    else:
        q = prog(t, t_out, 0.7, "out")
        x = lerp(640, 900, q)
        bolita_luz(ctx, x, FY, lerp(30, 70, q), cara="grin", ojos="happy")
        luz_rep = 1 - q * 0.6
        destello(ctx, 640, FY, 160, t, t_out)
    if s_rep > 0.01:
        repetidor(ctx, 540, FY, 1.3 * s_rep, luz=luz_rep, cara="grin" if luz_rep > 0.5 else "smile")
    kartel(ctx, "REPETIDOR", 540, 520, 76, t, T_CAJA + 0.1)


def d_cien(ctx, t):
    S.fondo(ctx, t)
    oceano(ctx, t)
    p = prog(t, T_CRUZAR - 0.1, 0.6, "out")
    cable_fondo(ctx, 110, lerp(110, 970, p))
    n = 14
    q = prog(t, T_CIEN - 0.9, 1.2, "inout")
    for k in range(n):
        x = lerp(240, 840, k / (n - 1))
        if k / n <= q:
            mini_repetidor(ctx, x, y_fondo(x) - 6, 1.25, luz=0.6 + 0.4 * math.sin(t * 8 - k))
    num = int(round(100 * q))
    if q > 0:
        cartel(ctx, f"× {num}", 540, 380, 110, s=pop(t, T_CIEN - 0.9))


def d_enchufe(ctx, t):
    S.fondo(ctx, t)
    # fondo del mar de cerca
    g = cairo.LinearGradient(0, 260, 0, 1400)
    g.add_color_stop_rgb(0, *MAR)
    g.add_color_stop_rgb(1, *MAR2)
    rrect(ctx, 40, 260, 1000, 1110, 50)
    ctx.set_source(g)
    ctx.fill_preserve()
    trazo(ctx, INK, 9)
    ctx.save()
    rrect(ctx, 40, 260, 1000, 1110, 50)
    ctx.clip()
    for k in range(6):
        x = (k * 230 + t * 30) % 1200 - 60
        y = 1180 - ((t * 60 + k * 170) % 900)
        ctx.arc(x, y, 8 + k % 3 * 4, 0, TAU)
        trazo(ctx, BLANCO, 4, 0.35)
    pez(ctx, 1100 - ((t - T_PROB2) * 160) % 1300, 520, 0.9, t)
    ctx.move_to(40, 1130)
    for x in range(40, 1041, 30):
        ctx.line_to(x, 1130 + 12 * math.sin(x * 0.02))
    ctx.line_to(1040, 1400)
    ctx.line_to(40, 1400)
    ctx.close_path()
    rellena(ctx, ARENA, 7)
    ctx.move_to(40, 1110)
    ctx.line_to(1040, 1110)
    trazo(ctx, INK, 30)
    ctx.move_to(40, 1110)
    ctx.line_to(1040, 1110)
    trazo(ctx, PLASTICO, 20)
    ctx.restore()
    repetidor(ctx, 540, 1060, 1.5, luz=0.0, cara="wavy", ojos="open", ceja="worried",
              look=(0.6, -0.6) if t > T_ENCHUFES else (0, 0))
    kartel(ctx, "PROBLEMA 2", 540, 360, 60, t, T_PROB2, box=ROJO, fg=BLANCO)
    s = pop(t, T_ENCHUFES - 0.15)
    if s > 0.01:
        enchufe(ctx, 790, 640, 1.2 * s)
        cruz_roja(ctx, 790, 640, 0.75 * pop(t, T_ENCHUFES + 0.25))


def d_voltios(ctx, t):
    S.fondo(ctx, t)
    oceano(ctx, t, etiquetas=False)
    estacion(ctx, 45, SUP - 100, 0.6)
    cable_fondo(ctx, 110, 1000)
    # corriente que viaja por el cable
    q = prog(t, T_VOLTIOS - 0.1, max(0.6, T_CABLE13 - T_VOLTIOS + 0.4), "inout")
    xf = lerp(110, 1000, q)
    if t >= T_VOLTIOS - 0.1:
        cable_fondo(ctx, 110, max(111, xf), w=8, col=COBRE)
        for k in range(3):
            xx = xf - k * 34
            if xx > 110:
                rayito(ctx, xx, y_fondo(xx) - 40, 0.55, a=1 - k * 0.3)
    for k in range(6):
        x = lerp(260, 920, k / 5)
        mini_repetidor(ctx, x, y_fondo(x) - 6, 1.3, luz=1.0 if xf > x else 0.0)
    if t >= T_COSTA - 0.2:
        rayito(ctx, 120, SUP - 330, 1.5 * pop(t, T_COSTA - 0.2))
    kartel(ctx, "10.000 VOLTIOS", 580, 290, 74, t, T_VOLTIOS - 0.15)
    # sección del cable
    s = pop(t, T_COBRE - 0.5)
    if s > 0.01:
        with en(ctx, 760, 800, s):
            ctx.arc(0, 0, 210, 0, TAU)
            rellena(ctx, hx("#DDEFFF"), 10)
            corte_cable(ctx, 0, 0, 160, t, cobre=prog(t, T_COBRE, 0.3))
        kartel(ctx, "COBRE", 760, 1060, 54, t, T_COBRE, box=COBRE)
        if t > T_COBRE:
            flecha(ctx, 600, 1000, 690, 880, t, color=COBRE, w=12)


def d_ancla(ctx, t):
    S.fondo(ctx, t)
    oceano(ctx, t, costas=False, etiquetas=False)
    XC = 560                                         # dónde se corta
    corte = t >= T_CORTA
    unido = t >= T_UNIR + 0.15
    # el barco del ancla
    xb = lerp(220, 300, prog(t, b(14), 1.0))
    a_barco = sale(t, T_BARCO, 0.4)
    if a_barco > 0.01:
        with alfa(ctx, a_barco):
            barco(ctx, xb, SUP - 20, 1.05, t)
    # el ancla baja y se arrastra hasta el cable
    if t >= T_ANCLA - 0.4 and a_barco > 0.01:
        bajada = prog(t, T_ANCLA - 0.4, 0.5, "out")
        arr = prog(t, T_ANCLA + 0.1, max(0.2, T_CORTA - T_ANCLA - 0.1), "in")
        ax = lerp(xb + 60, XC, arr)
        ay = lerp(SUP + 40, y_fondo(XC) - 30, bajada)
        with alfa(ctx, a_barco):
            ctx.move_to(xb + 60, SUP - 30)
            ctx.line_to(ax, ay - 80)
            trazo(ctx, INK, 6)
            ancla(ctx, ax, ay, 0.8, rot=-0.4 * arr)
    # cable (entero o cortado)
    if not corte or unido:
        cable_fondo(ctx, 0, 1080)
    else:
        sube = prog(t, T_PESCA, max(0.3, T_UNIR - T_PESCA), "inout")
        cable_fondo(ctx, 0, XC - 18)
        # la punta derecha la sube el gancho
        xs = list(range(XC + 18, 1081, 20))
        ctx.move_to(xs[0], lerp(y_fondo(xs[0]), SUP + 140, sube))
        for x in xs[1:]:
            k = clamp(1 - (x - XC) / 380)
            ctx.line_to(x, lerp(y_fondo(x), SUP + 140, sube * k))
        trazo(ctx, INK, 22)
        ctx.move_to(xs[0], lerp(y_fondo(xs[0]), SUP + 140, sube))
        for x in xs[1:]:
            k = clamp(1 - (x - XC) / 380)
            ctx.line_to(x, lerp(y_fondo(x), SUP + 140, sube * k))
        trazo(ctx, PLASTICO, 14)
    if corte:
        destello(ctx, XC, y_fondo(XC), 120, t, T_CORTA)
        sello(ctx, "CORTE", XC, 900, 96, t, T_CORTA, T_BARCO)
    # barco cablero y gancho
    if t >= T_BARCO - 0.3:
        xbc = lerp(1250, 700, prog(t, T_BARCO - 0.3, 0.8, "out"))
        barco(ctx, xbc, SUP - 20, 1.05, t, cable=True)
        if t >= T_GANCHO - 0.2:
            baja = prog(t, T_GANCHO - 0.2, max(0.3, T_PESCA - T_GANCHO), "out")
            sube = prog(t, T_PESCA, max(0.3, T_UNIR - T_PESCA), "inout") if t < T_UNIR + 0.15 else \
                1 - prog(t, T_UNIR + 0.15, 0.6)
            gx = lerp(xbc + 110, XC + 40, baja)
            gy = lerp(SUP, y_fondo(XC) - 30, baja)
            gy = lerp(gy, SUP + 140, sube)
            ctx.move_to(xbc + 110, SUP - 150)
            ctx.line_to(gx, gy - 60)
            trazo(ctx, INK, 6)
            gancho(ctx, gx, gy, 0.9)
    if unido:
        destello(ctx, XC, y_fondo(XC), 140, t, T_UNIR + 0.15)
        q = ((t - T_UNIR) * 1.2) % 1
        for k in range(3):
            xx = ((q + k / 3) % 1) * 1080
            bolita_luz(ctx, xx, y_fondo(xx) - 4, 14)
        kartel(ctx, "UNIDO", 540, 380, 70, t, T_UNIR + 0.2, box=VERDE)


MX0, MY0, MW, MH = 50, 455, 980, 490          # mapa equirectangular del mundo


def lonlat(lon, lat):
    return MX0 + (lon + 180) / 360 * MW, MY0 + (90 - lat) / 180 * MH


CONT = [
    [(-165, 65), (-140, 70), (-100, 72), (-80, 70), (-65, 60), (-55, 50), (-70, 43), (-76, 36), (-80, 30),
     (-82, 25), (-97, 22), (-92, 16), (-83, 9), (-78, 8), (-88, 14), (-105, 22), (-112, 29), (-120, 34),
     (-125, 42), (-125, 50), (-135, 57), (-150, 60), (-165, 58)],                                    # Norteamérica
    [(-55, 82), (-25, 82), (-20, 72), (-42, 60), (-55, 70)],                                        # Groenlandia
    [(-80, 10), (-60, 11), (-50, 2), (-35, -6), (-40, -22), (-55, -35), (-66, -55), (-73, -48), (-71, -20),
     (-81, -5)],                                                                                       # Sudamérica
    [(-10, 36), (-9, 43), (-2, 44), (-4, 48), (2, 51), (8, 56), (5, 60), (12, 66), (22, 70), (32, 70),
     (42, 66), (42, 45), (28, 41), (20, 40), (14, 44), (10, 38), (0, 38)],                            # Europa
    [(-6, 50), (2, 51), (0, 58), (-5, 58)],                                                          # Gran Bretaña
    [(-17, 15), (-17, 28), (-6, 36), (10, 37), (30, 31), (34, 28), (43, 12), (51, 12), (40, -5), (35, -25),
     (20, -35), (15, -28), (12, -5), (8, 4), (-8, 4)],                                                 # África
    [(42, 45), (42, 66), (60, 70), (100, 77), (140, 72), (170, 68), (180, 65), (160, 58), (142, 50),
     (130, 42), (122, 30), (110, 20), (106, 10), (100, 2), (95, 16), (80, 8), (72, 20), (60, 25), (50, 30),
     (36, 35)],                                                                                        # Asia
    [(113, -22), (130, -12), (145, -12), (153, -28), (146, -38), (130, -32), (115, -34)],             # Australia
    [(130, 32), (141, 36), (142, 44), (137, 37)],                                                    # Japón
]
ARCOS = [((-74, 40), (-5, 50), 50), ((-76, 37), (-3, 43), 40), ((-38, -4), (-9, 38), -30),
         ((-35, -8), (9, 3), 25), ((10, 37), (43, 12), -25), ((52, 12), (72, 19), 25), ((80, 7), (104, 1), 20),
         ((106, -2), (114, -28), -20), ((141, 35), (180, 30), 15), ((-180, 30), (-122, 37), 15),
         ((-80, 25), (-46, -1), -20), ((-17, 20), (-9, 38), -15)]


def arco(k):
    (lo0, la0), (lo1, la1), c = ARCOS[k]
    x0, y0 = lonlat(lo0, la0)
    x1, y1 = lonlat(lo1, la1)
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 - c * 2
    return (x0, y0), (mx, my), (x1, y1)


def en_arco(k, q):
    (x0, y0), (mx, my), (x1, y1) = arco(k)
    return ((1 - q) ** 2 * x0 + 2 * (1 - q) * q * mx + q * q * x1,
            (1 - q) ** 2 * y0 + 2 * (1 - q) * q * my + q * q * y1)


def mapa(ctx, t, a_cables=1.0):
    rrect(ctx, 30, 400, 1020, 600, 46)
    ctx.set_source_rgb(*hx("#1C6DB5"))
    ctx.fill_preserve()
    trazo(ctx, INK, 9)
    ctx.save()
    rrect(ctx, 30, 400, 1020, 600, 46)
    ctx.clip()
    for poly in CONT:
        pts = [lonlat(*p) for p in poly]
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.close_path()
        rellena(ctx, TIERRA, 5)
    for k in range(len(ARCOS)):
        (x0, y0), (mx, my), (x1, y1) = arco(k)
        for col, w in ((INK, 9), (LUZ, 4)):
            ctx.move_to(x0, y0)
            ctx.curve_to(mx, my, mx, my, x1, y1)
            trazo(ctx, col, w, a_cables)
        for j in range(2):
            px, py = en_arco(k, (t * 0.7 + k * 0.37 + j * 0.5) % 1)
            ctx.arc(px, py, 7, 0, TAU)
            ctx.set_source_rgba(*LUZ2, a_cables)
            ctx.fill()
    ctx.restore()


def d_mundo(ctx, t):
    S.fondo(ctx, t)
    mapa(ctx, t, a_cables=prog(t, b(15), 0.6))
    kartel(ctx, "CASI TODO", 540, 1160, 84, t, T_CASI)


def d_video(ctx, t):
    S.fondo(ctx, t)
    mapa(ctx, t)
    q = prog(t, T_VIDEO, 1.1, "inout")
    px, py = en_arco(1, q)
    telefono_mini(ctx, px, py - 150, 0.85 * pop(t, T_VIDEO - 0.1), t)
    sello(ctx, "ESTE VIDEO", 540, 1170, 84, t, b(16, "tambien"))


def estado_cierre(t):
    if t < T_PRENDE:
        return 0.0
    if t < T_APAGA:
        return 1.0
    return 0.0


def d_cierre(ctx, t):
    if t >= b(18) - 0.15:
        d_apertura(ctx, t - TOTAL)                   # el primer cuadro (el fondo de puntos cierra solo)
        return
    S.fondo(ctx, t)
    on = estado_cierre(t)
    with en(ctx, LX, LY, LS):
        haz(ctx, 470 * on, 110, on)
    linterna(ctx, LX, LY, LS, on, t, cara="grin" if on > 0.5 else "smile")


S.ESCENAS = [
    (0.0, d_apertura),
    (T_AHORA - 0.15, d_oceano),
    (b(6) - 0.15, d_pelo),
    (T_REBOTA - 0.15, d_rebota),
    (b(8) - 0.15, d_come),
    (b(10) - 0.15, d_caja),
    (T_CRUZAR - 0.15, d_cien),
    (T_PROB2 - 0.15, d_enchufe),
    (b(13) - 0.15, d_voltios),
    (b(14) - 0.15, d_ancla),
    (b(15) - 0.15, d_mundo),
    (T_VIDEO - 0.15, d_video),
    (b(17) - 0.15, d_cierre),
]


# ------------------------------------------------------------------ sonido
def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    ev(T_PREND, "clic", 0.6)
    ev(T_UNO - 0.05, "pop", 0.45)
    ev(T_APAG, "clic", 0.6)
    ev(T_CERO - 0.05, "pop", 0.4)
    for k in range(10):
        ev(T_ESCRIBE + k * 0.09, "tick", 0.12, f=1300 + 50 * k, d=0.03)
    ev(T_MENSAJE - 0.05, "pop", 0.45)
    ev(T_AHORA - 0.15, "whoosh", 0.3)
    ev(T_CRUCE, "pop", 0.35)
    ev(T_PROB1, "pop", 0.35)
    ev(T_PIERDE - 0.05, "clunk", 0.45)
    ev(T_METES - 0.1, "whoosh", 0.25)
    ev(T_PELO - 0.35, "pop", 0.35)
    for k in range(8):
        ev(T_REBOTA - 0.3 + k * 0.135, "tick", 0.16, f=1500 + 40 * k, d=0.03)
    ev(T_ESCAPA, "ding", 0.3)
    ev(T_COME - 0.4, "pop", 0.35)
    ev(T_NADA - 0.05, "clunk", 0.4)
    ev(T_CAJA - 0.2, "pop", 0.4)
    ev(T_ENCENDER, "ding", 0.35)
    for k in range(12):
        ev(T_CIEN - 0.9 + k * 0.1, "tick", 0.12, f=1100 + 40 * k, d=0.03)
    ev(T_CIEN, "pop", 0.4)
    ev(T_PROB2, "pop", 0.35)
    ev(T_ENCHUFES - 0.15, "pop", 0.35)
    ev(T_ENCHUFES + 0.25, "clunk", 0.45)
    ev(T_COSTA - 0.2, "zap", 0.35)
    ev(T_VOLTIOS - 0.1, "zap", 0.4)
    ev(T_COBRE - 0.5, "pop", 0.35)
    ev(T_ANCLA - 0.4, "whoosh", 0.3)
    ev(T_CORTA, "golpe", 0.5)
    ev(T_CORTA + 0.03, "zap", 0.35)
    ev(T_BARCO - 0.3, "whoosh", 0.3)
    ev(T_PESCA, "clunk", 0.4)
    ev(T_UNIR + 0.15, "ding", 0.4)
    ev(T_CASI, "pop", 0.4)
    ev(T_VIDEO, "whoosh", 0.3)
    ev(b(16, "tambien"), "clunk", 0.45)
    ev(T_PRENDE, "clic", 0.55)
    ev(T_APAGA, "clic", 0.55)
    return E


S.eventos = eventos

if __name__ == "__main__":
    S.main()
