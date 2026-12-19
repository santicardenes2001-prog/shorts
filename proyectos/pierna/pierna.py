"""Short "¿Por qué se te duerme la pierna?" — narración natural (armazón en cadena/marco.py).

Sentado con las piernas cruzadas → te levantás y el pie no está → lo ves pero no lo sentís → vuelve con agujitas →
nunca se durmió → nervios como cables que avisan al cerebro → uno pasa al costado de la rodilla, pegado a la piel →
al cruzar las piernas se aplasta y se queda sin sangre → deja de mandar señales, para el cerebro el pie no existe →
al moverte vuelve, pero desordenado: señales mezcladas = pinchazos → es una alarma → "Y aun así, ahora mismo…" + loop.

    python proyectos/pierna/pierna.py --escenas
    python proyectos/pierna/pierna.py --probar
    python proyectos/pierna/pierna.py                # render -> salidas/por_que_se_te_duerme_la_pierna.mp4
"""
import math
import os
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "cadena"))
import marco  # noqa: E402
from marco import TAU  # noqa: E402
import pantalla as P  # noqa: E402
from pantalla import AMARILLO, BLANCO, INK, clamp, ease, hx, lerp, pop, prog, rrect, texto  # noqa: E402
from picante import carita  # noqa: E402
from tierra import (ROJO, alfa, cruz_roja, destello, elipse, en, kartel, rellena, sale, sello, signo,  # noqa: E402
                    tilde, trazo, zetas)

NARRACION = [
    "Estás sentado con las piernas cruzadas.",                                       # b0
    "Te levantas, y tu pie no está.",                                                # b1
    "Lo ves, pero no lo sientes.",                                                   # b2
    "Y cuando vuelve, vuelve lleno de agujitas.",                                    # b3
    "Pero tu pie nunca se durmió.",                                                  # b4
    "Por tu pierna bajan nervios, como cables finitos.",                             # b5
    "Le avisan a tu cerebro todo lo que toca tu pie.",                               # b6
    "Uno de ellos pasa por el costado de tu rodilla, casi pegado a la piel.",        # b7
    "Cuando cruzas las piernas, lo aplastas.",                                       # b8
    "Y además le cortas la sangre que lo alimenta.",                                 # b9
    "El cable deja de mandar señales.",                                              # b10
    "Tu cerebro no recibe nada de tu pie, y para él, es como si no existiera.",      # b11
    "Cuando te mueves, el cable vuelve a funcionar.",                                # b12
    "Pero no arranca ordenado.",                                                     # b13
    "Dispara señales sueltas, todas mezcladas.",                                     # b14
    "Tu cerebro no las entiende, y las traduce como pinchazos.",                     # b15
    "Esas agujitas son una alarma.",                                                 # b16
    "Si te quedaras así mucho tiempo, el nervio se podría lastimar.",                # b17
    "Así que tu cuerpo te pincha hasta que te mueves.",                              # b18
    "Y aun así, ahora mismo...",                                                     # b19 (el loop sigue con b0)
]
S = marco.Short(AQUI, NARRACION, cola=0.2, salida="por_que_se_te_duerme_la_pierna.mp4")
b = S.b
TOTAL = S.TOTAL

PIEL = hx("#F6B98F")
PIEL2 = hx("#E3956A")
PELO = hx("#3B2A20")
REMERA = hx("#46C281")
REMERA2 = hx("#2E9E5E")
JEAN = hx("#3D63C9")
JEAN2 = hx("#2C4A9E")
SILLA = hx("#B8662B")
SILLA2 = hx("#8A4519")
NERVIO = hx("#FFD84D")
VENA = hx("#FF4D5E")
RAYOS = hx("#081330")
HUESO = hx("#E9F1FF")
SENAL = hx("#FFF3A0")
MEZCLA = [hx("#FF4D4D"), hx("#3DDC6A"), hx("#3D8BFF"), hx("#FFD600"), hx("#FF7AD9")]

# ------------------------------------------------------------------ tiempos
T_CRUZADAS = b(0, "cruzadas")
T_LEVANTAS = b(1, "levantas")
T_NOESTA = b(1, "esta")
T_VES = b(2, "ves")
T_SIENTES = b(2, "sientes")
T_VUELVE = b(3, "vuelve", n=1)
T_AGUJITAS = b(3, "agujitas")
T_NUNCA = b(4, "nunca")
T_DURMIO = b(4, "durmio")
T_NERVIOS = b(5, "nervios")
T_CABLES = b(5, "cables")
T_AVISAN = b(6, "avisan")
T_CEREBRO6 = b(6, "cerebro")
T_TOCA = b(6, "toca")
T_COSTADO = b(7, "costado")
T_RODILLA = b(7, "rodilla")
T_PIEL7 = b(7, "piel")
T_CRUZAS = b(8, "cruzas")
T_APLASTAS = b(8, "aplastas")
T_SANGRE = b(9, "sangre")
T_DEJA = b(10, "deja")
T_SENALES10 = b(10, "senales")
T_NADA = b(11, "nada")
T_EXISTIERA = b(11, "existiera")
T_MUEVES = b(12, "mueves")
T_FUNCIONAR = b(12, "funcionar")
T_ORDENADO = b(13, "ordenado")
T_DISPARA = b(14, "dispara")
T_MEZCLADAS = b(14, "mezcladas")
T_ENTIENDE = b(15, "entiende")
T_PINCHAZOS = b(15, "pinchazos")
T_ALARMA = b(16, "alarma")
T_LASTIMAR = b(17, "lastimar")
T_PINCHA = b(18, "pincha")
T_MUEVES18 = b(18, "mueves")
T_FIN = b(19)


def mezcla(c0, c1, p):
    return tuple(lerp(a, c, p) for a, c in zip(c0, c1))


def en_linea(pts, f):
    """Punto a la fracción f (0..1) de una polilínea."""
    largos = [math.hypot(x1 - x0, y1 - y0) for (x0, y0), (x1, y1) in zip(pts, pts[1:])]
    tot = sum(largos)
    d = clamp(f) * tot
    for (p0, p1), L in zip(zip(pts, pts[1:]), largos):
        if d <= L or L == 0:
            q = d / L if L else 0
            return lerp(p0[0], p1[0], q), lerp(p0[1], p1[1], q)
        d -= L
    return pts[-1]


def linea(ctx, pts):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)


# ------------------------------------------------------------------ dibujos base
def pie(ctx, x, y, s=1.0, rot=0.0, col=PIEL, a=1.0, punteado=False, borde=INK):
    """Pie descalzo de costado, mirando a la derecha; (x, y) = tobillo."""
    if a <= 0.01:
        return
    with en(ctx, x, y, s, rot), alfa(ctx, a):
        ctx.move_to(-38, -30)
        ctx.curve_to(-60, 30, -70, 80, -30, 92)
        ctx.line_to(170, 96)
        ctx.curve_to(215, 96, 222, 62, 196, 48)
        ctx.curve_to(140, 24, 70, 12, 34, -30)
        ctx.close_path()
        if punteado:
            ctx.set_dash([18, 14])
            trazo(ctx, BLANCO, 8, 0.9)
            ctx.set_dash([])
            return
        rellena(ctx, col, 9, borde=borde)
        for k in range(4):
            ctx.arc(150 + k * 14, 52 + k * 7, 10 - k, -1.2, 1.2)
            trazo(ctx, PIEL2, 4)


def cabeza(ctx, x, y, t, cara=("open", "smile", None), look=(0.4, 0)):
    ctx.arc(x, y, 108, 0, TAU)
    rellena(ctx, PIEL, 10)
    ctx.arc(x - 8, y - 18, 110, math.pi * 1.02, math.pi * 1.98)
    ctx.close_path()
    rellena(ctx, PELO, 10)
    elipse(ctx, x - 30, y + 14, 20, 28)          # oreja
    rellena(ctx, PIEL, 7)
    carita(ctx, x + 34, y + 10, 58, 1.0, ojos=cara[0], boca=cara[1], ceja=cara[2], look=look)


# geometría sentado (de costado, mirando a la derecha): muslo y pierna del mismo largo
PIE_K = 0.7                  # escala del pie en el cuerpo entero
HIP = (300, 905)
K_ABAJO = (630, 912)
A_ABAJO = (630, 1240)
HIP2 = (300, 862)
K_ARRIBA = (648, 792)
A_ARRIBA = (812, 1075)
CABEZA = (300, 352)
MUSLO_W, CANILLA_W = 128, 100


def silla(ctx):
    rrect(ctx, 120, 912, 330, 44, 14)
    rellena(ctx, SILLA, 9)
    rrect(ctx, 120, 500, 46, 456, 14)
    rellena(ctx, SILLA, 9)
    for x in (140, 410):
        rrect(ctx, x, 954, 30, 470, 10)
        rellena(ctx, SILLA2, 8)


def pierna(ctx, cadera, rodilla, tobillo, col, rot_pie=0.0, pie_a=1.0, pie_punteado=False, pie_col=PIEL):
    for extra, c in ((16, INK), (0, col)):
        ctx.move_to(*cadera)
        ctx.line_to(*rodilla)
        trazo(ctx, c, MUSLO_W + extra)
        ctx.move_to(*rodilla)
        ctx.line_to(*tobillo)
        trazo(ctx, c, CANILLA_W + extra)
    pie(ctx, tobillo[0], tobillo[1] + 6, PIE_K, rot_pie, col=pie_col, a=pie_a, punteado=pie_punteado)


def torso(ctx, x=300, top=500, bottom=920):
    rrect(ctx, x - 45, top - 75, 90, 100, 30)       # cuello
    rellena(ctx, PIEL, 9)
    rrect(ctx, x - 120, top, 240, bottom - top, 80)
    rellena(ctx, REMERA, 10)


def brazo_apoyado(ctx):
    for w, c in ((92, INK), (76, REMERA2)):
        linea(ctx, [(305, 570), (360, 750)])
        trazo(ctx, c, w)
    for w, c in ((78, INK), (64, PIEL)):
        linea(ctx, [(360, 750), (585, 770)])
        trazo(ctx, c, w)
    for w, c in ((92, INK), (76, REMERA2)):
        linea(ctx, [(305, 570), (350, 720)])
        trazo(ctx, c, w)
    ctx.arc(600, 772, 42, 0, TAU)
    rellena(ctx, PIEL, 8)


def sentado(ctx, t, cara=("open", "smile", None), pie_a=1.0, xray=0.0):
    silla(ctx)
    # pierna de abajo (más oscura) y la cruzada arriba
    pierna(ctx, HIP, K_ABAJO, A_ABAJO, JEAN2)
    torso(ctx)
    pierna(ctx, HIP2, K_ARRIBA, A_ARRIBA, JEAN, rot_pie=0.55, pie_a=pie_a)
    brazo_apoyado(ctx)
    cabeza(ctx, CABEZA[0], CABEZA[1] + 4 * math.sin(S.per(0.8) * t), t, cara)


# camino del nervio en la pierna cruzada (por abajo del muslo, al costado de la rodilla y al pie)
NERVIO_X = [(300, 360), (300, 560), (292, 868), (470, 850), (636, 836), (690, 866), (790, 1040), (860, 1110)]
VENA_X = [(p[0] + 8, p[1] + 14) for p in NERVIO_X[2:]]
APLASTE = (636, 838)


def rayos(ctx, a):
    ctx.set_source_rgba(*RAYOS, 0.68 * a)
    ctx.paint()


def nervio(ctx, pts, t, aplaste=0.0, apaga=0.0, col=NERVIO, w=16):
    """El nervio como cable amarillo; aplaste lo afina en APLASTE."""
    linea(ctx, pts)
    trazo(ctx, INK, w + 8)
    linea(ctx, pts)
    trazo(ctx, mezcla(col, hx("#7A6A3A"), apaga), w)
    if aplaste > 0.01:
        ax, ay = APLASTE
        elipse(ctx, ax, ay, 40 + 10 * aplaste, 12 * (1 - aplaste) + 4)
        ctx.set_source_rgb(*mezcla(col, hx("#7A6A3A"), apaga))
        ctx.fill()
        ctx.arc(ax, ay, 70 + 6 * math.sin(t * 10), 0, TAU)
        trazo(ctx, ROJO, 8, aplaste)


def senales(ctx, pts, t, n=6, vel=0.9, hasta=1.0, mezcla_k=0.0, seed=1, r=13):
    """Puntos de luz que suben del pie (fin de pts) al cerebro (principio)."""
    rnd = random.Random(seed)
    for k in range(n):
        fase = rnd.random()
        v = vel * (1 + mezcla_k * (rnd.random() * 2 - 1) * 0.8)
        f = 1 - ((t * v * 0.5 + fase) % 1)          # va de 1 (pie) a 0
        if f < 1 - hasta:
            continue
        x, y = en_linea(pts, f)
        if mezcla_k > 0:
            x += mezcla_k * 18 * math.sin(t * 17 + k * 3)
            y += mezcla_k * 18 * math.cos(t * 13 + k * 2)
        col = MEZCLA[k % len(MEZCLA)] if mezcla_k > 0.3 else SENAL
        ctx.arc(x, y, r * 1.8, 0, TAU)
        ctx.set_source_rgba(*col, 0.35)
        ctx.fill()
        ctx.arc(x, y, r, 0, TAU)
        ctx.set_source_rgb(*col)
        ctx.fill()


def alfiler(ctx, x, y, ang, s=1.0, col=ROJO):
    with en(ctx, x, y, s, ang):
        ctx.move_to(0, 0)
        ctx.line_to(0, -46)
        trazo(ctx, INK, 7)
        ctx.move_to(0, 0)
        ctx.line_to(0, -46)
        trazo(ctx, hx("#C9D1DE"), 3)
        ctx.arc(0, -50, 9, 0, TAU)
        rellena(ctx, col, 4)


AGUJAS = [(30, 40, -0.9), (80, 70, -0.2), (130, 60, 0.3), (175, 75, 0.8), (0, 80, -1.4), (60, 20, -0.5),
          (110, 30, 0.1), (160, 45, 0.6), (-20, 10, -1.8), (200, 85, 1.2), (95, 92, 2.8), (40, 92, 3.1)]


def agujitas(ctx, x, y, s, t, n_frac=1.0, rot=0.0):
    """Alfileres clavados en el pie (en coordenadas del pie: tobillo en (x, y))."""
    n = int(len(AGUJAS) * n_frac)
    with en(ctx, x, y, s, rot):
        for k, (px, py, ang) in enumerate(AGUJAS[:n]):
            j = 4 * math.sin(t * 40 + k * 1.7)
            alfiler(ctx, px + j, py, ang + 0.1 * math.sin(t * 30 + k), 1.0)


# ------------------------------------------------------------------ escenas
def d_apertura(ctx, u):
    S.fondo(ctx, u)
    sentado(ctx, u)
    # reloj que avanza (pasa el tiempo)
    with en(ctx, 860, 330, 1.0):
        ctx.arc(0, 0, 90, 0, TAU)
        rellena(ctx, BLANCO, 10)
        ang = S.per(0.9) * u
        ctx.move_to(0, 0)
        ctx.line_to(62 * math.sin(ang), -62 * math.cos(ang))
        trazo(ctx, INK, 8)
        ctx.move_to(0, 0)
        ctx.line_to(40 * math.sin(ang / 12), -40 * math.cos(ang / 12))
        trazo(ctx, INK, 11)


def parado(ctx, t, pie_a=1.0, punteado=False, cara=("open", "smile", None)):
    """De pie, mismas proporciones que sentado, achicado a 0,85 para que entre."""
    with en(ctx, 90, 110, 0.85):
        hip = (300, 905)
        for dx, col in ((-34, JEAN2), (34, JEAN)):
            for extra, c in ((16, INK), (0, col)):
                ctx.move_to(hip[0] + dx, hip[1])
                ctx.line_to(hip[0] + dx, hip[1] + 330)
                trazo(ctx, c, MUSLO_W + extra)
                ctx.move_to(hip[0] + dx, hip[1] + 330)
                ctx.line_to(hip[0] + dx, hip[1] + 640)
                trazo(ctx, c, CANILLA_W + extra)
            if dx < 0:
                pie(ctx, hip[0] + dx, hip[1] + 650, PIE_K)
            else:
                if punteado:
                    pie(ctx, hip[0] + dx, hip[1] + 650, PIE_K, punteado=True)
                else:
                    pie(ctx, hip[0] + dx, hip[1] + 650, PIE_K, a=pie_a)
        torso(ctx)
        for w, c in ((92, INK), (76, REMERA2)):
            linea(ctx, [(300, 570), (310, 800), (320, 960)])
            trazo(ctx, c, w)
        ctx.arc(322, 985, 42, 0, TAU)
        rellena(ctx, PIEL, 8)
        cabeza(ctx, 300, 352, t, cara)


def d_levanta(ctx, t):
    S.fondo(ctx, t)
    falta = t >= T_NOESTA - 0.15
    parado(ctx, t, pie_a=0.0 if falta else 1.0, punteado=falta, cara=("wide", "o", "worried") if falta else ("open", "smile", None))
    if falta:
        signo(ctx, "?", 640, 1200, 220, t, T_NOESTA - 0.1)


PIE_C = (380, 900)      # tobillo del pie grande en el primer plano
PIE_S = 2.5


def d_pie(ctx, t):
    S.fondo(ctx, t)
    # pierna (pantalón) que baja desde arriba y el pie grande
    for w, c in ((300, INK), (280, JEAN)):
        ctx.move_to(PIE_C[0], 200)
        ctx.line_to(PIE_C[0], PIE_C[1] - 40)
        trazo(ctx, c, w)
    vuelve = prog(t, T_VUELVE - 0.15, 0.4)
    gris = 1 - vuelve
    col = mezcla(PIEL, hx("#9AA3B2"), gris)
    jit = 6 * math.sin(t * 50) if t >= T_AGUJITAS - 0.2 and t < T_NUNCA - 0.2 else 0.0
    pie(ctx, PIE_C[0] + jit, PIE_C[1], PIE_S, col=col, a=lerp(0.55, 1.0, vuelve))
    if t < T_VUELVE - 0.2:
        kartel(ctx, "LO VES", 540, 1250, 80, t, T_VES - 0.1)
        if t >= T_VES:
            tilde(ctx, 820, 1250, pop(t, T_VES + 0.1))
        kartel(ctx, "NO LO SIENTES", 540, 260, 80, t, T_SIENTES - 0.1, box=ROJO, fg=BLANCO)
    if t >= T_AGUJITAS - 0.2:
        agujitas(ctx, PIE_C[0] + jit, PIE_C[1], PIE_S, t, n_frac=prog(t, T_AGUJITAS - 0.2, 0.5))
        kartel(ctx, "AGUJITAS", 540, 260, 90, t, T_AGUJITAS - 0.1, t1=T_NUNCA - 0.3)
    if t >= T_NUNCA - 0.2:
        zetas(ctx, 760, 520, t, 2.0)
        cruz_roja(ctx, 800, 480, 0.9 * pop(t, T_DURMIO - 0.1, 0.25))
        kartel(ctx, "NUNCA SE DURMIÓ", 540, 260, 80, t, T_NUNCA - 0.1)


# pierna recta en rayos X (de costado): cadera arriba, pie abajo
LX = 470
L_HIP, L_KNEE, L_ANK = (LX, 520), (LX + 10, 960), (LX, 1300)
NERV_P = [(LX - 260, 250), (LX - 40, 420), (LX - 40, 560), (LX - 35, 900), (LX + 58, 1000), (LX + 30, 1200),
          (LX + 20, 1310), (LX + 210, 1395)]
CEREBRO = (LX - 260, 250)


def pierna_recta(ctx, t, xr=1.0):
    for w, c in ((196, INK), (180, JEAN)):
        linea(ctx, [L_HIP, L_KNEE, L_ANK])
        trazo(ctx, c, w)
    pie(ctx, L_ANK[0], L_ANK[1] + 10, 1.25)
    if xr > 0.01:
        rayos(ctx, xr)
        with alfa(ctx, xr):
            # hueso de la pierna
            for (p0, p1) in ((L_HIP, L_KNEE), (L_KNEE, L_ANK)):
                ctx.move_to(*p0)
                ctx.line_to(*p1)
                trazo(ctx, HUESO, 34, 0.35)
            ctx.arc(L_KNEE[0], L_KNEE[1], 40, 0, TAU)
            ctx.set_source_rgba(*HUESO, 0.35)
            ctx.fill()
            # contorno de la pierna
            for w, c in ((196, BLANCO), (180, RAYOS)):
                linea(ctx, [L_HIP, L_KNEE, L_ANK])
                trazo(ctx, c, w, 0.6 if c == BLANCO else 1.0)
            pie(ctx, L_ANK[0], L_ANK[1] + 10, 1.25, col=RAYOS, borde=BLANCO)


def d_nervios(ctx, t):
    S.fondo(ctx, t)
    xr = prog(t, b(5) - 0.1, 0.5)
    pierna_recta(ctx, t, xr)
    dib = prog(t, T_NERVIOS - 0.1, 0.9)
    if dib > 0.01:
        n = max(2, int(len(NERV_P) * dib + 0.999))
        pts = NERV_P[:n]
        if n < len(NERV_P):
            pts = pts + [en_linea(NERV_P, dib)]
        nervio(ctx, pts, t)
    cer = pop(t, T_CEREBRO6 - 0.2)
    if t >= T_CEREBRO6 - 0.2:
        brillo = prog(t, T_TOCA + 0.6, 0.3) * (1 - prog(t, b(7) - 0.3, 0.3))
        P.cerebro(ctx, CEREBRO[0] + 40, CEREBRO[1] - 20, 0.6 * cer, brillo=brillo)
        carita(ctx, CEREBRO[0] + 35, CEREBRO[1] - 25, 34, 0.6, ojos="open", boca="smile")
    kartel(ctx, "CABLES", 820, 560, 80, t, T_CABLES - 0.1)
    if t >= T_AVISAN - 0.1:
        senales(ctx, NERV_P, t, n=5, vel=1.2)
    if t >= T_TOCA - 0.2:
        # una pluma que toca el pie
        q = prog(t, T_TOCA - 0.2, 0.5)
        with en(ctx, lerp(900, 760, q), lerp(1150, 1330, q), 1.0, -0.8 + 0.2 * math.sin(t * 6)):
            ctx.move_to(0, -110)
            ctx.curve_to(60, -60, 40, 60, 0, 110)
            ctx.curve_to(-40, 60, -60, -60, 0, -110)
            ctx.close_path()
            rellena(ctx, BLANCO, 6)
            ctx.move_to(0, -100)
            ctx.line_to(0, 130)
            trazo(ctx, INK, 5)


def d_rodilla(ctx, t):
    S.fondo(ctx, t)
    z = lerp(1.0, 1.6, ease(clamp((t - b(7) + 0.1) / 0.6), "inout"))
    ctx.save()
    P_ = (LX + 40, 990)
    ctx.translate(540, 860)
    ctx.scale(z, z)
    ctx.translate(-P_[0], -P_[1])
    pierna_recta(ctx, t, 1.0)
    nervio(ctx, NERV_P, t)
    senales(ctx, NERV_P, t, n=5, vel=1.2)
    if t >= T_COSTADO - 0.1:
        s = pop(t, T_COSTADO - 0.1)
        ctx.arc(LX + 62, 985, 75 * s, 0, TAU)
        ctx.set_dash([16, 12])
        trazo(ctx, BLANCO, 8)
        ctx.set_dash([])
    ctx.restore()
    kartel(ctx, "RODILLA", 540, 260, 84, t, T_RODILLA - 0.1, t1=T_PIEL7 - 0.3)
    kartel(ctx, "PEGADO A LA PIEL", 540, 260, 76, t, T_PIEL7 - 0.15)


def cruzado_xray(ctx, t, aplaste, sangre=1.0, senal=True, hasta=1.0, pie_a=1.0, cara=("open", "smile", None)):
    sentado(ctx, t, cara=cara, pie_a=pie_a)
    rayos(ctx, 1.0)
    # contorno de la pierna cruzada
    linea(ctx, [HIP2, K_ARRIBA, A_ARRIBA])
    trazo(ctx, BLANCO, MUSLO_W, 0.25)
    pie(ctx, A_ARRIBA[0], A_ARRIBA[1] + 6, PIE_K, 0.55, col=RAYOS, borde=BLANCO, a=lerp(0.25, 1.0, pie_a))
    # rodilla de abajo que aprieta
    ctx.arc(K_ABAJO[0], K_ABAJO[1], 62, 0, TAU)
    ctx.set_source_rgba(*HUESO, 0.3)
    ctx.fill()
    cabeza(ctx, CABEZA[0], CABEZA[1] + 4 * math.sin(S.per(0.8) * t), t, cara)
    # vena al lado del nervio
    linea(ctx, VENA_X)
    trazo(ctx, INK, 16)
    linea(ctx, VENA_X)
    trazo(ctx, mezcla(VENA, hx("#5A2A35"), 1 - sangre), 9)
    if sangre > 0.05:
        w = S.per(0.7)
        for k in range(6):
            f = (k / 6 + t * w / TAU) % 1
            x, y = en_linea(VENA_X, f)
            if abs(x - APLASTE[0]) < 60 and sangre < 0.9:
                continue
            ctx.arc(x, y, 8, 0, TAU)
            ctx.set_source_rgba(1, 0.7, 0.75, sangre)
            ctx.fill()
    nervio(ctx, NERVIO_X, t, aplaste=aplaste, apaga=1 - hasta)
    if senal:
        senales(ctx, NERVIO_X, t, n=6, vel=1.0, hasta=hasta)


def d_aplasta(ctx, t):
    S.fondo(ctx, t)
    ap = ease(clamp((t - T_APLASTAS + 0.1) / 0.3), "out")
    sangre = 1 - prog(t, T_SANGRE - 0.1, 0.6)
    cara = ("open", "smile", None)
    cruzado_xray(ctx, t, ap, sangre=sangre, cara=cara)
    kartel(ctx, "APLASTADO", 820, 560, 72, t, T_APLASTAS - 0.05, t1=T_SANGRE - 0.3, box=ROJO, fg=BLANCO)
    kartel(ctx, "SIN SANGRE", 820, 560, 72, t, T_SANGRE - 0.1, box=VENA, fg=BLANCO)


def d_sin_senal(ctx, t):
    S.fondo(ctx, t)
    corta = prog(t, T_DEJA - 0.1, 0.6)
    pie_a = 1 - 0.85 * prog(t, T_EXISTIERA - 0.3, 0.6)
    cruzado_xray(ctx, t, 1.0, sangre=0.0, senal=True, hasta=lerp(1.0, 0.0, corta) * 0.999 + 0.001 if corta < 1 else 0.0,
                 pie_a=pie_a)
    # las señales que salen del pie se frenan en el aplaste
    if corta > 0.2:
        rnd = random.Random(4)
        for k in range(5):
            f = ((t * 0.7 + rnd.random()) % 1)
            x, y = en_linea(NERVIO_X[4:], 1 - f * 0.9)
            if x < APLASTE[0] + 40:
                continue
            ctx.arc(x, y, 12, 0, TAU)
            ctx.set_source_rgba(*SENAL, corta)
            ctx.fill()
    kartel(ctx, "SIN SEÑAL", 820, 560, 76, t, T_SENALES10 - 0.1, box=hx("#5A6378"), fg=BLANCO)
    if t >= T_NADA - 0.2:
        # globo de pensamiento: el cerebro no ve el pie
        s = pop(t, T_NADA - 0.2)
        with en(ctx, 600, 230, s):
            elipse(ctx, 0, 0, 150, 100)
            rellena(ctx, BLANCO, 8)
            pie(ctx, -60, -40, 0.55, a=1 - prog(t, T_EXISTIERA - 0.2, 0.5) * 0.85)
            signo(ctx, "?", 90, 0, 90, t, T_EXISTIERA - 0.1, col=ROJO, sw=10)
        for k, (x, y, r) in enumerate(((445, 320, 22), (420, 360, 14))):
            ctx.arc(x, y, r * s, 0, TAU)
            rellena(ctx, BLANCO, 6)


def d_vuelve(ctx, t):
    S.fondo(ctx, t)
    xr = 1.0
    pierna_recta(ctx, t, xr)
    vuelve = prog(t, T_MUEVES - 0.1, 0.4)
    caos = prog(t, T_ORDENADO - 0.2, 0.5)
    nervio(ctx, NERV_P, t, apaga=1 - vuelve)
    if vuelve > 0.3:
        senales(ctx, NERV_P, t, n=int(lerp(4, 14, caos)), vel=lerp(1.0, 1.8, caos), mezcla_k=caos, seed=7, r=14)
    P.cerebro(ctx, CEREBRO[0] + 40, CEREBRO[1] - 20, 0.6, brillo=0.3 * vuelve)
    carita(ctx, CEREBRO[0] + 35, CEREBRO[1] - 25, 34, 0.6, ojos="wide" if caos > 0.5 else "open",
           boca="o" if caos > 0.5 else "smile")
    kartel(ctx, "VUELVE", 820, 560, 84, t, T_FUNCIONAR - 0.2, t1=T_ORDENADO - 0.3, box=hx("#46C281"), fg=BLANCO)
    kartel(ctx, "DESORDENADO", 800, 560, 66, t, T_ORDENADO - 0.15, t1=T_MEZCLADAS - 0.3, box=ROJO, fg=BLANCO)
    kartel(ctx, "MEZCLADAS", 800, 560, 76, t, T_MEZCLADAS - 0.15)


def d_pinchazos(ctx, t):
    S.fondo(ctx, t)
    pierna_recta(ctx, t, 1.0)
    nervio(ctx, NERV_P, t)
    senales(ctx, NERV_P, t, n=14, vel=1.8, mezcla_k=1.0, seed=7, r=14)
    P.cerebro(ctx, CEREBRO[0] + 40, CEREBRO[1] - 20, 0.6, brillo=0.2)
    carita(ctx, CEREBRO[0] + 35, CEREBRO[1] - 25, 34, 0.6, ojos="wide", boca="wavy", ceja="worried")
    signo(ctx, "?", CEREBRO[0] + 210, CEREBRO[1] - 60, 120, t, T_ENTIENDE - 0.1)
    if t >= T_PINCHAZOS - 0.2:
        agujitas(ctx, L_ANK[0], L_ANK[1] + 10, 1.25, t, n_frac=prog(t, T_PINCHAZOS - 0.2, 0.5))
    kartel(ctx, "PINCHAZOS", 800, 560, 80, t, T_PINCHAZOS - 0.1, box=ROJO, fg=BLANCO)


def sirena(ctx, x, y, s, t):
    with en(ctx, x, y, s):
        on = math.sin(t * 14) > 0
        if on:
            for k in range(6):
                a = k * TAU / 6 + t
                ctx.move_to(70 * math.cos(a), -40 + 70 * math.sin(a))
                ctx.line_to(130 * math.cos(a), -40 + 130 * math.sin(a))
            trazo(ctx, ROJO, 10, 0.7)
        ctx.arc(0, -40, 60, math.pi, 0)
        ctx.line_to(60, 20)
        ctx.line_to(-60, 20)
        ctx.close_path()
        rellena(ctx, hx("#FF4D4D") if on else hx("#B3262E"), 8)
        rrect(ctx, -80, 20, 160, 36, 10)
        rellena(ctx, hx("#5A6378"), 8)


def d_alarma(ctx, t):
    S.fondo(ctx, t)
    mueve = t >= T_PINCHA + 0.2
    wig = 0.25 * math.sin((t - T_PINCHA) * 14) * prog(t, T_PINCHA + 0.2, 0.3) if mueve else 0.0
    # pie grande
    for w, c in ((300, INK), (280, JEAN)):
        ctx.move_to(PIE_C[0], 200)
        ctx.line_to(PIE_C[0], PIE_C[1] - 40)
        trazo(ctx, c, w)
    pie(ctx, PIE_C[0], PIE_C[1], PIE_S, rot=wig)
    quedan = 1 - prog(t, T_MUEVES18 - 0.1, 0.5)
    if quedan > 0.01:
        agujitas(ctx, PIE_C[0], PIE_C[1], PIE_S, t, n_frac=quedan, rot=wig)
    if t < T_MUEVES18:
        sirena(ctx, 820, 1250, pop(t, T_ALARMA - 0.2), t)
    kartel(ctx, "ALARMA", 540, 260, 96, t, T_ALARMA - 0.1, t1=T_LASTIMAR - 0.3, box=ROJO, fg=BLANCO)
    if t >= T_LASTIMAR - 0.2:
        # cable con grietas
        s = pop(t, T_LASTIMAR - 0.2) * sale(t, T_PINCHA - 0.1)
        if s > 0.01:
            with en(ctx, 540, 260, s):
                ctx.move_to(-300, 0)
                ctx.line_to(300, 0)
                trazo(ctx, INK, 40)
                ctx.move_to(-300, 0)
                ctx.line_to(300, 0)
                trazo(ctx, NERVIO, 28)
                ctx.move_to(-20, -20)
                ctx.line_to(0, 0)
                ctx.line_to(-10, 20)
                ctx.move_to(40, -20)
                ctx.line_to(55, 4)
                ctx.line_to(46, 20)
                trazo(ctx, INK, 6)
            texto(ctx, "¡CUIDADO!", 540, 380, 70, fill=ROJO, alpha=s)
    if t >= T_MUEVES18:
        tilde(ctx, 820, 1250, 1.3 * pop(t, T_MUEVES18 + 0.2))


def d_cierre(ctx, t):
    """Sentado con las piernas cruzadas, igual que el primer cuadro (la voz sigue con b0)."""
    d_apertura(ctx, t - TOTAL)


S.ESCENAS = [
    (0.0, d_apertura),
    (b(1) - 0.12, d_levanta),
    (b(2) - 0.12, d_pie),
    (b(5) - 0.12, d_nervios),
    (b(7) - 0.12, d_rodilla),
    (b(8) - 0.12, d_aplasta),
    (b(10) - 0.12, d_sin_senal),
    (b(12) - 0.12, d_vuelve),
    (b(15) - 0.12, d_pinchazos),
    (b(16) - 0.12, d_alarma),
    (b(19) - 0.12, d_cierre),
]
S.SIN_PUNCH = {d_pie, d_rodilla, d_sin_senal, d_pinchazos}


def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    for k in range(int(b(1) / 0.5)):
        ev(k * 0.5, "tick", 0.12, f=1200, d=0.03)
    ev(T_LEVANTAS, "whoosh", 0.3)
    ev(T_NOESTA - 0.15, "boing", 0.4)
    ev(T_VES, "ding", 0.3)
    ev(T_SIENTES - 0.1, "clunk", 0.4)
    ev(T_AGUJITAS - 0.2, "zap", 0.35, d=0.5)
    ev(T_NUNCA - 0.2, "pop", 0.35)
    ev(T_DURMIO - 0.1, "clunk", 0.4)
    ev(b(5), "whoosh", 0.3)
    ev(T_CABLES - 0.1, "pop", 0.35)
    ev(T_CEREBRO6 - 0.2, "pop", 0.35)
    ev(T_TOCA, "ding", 0.3)
    ev(T_COSTADO - 0.1, "pop", 0.35)
    ev(T_PIEL7 - 0.15, "pop", 0.35)
    ev(T_APLASTAS - 0.05, "crunch", 0.5, d=0.25)
    ev(T_SANGRE - 0.1, "clunk", 0.4)
    ev(T_DEJA, "whoosh_suave", 0.4)
    ev(T_SENALES10 - 0.1, "clunk", 0.35)
    ev(T_NADA - 0.2, "pop", 0.35)
    ev(T_EXISTIERA - 0.1, "boing", 0.3)
    ev(T_MUEVES - 0.1, "whoosh", 0.3)
    ev(T_FUNCIONAR - 0.2, "ding", 0.35)
    for k in range(14):
        ev(T_DISPARA + k * 0.09, "tick", 0.16, f=900 + 140 * (k % 5), d=0.03)
    ev(T_MEZCLADAS - 0.15, "pop", 0.35)
    ev(T_ENTIENDE - 0.1, "boing", 0.3)
    ev(T_PINCHAZOS - 0.2, "zap", 0.45, d=0.4)
    ev(T_ALARMA - 0.2, "alarma", 0.35, d=0.9)
    ev(T_LASTIMAR - 0.2, "crunch", 0.3, d=0.15)
    ev(T_PINCHA + 0.2, "whoosh", 0.25)
    ev(T_MUEVES18 + 0.2, "ding", 0.35)
    return E


S.eventos = eventos

if __name__ == "__main__":
    S.main()
