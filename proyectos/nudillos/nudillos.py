"""Short "¿Qué suena cuando te crujen los dedos?" — referencia: los 5 más vistos (21/12/2026).

Vos hace crujir un dedo → no cruje ningún hueso → la articulación con líquido como aceite → al estirar se abre un hueco
de gas: ¡pop! → casi 70 años de debate (burbuja que explota o hueco que se abre) → 2015: resonancia, 0,3 s → ¿y la
artritis? → el médico que hizo crujir una sola mano durante 50 años → ninguna con artritis y un premio → loop.
"""
import math
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "cadena"))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "comun"))
import marco  # noqa: E402
from marco import TAU  # noqa: E402
import comun as C  # noqa: E402
from pantalla import AMARILLO, BLANCO, INK, clamp, ease, hx, lerp, pop, prog, rrect, texto  # noqa: E402
from picante import carita  # noqa: E402
from tierra import ROJO, alfa, cruz_roja, destello, elipse, en, kartel, rellena, sale, sello, signo, tilde, trazo  # noqa: E402

NARRACION = [
    "Cuando haces crujir tus dedos, no cruje ningún hueso y tampoco se rompe nada.",                    # b0
    "Entonces, ¿qué es ese ruido?",                                                                     # b1
    "Entre hueso y hueso hay un espacio lleno de un líquido espeso, que funciona como aceite.",          # b2
    "Cuando estiras el dedo, ese espacio se agranda de golpe.",                                         # b3
    "El líquido no alcanza a llenarlo y adentro se abre un hueco de gas.",                              # b4
    "¡Pop!",                                                                                            # b5
    "Durante casi 70 años, los científicos discutieron si el ruido era una burbuja que explotaba.",     # b6
    "En 2015 lo filmaron por dentro, con una resonancia, mientras le tiraban del dedo a un voluntario.",  # b7
    "El ruido aparece cuando el hueco se abre, en menos de un tercio de segundo.",                      # b8
    "¿Y la artritis?",                                                                                  # b9
    "Un médico lo probó en sí mismo.",                                                                  # b10
    "Durante 50 años hizo crujir los dedos de una sola mano y nunca los de la otra.",                   # b11
    "Al final, comparó las dos.",                                                                       # b12
    "Ninguna tenía artritis y le dieron un premio por eso.",                                            # b13
    "Así que, si ahora mismo te dieron ganas, ya sabes que.",                                           # b14 (loop -> b0)
]
S = marco.Short(AQUI, NARRACION, cola=0.2, salida="que_suena_cuando_te_crujen_los_dedos.mp4")
b = S.b
TOTAL = S.TOTAL

PIEL = hx("#F8C9A0")
PIEL2 = hx("#E8A57A")
HUESO = hx("#FFF6E5")
HUESO2 = hx("#E2D3B4")
ACEITE = hx("#F5C342")
ACEITE2 = hx("#D9A21E")
CAPSULA = hx("#F2A7B5")
RAYOS = hx("#081330")
GRIS = hx("#C9D1DE")
GRIS2 = hx("#8B95A8")
VERDE = hx("#46C281")

T_CRUJIR = b(0, "crujir")
T_HUESO0 = b(0, "hueso")
T_ROMPE = b(0, "rompe")
T_RUIDO1 = b(1, "ruido")
T_LIQUIDO = b(2, "liquido")
T_ACEITE = b(2, "aceite")
T_ESTIRAS = b(3, "estiras")
T_AGRANDA = b(3, "agranda")
T_ALCANZA = b(4, "alcanza")
T_GAS = b(4, "gas")
T_POP = b(5)
T_ANOS6 = b(6, "anos")
T_BURBUJA = b(6, "burbuja")
T_2015 = b(7, "2015")
T_RESONANCIA = b(7, "resonancia")
T_TIRABAN = b(7, "tiraban")
T_HUECO8 = b(8, "hueco")
T_TERCIO = b(8, "tercio")
T_ARTRITIS9 = b(9, "artritis")
T_MEDICO = b(10, "medico")
T_MISMO = b(10, "mismo")
T_ANOS11 = b(11, "anos")
T_SOLA = b(11, "sola")
T_OTRA = b(11, "otra")
T_COMPARO = b(12, "comparo")
T_NINGUNA = b(13, "ninguna")
T_PREMIO = b(13, "premio")
T_GANAS = b(14, "ganas")
T_FIN = b(14, "sabes")


# ------------------------------------------------------------------ mano de frente (dedos para arriba)
DEDOS = [(-78, 150), (-26, 182), (26, 172), (78, 138)]     # x, largo


def mano_frente(ctx, x, y, s, t, estira=0.0, xray=0.0, cara_hueso=("open", "smile")):
    """Mano derecha de frente; el índice (segundo dedo) se estira hacia arriba con `estira`."""
    with en(ctx, x, y, s):
        partes = []
        for k, (dx, L) in enumerate(DEDOS):
            extra = 28 * estira if k == 1 else 0
            partes.append((dx, L + extra))
        def forma():
            for dx, L in partes:
                rrect(ctx, dx - 24, -L, 48, L + 40, 24)
            rrect(ctx, -110, 0, 220, 230, 70)
            ctx.save()
            ctx.translate(-120, 110)
            ctx.rotate(-0.6)
            rrect(ctx, -30, -130, 56, 150, 28)
            ctx.restore()
        forma()
        trazo(ctx, INK, 18)
        forma()
        ctx.set_source_rgb(*PIEL)
        ctx.fill()
        for dx, L in partes:                       # pliegues de los nudillos
            for f in (0.35, 0.68):
                ctx.move_to(dx - 14, -L * f)
                ctx.line_to(dx + 14, -L * f)
                trazo(ctx, PIEL2, 4)
        if xray > 0.01:
            with alfa(ctx, xray):
                forma()
                ctx.set_source_rgb(*RAYOS)
                ctx.fill()
                for k, (dx, L) in enumerate(partes):
                    segs = [(-L, -L * 0.68 - 6), (-L * 0.68 + 6, -L * 0.35 - 6), (-L * 0.35 + 6, 10)]
                    for (y0, y1) in segs:
                        rrect(ctx, dx - 12, y0 + 8, 24, (y1 - y0) - 8, 12)
                        rellena(ctx, HUESO, 4)
                    rrect(ctx, dx - 12, 26, 24, 150, 12)
                    rellena(ctx, HUESO, 4)
                k = 1
                dx, L = partes[k]
                carita(ctx, dx, -L * 0.52, 18, 0.28, ojos=cara_hueso[0], boca=cara_hueso[1])
                carita(ctx, dx, -L * 0.17, 18, 0.28, ojos=cara_hueso[0], boca=cara_hueso[1])


def crac(ctx, x, y, t, t0, txt="¡CRAC!", size=110):
    if t < t0 or t > t0 + 0.9:
        return
    s = pop(t, t0, 0.2) * sale(t, t0 + 0.7)
    with en(ctx, x, y, s, -0.15):
        texto(ctx, txt, 0, 0, size, fill=AMARILLO, sw=14)


VX, VY, VK = 300, 1400, 1.2
MX, MY, MS = 760, 960, 1.45


def d_apertura(ctx, u):
    S.fondo(ctx, u)
    xray = prog(u, T_HUESO0 - 0.3, 0.4)
    C.vos(ctx, "o" if T_CRUJIR - 0.1 <= u < T_HUESO0 else "neutral", VX, VY, VK)
    tir = max(0.0, 1 - abs(u - T_CRUJIR) / 0.35) if u < T_CRUJIR + 0.35 else 0.0
    mano_frente(ctx, MX, MY, MS, u, estira=tir, xray=xray)
    if u >= T_CRUJIR - 0.4 and u < T_CRUJIR + 0.3:
        # flecha que tira del índice
        ctx.move_to(MX - 26 * MS, MY - 230 * MS)
        ctx.line_to(MX - 26 * MS, MY - 300 * MS)
        trazo(ctx, BLANCO, 12, prog(u, T_CRUJIR - 0.4, 0.2))
    crac(ctx, MX - 40, MY - 380, u, T_CRUJIR)
    if u >= T_CRUJIR:
        destello(ctx, MX - 26 * MS, MY - 120 * MS, 120, u, T_CRUJIR, 0.4)
    if u >= T_HUESO0 - 0.1:
        tilde(ctx, 960, 720, 1.1 * pop(u, T_HUESO0 - 0.1))
        texto(ctx, "HUESOS SANOS", 760, 1420, 56, fill=BLANCO, alpha=prog(u, T_HUESO0, 0.3))
    if u >= T_ROMPE - 0.1:
        tilde(ctx, 960, 900, 1.1 * pop(u, T_ROMPE - 0.1))
    signo(ctx, "?", 560, 380, 240, u, T_RUIDO1 - 0.1)


# ------------------------------------------------------------------ la articulación por dentro
AX, AY = 540, 880


def articulacion(ctx, t, sep=0.0, gas=0.0, cara=("open", "smile"), aceite_lab=0.0):
    """Dos huesos con cara (arriba y abajo), la cápsula y el líquido en el medio. sep: cuánto se separan."""
    g = 30 + 120 * sep
    # cápsula
    rrect(ctx, AX - 230, AY - g / 2 - 90, 460, g + 180, 90)
    ctx.set_source_rgba(*CAPSULA, 0.35)
    ctx.fill_preserve()
    trazo(ctx, CAPSULA, 8)
    # líquido
    rrect(ctx, AX - 200, AY - g / 2 - 30, 400, g + 60, 40)
    rellena(ctx, ACEITE, 6)
    for k in range(5):
        ctx.arc(AX - 150 + k * 75, AY + 10 * math.sin(t * 3 + k), 8, 0, TAU)
        ctx.set_source_rgba(1, 1, 1, 0.4)
        ctx.fill()
    if gas > 0.01:
        elipse(ctx, AX, AY, 150 * gas, (g / 2 + 10) * gas)
        rellena(ctx, BLANCO, 6)
        texto(ctx, "GAS", AX, AY + 6, 48 * gas + 1, fill=INK, stroke=None)
    for lado in (-1, 1):
        y0 = AY + lado * (g / 2)
        with en(ctx, AX, y0, 1.0):
            ctx.save()
            ctx.scale(1, lado)
            ctx.move_to(-120, 400)
            ctx.curve_to(-150, 430, -150, 480, -100, 490)
            ctx.curve_to(-60, 500, -30, 470, 0, 470)
            ctx.curve_to(30, 470, 60, 500, 100, 490)
            ctx.curve_to(150, 480, 150, 430, 120, 400)
            ctx.line_to(110, 60)
            ctx.curve_to(110, -10, 60, 0, 0, 0)
            ctx.curve_to(-60, 0, -110, -10, -110, 60)
            ctx.close_path()
            ctx.restore()
            rellena(ctx, HUESO, 10)
            carita(ctx, 0, lado * 170, 56, 0.85, ojos=cara[0], boca=cara[1])


def aceitera(ctx, x, y, s):
    with en(ctx, x, y, s):
        elipse(ctx, 0, 40, 90, 70)
        rellena(ctx, GRIS, 8)
        ctx.move_to(60, 10)
        ctx.line_to(170, -70)
        trazo(ctx, INK, 22)
        ctx.move_to(60, 10)
        ctx.line_to(170, -70)
        trazo(ctx, GRIS2, 12)
        rrect(ctx, -30, -50, 60, 40, 10)
        rellena(ctx, GRIS2, 7)
        ctx.arc(175, -40, 12, 0, TAU)
        rellena(ctx, ACEITE, 4)


def d_adentro(ctx, t):
    S.fondo(ctx, t)
    sep = ease(clamp((t - T_AGRANDA + 0.2) / 0.3), "out") if t >= T_ESTIRAS - 0.2 else 0.0
    gas = ease(clamp((t - T_GAS + 0.3) / 0.25), "out")
    cara = ("wide", "o") if t >= T_POP - 0.1 else ("open", "smile")
    articulacion(ctx, t, sep=sep, gas=gas, cara=cara)
    kartel(ctx, "LÍQUIDO", 540, 250, 84, t, T_LIQUIDO - 0.1, t1=T_ESTIRAS - 0.3, box=ACEITE)
    if t >= T_ACEITE - 0.2 and t < T_ESTIRAS:
        aceitera(ctx, 870, 1300, pop(t, T_ACEITE - 0.2) * sale(t, T_ESTIRAS - 0.2))
    if t >= T_ESTIRAS - 0.2:
        a = prog(t, T_ESTIRAS - 0.2, 0.3) * sale(t, T_GAS)
        for lado in (-1, 1):
            ctx.move_to(940, AY + lado * 150)
            ctx.line_to(940, AY + lado * 330)
            trazo(ctx, BLANCO, 12, a)
    kartel(ctx, "SE AGRANDA", 540, 250, 84, t, T_AGRANDA - 0.1, t1=T_GAS - 0.3)
    kartel(ctx, "HUECO DE GAS", 540, 250, 84, t, T_GAS - 0.1, t1=T_POP - 0.1, box=BLANCO)
    if t >= T_POP - 0.1:
        destello(ctx, AX, AY, 260, t, T_POP - 0.05, 0.5)
        with en(ctx, 820, AY - 80, pop(t, T_POP - 0.1, 0.2), -0.1):
            texto(ctx, "¡POP!", 0, 0, 170, fill=AMARILLO, sw=16)


def tarjeta(ctx, x, y, s, titulo, dibujo, marca=None):
    with en(ctx, x, y, s):
        rrect(ctx, -220, -220, 440, 440, 36)
        rellena(ctx, hx("#1A2140"), 9)
        dibujo(ctx)
        texto(ctx, titulo, 0, 170, 40, fill=BLANCO)
        if marca == "si":
            tilde(ctx, 170, -170, 0.8)
        elif marca == "no":
            cruz_roja(ctx, 170, -170, 0.4)


def _burbuja_explota(ctx):
    for k in range(8):
        a = k * TAU / 8
        ctx.move_to(60 * math.cos(a), -20 + 60 * math.sin(a))
        ctx.line_to(110 * math.cos(a), -20 + 110 * math.sin(a))
    trazo(ctx, AMARILLO, 8)
    ctx.arc(0, -20, 40, 0, TAU)
    ctx.set_dash([10, 8])
    trazo(ctx, BLANCO, 6)
    ctx.set_dash([])


def _hueco_abre(ctx):
    rrect(ctx, -120, -110, 240, 60, 20)
    rellena(ctx, HUESO, 6)
    rrect(ctx, -120, 30, 240, 60, 20)
    rellena(ctx, HUESO, 6)
    elipse(ctx, 0, -10, 80, 26)
    rellena(ctx, BLANCO, 5)


def d_debate(ctx, t):
    S.fondo(ctx, t)
    s1 = pop(t, b(6) - 0.05)
    s2 = pop(t, T_BURBUJA - 0.3)
    gana = t >= T_HUECO8 - 0.2
    tarjeta(ctx, 290, 860, 1.0 * s1, "¿BURBUJA QUE EXPLOTA?", _burbuja_explota, "no" if gana else None)
    if t >= T_BURBUJA - 0.3:
        tarjeta(ctx, 790, 860, 1.0 * s2, "¿HUECO QUE SE ABRE?", _hueco_abre, "si" if gana else None)
    texto(ctx, "VS", 540, 860, 80, fill=AMARILLO, alpha=s2)
    if t >= T_ANOS6 - 0.3:
        s = pop(t, T_ANOS6 - 0.3)
        n = int(1947 + 68 * clamp((t - T_ANOS6) / 2.4))
        with en(ctx, 540, 360, s):
            rrect(ctx, -240, -80, 480, 160, 30)
            rellena(ctx, BLANCO, 9)
            texto(ctx, str(n), 0, 6, 100, fill=INK, stroke=None)
        texto(ctx, "CASI 70 AÑOS", 540, 1230, 64, fill=BLANCO, alpha=s)


def resonador(ctx, x, y, s, t, hueco):
    with en(ctx, x, y, s):
        ctx.arc(0, 0, 330, 0, TAU)
        rellena(ctx, hx("#E9EEF6"), 12)
        ctx.arc(0, 0, 170, 0, TAU)
        rellena(ctx, hx("#1A2140"), 10)
        texto(ctx, "RESONANCIA", 0, 250, 46, fill=INK, stroke=None)
        # el dedo adentro, tirado por un cable
        rrect(ctx, -130, -26, 200, 52, 26)
        rellena(ctx, PIEL, 6)
        ctx.move_to(70, 0)
        ctx.line_to(330, 0)
        trazo(ctx, INK, 10)
        rrect(ctx, -60, -18, 22, 36, 8)
        ctx.set_source_rgba(1, 1, 1, 0.4)
        ctx.fill()
        if hueco > 0.01:
            elipse(ctx, -49, 0, 16 * hueco, 10 * hueco)
            ctx.set_source_rgb(1, 1, 1)
            ctx.fill()


def d_resonancia(ctx, t):
    S.fondo(ctx, t)
    kartel(ctx, "2015", 540, 250, 110, t, T_2015 - 0.1)
    hueco = ease(clamp((t - T_HUECO8) / 0.3), "out")
    resonador(ctx, 540, 800, 1.0 * pop(t, T_RESONANCIA - 0.3), t, hueco)
    # monitor con la articulación
    if t >= T_TIRABAN - 0.2:
        s = pop(t, T_TIRABAN - 0.2)
        with en(ctx, 540, 1290, s):
            rrect(ctx, -260, -150, 520, 300, 26)
            rellena(ctx, hx("#0A0F1F"), 9)
            rrect(ctx, -60, -120, 120, 90, 20)
            ctx.set_source_rgb(0.75, 0.75, 0.75)
            ctx.fill()
            rrect(ctx, -60, 30 + 20 * hueco, 120, 90, 20)
            ctx.set_source_rgb(0.75, 0.75, 0.75)
            ctx.fill()
            if hueco > 0.01:
                elipse(ctx, 0, 0 + 10 * hueco, 60 * hueco, 18 * hueco)
                ctx.set_source_rgb(0.05, 0.05, 0.05)
                ctx.fill()
                ctx.arc(0, 10, 90 * hueco, 0, TAU)
                trazo(ctx, AMARILLO, 5, hueco)
    if t >= T_TERCIO - 0.2:
        s = pop(t, T_TERCIO - 0.2)
        with en(ctx, 860, 520, s):
            rrect(ctx, -150, -60, 300, 120, 24)
            rellena(ctx, hx("#1A2140"), 8)
            texto(ctx, "0,3 s", 0, 4, 70, fill=AMARILLO, stroke=None)


def mano_simple(ctx, x, y, s, t, sacude=0.0):
    with en(ctx, x, y, s, sacude * 0.08 * math.sin(t * 30)):
        mano_frente(ctx, 0, 0, 1.0, t)


def d_medico(ctx, t):
    S.fondo(ctx, t)
    kartel(ctx, "¿Y LA ARTRITIS?", 540, 250, 84, t, b(9) - 0.05, t1=T_MEDICO - 0.3)
    s = pop(t, b(9) - 0.1)
    izq_crac = t >= T_SOLA - 0.6 and t < T_COMPARO
    mano_simple(ctx, 300, 1050, 0.95 * s, t, sacude=1.0 if izq_crac else 0.0)
    mano_simple(ctx, 780, 1050, 0.95 * s, t)
    texto(ctx, "CRUJE", 300, 1350, 56, fill=AMARILLO, alpha=prog(t, T_SOLA - 0.3, 0.3))
    texto(ctx, "NUNCA", 780, 1350, 56, fill=hx("#9CC2FF"), alpha=prog(t, T_OTRA - 0.3, 0.3))
    if izq_crac:
        for k in range(6):
            t0 = T_SOLA - 0.5 + k * 0.45
            crac(ctx, 300 + 40 * math.sin(k * 2), 640 + 30 * math.cos(k), t, t0, txt="CRAC", size=60)
    if t >= T_MEDICO - 0.15 and t < T_NINGUNA - 0.3:
        kartel(ctx, "EN SÍ MISMO", 540, 250, 80, t, T_MEDICO - 0.1)
    if t >= T_ANOS11 - 0.3:
        sa = pop(t, T_ANOS11 - 0.3) * sale(t, T_NINGUNA - 0.3)
        if sa > 0.01:
            n = int(50 * clamp((t - T_ANOS11) / max(1.0, T_COMPARO - T_ANOS11)))
            with en(ctx, 540, 470, sa):
                rrect(ctx, -170, -70, 340, 140, 24)
                rellena(ctx, BLANCO, 8)
                texto(ctx, "%d AÑOS" % n, 0, 6, 72, fill=INK, stroke=None)
    if t >= T_COMPARO - 0.1:
        ctx.move_to(390, 1050)
        ctx.line_to(690, 1050)
        trazo(ctx, BLANCO, 8, prog(t, T_COMPARO - 0.1, 0.3) * sale(t, T_NINGUNA))
    if t >= T_NINGUNA - 0.1:
        for x in (300, 780):
            tilde(ctx, x + 150, 800, 1.0 * pop(t, T_NINGUNA - 0.1))
        sello(ctx, "SIN ARTRITIS", 540, 250, 80, t, T_NINGUNA - 0.05, t1=T_PREMIO - 0.2)
    if t >= T_PREMIO - 0.2:
        s = pop(t, T_PREMIO - 0.2)
        with en(ctx, 540, 360, s):
            ctx.move_to(-60, -120)
            ctx.line_to(-90, -220)
            ctx.move_to(60, -120)
            ctx.line_to(90, -220)
            trazo(ctx, ROJO, 18)
            ctx.arc(0, 0, 110, 0, TAU)
            rellena(ctx, AMARILLO, 10)
            ctx.arc(0, 0, 70, 0, TAU)
            trazo(ctx, hx("#D9A21E"), 8)
            texto(ctx, "★", 0, 10, 90, fill=hx("#D9A21E"), stroke=None)
        destello(ctx, 540, 360, 200, t, T_PREMIO, 0.5)


def d_cierre(ctx, t):
    if t >= T_FIN - 0.4:
        d_apertura(ctx, t - TOTAL)
        return
    S.fondo(ctx, t)
    C.vos(ctx, "mira", VX, VY, VK)
    mano_frente(ctx, MX, MY, MS, t)
    signo(ctx, "!", 560, 420, 200, t, T_GANAS - 0.2, T_FIN - 0.5)


S.ESCENAS = [
    (0.0, d_apertura),
    (b(2) - 0.12, d_adentro),
    (b(6) - 0.12, d_debate),
    (b(7) - 0.12, d_resonancia),
    (b(9) - 0.12, d_medico),
    (b(14) - 0.12, d_cierre),
]
S.SIN_PUNCH = {d_resonancia}


def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    ev(T_CRUJIR, "crunch", 0.6, d=0.12)
    ev(T_HUESO0 - 0.1, "ding", 0.3)
    ev(T_ROMPE - 0.1, "ding", 0.3)
    ev(T_RUIDO1 - 0.1, "boing", 0.3)
    ev(b(2) - 0.1, "whoosh", 0.3)
    ev(T_LIQUIDO - 0.1, "plop", 0.35)
    ev(T_ACEITE - 0.2, "pop", 0.3)
    ev(T_AGRANDA - 0.2, "whoosh", 0.3)
    ev(T_GAS - 0.3, "boing", 0.25)
    ev(T_POP - 0.05, "pop", 0.8)
    ev(b(6) - 0.05, "pop", 0.35)
    ev(T_BURBUJA - 0.3, "pop", 0.35)
    for k in range(10):
        ev(T_ANOS6 + k * 0.24, "tick", 0.13, f=1300, d=0.03)
    ev(T_2015 - 0.1, "clunk", 0.4)
    ev(T_RESONANCIA - 0.3, "whoosh", 0.3)
    ev(T_HUECO8, "pop", 0.5)
    ev(T_TERCIO - 0.2, "tick", 0.3, f=1600, d=0.04)
    ev(b(9) - 0.05, "boing", 0.3)
    ev(T_MEDICO - 0.1, "pop", 0.3)
    for k in range(6):
        ev(T_SOLA - 0.5 + k * 0.45, "crunch", 0.25, d=0.08)
    ev(T_COMPARO - 0.1, "whoosh", 0.25)
    ev(T_NINGUNA - 0.1, "ding", 0.4)
    ev(T_PREMIO - 0.2, "ding", 0.45)
    return E


S.eventos = eventos

if __name__ == "__main__":
    S.main()
