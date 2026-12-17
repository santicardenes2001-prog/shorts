"""Short "¿Cómo se arregla un hueso roto?" — narración natural (armazón en cadena/marco.py).

Hueso que se rompe → el médico no lo pega ni lo cose, pone un yeso → ¿quién lo arregla? → el hueso está vivo
(sangre adentro) → la sangre llena el hueco y se cuaja (molde) → células lo cambian por cartílago → puente que se
dobla → yeso → calcio, hueso con bulto → células que se comen el hueso → el bulto casi desaparece, sin cicatriz →
pasa en todo el esqueleto, casi nuevo cada 10 años → el hueso entero del primer cuadro ("Por eso…" + loop).

    python proyectos/hueso/hueso.py --escenas
    python proyectos/hueso/hueso.py --probar
    python proyectos/hueso/hueso.py                  # render -> salidas/como_se_arregla_un_hueso.mp4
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
                    signo, tilde, trazo, zetas)

NARRACION = [
    "Cuando te rompes un hueso, el médico no lo pega ni lo cose.",                       # b0
    "Te pone un yeso y listo.",                                                          # b1
    "Entonces, ¿quién lo arregla?",                                                      # b2
    "Lo arreglas tú, sin darte cuenta.",                                                 # b3
    "El hueso está vivo, y por dentro corre sangre.",                                    # b4
    "Cuando se parte, esa sangre se escapa y llena el hueco.",                           # b5
    "En unas horas se cuaja como una gelatina, y esa gelatina es el molde.",             # b6
    "Sobre ese molde llegan células que lo cambian por cartílago, como el de tu nariz.",  # b7
    "En dos semanas, las puntas ya están unidas.",                                       # b8
    "Pero ese puente se dobla con cualquier movimiento.",                                # b9
    "Para eso es el yeso: para que no se tuerza.",                                       # b10
    "Mientras tanto, otras células lo llenan de calcio hasta volverlo hueso.",           # b11
    "Queda un bulto grueso, como un nudo.",                                              # b12
    "Y ahí pasa lo más raro.",                                                           # b13
    "Aparecen células que se comen tu hueso.",                                           # b14
    "Durante años, muerden lo que sobra, hasta que el bulto casi desaparece.",           # b15
    "Sin cicatriz.",                                                                     # b16
    "Y lo hacen siempre, en todo tu cuerpo, aunque no te rompas nada.",                  # b17
    "Cada 10 años, tienes casi un esqueleto nuevo.",                                     # b18
    "Tu cuerpo sabe rehacer sus huesos solo.",                                           # b19
    "Por eso...",                                                                        # b20 (el loop sigue con b0)
]
S = marco.Short(AQUI, NARRACION, cola=0.2, salida="como_se_arregla_un_hueso.mp4")
b = S.b
TOTAL = S.TOTAL

HUESO = CREMA
HUESO_SOMBRA = hx("#E2D3B4")
HUESO_VIEJO = hx("#D9C48A")
MEDULA = hx("#B8323F")
MEDULA2 = hx("#E0606B")
SANGRE = hx("#E5383B")
SANGRE2 = hx("#B3202B")
GELATINA = hx("#9E1B2E")
CARTILAGO = hx("#9FD8EE")
CARTILAGO2 = hx("#6FB9D9")
YESO = hx("#F7F9FC")
YESO2 = hx("#D5DCE8")
CEL_CART = hx("#5B8CFF")
CEL_CALCIO = hx("#FFB23D")
CEL_COME = hx("#B05CFF")
CEL_COME2 = hx("#7A2FC9")
PIEL = hx("#F6B98F")
PIEL2 = hx("#E3956A")
TUBO = hx("#3DBE8C")
METAL = hx("#C9D1DE")
RAYOS = hx("#0B1633")

# ------------------------------------------------------------------ geometría del hueso (en unidades del hueso)
L = 840           # largo total
SH = 58           # medio alto de la caña
KR = 72           # radio de cada nudo de las puntas
KX = L / 2 - 72   # x de los nudos
KY = 50           # separación vertical de los nudos
CARA_X = -KX + 6  # la cara va en la punta izquierda
BX, BY = 540, 860
HS = 1.12        # escala del hueso
GIRO = 90        # vertical, la cara arriba


def _forma(ctx):
    rrect(ctx, -KX, -SH, 2 * KX, 2 * SH, 20)
    for sx in (-1, 1):
        for sy in (-1, 1):
            ctx.new_sub_path()
            ctx.arc(sx * KX, sy * KY, KR, 0, TAU)


def _jag(sh):
    """Borde partido: zigzag de arriba abajo cerca de x = 0."""
    pts = [(-6, -sh - 30), (14, -sh + 4), (-12, -sh * 0.55), (16, -sh * 0.15), (-14, sh * 0.25), (12, sh * 0.62),
           (-8, sh + 4), (6, sh + 30)]
    return pts


def _clip_mitad(ctx, lado):
    pts = _jag(SH)
    far = -900 if lado < 0 else 900
    ctx.move_to(far, -400)
    for x, y in pts:
        ctx.line_to(x, y)
    ctx.line_to(far, 400)
    ctx.close_path()
    ctx.clip()


def hueso_entero(ctx, t, corte=0.0, viejo=0.0):
    _forma(ctx)
    trazo(ctx, INK, 16)
    _forma(ctx)
    ctx.set_source_rgb(*[lerp(a, c, viejo) for a, c in zip(HUESO, HUESO_VIEJO)])
    ctx.fill()
    # brillo y sombra
    rrect(ctx, -KX + 60, SH * 0.35, 2 * KX - 120, SH * 0.45, 12)
    ctx.set_source_rgba(*HUESO_SOMBRA, 0.8)
    ctx.fill()
    rrect(ctx, -KX + 90, -SH * 0.72, 2 * KX - 260, SH * 0.22, 8)
    ctx.set_source_rgba(1, 1, 1, 0.55)
    ctx.fill()
    if corte > 0.01:
        canal(ctx, t, corte)


def canal(ctx, t, a):
    """Corte del hueso: un canal adentro por donde corre sangre."""
    x0, x1, h = -KX + 120, KX - 110, SH * 0.46
    with alfa(ctx, a):
        rrect(ctx, x0, -h, x1 - x0, 2 * h, h)
        rellena(ctx, MEDULA, 5)
        ctx.save()
        rrect(ctx, x0, -h, x1 - x0, 2 * h, h)
        ctx.clip()
        w = S.per(1.6)
        largo = x1 - x0
        for k in range(14):
            fase = (k / 14 + t * w / TAU) % 1
            x = x0 + fase * largo
            y = math.sin(k * 2.3) * h * 0.45
            elipse(ctx, x, y, 11, 8)
            ctx.set_source_rgb(*MEDULA2)
            ctx.fill()
        ctx.restore()


def cara_hueso(ctx, t, ojos="open", boca="smile", ceja=None, look=(0, 0)):
    carita(ctx, CARA_X, -18, 64, 1.0, ojos=ojos, boca=boca, ceja=ceja, look=look)


def hueco(ctx, gap, t, llena=0.0, cuaja=0.0, cart=0.0, calc=0.0, tiembla=0.0):
    """Lo que llena el hueco entre las dos mitades (se dibuja debajo de ellas)."""
    w = gap + 50
    h = SH * 0.98
    if llena <= 0.01:
        return
    alto = 2 * h * llena
    y0 = h - alto
    sx = 1 + 0.06 * tiembla * math.sin(t * 22)
    with en(ctx, 0, 0, 1.0):
        ctx.scale(sx, 1 / sx)
        col = [lerp(a, c, cuaja) for a, c in zip(SANGRE, GELATINA)]
        ctx.rectangle(-w / 2, y0, w, alto)
        ctx.set_source_rgb(*col)
        ctx.fill()
        if cuaja < 0.5:          # glóbulos
            for k in range(6):
                yy = y0 + (k + 0.5) * alto / 6
                elipse(ctx, -w / 4 + (k % 2) * w / 2, yy, 9, 7)
                ctx.set_source_rgba(*SANGRE2, 1 - cuaja * 2)
                ctx.fill()
        else:                    # brillo de gelatina
            elipse(ctx, -w * 0.15, y0 + alto * 0.25, w * 0.12, alto * 0.12)
            ctx.set_source_rgba(1, 1, 1, 0.35 * (cuaja - 0.5) * 2)
            ctx.fill()
        if cart > 0.01:
            ctx.rectangle(-w / 2, -h, w * cart, 2 * h)
            ctx.set_source_rgb(*CARTILAGO)
            ctx.fill()
        if calc > 0.01:
            ctx.rectangle(-w / 2, -h, w * calc, 2 * h)
            ctx.set_source_rgb(*HUESO)
            ctx.fill()


def callo(ctx, k, cart=1.0, calc=0.0, ang=0.0):
    """El bulto alrededor de la fractura: cartílago (celeste) que se vuelve hueso."""
    if k <= 0.01:
        return
    with en(ctx, 0, 0, 1.0, math.radians(ang / 2)):
        rx, ry = 70 + 90 * k, SH + 52 * k
        col = [lerp(a, c, calc) for a, c in zip(CARTILAGO, HUESO)]
        elipse(ctx, 0, 0, rx, ry)
        ctx.set_source_rgba(*col, lerp(0.78, 1.0, calc))
        ctx.fill_preserve()
        trazo(ctx, INK, 10)
        # vetas
        for sy in (-1, 1):
            ctx.move_to(-rx * 0.55, sy * ry * 0.45)
            ctx.curve_to(-rx * 0.2, sy * ry * 0.62, rx * 0.2, sy * ry * 0.62, rx * 0.55, sy * ry * 0.45)
            trazo(ctx, CARTILAGO2 if calc < 0.5 else HUESO_SOMBRA, 6, 0.9)


def hueso(ctx, x, y, s, t, gap=0.0, ang=0.0, roto=None, corte=0.0, llena=0.0, cuaja=0.0, cart=0.0, calc=0.0,
          k_callo=0.0, tiembla=0.0, cara=("open", "smile", None), look=(0, 0), giro=GIRO, viejo=0.0):
    """Hueso horizontal con cara; si está roto, dos mitades separadas por `gap` y la derecha doblada `ang` grados."""
    if roto is None:
        roto = gap > 0.5 or abs(ang) > 0.05
    with en(ctx, x, y, s, math.radians(giro)):
        if not roto:
            hueso_entero(ctx, t, corte, viejo)
        else:
            hueco(ctx, gap, t, llena, cuaja, cart, calc, tiembla)
            for lado in (-1, 1):
                ctx.save()
                if lado < 0:
                    ctx.translate(-gap / 2, 0)
                else:
                    ctx.translate(gap / 2, 0)
                    ctx.rotate(math.radians(ang))
                _clip_mitad(ctx, lado)
                hueso_entero(ctx, t, corte, viejo)
                # borde partido marcado
                pts = _jag(SH)[1:-1]
                ctx.move_to(*pts[0])
                for p in pts[1:]:
                    ctx.line_to(*p)
                trazo(ctx, INK, 8)
                ctx.restore()
            callo(ctx, k_callo, cart, calc, ang)
        ctx.save()
        ctx.translate(CARA_X, -10)
        ctx.rotate(-math.radians(giro))
        carita(ctx, 0, 0, 64, 1.0, ojos=cara[0], boca=cara[1], ceja=cara[2], look=look)
        ctx.restore()


def bob(t, amp=8.0, f=2.2):
    return amp * math.sin(S.per(f) * t)


# ------------------------------------------------------------------ objetos
def yeso(ctx, x, y, s, a=1.0, xray=0.0, ancho=560, rot=GIRO):
    """Yeso blanco alrededor del medio del hueso. xray > 0: se vuelve transparente."""
    if a <= 0.01:
        return
    h = 2 * SH + 90
    with en(ctx, x, y, s, math.radians(rot)), alfa(ctx, a * lerp(1.0, 0.38, xray)):
        rrect(ctx, -ancho / 2, -h / 2, ancho, h, 40)
        rellena(ctx, YESO, 12)
        ctx.save()
        rrect(ctx, -ancho / 2, -h / 2, ancho, h, 40)
        ctx.clip()
        for k in range(-8, 9):
            ctx.move_to(k * 50 - 60, -h / 2 - 10)
            ctx.line_to(k * 50 + 60, h / 2 + 10)
        trazo(ctx, YESO2, 6)
        ctx.restore()


def pomo(ctx, x, y, s):
    """Tubo de pegamento."""
    with en(ctx, x, y, s, -0.35):
        ctx.move_to(-110, -50)
        ctx.line_to(60, -40)
        ctx.line_to(60, 40)
        ctx.line_to(-110, 50)
        ctx.line_to(-125, 0)
        ctx.close_path()
        rellena(ctx, TUBO, 8)
        rrect(ctx, 60, -24, 40, 48, 8)
        rellena(ctx, METAL, 7)
        ctx.move_to(100, -12)
        ctx.line_to(150, -4)
        ctx.line_to(150, 4)
        ctx.line_to(100, 12)
        ctx.close_path()
        rellena(ctx, METAL, 6)
        texto(ctx, "PEGA", -30, 2, 40, fill=BLANCO, sw=6)


def aguja(ctx, x, y, s, t):
    with en(ctx, x, y, s, -0.6):
        ctx.move_to(-130, 0)
        ctx.line_to(130, 0)
        trazo(ctx, INK, 22)
        ctx.move_to(-130, 0)
        ctx.line_to(130, 0)
        trazo(ctx, METAL, 12)
        elipse(ctx, -108, 0, 14, 5)
        ctx.set_source_rgb(*INK)
        ctx.fill()
        ctx.move_to(-108, 0)
        ctx.curve_to(-180, 80, -60, 150, -170, 190)
        trazo(ctx, ROJO, 7)


def reloj(ctx, x, y, s, t, t0):
    with en(ctx, x, y, s):
        ctx.arc(0, 0, 70, 0, TAU)
        rellena(ctx, BLANCO, 9)
        q = max(0.0, t - t0)
        for ang, largo, w in ((q * 9, 52, 7), (q * 0.75, 34, 10)):
            ctx.move_to(0, 0)
            ctx.line_to(largo * math.sin(ang), -largo * math.cos(ang))
            trazo(ctx, INK, w)


def calendario(ctx, x, y, s, txt):
    with en(ctx, x, y, s):
        rrect(ctx, -80, -80, 160, 170, 18)
        rellena(ctx, BLANCO, 8)
        rrect(ctx, -80, -80, 160, 50, 18)
        rellena(ctx, ROJO, 8)
        for sx in (-40, 40):
            rrect(ctx, sx - 8, -100, 16, 40, 8)
            rellena(ctx, INK, 0)
        texto(ctx, txt, 0, 28, 70, fill=INK, stroke=None)


def nariz(ctx, x, y, s, a=1.0):
    """Perfil de nariz con el cartílago de la punta marcado."""
    with en(ctx, x, y, s), alfa(ctx, a):
        ctx.arc(0, 0, 150, 0, TAU)
        ctx.set_source_rgb(*hx("#1A2140"))
        ctx.fill()
        ctx.save()
        ctx.arc(0, 0, 150, 0, TAU)
        ctx.clip()
        ctx.move_to(-160, -160)
        ctx.line_to(-30, -160)
        ctx.curve_to(-20, -90, 10, -40, 70, 10)
        ctx.curve_to(95, 35, 70, 70, 20, 65)
        ctx.curve_to(10, 100, -10, 120, -20, 160)
        ctx.line_to(-160, 160)
        ctx.close_path()
        rellena(ctx, PIEL, 8)
        # cartílago (punta y tabique)
        ctx.move_to(-20, -60)
        ctx.curve_to(5, -25, 40, 5, 58, 22)
        ctx.curve_to(66, 34, 50, 48, 22, 46)
        ctx.curve_to(0, 30, -20, -10, -20, -60)
        ctx.close_path()
        ctx.set_source_rgba(*CARTILAGO, 0.95)
        ctx.fill_preserve()
        trazo(ctx, CARTILAGO2, 5)
        ctx.restore()
        ctx.arc(0, 0, 150, 0, TAU)
        trazo(ctx, INK, 14)
        ctx.arc(0, 0, 150, 0, TAU)
        trazo(ctx, CARTILAGO2, 6)


def celula(ctx, x, y, r, col, t, cara=("open", "smile"), look=(0, 0), carga=None):
    with en(ctx, x, y, 1.0):
        w = 1 + 0.05 * math.sin(t * 9 + x * 0.01)
        elipse(ctx, 0, 0, r * w, r / w)
        rellena(ctx, col, 7)
        elipse(ctx, -r * 0.3, -r * 0.35, r * 0.25, r * 0.15)
        ctx.set_source_rgba(1, 1, 1, 0.4)
        ctx.fill()
        carita(ctx, 0, -r * 0.12, r * 0.62, r / 70, ojos=cara[0], boca=cara[1], look=look)
        if carga:
            ctx.arc(r * 0.8, -r * 0.6, r * 0.32, 0, TAU)
            rellena(ctx, BLANCO, 5)


def comecelula(ctx, x, y, r, t, mira=1, a=1.0, fase=0.0):
    """Célula que come hueso: violeta, con boca que mastica (tipo comecocos) y dientes."""
    if a <= 0.01:
        return
    abre = 0.12 + 0.5 * abs(math.sin(t * 9 + fase))
    with en(ctx, x, y, a), alfa(ctx, 1.0):
        ctx.scale(mira, 1)
        ctx.move_to(0, 0)
        ctx.arc(0, 0, r, abre, TAU - abre)
        ctx.close_path()
        rellena(ctx, CEL_COME, 8)
        # dientes
        for k in range(3):
            f = (k + 0.5) / 3
            px = r * f * math.cos(abre)
            py = r * f * math.sin(abre)
            ctx.move_to(px - 8, py)
            ctx.line_to(px, py - 14)
            ctx.line_to(px + 8, py)
            ctx.close_path()
            ctx.move_to(px - 8, -py)
            ctx.line_to(px, -py + 14)
            ctx.line_to(px + 8, -py)
            ctx.close_path()
        ctx.set_source_rgb(*BLANCO)
        ctx.fill()
        # varios núcleos (como los osteoclastos)
        for (nx, ny) in ((-r * 0.45, r * 0.35), (-r * 0.15, r * 0.55), (-r * 0.6, 0.0)):
            ctx.arc(nx, ny, r * 0.1, 0, TAU)
            ctx.set_source_rgb(*CEL_COME2)
            ctx.fill()
        carita(ctx, -r * 0.05, -r * 0.45, r * 0.42, r / 110, ojos="open", boca="flat", ceja="angry")


# ------------------------------------------------------------------ esqueleto
_HUESOS = []   # segmentos (x0, y0, x1, y1, ancho) en unidades del esqueleto (alto ~1280)


def _arma_esqueleto():
    seg = []
    # columna
    for k in range(15):
        y = -470 + k * 30
        seg.append((0, y, 0, y + 18, 30))
    for sx in (-1, 1):
        # costillas (arcos aproximados con dos tramos)
        for k in range(6):
            y = -420 + k * 38
            ancho = 120 + 22 * min(k, 3)
            seg.append((sx * 14, y, sx * ancho * 0.7, y - 6, 15))
            seg.append((sx * ancho * 0.7, y - 6, sx * ancho, y + 40 + 6 * k, 15))
        seg.append((sx * 20, -455, sx * 135, -440, 18))          # clavícula
        seg.append((sx * 150, -430, sx * 180, -190, 30))         # húmero
        seg.append((sx * 180, -180, sx * 200, 40, 20))           # cúbito
        seg.append((sx * 168, -178, sx * 180, 40, 16))           # radio
        for d in range(4):                                       # dedos
            seg.append((sx * (175 + d * 10), 70, sx * (172 + d * 16), 150, 10))
        seg.append((sx * 80, 40, sx * 95, 360, 38))              # fémur
        seg.append((sx * 95, 385, sx * 100, 640, 30))            # tibia
        seg.append((sx * 120, 390, sx * 125, 630, 14))           # peroné
        seg.append((sx * 100, 660, sx * 165, 680, 22))           # pie
    return seg


_HUESOS = _arma_esqueleto()
PUNTOS_COME = [((x0 + x1) / 2, (y0 + y1) / 2) for (x0, y0, x1, y1, w) in _HUESOS if w >= 14]
random.Random(3).shuffle(PUNTOS_COME)
PUNTOS_COME = PUNTOS_COME[:26]


def esqueleto(ctx, cx, cy, s, t, col=HUESO, barrido=None, puntos=0.0, a=1.0):
    def dibuja(color):
        for (x0, y0, x1, y1, w) in _HUESOS:
            ctx.move_to(x0, y0)
            ctx.line_to(x1, y1)
            trazo(ctx, INK, w + 14)
        for (x0, y0, x1, y1, w) in _HUESOS:
            ctx.move_to(x0, y0)
            ctx.line_to(x1, y1)
            trazo(ctx, color, w)
        # pelvis
        for sx in (-1, 1):
            ctx.move_to(0, -30)
            ctx.curve_to(sx * 60, -70, sx * 140, -40, sx * 120, 30)
            ctx.curve_to(sx * 100, 60, sx * 40, 50, 0, 40)
            ctx.close_path()
            rellena(ctx, color, 12)
        # cráneo
        elipse(ctx, 0, -600, 86, 98)
        rellena(ctx, color, 12)
        rrect(ctx, -46, -540, 92, 60, 22)
        rellena(ctx, color, 12)
        for sx in (-1, 1):
            elipse(ctx, sx * 34, -605, 22, 26)
            ctx.set_source_rgb(*INK)
            ctx.fill()
        ctx.move_to(0, -580)
        ctx.line_to(-10, -556)
        ctx.line_to(10, -556)
        ctx.close_path()
        ctx.set_source_rgb(*INK)
        ctx.fill()
        for k in range(-2, 3):
            ctx.move_to(k * 14, -528)
            ctx.line_to(k * 14, -500)
        trazo(ctx, INK, 4)

    with en(ctx, cx, cy, s), alfa(ctx, a):
        dibuja(col)
        if barrido is not None:
            y_corte = lerp(720, -720, barrido)
            ctx.save()
            ctx.rectangle(-400, y_corte, 800, 1500)
            ctx.clip()
            dibuja(BLANCO)
            ctx.restore()
            if 0.0 < barrido < 1.0:
                ctx.move_to(-330, y_corte)
                ctx.line_to(330, y_corte)
                trazo(ctx, AMARILLO, 10, 0.9)
        if puntos > 0.01:
            rnd = random.Random(5)
            n = int(len(PUNTOS_COME) * puntos)
            for k, (px, py) in enumerate(PUNTOS_COME[:n]):
                fase = rnd.random() * TAU
                abre = 0.15 + 0.45 * abs(math.sin(t * 8 + fase))
                ctx.move_to(px, py)
                ctx.arc(px, py, 24, abre, TAU - abre)
                ctx.close_path()
                rellena(ctx, CEL_COME, 5)


# ------------------------------------------------------------------ tiempos
T_ROMPE = b(0, "rompes") + 0.15
T_PEGA = b(0, "pega")
T_COSE = b(0, "cose")
T_YESO1 = b(1, "yeso")
T_LISTO = b(1, "listo")
T_QUIEN = b(2, "quien")
T_TU = b(3, "tu")
T_CUENTA = b(3, "darte")
T_VIVO = b(4, "vivo")
T_SANGRE4 = b(4, "sangre")
T_PARTE = b(5, "parte")
T_ESCAPA = b(5, "escapa")
T_HUECO = b(5, "hueco", fin=True)
T_HORAS = b(6, "horas")
T_CUAJA = b(6, "cuaja")
T_MOLDE = b(6, "molde")
T_LLEGAN = b(7, "llegan")
T_CAMBIAN = b(7, "cambian")
T_CARTI = b(7, "cartilago")
T_NARIZ = b(7, "nariz")
T_DOS = b(8, "dos")
T_UNIDAS = b(8, "unidas")
T_DOBLA = b(9, "dobla")
T_YESO2 = b(10, "yeso")
T_TUERZA = b(10, "tuerza")
T_LLENAN = b(11, "llenan")
T_CALCIO = b(11, "calcio")
T_VOLVER = b(11, "volverlo")
T_BULTO = b(12, "bulto")
T_NUDO = b(12, "nudo")
T_RARO = b(13, "raro")
T_APARECEN = b(14)
T_COMEN = b(14, "comen")
T_ANOS = b(15, "anos")
T_MUERDEN = b(15, "muerden")
T_DESAP = b(15, "desaparece", fin=True)
T_SIN = b(16)
T_SIEMPRE = b(17, "siempre")
T_TODO = b(17, "todo")
T_AUNQUE = b(17, "aunque")
T_DIEZ = b(18, "10")
T_NUEVO = b(18, "nuevo")
T_SOLO = b(19, "solo")
T_FIN = b(20)

GAP_ZOOM = 120   # hueco que se ve de cerca


def marco_h(ctx):
    """Coordenadas del hueso (x a lo largo, y a lo ancho)."""
    return en(ctx, BX, BY, HS, math.radians(GIRO))


def a_pantalla(lx, ly):
    a = math.radians(GIRO)
    return BX + HS * (lx * math.cos(a) - ly * math.sin(a)), BY + HS * (lx * math.sin(a) + ly * math.cos(a))


# ------------------------------------------------------------------ escenas
def d_apertura(ctx, u):
    """u = t (o t - TOTAL en el cierre, con u < 0: el hueso entero de antes de romperse)."""
    S.fondo(ctx, u)
    if u < T_ROMPE:
        hueso(ctx, BX, BY + bob(u), HS, u, cara=("open", "smile", None), giro=GIRO + 1.5 * math.sin(S.per(1.1) * u))
        return
    q = u - T_ROMPE
    sacude = 14 * math.exp(-q * 7) * math.sin(q * 60)
    gap = 46 * ease(clamp(q / 0.12), "out")
    ang = 9 * ease(clamp(q / 0.2), "out")
    hueso(ctx, BX + sacude, BY, HS, u, gap=gap, ang=ang, cara=("wide", "o", "worried"), giro=GIRO - 3)
    destello(ctx, BX, BY, 190, u, T_ROMPE, 0.45)
    if q < 1.1:
        s = pop(u, T_ROMPE, 0.25) * sale(u, T_ROMPE + 0.9)
        with en(ctx, 830, BY - 120, s, -0.12):
            texto(ctx, "¡CRAC!", 0, 0, 120, fill=AMARILLO, sw=14)
    # el médico no lo pega ni lo cose
    if u >= T_PEGA - 0.15:
        pomo(ctx, 210, 1080, 0.85 * pop(u, T_PEGA - 0.15))
        cruz_roja(ctx, 210, 1080, 0.55 * pop(u, T_PEGA + 0.3, 0.25))
    if u >= T_COSE - 0.15:
        aguja(ctx, 880, 1060, 0.8 * pop(u, T_COSE - 0.15), u)
        cruz_roja(ctx, 880, 1080, 0.55 * pop(u, T_COSE + 0.25, 0.25))


def d_yeso1(ctx, t):
    S.fondo(ctx, t)
    baja = ease(clamp((t - (T_YESO1 - 0.35)) / 0.35), "out")
    gap = lerp(46, 22, baja)
    ang = lerp(9, 0, baja)
    hueso(ctx, BX, BY, HS, t, gap=gap, ang=ang, cara=("open", "flat", "worried"))
    yeso(ctx, BX, lerp(BY - 1400, BY, baja), HS, a=1.0 if t > T_YESO1 - 0.35 else 0.0)
    kartel(ctx, "¿Y LISTO?", BX, 230, 84, t, T_LISTO - 0.1)


def d_quien(ctx, t):
    S.fondo(ctx, t)
    xr = prog(t, b(2) - 0.1, 0.5)
    ctx.set_source_rgba(*RAYOS, 0.55 * xr)
    ctx.paint()
    hueso(ctx, BX, BY, HS, t, gap=22, cara=("closed", "smile", None) if t >= T_CUENTA else ("open", "flat", None))
    yeso(ctx, BX, BY, HS, xray=xr)
    signo(ctx, "?", 850, 700, 260, t, T_QUIEN - 0.1, T_TU - 0.2)
    kartel(ctx, "TÚ", BX, 230, 120, t, T_TU - 0.1)
    if t >= T_CUENTA - 0.1:
        zetas(ctx, 760, 400, t, 1.3, a=prog(t, T_CUENTA - 0.1, 0.3))


def d_vivo(ctx, t):
    S.fondo(ctx, t)
    c = prog(t, b(4) + 0.1, 0.6)
    late = 1 + 0.03 * max(0.0, math.sin(S.per(7.5) * t)) ** 8
    hueso(ctx, BX, BY, HS * late, t, gap=40, corte=c, cara=("open", "smile", None))
    kartel(ctx, "VIVO", BX, 230, 100, t, T_VIVO - 0.1, box=hx("#46C281"), fg=BLANCO)
    if t >= T_SANGRE4 - 0.1:
        s = pop(t, T_SANGRE4 - 0.1)
        with en(ctx, 860, 980, s):
            ctx.move_to(0, -80)
            ctx.curve_to(70, 10, 64, 70, 0, 70)
            ctx.curve_to(-64, 70, -70, 10, 0, -80)
            ctx.close_path()
            rellena(ctx, SANGRE, 9)
        texto(ctx, "SANGRE", 860, 1110, 60, fill=BLANCO, alpha=s)
        flecha_simple(ctx, 760, 990, 620, 1010, s)


def flecha_simple(ctx, x0, y0, x1, y1, a=1.0):
    if a <= 0.01:
        return
    ang = math.atan2(y1 - y0, x1 - x0)
    ctx.move_to(x0, y0)
    ctx.line_to(x1, y1)
    trazo(ctx, BLANCO, 10, a)
    for d in (-0.5, 0.5):
        ctx.move_to(x1, y1)
        ctx.line_to(x1 - 34 * math.cos(ang + d), y1 - 34 * math.sin(ang + d))
    trazo(ctx, BLANCO, 10, a)


def d_sangre(ctx, t):
    S.fondo(ctx, t)
    abre = ease(clamp((t - T_PARTE) / 0.4), "out")
    gap = lerp(40, GAP_ZOOM, abre)
    llena = prog(t, T_ESCAPA - 0.1, max(0.5, T_HUECO - T_ESCAPA + 0.1), "out")
    hueso(ctx, BX, BY, HS, t, gap=gap, corte=1.0, llena=llena, cara=("wide", "o", "worried"))
    # gotas que salen del canal hacia el hueco
    if T_ESCAPA - 0.2 < t < T_HUECO + 0.3:
        with marco_h(ctx):
            for k in range(5):
                f = ((t - T_ESCAPA) * 1.8 + k / 5) % 1
                for lado in (-1, 1):
                    x = lado * (gap / 2 + 30 - 40 * f)
                    y = -20 + 40 * math.sin(k * 1.7) * f
                    elipse(ctx, x, y, 12, 10)
                    rellena(ctx, SANGRE, 5)
    kartel(ctx, "SE ESCAPA", BX, 230, 84, t, T_ESCAPA - 0.1, box=SANGRE, fg=BLANCO)


def d_gelatina(ctx, t):
    S.fondo(ctx, t)
    cuaja = prog(t, T_CUAJA - 0.1, 0.8)
    tiembla = cuaja * (1 - prog(t, T_MOLDE - 0.2, 0.4))
    hueso(ctx, BX, BY, HS, t, gap=GAP_ZOOM, corte=1.0, llena=1.0, cuaja=cuaja, tiembla=tiembla,
          cara=("open", "flat", None))
    if t >= T_HORAS - 0.15:
        s = pop(t, T_HORAS - 0.15)
        reloj(ctx, 330, 230, s, t, T_HORAS)
        texto(ctx, "HORAS", 590, 230, 84, fill=BLANCO, alpha=s)
    sello(ctx, "MOLDE", 840, 900, 80, t, T_MOLDE, rot=-10)
    if t >= T_MOLDE:
        flecha_simple(ctx, 720, 960, 630, 920, prog(t, T_MOLDE + 0.1, 0.2))


def _llegada(t, t0, x0, y0, x1, y1, d=0.6):
    q = ease(clamp((t - t0) / d), "out")
    return lerp(x0, x1, q), lerp(y0, y1, q)


CELS7 = [(-1, -1, 0.0), (1, -1, 0.12), (-1, 1, 0.2), (1, 1, 0.3), (-1, 0, 0.42)]


def d_cartilago(ctx, t):
    S.fondo(ctx, t)
    cart = prog(t, T_CAMBIAN, max(0.8, T_CARTI - T_CAMBIAN + 0.6))
    hueso(ctx, BX, BY, HS, t, gap=GAP_ZOOM, corte=1.0, llena=1.0, cuaja=1.0, cart=cart, k_callo=0.75 * cart,
          cara=("open", "smile", None))
    for k, (sx, sy, dl) in enumerate(CELS7):
        if t < T_LLEGAN - 0.2 + dl:
            continue
        x, y = _llegada(t, T_LLEGAN - 0.2 + dl, BX + sx * 700, BY + sy * 300, BX + sx * 225, BY + sy * 150)
        y += 8 * math.sin(t * 6 + k)
        celula(ctx, x, y, 58, CEL_CART, t, cara=("happy", "grin") if cart > 0.5 else ("open", "smile"),
               look=(-sx * 0.6, 0))
    kartel(ctx, "CARTÍLAGO", BX, 230, 84, t, T_CARTI - 0.1, box=CARTILAGO)
    if t >= T_NARIZ - 0.2:
        nariz(ctx, 845, 1190, 0.85 * pop(t, T_NARIZ - 0.2))


def bend(t):
    if t < T_DOBLA - 0.1:
        return 0.0
    return 11 * math.sin((t - T_DOBLA + 0.1) * 7) * min(1.0, (t - T_DOBLA + 0.1) * 3)


def d_unidas(ctx, t):
    S.fondo(ctx, t)
    ang = bend(t)
    hueso(ctx, BX, BY, HS, t, gap=GAP_ZOOM, ang=ang, corte=1.0, llena=1.0, cuaja=1.0, cart=1.0, k_callo=0.75,
          cara=("wide", "o", "worried") if t >= T_DOBLA else ("happy", "grin", None))
    if t >= T_DOS - 0.15:
        s = pop(t, T_DOS - 0.15) * sale(t, T_DOBLA - 0.3)
        if s > 0.01:
            calendario(ctx, 280, 240, s, "14")
            texto(ctx, "2 SEMANAS", 630, 240, 80, fill=BLANCO, alpha=min(1, s))
    if t >= T_UNIDAS - 0.1 and t < T_DOBLA - 0.2:
        tilde(ctx, 840, 900, 1.4 * pop(t, T_UNIDAS - 0.1))
    kartel(ctx, "SE DOBLA", BX, 230, 90, t, T_DOBLA - 0.05, box=ROJO, fg=BLANCO)


def d_yeso2(ctx, t):
    S.fondo(ctx, t)
    baja = ease(clamp((t - (T_YESO2 - 0.4)) / 0.4), "out")
    ang = bend(t) * (1 - baja)
    xr = prog(t, T_YESO2 + 0.1, 0.5)
    ctx.set_source_rgba(*RAYOS, 0.45 * xr)
    ctx.paint()
    hueso(ctx, BX, BY, HS, t, gap=GAP_ZOOM, ang=ang, corte=1.0, llena=1.0, cuaja=1.0, cart=1.0, k_callo=0.75,
          cara=("happy", "grin", None) if baja > 0.9 else ("wide", "o", "worried"))
    yeso(ctx, BX, lerp(BY - 1500, BY, baja), HS, a=1.0 if t > T_YESO2 - 0.4 else 0.0, xray=xr, ancho=600)
    kartel(ctx, "YESO", BX, 230, 96, t, T_YESO2 - 0.1)
    if t >= T_TUERZA - 0.1:
        tilde(ctx, 850, 900, 1.4 * pop(t, T_TUERZA - 0.1))


CELS11 = [(-1, -1, 0.0), (1, -1, 0.1), (-1, 1, 0.18), (1, 1, 0.26)]


def d_calcio(ctx, t):
    S.fondo(ctx, t)
    calc = prog(t, T_LLENAN, max(0.8, T_VOLVER - T_LLENAN + 0.8))
    k_callo = lerp(0.75, 1.0, calc)
    hueso(ctx, BX, BY, HS, t, gap=GAP_ZOOM, corte=1.0, llena=1.0, cuaja=1.0, cart=1.0, calc=calc,
          k_callo=k_callo, cara=("open", "smile", None))
    for k, (sx, sy, dl) in enumerate(CELS11):
        t0 = b(11) - 0.1 + dl
        if t < t0:
            continue
        x, y = _llegada(t, t0, BX + sx * 700, BY + sy * 320, BX + sx * 280, BY + sy * 210)
        y += 8 * math.sin(t * 6 + k)
        celula(ctx, x, y, 56, CEL_CALCIO, t, cara=("happy", "grin"), carga=True, look=(-sx * 0.6, 0))
        if T_LLENAN - 0.1 < t < T_VOLVER + 0.6:
            for j in range(3):
                f = ((t - T_LLENAN) * 1.6 + j / 3 + k * 0.17) % 1
                px = lerp(x, BX + sx * 70, f)
                py = lerp(y, BY + sy * 60, f) - 60 * math.sin(f * math.pi)
                ctx.arc(px, py, 14, 0, TAU)
                rellena(ctx, BLANCO, 5)
    kartel(ctx, "CALCIO", BX, 230, 96, t, T_CALCIO - 0.1, box=BLANCO)


def d_bulto(ctx, t):
    S.fondo(ctx, t, oscuro=0.55 * prog(t, T_RARO - 0.2, 0.4))
    hueso(ctx, BX, BY, HS, t, gap=GAP_ZOOM, corte=1.0, llena=1.0, cuaja=1.0, cart=1.0, calc=1.0, k_callo=1.0,
          cara=("open", "flat", "worried"))
    if t >= T_BULTO - 0.1:
        s = pop(t, T_BULTO - 0.1) * sale(t, T_RARO - 0.3)
        if s > 0.01:
            with marco_h(ctx):
                elipse(ctx, 0, 0, 190 + 20 * s, SH + 75)
                ctx.set_dash([22, 16])
                trazo(ctx, AMARILLO, 9, s)
                ctx.set_dash([])
    kartel(ctx, "BULTO", BX, 230, 100, t, T_BULTO - 0.1, t1=T_RARO - 0.3)
    signo(ctx, "!", 850, 760, 260, t, T_RARO - 0.1, col=ROJO)


COMEN = [(-1, -1, 0.0, 0.0), (1, -1, 0.15, 1.3), (-1, 1, 0.25, 2.1), (1, 1, 0.35, 0.7)]


def remodela(t):
    return prog(t, T_MUERDEN - 0.2, max(1.0, T_DESAP - T_MUERDEN + 0.2), "inout")


def d_comen(ctx, t):
    S.fondo(ctx, t)
    rem = remodela(t)
    k_callo = lerp(1.0, 0.0, rem)
    gap = lerp(GAP_ZOOM, 0.0, rem)
    cara = ("wide", "o", "worried") if t < T_MUERDEN else ("open", "smile", None)
    if rem > 0.98:
        cara = ("happy", "grin", None)
    hueso(ctx, BX, BY, HS, t, gap=gap, roto=rem < 0.98, corte=1.0 - rem, llena=1.0, cuaja=1.0, cart=1.0,
          calc=1.0, k_callo=k_callo, cara=cara)
    largo = (70 + 90 * max(k_callo, 0.2)) * HS      # a lo largo del hueso (vertical)
    ancho = (SH + 52 * max(k_callo, 0.2)) * HS      # a lo ancho (horizontal)
    for k, (sx, sy, dl, fase) in enumerate(COMEN):
        t0 = T_APARECEN - 0.15 + dl
        if t < t0:
            continue
        sal = sale(t, T_DESAP + 0.15, 0.3)
        x, y = _llegada(t, t0, BX + sx * 700, BY + sy * 500, BX + sx * (ancho + 60), BY + sy * largo * 0.55)
        comecelula(ctx, x, y, 78, t, mira=-sx, a=pop(t, t0) * sal, fase=fase)
        if T_MUERDEN - 0.2 < t < T_DESAP:
            for j in range(3):
                f = ((t - T_MUERDEN) * 2.2 + j / 3 + k * 0.21) % 1
                mx = x + sx * 30 + sx * 110 * f
                my = y - 50 * math.sin(f * math.pi) + 40 * f
                ctx.rectangle(mx - 8, my - 8, 16, 16)
                ctx.set_source_rgba(*HUESO, 1 - f)
                ctx.fill()
    sello(ctx, "SE COMEN TU HUESO", BX, 240, 64, t, T_COMEN, t1=T_ANOS - 0.2)
    if t >= T_ANOS - 0.1:
        s = pop(t, T_ANOS - 0.1) * sale(t, T_SIN - 0.25)
        if s > 0.01:
            n = 1 + int(clamp((t - T_ANOS) / max(0.5, T_DESAP - T_ANOS)) * 4)
            calendario(ctx, 340, 240, s, str(min(n, 5)))
            texto(ctx, "AÑOS", 600, 240, 90, fill=BLANCO, alpha=min(1, s))
    if t >= T_SIN - 0.1:
        kartel(ctx, "SIN CICATRIZ", BX, 240, 84, t, T_SIN - 0.1, box=hx("#46C281"), fg=BLANCO)
        destello(ctx, BX, BY, 220, t, T_SIN, 0.5)


SKX, SKY, SKS = 540, 880, 0.78


def d_siempre(ctx, t):
    S.fondo(ctx, t)
    puntos = prog(t, T_SIEMPRE - 0.1, 0.4) * 0.35 + prog(t, T_TODO - 0.1, 0.6) * 0.65
    esqueleto(ctx, SKX, SKY, SKS, t, puntos=puntos)
    kartel(ctx, "TODO TU CUERPO", BX, 250, 72, t, T_TODO - 0.1)
    if t >= T_AUNQUE - 0.1:
        tilde(ctx, 870, 1140, 1.2 * pop(t, T_AUNQUE + 0.3))


def d_nuevo(ctx, t):
    S.fondo(ctx, t)
    barrido = prog(t, T_DIEZ + 0.1, max(0.8, T_NUEVO - T_DIEZ), "inout")
    esqueleto(ctx, SKX, SKY, SKS, t, col=HUESO_VIEJO, barrido=barrido, puntos=1.0 - barrido)
    if t >= T_DIEZ - 0.15:
        s = pop(t, T_DIEZ - 0.15)
        n = int(round(10 * clamp((t - T_DIEZ) / max(0.6, T_NUEVO - T_DIEZ))))
        calendario(ctx, 330, 250, 0.85 * s, str(n))
        texto(ctx, "AÑOS", 580, 250, 84, fill=BLANCO, alpha=min(1, s))
    sello(ctx, "NUEVO", 820, 900, 84, t, T_NUEVO, rot=8, col=hx("#2BAA55"))
    destello(ctx, SKX, SKY - 600 * SKS, 160, t, T_NUEVO, 0.5)


def d_cierre(ctx, t):
    """El hueso entero del primer cuadro; desde 'Por eso' es exactamente la apertura (la voz sigue con b0)."""
    d_apertura(ctx, t - TOTAL)
    if t < T_FIN:
        destello(ctx, BX, BY - 300, 230, t, T_SOLO - 0.05, 0.55)


S.ESCENAS = [
    (0.0, d_apertura),
    (b(1) - 0.12, d_yeso1),
    (b(2) - 0.12, d_quien),
    (b(4) - 0.12, d_vivo),
    (b(5) - 0.12, d_sangre),
    (b(6) - 0.12, d_gelatina),
    (b(7) - 0.12, d_cartilago),
    (b(8) - 0.12, d_unidas),
    (b(10) - 0.12, d_yeso2),
    (b(11) - 0.12, d_calcio),
    (b(12) - 0.12, d_bulto),
    (b(14) - 0.12, d_comen),
    (b(17) - 0.12, d_siempre),
    (b(18) - 0.12, d_nuevo),
    (b(19) - 0.12, d_cierre),
]
S.SIN_PUNCH = {d_yeso1, d_quien, d_gelatina, d_cartilago, d_unidas, d_yeso2, d_calcio, d_bulto, d_comen, d_nuevo}


def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    ev(T_ROMPE - 0.02, "crunch", 0.9, d=0.35)
    ev(T_ROMPE, "golpe", 0.5)
    ev(T_PEGA - 0.15, "pop", 0.35)
    ev(T_PEGA + 0.3, "clunk", 0.4)
    ev(T_COSE - 0.15, "pop", 0.35)
    ev(T_COSE + 0.25, "clunk", 0.4)
    ev(T_YESO1 - 0.35, "whoosh", 0.3)
    ev(T_YESO1, "plop", 0.45)
    ev(T_LISTO - 0.1, "pop", 0.35)
    ev(T_QUIEN - 0.1, "boing", 0.3)
    ev(T_TU - 0.1, "pop", 0.4)
    ev(T_VIVO - 0.1, "pop", 0.35)
    ev(T_SANGRE4 - 0.1, "plop", 0.35)
    ev(T_PARTE, "crunch", 0.4, d=0.2)
    ev(T_ESCAPA, "vertido", 0.3)
    ev(T_HORAS - 0.15, "pop", 0.35)
    for k in range(8):
        ev(T_HORAS + 0.1 + k * 0.08, "tick", 0.12, f=1300, d=0.03)
    ev(T_CUAJA, "boing", 0.25)
    ev(T_MOLDE, "clunk", 0.45)
    ev(T_LLEGAN - 0.2, "whoosh", 0.25)
    ev(T_CARTI - 0.1, "pop", 0.4)
    ev(T_NARIZ - 0.2, "pop", 0.35)
    ev(T_DOS - 0.15, "pop", 0.35)
    ev(T_UNIDAS - 0.1, "ding", 0.35)
    ev(T_DOBLA - 0.05, "boing", 0.4)
    ev(T_YESO2 - 0.4, "whoosh", 0.3)
    ev(T_YESO2, "plop", 0.45)
    ev(T_TUERZA - 0.1, "ding", 0.35)
    ev(b(11) - 0.1, "whoosh", 0.25)
    for k in range(6):
        ev(T_LLENAN + k * 0.22, "tick", 0.15, f=1500 + 60 * k, d=0.03)
    ev(T_CALCIO - 0.1, "pop", 0.4)
    ev(T_BULTO - 0.1, "pop", 0.35)
    ev(T_RARO - 0.1, "golpe", 0.45)
    ev(T_APARECEN - 0.15, "whoosh", 0.3)
    ev(T_COMEN, "clunk", 0.5)
    k = 0
    while T_MUERDEN + k * 0.3 < T_DESAP:
        ev(T_MUERDEN + k * 0.3, "crunch", 0.18, d=0.08)
        k += 1
    ev(T_ANOS - 0.1, "pop", 0.35)
    ev(T_SIN - 0.1, "ding", 0.4)
    ev(T_SIEMPRE - 0.1, "pop", 0.3)
    ev(T_TODO - 0.1, "pop", 0.35)
    ev(T_AUNQUE + 0.3, "ding", 0.3)
    ev(T_DIEZ - 0.15, "pop", 0.35)
    ev(T_DIEZ + 0.1, "subida", 0.3, d=max(0.6, T_NUEVO - T_DIEZ))
    ev(T_NUEVO, "clunk", 0.45)
    ev(T_SOLO - 0.05, "ding", 0.35)
    return E


S.eventos = eventos

if __name__ == "__main__":
    S.main()
