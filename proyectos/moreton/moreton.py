"""Short "¿Por qué los moretones cambian de color?" — narración natural (armazón en cadena/marco.py).

Golpe en el brazo → mancha roja, violeta, verde, amarilla y desaparece → bajo la piel: se rompen los tubitos y la
sangre queda atrapada → roja con oxígeno, violeta sin oxígeno → células que se comen la sangre, guardan el hierro
para sangre nueva → lo que sobra verde → amarillo → al hígado y al intestino, las bacterias lo vuelven marrón → pasa
todos los días con la sangre vieja → color de la orina y de la caca → la mancha se apaga ("Hasta que un día…" + loop).

    python proyectos/moreton/moreton.py --escenas
    python proyectos/moreton/moreton.py --probar
    python proyectos/moreton/moreton.py              # render -> salidas/por_que_los_moretones_cambian_de_color.mp4
"""
import math
import os
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "cadena"))
import marco  # noqa: E402
from marco import TAU  # noqa: E402
from pantalla import AMARILLO, BLANCO, INK, clamp, ease, hx, lerp, pop, prog, rrect, texto  # noqa: E402
from picante import carita  # noqa: E402
from tierra import (CREMA, ROJO, alfa, cruz_roja, destello, elipse, en, kartel, rellena, sale, sello,  # noqa: E402
                    signo, tilde, trazo)

NARRACION = [
    "Te golpeas, y al rato aparece una mancha roja.",                                # b0
    "Después se pone violeta.",                                                      # b1
    "Después, verde.",                                                               # b2
    "Después, amarilla.",                                                            # b3
    "Y un día desaparece.",                                                          # b4
    "Nadie la pintó.",                                                               # b5
    "Entonces, ¿de dónde salen esos colores?",                                       # b6
    "Cuando te golpeas, se rompen unos tubitos de sangre debajo de la piel.",        # b7
    "La sangre se escapa y queda atrapada ahí.",                                     # b8
    "Al principio es roja, porque todavía tiene oxígeno.",                           # b9
    "Pero lo va perdiendo, y sin oxígeno, debajo de la piel, se ve violeta.",        # b10
    "Entonces llegan unas células que se comen esa sangre.",                         # b11
    "Le sacan el hierro y lo guardan, para fabricar sangre nueva.",                  # b12
    "Lo que sobra se vuelve verde.",                                                 # b13
    "Y tu cuerpo lo convierte en amarillo.",                                         # b14
    "Ese amarillo viaja hasta el hígado, y de ahí al intestino.",                    # b15
    "Ahí, unas bacterias lo vuelven marrón.",                                        # b16
    "Y no pasa solo con los golpes.",                                                # b17
    "Tu cuerpo recicla así la sangre vieja todos los días.",                         # b18
    "De ahí sale el color de tu orina.",                                             # b19
    "Y el marrón de tu caca.",                                                       # b20
    "Mientras tanto, la mancha se apaga, hasta que no queda nada.",                  # b21
    "Hasta que un día...",                                                           # b22 (el loop sigue con b0)
]
S = marco.Short(AQUI, NARRACION, cola=0.2, salida="por_que_los_moretones_cambian_de_color.mp4")
b = S.b
TOTAL = S.TOTAL

PIEL = hx("#F6B98F")
PIEL2 = hx("#E3956A")
PIEL_LUZ = hx("#FFD3B0")
DERMIS = hx("#F3B3A6")
DERMIS2 = hx("#E8968A")
ROJO_M = hx("#E8423F")
VIOLETA = hx("#6A3FA8")
VERDE_M = hx("#7BBF3F")
AMARILLO_M = hx("#F2C94C")
MARRON = hx("#8B5A2B")
MARRON2 = hx("#6B4220")
SANGRE = hx("#E5383B")
SANGRE2 = hx("#A8202B")
O2 = hx("#7FD3FF")
HIERRO = hx("#9AA3B2")
HIERRO2 = hx("#6C7686")
MACRO = hx("#4FC3F7")
MACRO2 = hx("#2A8FC4")
MADERA = hx("#B8662B")
MADERA2 = hx("#8A4519")
HIGADO = hx("#A8433A")
HIGADO2 = hx("#7E2E27")
TRIPA = hx("#FF9DB0")
TRIPA2 = hx("#E06F86")
BACTERIA = hx("#5FD38D")
SILUETA = hx("#22305E")
VIDRIO = hx("#DDF1FF")

COLORES = [ROJO_M, VIOLETA, VERDE_M, AMARILLO_M]

# ------------------------------------------------------------------ tiempos
T_GOLPE = b(0, "golpeas") + 0.2
T_ROJA = b(0, "roja")
T_VIOL = b(1, "violeta")
T_VERDE = b(2, "verde")
T_AMAR = b(3, "amarilla")
T_DESAP = b(4, "desaparece")
T_PINTO = b(5, "pinto")
T_COLORES = b(6, "colores")
T_DONDE = b(6, "donde")
T_ROMPEN = b(7, "rompen")
T_TUBITOS = b(7, "tubitos")
T_PIEL7 = b(7, "piel")
T_ESCAPA = b(8, "escapa")
T_ATRAPADA = b(8, "atrapada")
T_ROJA9 = b(9, "roja")
T_OXIGENO9 = b(9, "oxigeno")
T_PERDIENDO = b(10, "perdiendo")
T_VIOL10 = b(10, "violeta")
T_LLEGAN = b(11, "llegan")
T_COMEN = b(11, "comen")
T_HIERRO = b(12, "hierro")
T_GUARDAN = b(12, "guardan")
T_NUEVA = b(12, "nueva")
T_SOBRA = b(13, "sobra")
T_VERDE13 = b(13, "verde")
T_AMAR14 = b(14, "amarillo")
T_HIGADO = b(15, "higado")
T_INTESTINO = b(15, "intestino")
T_BACTERIAS = b(16, "bacterias")
T_MARRON = b(16, "marron")
T_GOLPES = b(17, "golpes")
T_VIEJA = b(18, "vieja")
T_DIAS = b(18, "dias")
T_ORINA = b(19, "orina")
T_CACA = b(20, "caca")
T_APAGA = b(21, "apaga")
T_NADA = b(21, "nada", fin=True)
T_FIN = b(22)


def mezcla(c0, c1, p):
    return tuple(lerp(a, c, p) for a, c in zip(c0, c1))


# ------------------------------------------------------------------ brazo y moretón
A0, A1 = (-180, 1580), (1260, 240)          # el brazo cruza en diagonal
_dx, _dy = A1[0] - A0[0], A1[1] - A0[1]
_n = math.hypot(_dx, _dy)
DIR = (_dx / _n, _dy / _n)
NOR = (-DIR[1], DIR[0])                     # normal hacia abajo a la derecha
MC = (540, 925)                             # centro del moretón (sobre el eje del brazo)
ANCHO = 175                                 # medio ancho del brazo
CONTACTO = (MC[0] + ANCHO * NOR[0], MC[1] + ANCHO * NOR[1])


def brazo(ctx, dx=0.0, dy=0.0):
    with en(ctx, dx, dy, 1.0):
        ctx.move_to(*A0)
        ctx.line_to(*A1)
        ctx.set_line_cap(1)
        trazo(ctx, INK, 2 * ANCHO + 16)
        ctx.move_to(*A0)
        ctx.line_to(*A1)
        trazo(ctx, PIEL, 2 * ANCHO)
        # sombra abajo y brillo arriba
        off = ANCHO * 0.62
        ctx.move_to(A0[0] + off * NOR[0], A0[1] + off * NOR[1])
        ctx.line_to(A1[0] + off * NOR[0], A1[1] + off * NOR[1])
        trazo(ctx, PIEL2, ANCHO * 0.55, 0.55)
        off = -ANCHO * 0.55
        ctx.move_to(A0[0] + off * NOR[0], A0[1] + off * NOR[1])
        ctx.line_to(A1[0] + off * NOR[0], A1[1] + off * NOR[1])
        trazo(ctx, PIEL_LUZ, ANCHO * 0.25, 0.6)


MANCHA = [(0, 0, 1.0, 0.75), (-40, -18, 0.62, 0.5), (46, 14, 0.55, 0.42), (-12, 36, 0.5, 0.36), (30, -38, 0.42, 0.3)]


def moreton(ctx, col, a, s=1.0, dx=0.0, dy=0.0):
    """Mancha irregular sobre el brazo, alargada en la dirección del brazo."""
    if a <= 0.01:
        return
    ang = math.atan2(DIR[1], DIR[0])
    with en(ctx, MC[0] + dx, MC[1] + dy, s, ang), alfa(ctx, a):
        for k, (x, y, rx, ry) in enumerate(MANCHA):
            for capa, (m, al) in enumerate(((1.25, 0.35), (1.0, 0.75), (0.7, 1.0))):
                elipse(ctx, x, y, 150 * rx * m, 120 * ry * m)
                c = mezcla(col, PIEL, 0.45) if capa == 0 else (col if capa == 2 else mezcla(col, PIEL, 0.2))
                ctx.set_source_rgba(*c, al)
                ctx.fill()


def color_moreton(t):
    """Color y opacidad del moretón en la apertura."""
    if t < T_ROJA - 0.3:
        return ROJO_M, 0.0
    a = prog(t, T_ROJA - 0.3, 0.6) * (1 - prog(t, T_DESAP, 0.6))
    col = ROJO_M
    col = mezcla(col, VIOLETA, prog(t, T_VIOL - 0.2, 0.5))
    col = mezcla(col, VERDE_M, prog(t, T_VERDE - 0.2, 0.5))
    col = mezcla(col, AMARILLO_M, prog(t, T_AMAR - 0.2, 0.5))
    return col, a


def mesa(ctx, d):
    """Esquina de una mesa de madera; la punta queda en CONTACTO + d * NOR."""
    x, y = CONTACTO[0] + d * NOR[0], CONTACTO[1] + d * NOR[1]
    ang = math.atan2(NOR[1], NOR[0])
    with en(ctx, x, y, 1.0, ang - math.pi / 4):
        rrect(ctx, 0, 0, 900, 900, 26)
        rellena(ctx, MADERA, 12)
        for k in range(1, 6):
            ctx.move_to(40, k * 150)
            ctx.curve_to(300, k * 150 - 30, 600, k * 150 + 30, 880, k * 150)
            trazo(ctx, MADERA2, 6, 0.6)


def dist_mesa(u):
    t0 = T_GOLPE - 0.6
    if u < t0:
        return 900.0
    if u < T_GOLPE:
        return lerp(900, 0, ease(clamp((u - t0) / 0.6), "in"))
    return lerp(0, 900, ease(clamp((u - T_GOLPE - 0.15) / 0.5), "inout"))


def pincel(ctx, x, y, s, rot=-0.5):
    with en(ctx, x, y, s, rot):
        rrect(ctx, -14, -10, 28, 200, 12)
        rellena(ctx, MADERA, 7)
        rrect(ctx, -20, -60, 40, 56, 8)
        rellena(ctx, HIERRO, 7)
        ctx.move_to(-20, -60)
        ctx.curve_to(-26, -120, -6, -150, 0, -170)
        ctx.curve_to(6, -150, 26, -120, 20, -60)
        ctx.close_path()
        rellena(ctx, VIOLETA, 7)


def chips(ctx, t):
    """Los cuatro colores que van apareciendo arriba."""
    tiempos = [T_ROJA, T_VIOL, T_VERDE, T_AMAR]
    for k, (col, t0) in enumerate(zip(COLORES, tiempos)):
        if t < t0 - 0.2:
            continue
        s = pop(t, t0 - 0.2)
        x = 255 + k * 190
        with en(ctx, x, 270, s):
            ctx.arc(0, 0, 62, 0, TAU)
            rellena(ctx, col, 10)


# ------------------------------------------------------------------ corte de la piel
PX0, PX1, PY0, PY1 = 60, 1020, 400, 1390
SUP = 520           # borde de arriba de la piel
TUBO_Y = 700        # el tubito que se rompe
TUBO2_Y = 1260
POOL = (540, 960, 300, 175)
rnd = random.Random(7)
DISCOS = []
while len(DISCOS) < 34:
    x, y = rnd.uniform(-1, 1), rnd.uniform(-1, 1)
    if x * x + y * y < 0.85:
        DISCOS.append((POOL[0] + x * POOL[2], POOL[1] + y * POOL[3], rnd.random()))


def disco(ctx, x, y, r, col, a=1.0, cara=None):
    if a <= 0.01 or r < 2:
        return
    with alfa(ctx, a):
        elipse(ctx, x, y, r, r * 0.9)
        rellena(ctx, col, 5)
        elipse(ctx, x, y, r * 0.48, r * 0.42)
        ctx.set_source_rgba(*mezcla(col, INK, 0.25), 0.7)
        ctx.fill()
        if cara:
            carita(ctx, x, y - r * 0.05, r * 0.6, r / 75, ojos=cara[0], boca=cara[1])


def panel(ctx, t, roto=0.0, flujo=True):
    """Corte de la piel: aire arriba, piel, y adentro dos tubitos de sangre."""
    ctx.save()
    rrect(ctx, PX0, PY0, PX1 - PX0, PY1 - PY0, 40)
    ctx.clip()
    ctx.rectangle(PX0, PY0, PX1 - PX0, SUP - PY0)
    ctx.set_source_rgb(*hx("#1B2A55"))
    ctx.fill()
    ctx.rectangle(PX0, SUP, PX1 - PX0, PY1 - SUP)
    ctx.set_source_rgb(*DERMIS)
    ctx.fill()
    ctx.rectangle(PX0, SUP, PX1 - PX0, 70)
    ctx.set_source_rgb(*PIEL)
    ctx.fill()
    for k in range(9):                      # textura de la piel
        x = PX0 + 40 + k * 110
        ctx.move_to(x, SUP + 70)
        ctx.curve_to(x + 30, SUP + 160, x - 30, SUP + 260, x + 10, SUP + 360)
        trazo(ctx, DERMIS2, 5, 0.5)
    ctx.move_to(PX0, SUP)
    ctx.line_to(PX1, SUP)
    trazo(ctx, INK, 8)
    for ty, rot in ((TUBO_Y, roto), (TUBO2_Y, 0.0)):
        tubo(ctx, t, ty, rot, flujo)
    ctx.restore()
    rrect(ctx, PX0, PY0, PX1 - PX0, PY1 - PY0, 40)
    trazo(ctx, INK, 12)
    texto(ctx, "PIEL", PX0 + 120, SUP + 36, 40, fill=INK, stroke=None)


def tubo(ctx, t, ty, roto, flujo):
    h = 34
    gap = 80 * roto
    for lado in (-1, 1):
        x0 = PX0 - 20 if lado < 0 else 540 + gap / 2
        x1 = 540 - gap / 2 if lado < 0 else PX1 + 20
        rrect(ctx, x0, ty - h, x1 - x0, 2 * h, h if roto > 0.01 else 0)
        rellena(ctx, hx("#F7C9C0"), 8)
    if not flujo:
        return
    w = S.per(0.5)
    for k in range(12):
        f = (k / 12 + t * w / TAU) % 1
        x = PX0 + f * (PX1 - PX0)
        if roto > 0.01 and abs(x - 540) < gap / 2 + 20:
            continue
        disco(ctx, x, ty + 6 * math.sin(k * 2.1), 22, SANGRE)


def pila(ctx, t, n_frac, col_fn, a=1.0, comido=None, o2=0.0):
    """La sangre atrapada: discos en el charco. col_fn(k) da el color de cada uno."""
    n = int(len(DISCOS) * n_frac + 0.999)
    for k, (x, y, fase) in enumerate(DISCOS[:n]):
        if comido and comido(k):
            continue
        yy = y + 4 * math.sin(t * 2 + fase * 6)
        disco(ctx, x, yy, 30, col_fn(k), a)
        if o2 > 0.01 and k % 2 == 0:
            ox, oy = x + 26, yy - 26 - (1 - o2) * 220 * (0.5 + fase)
            with alfa(ctx, o2):
                ctx.arc(ox, oy, 12, 0, TAU)
                rellena(ctx, O2, 4)


def macro(ctx, x, y, r, t, mira=1, a=1.0, fase=0.0, come=True, cara=("open", "smile")):
    """Célula que come sangre: celeste, con boca de comecocos."""
    if a <= 0.01:
        return
    abre = (0.12 + 0.5 * abs(math.sin(t * 9 + fase))) if come else 0.35
    with en(ctx, x, y, a):
        ctx.scale(mira, 1)
        ctx.move_to(0, 0)
        ctx.arc(0, 0, r, abre, TAU - abre)
        ctx.close_path()
        rellena(ctx, MACRO, 8)
        ctx.arc(-r * 0.45, r * 0.4, r * 0.16, 0, TAU)
        ctx.set_source_rgb(*MACRO2)
        ctx.fill()
        carita(ctx, -r * 0.05, -r * 0.45, r * 0.42, r / 110, ojos=cara[0], boca=cara[1])


def bolsa_hierro(ctx, x, y, s, n_bolas):
    with en(ctx, x, y, s):
        ctx.move_to(-90, -40)
        ctx.curve_to(-120, 60, -100, 120, 0, 120)
        ctx.curve_to(100, 120, 120, 60, 90, -40)
        ctx.close_path()
        rellena(ctx, hx("#C9A26B"), 8)
        ctx.move_to(-70, -40)
        ctx.line_to(70, -40)
        trazo(ctx, MADERA2, 10)
        for k in range(min(n_bolas, 7)):
            bx = -50 + (k % 4) * 34
            by = 30 + (k // 4) * 34
            ctx.arc(bx, by, 16, 0, TAU)
            rellena(ctx, HIERRO, 4)
        texto(ctx, "HIERRO", 0, 168, 46, fill=BLANCO, sw=8)


# ------------------------------------------------------------------ escenas
def d_apertura(ctx, u):
    """u = t (o t - TOTAL en el cierre: el brazo sano con la mesa que se acerca)."""
    S.fondo(ctx, u)
    q = u - T_GOLPE
    sac = 18 * math.exp(-q * 7) * math.sin(q * 55) if q > 0 else 0.0
    sx, sy = -sac * NOR[0], -sac * NOR[1]
    mesa(ctx, dist_mesa(u))
    brazo(ctx, sx, sy)
    col, a = color_moreton(u)
    moreton(ctx, col, a, s=lerp(0.6, 1.0, prog(u, T_ROJA - 0.3, 0.8)), dx=sx, dy=sy)
    if 0 <= q < 0.9:
        destello(ctx, CONTACTO[0], CONTACTO[1], 170, u, T_GOLPE, 0.45)
        s = pop(u, T_GOLPE, 0.2) * sale(u, T_GOLPE + 0.7)
        with en(ctx, 300, 600, s, -0.15):
            texto(ctx, "¡PUM!", 0, 0, 130, fill=AMARILLO, sw=14)
    chips(ctx, u)
    if u >= T_PINTO - 0.2:
        pincel(ctx, 250, 620, 1.0 * pop(u, T_PINTO - 0.2))
        cruz_roja(ctx, 250, 600, 0.6 * pop(u, T_PINTO + 0.3, 0.25), a=sale(u, T_DONDE - 0.2))
    signo(ctx, "?", 840, 560, 240, u, T_DONDE - 0.1)


def d_rompe(ctx, t):
    S.fondo(ctx, t)
    roto = ease(clamp((t - T_ROMPEN) / 0.25), "out")
    panel(ctx, t, roto)
    if t >= T_ROMPEN:
        destello(ctx, 540, TUBO_Y, 140, t, T_ROMPEN, 0.45)
        # primeras gotas que salen
        n = clamp((t - T_ROMPEN) / 1.5)
        pila(ctx, t, 0.25 * n, lambda k: SANGRE)
    kartel(ctx, "BAJO LA PIEL", 540, 250, 80, t, b(7) - 0.05)


def d_atrapada(ctx, t):
    S.fondo(ctx, t)
    panel(ctx, t, 1.0)
    n = lerp(0.25, 1.0, prog(t, T_ESCAPA - 0.2, max(0.8, T_ATRAPADA - T_ESCAPA + 0.3), "out"))
    # chorro que sale del tubo roto
    if t < T_ATRAPADA + 0.4:
        for k in range(6):
            f = ((t * 1.6) + k / 6) % 1
            disco(ctx, 540 + 30 * math.sin(k * 2.0), lerp(TUBO_Y + 20, POOL[1] - 60, f), 22, SANGRE, 1 - f * 0.3)
    pila(ctx, t, n, lambda k: SANGRE)
    sello(ctx, "ATRAPADA", 540, 250, 76, t, T_ATRAPADA)


def d_oxigeno(ctx, t):
    S.fondo(ctx, t)
    panel(ctx, t, 1.0)
    pierde = prog(t, T_PERDIENDO - 0.1, max(0.8, T_VIOL10 - T_PERDIENDO), "inout")
    viol = prog(t, T_VIOL10 - 0.5, 0.7)
    o2 = 1.0 if t < T_PERDIENDO - 0.1 else 1 - pierde
    aparece_o2 = prog(t, T_OXIGENO9 - 0.2, 0.4)
    pila(ctx, t, 1.0, lambda k: mezcla(SANGRE, mezcla(SANGRE2, VIOLETA, 0.7), max(pierde * 0.6, viol)),
         o2=o2 * aparece_o2)
    if t < T_PERDIENDO:
        kartel(ctx, "OXÍGENO", 540, 250, 80, t, T_OXIGENO9 - 0.15, box=O2)
    else:
        kartel(ctx, "SIN OXÍGENO", 540, 250, 80, t, T_PERDIENDO - 0.05, box=VIOLETA, fg=BLANCO)


MACROS = [(-1, -1, 0.0, 0.0), (1, -1, 0.15, 1.1), (-1, 1, 0.25, 2.3), (1, 1, 0.35, 0.6)]


def _llegada(t, t0, x0, y0, x1, y1, d=0.6):
    q = ease(clamp((t - t0) / d), "out")
    return lerp(x0, x1, q), lerp(y0, y1, q)


def pos_macro(t, k):
    sx, sy, dl, fase = MACROS[k]
    t0 = T_LLEGAN - 0.2 + dl
    x, y = _llegada(t, t0, 540 + sx * 700, POOL[1] + sy * 500, 540 + sx * 190, POOL[1] + sy * 120)
    return x, y + 8 * math.sin(t * 5 + fase), t0


def comidos(t):
    """Fracción de discos comidos."""
    return prog(t, T_COMEN - 0.1, max(1.0, b(12) - T_COMEN + 0.4), "inout")


def d_comen(ctx, t):
    S.fondo(ctx, t)
    panel(ctx, t, 1.0, flujo=False)
    c = comidos(t)
    pila(ctx, t, 1.0, lambda k: VIOLETA, comido=lambda k: DISCOS[k][2] < c * 0.7)
    for k, (sx, sy, dl, fase) in enumerate(MACROS):
        x, y, t0 = pos_macro(t, k)
        if t >= t0:
            macro(ctx, x, y, 80, t, mira=-sx, a=pop(t, t0), fase=fase, come=t >= T_COMEN - 0.2)
    sello(ctx, "SE COMEN LA SANGRE", 540, 250, 60, t, T_COMEN)


def d_hierro(ctx, t):
    S.fondo(ctx, t)
    panel(ctx, t, 1.0, flujo=False)
    pila(ctx, t, 1.0, lambda k: VIOLETA, comido=lambda k: DISCOS[k][2] < 0.7)
    n_bolas = int(7 * prog(t, T_HIERRO, max(0.8, T_GUARDAN - T_HIERRO + 0.4)))
    for k, (sx, sy, dl, fase) in enumerate(MACROS):
        x, y, _ = pos_macro(t, k)
        macro(ctx, x, y, 80, t, mira=-sx, fase=fase, come=False, cara=("happy", "grin"))
        if T_HIERRO - 0.1 < t < T_GUARDAN + 0.6:
            f = ((t - T_HIERRO) * 1.4 + k * 0.25) % 1
            bx = lerp(x, 820, f)
            by = lerp(y, 1170, f) - 120 * math.sin(f * math.pi)
            ctx.arc(bx, by, 18, 0, TAU)
            rellena(ctx, HIERRO, 5)
    if t >= T_HIERRO - 0.2:
        bolsa_hierro(ctx, 830, 1180, 0.9 * pop(t, T_HIERRO - 0.2), n_bolas)
    # sangre nueva que sale de la bolsa
    if t >= T_NUEVA - 0.2:
        for k in range(4):
            s = pop(t, T_NUEVA - 0.2 + k * 0.1)
            disco(ctx, 170 + k * 120, 250, 52 * s, SANGRE, cara=("happy", "grin"))
        texto(ctx, "NUEVA", 820, 250, 70, fill=BLANCO, alpha=prog(t, T_NUEVA, 0.3))


def resto_col(t):
    col = mezcla(VIOLETA, VERDE_M, prog(t, T_VERDE13 - 0.3, 0.6))
    return mezcla(col, AMARILLO_M, prog(t, T_AMAR14 - 0.3, 0.6))


def d_verde(ctx, t):
    S.fondo(ctx, t)
    panel(ctx, t, 1.0, flujo=False)
    col = resto_col(t)
    # lo que sobra: manchas blandas en el lugar del charco
    for k, (x, y, fase) in enumerate(DISCOS[::2]):
        r = 34 + 8 * math.sin(t * 3 + fase * 5)
        elipse(ctx, x, y, r * 1.2, r)
        rellena(ctx, col, 5)
    for k, (sx, sy, dl, fase) in enumerate(MACROS):
        x, y, _ = pos_macro(t, k)
        x += sx * 160 * prog(t, b(13), 0.6)
        macro(ctx, x, y, 80, t, mira=-sx, fase=fase, come=False, cara=("happy", "grin"))
    kartel(ctx, "VERDE", 540, 250, 90, t, T_VERDE13 - 0.15, t1=T_AMAR14 - 0.3, box=VERDE_M)
    kartel(ctx, "AMARILLO", 540, 250, 90, t, T_AMAR14 - 0.15, box=AMARILLO_M)


# ------------------------------------------------------------------ cuerpo: hígado e intestino
CX, CY = 540, 860


def cuerpo(ctx):
    """Silueta de frente (el que mira ve el lado derecho del cuerpo a su izquierda)."""
    ctx.arc(CX, CY - 520, 120, 0, TAU)
    rellena(ctx, SILUETA, 10)
    rrect(ctx, CX - 250, CY - 380, 500, 820, 150)
    rellena(ctx, SILUETA, 10)
    for sx in (-1, 1):
        rrect(ctx, CX + sx * 320 - 55, CY - 340, 110, 620, 55)
        rellena(ctx, SILUETA, 10)


def higado(ctx, x, y, s, brillo=0.0):
    with en(ctx, x, y, s):
        ctx.move_to(-150, -40)
        ctx.curve_to(-120, -110, 60, -120, 150, -70)
        ctx.curve_to(170, -40, 120, 10, 60, 30)
        ctx.curve_to(0, 60, -110, 80, -150, 40)
        ctx.close_path()
        rellena(ctx, mezcla(HIGADO, AMARILLO_M, brillo * 0.4), 8)
        carita(ctx, -30, -30, 40, 0.65, ojos="open", boca="smile")


def tripas(ctx, x, y, s, t):
    with en(ctx, x, y, s):
        rrect(ctx, -170, -150, 340, 300, 110)
        rellena(ctx, TRIPA, 9)
        for k in range(4):
            yy = -100 + k * 66
            ctx.move_to(-120, yy)
            ctx.curve_to(-40, yy - 30, 40, yy + 30, 120, yy)
            trazo(ctx, TRIPA2, 9)


CAMINO = [(860, 650), (760, 560), (560, 560), (420, 640)]        # del brazo al hígado (a la izquierda)
CAMINO2 = [(420, 640), (440, 760), (540, 860), (560, 980)]       # del hígado al intestino


def _bezier(pts, f):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = pts
    g = 1 - f
    return (g ** 3 * x0 + 3 * g * g * f * x1 + 3 * g * f * f * x2 + f ** 3 * x3,
            g ** 3 * y0 + 3 * g * g * f * y1 + 3 * g * f * f * y2 + f ** 3 * y3)


def bacteria(ctx, x, y, s, t, fase=0.0):
    with en(ctx, x, y, s, 0.4 * math.sin(t * 3 + fase)):
        rrect(ctx, -46, -24, 92, 48, 24)
        rellena(ctx, BACTERIA, 6)
        for k in (-1, 1):
            ctx.move_to(k * 46, 0)
            ctx.curve_to(k * 70, -16, k * 80, 16, k * 100, 0)
            trazo(ctx, INK, 4)
        carita(ctx, 0, -4, 30, 0.42, ojos="open", boca="grin")


def d_viaje(ctx, t):
    S.fondo(ctx, t)
    cuerpo(ctx)
    hg = pop(t, T_HIGADO - 0.25)
    tp = pop(t, T_INTESTINO - 0.25)
    if t >= T_INTESTINO - 0.25:
        tripas(ctx, 540, 1080, tp, t)
    if t >= T_HIGADO - 0.25:
        higado(ctx, 440, 640, hg, brillo=prog(t, T_HIGADO, 0.4))
    # moretón amarillo en el brazo derecho de la pantalla
    elipse(ctx, 860, 640, 34, 44)
    ctx.set_source_rgba(*AMARILLO_M, 0.9 * (1 - prog(t, b(15) + 0.3, 1.0)))
    ctx.fill()
    marr = prog(t, T_MARRON - 0.2, 0.6)
    for k in range(7):
        t0 = b(15) + k * 0.18
        if t < t0:
            continue
        f1 = clamp((t - t0) / max(0.6, T_HIGADO - b(15)))
        if f1 < 1:
            x, y = _bezier(CAMINO, ease(f1, "inout"))
            col = AMARILLO_M
        else:
            f2 = clamp((t - t0 - max(0.6, T_HIGADO - b(15))) / max(0.6, T_INTESTINO - T_HIGADO + 0.3))
            x, y = _bezier(CAMINO2, ease(f2, "inout"))
            if f2 >= 1:
                x += 90 * math.sin(k * 1.9)
                y += 40 * math.cos(k * 2.7) + 80
            col = mezcla(AMARILLO_M, MARRON, marr) if f2 >= 1 else AMARILLO_M
        ctx.arc(x, y, 20, 0, TAU)
        rellena(ctx, col, 5)
    if t >= T_BACTERIAS - 0.2:
        for k, (bx, by) in enumerate(((440, 1030), (640, 1010), (470, 1150), (620, 1150))):
            bacteria(ctx, bx, by, 0.9 * pop(t, T_BACTERIAS - 0.2 + k * 0.08), t, fase=k)
    kartel(ctx, "HÍGADO", 540, 230, 80, t, T_HIGADO - 0.1, t1=T_INTESTINO - 0.25, box=HIGADO, fg=BLANCO)
    kartel(ctx, "INTESTINO", 540, 230, 80, t, T_INTESTINO - 0.1, t1=T_MARRON - 0.3, box=TRIPA)
    kartel(ctx, "MARRÓN", 540, 230, 90, t, T_MARRON - 0.1, box=MARRON, fg=BLANCO)


VASO_Y = 900


def d_diario(ctx, t):
    S.fondo(ctx, t)
    # un vaso de sangre por donde pasan glóbulos; los viejos (pálidos y cansados) se los comen
    rrect(ctx, -40, VASO_Y - 120, 1160, 240, 120)
    rellena(ctx, hx("#F7C9C0"), 12)
    w = S.per(0.35)
    xm = 760
    for k in range(10):
        f = (k / 10 + t * w / TAU) % 1
        x = -60 + f * 1200
        viejo = k % 3 == 0
        if viejo and x > xm - 40:
            continue
        col = mezcla(SANGRE, hx("#C9A3A3"), 0.6) if viejo else SANGRE
        disco(ctx, x, VASO_Y + 20 * math.sin(k * 1.7), 52, col,
              cara=("closed", "flat") if viejo else ("open", "smile"))
    macro(ctx, xm + 30, VASO_Y - 10, 95, t, mira=-1, fase=0.3, come=True)
    kartel(ctx, "NO SOLO LOS GOLPES", 540, 260, 66, t, T_GOLPES - 0.3, t1=T_VIEJA - 0.3)
    if t >= T_VIEJA - 0.2:
        texto(ctx, "VIEJA", 300, 680, 64, fill=hx("#E7C9C9"), alpha=prog(t, T_VIEJA - 0.2, 0.3) * sale(t, T_DIAS))
    if t >= T_DIAS - 0.2:
        s = pop(t, T_DIAS - 0.2)
        with en(ctx, 330, 260, s):
            rrect(ctx, -80, -80, 160, 170, 18)
            rellena(ctx, BLANCO, 8)
            rrect(ctx, -80, -80, 160, 50, 18)
            rellena(ctx, ROJO, 8)
            n = 1 + int((t - T_DIAS) * 6) % 31
            texto(ctx, str(n), 0, 28, 70, fill=INK, stroke=None)
        texto(ctx, "TODOS LOS DÍAS", 680, 260, 62, fill=BLANCO, alpha=min(1, s))


def gota(ctx, x, y, s, col, t, cara=("open", "smile")):
    with en(ctx, x, y, s):
        ctx.move_to(0, -110)
        ctx.curve_to(80, -10, 80, 90, 0, 90)
        ctx.curve_to(-80, 90, -80, -10, 0, -110)
        ctx.close_path()
        rellena(ctx, col, 10)
        elipse(ctx, -28, -10, 14, 24)
        ctx.set_source_rgba(1, 1, 1, 0.5)
        ctx.fill()
        carita(ctx, 0, 22, 46, 0.75, ojos=cara[0], boca=cara[1])


def caca(ctx, x, y, s, t):
    with en(ctx, x, y, s, 0.05 * math.sin(t * 4)):
        for (yy, rx, ry) in ((60, 120, 50), (0, 95, 42), (-55, 66, 34)):
            elipse(ctx, 0, yy, rx, ry)
            rellena(ctx, MARRON, 10)
        ctx.move_to(-10, -86)
        ctx.curve_to(10, -120, 30, -110, 20, -135)
        trazo(ctx, INK, 10)
        ctx.move_to(-10, -86)
        ctx.curve_to(10, -120, 30, -110, 20, -135)
        trazo(ctx, MARRON, 5)
        carita(ctx, 0, 20, 50, 0.75, ojos="happy", boca="grin")


def d_bano(ctx, t):
    S.fondo(ctx, t)
    # de dónde sale: la sangre vieja, arriba
    disco(ctx, 540, 360, 70, mezcla(SANGRE, hx("#C9A3A3"), 0.5), cara=("closed", "flat"))
    s1 = pop(t, T_ORINA - 0.2)
    if t >= T_ORINA - 0.2:
        ctx.move_to(500, 450)
        ctx.curve_to(420, 560, 330, 640, 300, 720)
        trazo(ctx, BLANCO, 10, s1)
        gota(ctx, 300, 900, 1.15 * s1, AMARILLO_M, t)
        texto(ctx, "ORINA", 300, 1110, 72, fill=AMARILLO_M, alpha=s1)
    s2 = pop(t, T_CACA - 0.2)
    if t >= T_CACA - 0.2:
        ctx.move_to(580, 450)
        ctx.curve_to(660, 560, 750, 640, 780, 720)
        trazo(ctx, BLANCO, 10, s2)
        caca(ctx, 780, 900, 1.1 * s2, t)
        texto(ctx, "CACA", 780, 1110, 72, fill=hx("#D9A066"), alpha=s2)


def d_cierre(ctx, t):
    """La mancha se apaga sobre el brazo; desde 'Hasta que un día' es la apertura (la voz sigue con b0)."""
    if t >= T_FIN:
        d_apertura(ctx, t - TOTAL)
        return
    S.fondo(ctx, t)
    mesa(ctx, 900)
    brazo(ctx)
    a = 1 - prog(t, T_APAGA - 0.2, max(0.8, T_NADA - T_APAGA + 0.2), "inout")
    moreton(ctx, AMARILLO_M, 0.9 * a, s=lerp(0.85, 1.0, a))
    if t >= T_NADA - 0.1:
        tilde(ctx, 840, 560, 1.3 * pop(t, T_NADA - 0.1) * sale(t, T_FIN - 0.25))


S.ESCENAS = [
    (0.0, d_apertura),
    (b(7) - 0.12, d_rompe),
    (b(8) - 0.12, d_atrapada),
    (b(9) - 0.12, d_oxigeno),
    (b(11) - 0.12, d_comen),
    (b(12) - 0.12, d_hierro),
    (b(13) - 0.12, d_verde),
    (b(15) - 0.12, d_viaje),
    (b(17) - 0.12, d_diario),
    (b(19) - 0.12, d_bano),
    (b(21) - 0.12, d_cierre),
]
S.SIN_PUNCH = {d_atrapada, d_oxigeno, d_comen, d_hierro, d_verde}


def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    ev(T_GOLPE - 0.3, "whoosh", 0.35)
    ev(T_GOLPE, "golpe", 0.7)
    ev(T_GOLPE + 0.02, "clunk", 0.5)
    for t0 in (T_ROJA, T_VIOL, T_VERDE, T_AMAR):
        ev(t0 - 0.2, "pop", 0.4)
    ev(T_DESAP, "whoosh", 0.25)
    ev(T_PINTO - 0.2, "pop", 0.35)
    ev(T_PINTO + 0.3, "clunk", 0.4)
    ev(T_DONDE - 0.1, "boing", 0.3)
    ev(b(7) - 0.05, "whoosh", 0.3)
    ev(T_ROMPEN, "crunch", 0.5, d=0.2)
    ev(T_ESCAPA - 0.1, "vertido", 0.3)
    ev(T_ATRAPADA, "clunk", 0.45)
    ev(T_OXIGENO9 - 0.2, "pop", 0.35)
    for k in range(5):
        ev(T_PERDIENDO + k * 0.15, "plop", 0.15)
    ev(T_VIOL10 - 0.1, "pop", 0.35)
    ev(T_LLEGAN - 0.2, "whoosh", 0.3)
    k = 0
    while T_COMEN + k * 0.3 < b(12):
        ev(T_COMEN + k * 0.3, "crunch", 0.18, d=0.08)
        k += 1
    ev(T_COMEN, "clunk", 0.45)
    for k in range(7):
        ev(T_HIERRO + k * 0.2, "tick", 0.2, f=1100 + 80 * k, d=0.04)
    ev(T_NUEVA - 0.2, "pop", 0.4)
    ev(T_VERDE13 - 0.15, "pop", 0.4)
    ev(T_AMAR14 - 0.15, "pop", 0.4)
    ev(b(15), "whoosh", 0.3)
    ev(T_HIGADO - 0.25, "pop", 0.4)
    ev(T_INTESTINO - 0.25, "pop", 0.4)
    ev(T_BACTERIAS - 0.2, "boing", 0.3)
    ev(T_MARRON - 0.1, "clunk", 0.4)
    ev(T_GOLPES - 0.3, "pop", 0.35)
    ev(T_DIAS - 0.2, "pop", 0.35)
    for k in range(6):
        ev(T_DIAS + k / 6, "tick", 0.15, f=1400, d=0.03)
    ev(T_ORINA - 0.2, "plop", 0.45)
    ev(T_CACA - 0.2, "boing", 0.4)
    ev(T_APAGA, "whoosh", 0.25)
    ev(T_NADA - 0.1, "ding", 0.35)
    return E


S.eventos = eventos

if __name__ == "__main__":
    S.main()
