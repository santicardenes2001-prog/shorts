"""Short "¿Por qué te ruge la panza?" — referencia: los 5 más vistos (21/12/2026).

A Vos le ruge la panza en silencio → no es el hambre → es una limpieza: una ola de apretones que barre restos,
bacterias y basura (el barrendero) → suena fuerte porque está vacía (tambor) → por eso coincide con el hambre → vuelve
cada hora y media o dos y se corta al comer → 9 litros por día → "acuérdate..." + loop.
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
    "Cuando tu panza ruge, no es el hambre la que hace ruido.",                                       # b0
    "El hambre no suena.",                                                                            # b1
    "Entonces, ¿qué está sonando allá adentro?",                                                      # b2
    "Una limpieza.",                                                                                  # b3
    "Cuando pasan un par de horas sin comer, tu estómago arranca una ola de apretones.",              # b4
    "Empieza arriba y baja por los intestinos, empujando todo lo que quedó: restos de comida, bacterias, basura, como un barrendero cuando termina la fiesta.",  # b5
    "Y si suena tan fuerte, es porque está vacío.",                                                   # b6
    "Lo que se mueve ahí adentro es casi todo aire y líquido.",                                       # b7
    "Sin comida que lo tape, el ruido rebota como en un tambor.",                                     # b8
    "Por eso coincide con el hambre. Los dos aparecen cuando tu panza se vacía.",                     # b9
    "Esa limpieza vuelve cada hora y media o dos horas, mientras no comas, y apenas comes algo, se corta de golpe.",  # b10
    "El barrendero se va, porque empezó otra fiesta.",                                                # b11
    "Y trabaja duro. Por tus tripas pasan unos 9 litros de líquido por día.",                         # b12
    "Así que la próxima vez que te pase en pleno silencio, acuérdate.",                               # b13 (loop -> b0)
]
S = marco.Short(AQUI, NARRACION, cola=0.2, salida="por_que_te_ruge_la_panza.mp4")
b = S.b
TOTAL = S.TOTAL

ESTOMAGO = hx("#F58BA0")
ESTOMAGO2 = hx("#D95E7A")
TRIPA = hx("#FFB3C1")
TRIPA2 = hx("#E48A9E")
LIQUIDO = hx("#7FD3FF")
MIGA = hx("#B8662B")
BACTERIA = hx("#5FD38D")
BASURA = hx("#9AA3B2")
ESCOBA = hx("#E2A35B")
ESCOBA2 = hx("#A86F2D")
PLATO = hx("#EEF2F8")
SONIDO = hx("#FFD84D")

T_RUGE = b(0, "ruge")
T_HAMBRE0 = b(0, "hambre")
T_SUENA1 = b(1, "suena")
T_SONANDO = b(2, "sonando")
T_LIMPIEZA = b(3)
T_HORAS = b(4, "horas")
T_OLA = b(4, "ola")
T_EMPIEZA = b(5, "empieza")
T_INTESTINOS = b(5, "intestinos")
T_RESTOS = b(5, "restos")
T_BACTERIAS = b(5, "bacterias")
T_BASURA = b(5, "basura")
T_BARRENDERO = b(5, "barrendero")
T_FIESTA5 = b(5, "fiesta")
T_VACIO = b(6, "vacio")
T_AIRE = b(7, "aire")
T_LIQUIDO7 = b(7, "liquido")
T_TAMBOR = b(8, "tambor")
T_COINCIDE = b(9, "coincide")
T_VACIA = b(9, "vacia")
T_HORA10 = b(10, "hora")
T_COMES = b(10, "comes")
T_CORTA = b(10, "corta")
T_VA = b(11, "va")
T_FIESTA11 = b(11, "fiesta")
T_DURO = b(12, "duro")
T_LITROS = b(12, "litros")
T_SILENCIO = b(13, "silencio")
T_FIN = b(13, "acuerdate")

VX, VY, VK = 420, 1360, 1.35
PANZA_V = C.punto(VX, VY, VK, 260, 590)


def ondas(ctx, x, y, t, a=1.0, n=3, r0=60):
    if a <= 0.01:
        return
    for k in range(n):
        f = ((t * 1.6 + k / n) % 1)
        r = r0 + 160 * f
        ctx.arc(x, y, r, -0.9, 0.9)
        trazo(ctx, SONIDO, 10, a * (1 - f))


def plato(ctx, x, y, s, t, tachado=0.0, mudo=0.0):
    with en(ctx, x, y, s):
        elipse(ctx, 0, 0, 130, 60)
        rellena(ctx, PLATO, 8)
        elipse(ctx, 0, 0, 80, 34)
        trazo(ctx, hx("#C9D1DE"), 5)
        texto(ctx, "HAMBRE", 0, 110, 46, fill=BLANCO)
        if mudo > 0.01:
            with en(ctx, 150, -110, mudo):
                ctx.move_to(-40, -20)
                ctx.line_to(-10, -20)
                ctx.line_to(20, -50)
                ctx.line_to(20, 50)
                ctx.line_to(-10, 20)
                ctx.line_to(-40, 20)
                ctx.close_path()
                rellena(ctx, BLANCO, 6)
                ctx.move_to(40, -30)
                ctx.line_to(90, 30)
                ctx.move_to(90, -30)
                ctx.line_to(40, 30)
                trazo(ctx, ROJO, 10)
    if tachado > 0.01:
        cruz_roja(ctx, x, y, 0.55 * tachado)


def d_apertura(ctx, u):
    S.fondo(ctx, u)
    # cartel de silencio
    with en(ctx, 800, 420, 1.0):
        rrect(ctx, -170, -70, 340, 140, 20)
        rellena(ctx, BLANCO, 8)
        texto(ctx, "SILENCIO", 0, 6, 58, fill=INK, stroke=None)
    ruge = u >= T_RUGE - 0.15
    C.vos(ctx, "o" if ruge else "neutral", VX, VY, VK, rot=0.03 * math.sin(u * 25) * (1 if ruge and u < T_RUGE + 0.8 else 0))
    if ruge:
        ondas(ctx, PANZA_V[0] + 120, PANZA_V[1], u, a=prog(u, T_RUGE - 0.15, 0.2))
        with en(ctx, PANZA_V[0] + 330, PANZA_V[1] - 60, pop(u, T_RUGE - 0.15) * sale(u, T_HAMBRE0)):
            texto(ctx, "GRRR", 0, 0, 90, fill=SONIDO, sw=12)
    if u >= T_HAMBRE0 - 0.2:
        plato(ctx, 820, 900, pop(u, T_HAMBRE0 - 0.2), u, tachado=pop(u, T_HAMBRE0 + 0.3, 0.25),
              mudo=pop(u, T_SUENA1 - 0.1))
    signo(ctx, "?", 800, 640, 200, u, T_SONANDO - 0.2)


# ------------------------------------------------------------------ estómago e intestinos
CAMINO = [(500, 430), (430, 520), (470, 640), (600, 700), (700, 640), (720, 560)]   # estómago (J)
TRIPAS = [(720, 760), (300, 760), (300, 880), (780, 880), (780, 1000), (300, 1000), (300, 1120), (780, 1120),
          (780, 1240), (380, 1240)]
RUTA = CAMINO + TRIPAS


def en_linea(pts, f):
    L = [math.hypot(b_[0] - a[0], b_[1] - a[1]) for a, b_ in zip(pts, pts[1:])]
    d = clamp(f) * sum(L)
    for (a, b_), l in zip(zip(pts, pts[1:]), L):
        if d <= l:
            q = d / l if l else 0
            return lerp(a[0], b_[0], q), lerp(a[1], b_[1], q)
        d -= l
    return pts[-1]


def estomago(ctx, t, cara=("open", "smile"), vacio=0.0, s=1.0, x=0, y=0):
    with en(ctx, x, y, s):
        ctx.move_to(470, 380)
        ctx.curve_to(400, 420, 360, 560, 420, 660)
        ctx.curve_to(480, 760, 680, 760, 760, 640)
        ctx.curve_to(820, 560, 790, 470, 720, 470)
        ctx.curve_to(660, 470, 640, 540, 600, 560)
        ctx.curve_to(540, 580, 530, 440, 560, 380)
        ctx.close_path()
        rellena(ctx, ESTOMAGO, 10)
        carita(ctx, 590, 650, 50, 0.75, ojos=cara[0], boca=cara[1])


def tripas(ctx):
    ctx.move_to(*TRIPAS[0])
    for p in TRIPAS[1:]:
        ctx.line_to(*p)
    ctx.set_line_join(1)
    trazo(ctx, INK, 96)
    ctx.move_to(*TRIPAS[0])
    for p in TRIPAS[1:]:
        ctx.line_to(*p)
    trazo(ctx, TRIPA, 80)
    ctx.move_to(720, 640)
    ctx.line_to(720, 760)
    trazo(ctx, INK, 96)
    ctx.move_to(720, 640)
    ctx.line_to(720, 760)
    trazo(ctx, TRIPA, 80)


def escoba(ctx, x, y, s, t, ang=0.0):
    with en(ctx, x, y, s, ang + 0.2 * math.sin(t * 10)):
        ctx.move_to(0, -120)
        ctx.line_to(0, 40)
        trazo(ctx, INK, 18)
        ctx.move_to(0, -120)
        ctx.line_to(0, 40)
        trazo(ctx, ESCOBA2, 10)
        ctx.move_to(-50, 40)
        ctx.line_to(50, 40)
        ctx.line_to(70, 110)
        ctx.line_to(-70, 110)
        ctx.close_path()
        rellena(ctx, ESCOBA, 7)
        carita(ctx, 0, 70, 24, 0.36, ojos="happy", boca="grin")


RESTOS = [(0.08, MIGA), (0.14, BACTERIA), (0.2, BASURA), (0.27, MIGA), (0.33, BACTERIA), (0.4, BASURA),
          (0.47, MIGA), (0.55, BACTERIA), (0.63, BASURA), (0.72, MIGA), (0.8, BACTERIA), (0.88, BASURA)]


def ola(ctx, t, f, restos=True, escoba_s=0.0):
    """La ola de apretones en la fracción f del recorrido; empuja los restos que tiene delante."""
    x, y = en_linea(RUTA, f)
    ctx.arc(x, y, 58, 0, TAU)
    ctx.set_source_rgba(*ESTOMAGO2, 0.85)
    ctx.fill()
    ctx.arc(x, y, 58, 0, TAU)
    trazo(ctx, INK, 6)
    if restos:
        for k, (pos, col) in enumerate(RESTOS):
            p = max(pos, f + 0.02 + 0.015 * (k % 3))
            if p >= 1:
                continue
            px, py = en_linea(RUTA, p)
            py += 10 * math.sin(k * 2.1)
            if col == BACTERIA:
                rrect(ctx, px - 18, py - 9, 36, 18, 9)
                rellena(ctx, col, 4)
            elif col == BASURA:
                ctx.rectangle(px - 12, py - 12, 24, 24)
                rellena(ctx, col, 4)
            else:
                ctx.arc(px, py, 12, 0, TAU)
                rellena(ctx, col, 4)
    if escoba_s > 0.01:
        escoba(ctx, x, y - 20, escoba_s, t)


def sistema(ctx, t, cara=("open", "smile")):
    tripas(ctx)
    estomago(ctx, t, cara)


def d_limpieza(ctx, t):
    S.fondo(ctx, t)
    sistema(ctx, t)
    kartel(ctx, "LIMPIEZA", 540, 250, 96, t, T_LIMPIEZA - 0.05, t1=T_HORAS - 0.3, box=BACTERIA)
    if t >= T_HORAS - 0.2:
        s = pop(t, T_HORAS - 0.2) * sale(t, T_OLA)
        if s > 0.01:
            with en(ctx, 540, 250, s):
                rrect(ctx, -220, -60, 440, 120, 24)
                rellena(ctx, BLANCO, 8)
                texto(ctx, "2 HORAS SIN COMER", 0, 6, 46, fill=INK, stroke=None)
    if t < T_OLA - 0.2:
        ola(ctx, t, 0.0, restos=True)
    else:
        f = 0.85 * clamp((t - T_OLA + 0.2) / max(2.0, T_FIESTA5 + 1.5 - T_OLA))
        ola(ctx, t, f, restos=True, escoba_s=pop(t, T_BARRENDERO - 0.2) * 1.0)
        kartel(ctx, "OLA DE APRETONES", 540, 250, 72, t, T_OLA - 0.1, t1=T_BARRENDERO - 0.3, box=ESTOMAGO)
    for (lab, tt, x, y, col) in (("RESTOS", T_RESTOS, 900, 760, MIGA), ("BACTERIAS", T_BACTERIAS, 900, 880, BACTERIA),
                                  ("BASURA", T_BASURA, 900, 1000, BASURA)):
        if t >= tt - 0.15:
            texto(ctx, lab, x, y, 40, fill=col, alpha=prog(t, tt - 0.15, 0.3))
    kartel(ctx, "BARRENDERO", 540, 250, 80, t, T_BARRENDERO - 0.1, box=ESCOBA)


def tambor(ctx, x, y, s, t, golpe=0.0):
    with en(ctx, x, y, s):
        elipse(ctx, 0, 60, 150, 50)
        rellena(ctx, ROJO, 8)
        ctx.rectangle(-150, -40, 300, 100)
        ctx.set_source_rgb(*ROJO)
        ctx.fill()
        ctx.move_to(-150, -40)
        ctx.line_to(-150, 60)
        ctx.move_to(150, -40)
        ctx.line_to(150, 60)
        trazo(ctx, INK, 8)
        elipse(ctx, 0, -40, 150, 50)
        rellena(ctx, BLANCO, 8)
        for k in range(5):
            ctx.move_to(-130 + k * 65, -10)
            ctx.line_to(-100 + k * 65, 50)
        trazo(ctx, AMARILLO, 6)


def d_vacio(ctx, t):
    S.fondo(ctx, t)
    estomago(ctx, t, cara=("wide", "o"), s=1.6, x=-330, y=-250)
    # adentro: aire y un poco de líquido
    for k in range(7):
        bx = 430 + (k % 4) * 90 + 20 * math.sin(t * 2 + k)
        by = 700 + (k // 4) * 110 + 15 * math.cos(t * 3 + k)
        ctx.arc(bx, by, 28 + 8 * (k % 3), 0, TAU)
        ctx.set_source_rgba(1, 1, 1, 0.55 * prog(t, T_AIRE - 0.3, 0.4))
        ctx.fill()
    if t >= T_LIQUIDO7 - 0.3:
        elipse(ctx, 560, 900, 160, 40)
        ctx.set_source_rgba(*LIQUIDO, 0.8 * prog(t, T_LIQUIDO7 - 0.3, 0.4))
        ctx.fill()
    ondas(ctx, 820, 760, t, a=prog(t, b(8) - 0.2, 0.4), n=4, r0=80)
    kartel(ctx, "VACÍO", 540, 250, 100, t, T_VACIO - 0.1, t1=T_AIRE - 0.3)
    kartel(ctx, "AIRE Y LÍQUIDO", 540, 250, 76, t, T_AIRE - 0.15, t1=T_TAMBOR - 0.3, box=LIQUIDO)
    if t >= T_TAMBOR - 0.2:
        tambor(ctx, 800, 1250, pop(t, T_TAMBOR - 0.2), t)
        kartel(ctx, "TAMBOR", 540, 250, 96, t, T_TAMBOR - 0.1, box=ROJO, fg=BLANCO)


def d_coincide(ctx, t):
    S.fondo(ctx, t)
    plato(ctx, 290, 860, 1.2 * pop(t, b(9) - 0.05), t)
    estomago(ctx, t, cara=("open", "flat"), s=0.7, x=440, y=430)
    texto(ctx, "VACÍA", 840, 1140, 50, fill=BLANCO)
    texto(ctx, "=", 560, 870, 140, fill=AMARILLO, alpha=prog(t, T_COINCIDE - 0.1, 0.3))
    kartel(ctx, "AL MISMO TIEMPO", 540, 300, 76, t, T_COINCIDE - 0.1)


def reloj(ctx, x, y, s, t):
    with en(ctx, x, y, s):
        ctx.arc(0, 0, 90, 0, TAU)
        rellena(ctx, BLANCO, 9)
        a = t * 4
        ctx.move_to(0, 0)
        ctx.line_to(66 * math.sin(a), -66 * math.cos(a))
        trazo(ctx, INK, 8)
        ctx.move_to(0, 0)
        ctx.line_to(42 * math.sin(a / 12), -42 * math.cos(a / 12))
        trazo(ctx, INK, 11)


def sandwich(ctx, x, y, s):
    with en(ctx, x, y, s):
        rrect(ctx, -90, -40, 180, 30, 14)
        rellena(ctx, hx("#E2A35B"), 7)
        rrect(ctx, -95, -12, 190, 16, 8)
        rellena(ctx, hx("#7BBF3F"), 5)
        rrect(ctx, -90, 6, 180, 30, 14)
        rellena(ctx, hx("#E2A35B"), 7)


def d_ciclo(ctx, t):
    S.fondo(ctx, t)
    sistema(ctx, t, cara=("happy", "grin") if t >= T_COMES else ("open", "smile"))
    come = t >= T_COMES - 0.3
    if not come:
        f = ((t - b(10)) / 2.2) % 1
        ola(ctx, t, f, restos=False, escoba_s=1.0)
    reloj(ctx, 880, 330, 0.9 * pop(t, T_HORA10 - 0.3) * sale(t, T_COMES - 0.3), t)
    if t >= T_HORA10 - 0.2 and t < T_COMES - 0.3:
        texto(ctx, "CADA 1,5 A 2 H", 470, 330, 60, fill=BLANCO, alpha=prog(t, T_HORA10 - 0.2, 0.3))
    if come:
        q = ease(clamp((t - T_COMES + 0.3) / 0.5), "in")
        sandwich(ctx, 560, lerp(-100, 560, q), 1.0)
        if t >= T_CORTA - 0.1:
            sello(ctx, "SE CORTA", 540, 300, 90, t, T_CORTA - 0.1, t1=T_VA - 0.2)
    if t >= T_VA - 0.2:
        # el barrendero se va saludando
        q = ease(clamp((t - T_VA + 0.2) / 1.2), "in")
        escoba(ctx, lerp(720, 1250, q), lerp(760, 600, q), 1.3, t, ang=0.4)
    if t >= T_FIESTA11 - 0.2:
        for k in range(14):
            f = ((t - T_FIESTA11) * 0.8 + k / 14) % 1
            x = 420 + (k * 53) % 320
            y = 380 + f * 360
            ctx.rectangle(x, y, 14, 22)
            ctx.set_source_rgb(*(AMARILLO, ROJO, BACTERIA, LIQUIDO)[k % 4])
            ctx.fill()
        kartel(ctx, "OTRA FIESTA", 540, 250, 84, t, T_FIESTA11 - 0.1)


def botella(ctx, x, y, s, nivel):
    with en(ctx, x, y, s):
        rrect(ctx, -40, -110, 80, 220, 26)
        ctx.set_source_rgb(*hx("#1A2140"))
        ctx.fill()
        if nivel > 0.01:
            ctx.save()
            rrect(ctx, -40, -110, 80, 220, 26)
            ctx.clip()
            ctx.rectangle(-40, 110 - 220 * nivel, 80, 220 * nivel)
            ctx.set_source_rgb(*LIQUIDO)
            ctx.fill()
            ctx.restore()
        rrect(ctx, -40, -110, 80, 220, 26)
        trazo(ctx, INK, 8)
        rrect(ctx, -18, -140, 36, 34, 8)
        rellena(ctx, BLANCO, 6)
        carita(ctx, 0, 20, 20, 0.3, ojos="open", boca="smile")


def d_litros(ctx, t):
    S.fondo(ctx, t)
    kartel(ctx, "TRABAJA DURO", 540, 250, 84, t, T_DURO - 0.15, t1=T_LITROS - 0.4)
    llena = clamp((t - T_LITROS + 0.6) / 1.6) * 9
    for k in range(9):
        x = 230 + (k % 3) * 310
        y = 560 + (k // 3) * 330
        botella(ctx, x, y, 1.2 * pop(t, b(12) + 0.05 * k), clamp(llena - k))
    if t >= T_LITROS - 0.2:
        texto(ctx, "9 LITROS POR DÍA", 540, 250, 76, fill=LIQUIDO, alpha=prog(t, T_LITROS - 0.2, 0.3))


def d_cierre(ctx, t):
    if t >= T_FIN - 0.3:
        d_apertura(ctx, t - TOTAL)
        return
    S.fondo(ctx, t)
    with en(ctx, 800, 420, 1.0):
        rrect(ctx, -170, -70, 340, 140, 20)
        rellena(ctx, BLANCO, 8)
        texto(ctx, "SILENCIO", 0, 6, 58, fill=INK, stroke=None)
    C.vos(ctx, "neutral", VX, VY, VK)
    escoba(ctx, PANZA_V[0], PANZA_V[1], 0.6 * pop(t, T_SILENCIO - 0.3), t)


S.ESCENAS = [
    (0.0, d_apertura),
    (b(3) - 0.12, d_limpieza),
    (b(6) - 0.12, d_vacio),
    (b(9) - 0.12, d_coincide),
    (b(10) - 0.12, d_ciclo),
    (b(12) - 0.12, d_litros),
    (b(13) - 0.12, d_cierre),
]
S.SIN_PUNCH = set()


def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    ev(T_RUGE - 0.15, "boing", 0.5)
    ev(T_RUGE, "golpe", 0.35)
    ev(T_HAMBRE0 - 0.2, "pop", 0.35)
    ev(T_HAMBRE0 + 0.3, "clunk", 0.35)
    ev(T_SUENA1 - 0.1, "pop", 0.3)
    ev(T_SONANDO - 0.2, "boing", 0.3)
    ev(T_LIMPIEZA - 0.05, "ding", 0.4)
    ev(T_OLA - 0.2, "whoosh", 0.3)
    ev(T_RESTOS - 0.15, "pop", 0.25)
    ev(T_BACTERIAS - 0.15, "pop", 0.25)
    ev(T_BASURA - 0.15, "pop", 0.25)
    ev(T_BARRENDERO - 0.2, "ding", 0.35)
    ev(T_VACIO - 0.1, "pop", 0.35)
    for k in range(4):
        ev(T_TAMBOR - 0.2 + k * 0.25, "golpe", 0.3)
    ev(T_COINCIDE - 0.1, "ding", 0.35)
    ev(T_HORA10 - 0.3, "pop", 0.3)
    ev(T_COMES - 0.3, "whoosh", 0.3)
    ev(T_CORTA - 0.1, "clunk", 0.45)
    ev(T_VA - 0.2, "whoosh", 0.3)
    ev(T_FIESTA11 - 0.1, "ding", 0.35)
    for k in range(9):
        ev(T_LITROS - 0.6 + k * 0.18, "plop", 0.2)
    ev(T_SILENCIO - 0.3, "pop", 0.3)
    return E


S.eventos = eventos

if __name__ == "__main__":
    S.main()
