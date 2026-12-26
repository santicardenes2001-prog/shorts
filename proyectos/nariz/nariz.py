"""Short "Tápate un lado de la nariz" (26/12/2026).

Mundo: obra vial. La nariz es una montaña con dos túneles y dos obreros que se turnan. Celeste, hormigón y naranja de
obra. La apertura es una cara enorme que hace la prueba con el dedo, para copiarla mientras se mira.
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "comun"))
from escena import *  # noqa: E402,F401,F403

NARRACION = [
    "Tápate un lado de la nariz y respira.",                                                          # 0
    "Ahora prueba con el otro.",                                                                      # 1
    "Uno pasa mucho mejor, ¿no?",                                                                     # 2
    "Y no hace falta que estés resfriado.",                                                           # 3
    "Si repites la prueba dentro de unas horas, es probable que haya ganado el otro lado.",           # 4
    "Tu nariz hace turnos.",                                                                          # 5
    "Mientras un lado trabaja, el otro descansa.",                                                    # 6
    "Y después cambian, todo el día, sin avisarte.",                                                  # 7
    "Lo hace hinchándose:",                                                                           # 8
    "el lado que descansa se llena de sangre por dentro y casi cierra el paso.",                      # 9
    "Se cree que así ninguno de los dos se reseca, porque por ahí pasa aire todo el tiempo.",         # 10
    "Solo te das cuenta cuando te resfrías,",                                                         # 11
    "porque el lado que descansaba ya estaba angosto y ahora, además, está lleno de mocos.",          # 12
    "Por eso sientes que siempre se te tapa uno solo.",                                               # 13
    "De noche hasta puedes meterte en el turno.",                                                     # 14
    "Acuéstate de costado y, al rato, el lado de abajo se tapa y el de arriba se abre.",              # 15
    "Date vuelta y se invierte.",                                                                     # 16
    "Ahora mismo, uno de los dos está descansando.",                                                  # 17
    "Para saber cuál es…",                                                                            # 18
]
S = Corto(AQUI, NARRACION, cola=0.4, salida="tapate_un_lado_de_la_nariz.mp4", sub={"color_activa": "#FFB000"})
b, TOTAL = S.b, S.TOTAL

NAR, AMA, CEL, GRIS, PIEL, PIEL2, GUANTE = "#FF7A1A", "#FFC92E", "#5CC8F2", "#8A95A5", "#F4C09A", "#E39E74", "#FFC92E"
AIRE = "#FFFFFF"


def casco(col):
    def f(ctx):
        ctx.move_to(-84, -40)
        ctx.curve_to(-90, -140, 90, -140, 84, -40)
        ctx.close_path()
        rellena(ctx, hx(col), 7)
        elipse(ctx, 0, -40, 104, 15)
        rellena(ctx, hx(col), 7)
        caja(ctx, -13, -122, 26, 72, "#FFFFFF", 8, 5)
    return f


def chaleco(L):
    return {**L, "tiradores": "#F4FF61"}


IZQ = chaleco(look(remera=NAR, pantalon="#33415C", gorro=casco(AMA), pelo="#3A261C", zapato="#5C3A1E"))
DER = chaleco(look(remera="#2E9E6B", pantalon="#33415C", gorro=casco("#FFFFFF"), pelo="#1B1B1B", piel="#A9714B", barba="#1B1B1B", zapato="#5C3A1E"))


def flujo(ctx, x, y0, y1, w, fuerza, t, col=AIRE, sale_=False, borde=0):
    """Aire que entra (de y0 hacia y1); fuerza 0..1 cambia cantidad, largo y velocidad."""
    if fuerza <= .02:
        return
    n = int(3 + 9 * fuerza)
    for k, (dx, f, l_) in enumerate(azar(n, (-1, 1), (0, 1), (.7, 1.2), semilla=int(x) % 97 + 3)):
        q = (t * (.5 + 1.1 * fuerza) + f) % 1
        if sale_:
            q = 1 - q
        y = lerp(y0, y1, q)
        xx = x + dx * w * lerp(1.6, .35, q)
        largo = (40 + 110 * fuerza) * l_
        linea(ctx, [(xx, y), (x + dx * w * lerp(1.6, .35, max(0, q - .12)), y + largo)], col, 7 + 9 * fuerza, .95 * sin(pi * clamp(q * 1.1 + .05)), borde)


# ------------------------------------------------------------------ la cara que hace la prueba
def fondo_obra(ctx):
    degrade(ctx, 0, 0, W, H, "#5CC8F2", "#A9E4FA", "#5CC8F2")
    for k in range(-4, 16):
        ctx.move_to(k * 180, 0)
        ctx.line_to(k * 180 + 90, 0)
        ctx.line_to(k * 180 - 500, H)
        ctx.line_to(k * 180 - 590, H)
        ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, .14)
    ctx.fill()


def dedo(ctx, x, y, s, lado):
    """Índice que aprieta desde el costado `lado` (-1 izquierda, 1 derecha); la punta está en (x, y)."""
    with en(ctx, x, y, s):
        ctx.scale(lado, 1)
        caja(ctx, 330, 60, 420, 300, "#33415C", 60, 13)
        for k in range(3):
            caja(ctx, 150, 78 + k * 74, 190, 84, GUANTE, 42, 11)
        caja(ctx, 190, -40, 200, 330, GUANTE, 80, 11)
        ctx.rectangle(200, 90, 100, 190)
        ctx.set_source_rgb(*hx(GUANTE))
        ctx.fill()
        with en(ctx, 0, 0, 1, .16):
            caja(ctx, 0, -46, 330, 92, GUANTE, 46, 12)
            caja(ctx, 8, -26, 56, 46, "#FFF3B8", 22, 6)
        ctx.rectangle(215, -6, 90, 70)
        ctx.set_source_rgb(*hx(GUANTE))
        ctx.fill()


def carota(ctx, t, tapa=(0, 0), fuerza=(1, .2), ojos_="open", ceja=None, boca="smile", mira=(0, .8), hinchada=0.0, moco=(0, 0), roja=0.0):
    """Cara enorme. tapa / fuerza / moco: (izquierda, derecha de la pantalla)."""
    resp = sin(t * S.per(2.6))
    ctx.save()
    ctx.translate(0, 8 * resp)
    ctx.move_to(-60, 330)
    ctx.curve_to(100, 120, 980, 120, 1140, 330)
    ctx.line_to(1140, 1960)
    ctx.line_to(-60, 1960)
    ctx.close_path()
    rellena(ctx, hx(PIEL), 16)
    ctx.move_to(-80, 480)
    ctx.curve_to(60, 90, 1020, 90, 1160, 480)
    ctx.line_to(1160, -60)
    ctx.line_to(-80, -60)
    ctx.close_path()
    rellena(ctx, hx("#4A2A1C"), 16)
    for k in range(11):
        poli(ctx, [(k * 106 - 20, 236), (k * 106 + 70, 224), (k * 106 + 20, 330 + 24 * (k % 2))], "#4A2A1C", 1)
    carita(ctx, 540, 560, 420, 3.6, ojos=ojos_, boca="", ceja=ceja, look=mira)
    for sx in (-1, 1):
        elipse(ctx, 540 + sx * 400, 860, 100, 60)
        ctx.set_source_rgba(1, .45, .4, .28 + .3 * roja)
        ctx.fill()
    # nariz
    apr = (tapa[0], tapa[1])
    ctx.move_to(440, 560)
    ctx.curve_to(430, 740, 350 + 50 * apr[0], 800, 260 + 74 * apr[0], 920)
    ctx.curve_to(210 + 100 * apr[0], 1060, 330 + 40 * apr[0], 1130, 430, 1104)
    ctx.curve_to(480, 1150, 600, 1150, 650, 1104)
    ctx.curve_to(750 - 40 * apr[1], 1130, 870 - 100 * apr[1], 1060, 820 - 74 * apr[1], 920)
    ctx.curve_to(730 - 50 * apr[1], 800, 650, 740, 640, 560)
    c = tuple(lerp(a, d, roja) for a, d in zip(hx("#F0B086"), hx("#F2706A")))
    ctx.set_source_rgb(*c)
    ctx.fill_preserve()
    trazo(ctx, INK, 15)
    ctx.move_to(500, 640)
    ctx.curve_to(480, 800, 470, 880, 500, 960)
    trazo(ctx, hx("#FFDDC2"), 26, .8)
    for k, x in enumerate((400, 680)):
        a = 1 - .82 * apr[k]
        elipse(ctx, x + (50 * apr[0] if k == 0 else -50 * apr[1]), 1040, 74 * a, 46 * (1 - .3 * apr[k]))
        rellena(ctx, hx("#6B2B22"), 11)
        if moco[k] > .02:
            g = moco[k]
            ctx.move_to(x - 62, 1036)
            ctx.curve_to(x - 60, 1080 + 150 * g, x - 10, 1090 + (230 + 30 * sin(t * 3)) * g, x, 1090 + (240 + 30 * sin(t * 3)) * g)
            ctx.curve_to(x + 14, 1090 + 200 * g, x + 60, 1080 + 120 * g, x + 62, 1036)
            ctx.close_path()
            rellena(ctx, hx("#B6D957"), 10)
    # boca
    if boca == "smile":
        ctx.move_to(420, 1290)
        ctx.curve_to(480, 1350, 600, 1350, 660, 1290)
        trazo(ctx, INK, 18)
    elif boca == "o":
        elipse(ctx, 540, 1310, 58, 46 + 14 * resp)
        rellena(ctx, hx("#6B2B22"), 12)
    else:
        ctx.move_to(430, 1316)
        ctx.curve_to(480, 1286, 600, 1340, 650, 1306)
        trazo(ctx, INK, 18)
    ctx.restore()
    for k, x in enumerate((400, 680)):
        f = fuerza[k] * (1 - apr[k])
        flujo(ctx, x, 1800, 1050, 90, f, t, "#D8F6FF", borde=4)


TPR, TOT, TMJ = b(1, "prueba"), b(1, "otro"), b(2, "mejor")


def d_prueba(ctx, u):
    fijo(ctx, "obra", fondo_obra)
    camb = prog(u, TPR - .25, .45, "inout")
    izq = 1 - prog(u, TPR - .3, .2)      # primero tapa la izquierda
    der = prog(u, TPR + .1, .2)
    suelta = prog(u, b(2) + .55, .3)
    der *= 1 - suelta
    if u < -.35:
        izq = prog(u, -.7, .3)
    ojos_ = "closed" if .8 < u < TPR - .3 else ("wide" if der > .5 and u > TOT else "open")
    carota(ctx, u, (izq, der), (.12, 1.0), ojos_, "up" if u > TMJ - .3 else None, "smile" if u < TOT or u > TMJ else "wavy", (.4 * sin(u * S.per(1.3)), .8))
    if izq > .02:
        dedo(ctx, lerp(60, 336, izq), 1010, 1.0, -1)
    if der > .02:
        dedo(ctx, lerp(1020, 744, der), 1010, 1.0, 1)
    _ = camb
    if u > b(0, "respira") - .15 and u < TPR - .2:
        with en(ctx, 860, 1400, pop(u, b(0, "respira") - .15), .05):
            cartel(ctx, "PASA BIEN", 0, 0, 74, box=hx("#7BE495"))
    if u > TOT - .1 and u < b(2) + .5:
        with en(ctx, 240, 1400, pop(u, TOT - .1), -.05):
            cartel(ctx, "¿Y ESTE?", 0, 0, 78, box=hx("#FF8A80"))
    if u > TMJ - .3:                     # comparación
        q = prog(u, TMJ - .3, .4, "out")
        for x, v, c in ((130, .22, "#FF8A80"), (950, 1.0, "#7BE495")):
            caja(ctx, x - 50, 420, 100, 480, "#2B3A4A", 26, 11)
            h_ = 456 * v * q * (1 + .03 * sin(u * 12))
            caja(ctx, x - 38, 888 - h_, 76, h_, c, 18, 5)
        tilde(ctx, 950, 360, 1.3 * pop(u, TMJ))
    elif u < 1.2 and u > -.2:
        with en(ctx, 540, 190, 1 + .03 * sin(u * 8)):
            texto(ctx, "PRUÉBALO AHORA", 0, 0, 104, fill=hx(AMA), sw=16)


# ------------------------------------------------------------------ no estás resfriado / cambia el ganador
def d_sano(ctx, t):
    fijo(ctx, "obra", fondo_obra)
    tr = b(3, "resfriado")
    for k in range(14):
        a = k * TAU / 14 + t * .3
        ctx.move_to(540, 820)
        ctx.arc(540, 820, 1500, a, a + pi / 14)
        ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, .18)
    ctx.fill()
    j = abs(sin(t * 7))
    persona(ctx, 540, 1130 - 22 * j, 1.7, look(remera=AMA, pelo="#4A2A1C"), md=(136, -226), mi=(-136, -226), ojos="happy", boca="grin", rubor=True)
    for k, (x, y, r) in enumerate(((190, 560, -.1), (890, 560, .1))):
        t0 = b(3) + .1 + k * .25
        with en(ctx, x, y, 1.15 * pop(t, t0), r + .05 * sin(t * 5 + k)):
            if k == 0:                   # pañuelos
                caja(ctx, -110, -40, 220, 140, CEL, 16, 11)
                poli(ctx, [(-50, -40), (-70, -130), (-10, -100), (30, -150), (60, -40)], "#FFFFFF", 9)
            else:                        # termómetro
                caja(ctx, -28, -150, 56, 210, "#FFFFFF", 28, 10)
                bola(ctx, 0, 80, 50, "#E63946", 10)
                caja(ctx, -11, -60, 22, 130, "#E63946", 10, .01)
        if t > tr - .1 + k * .12:
            cruz_roja(ctx, x, y, 1.0 * pop(t, tr - .1 + k * .12, .2))
    kartel(ctx, "SIN RESFRÍO", 540, 230, 104, t, tr - .15, box=hx("#7BE495"))


def d_horas(ctx, t):
    th, tg, to = b(4, "horas"), b(4, "ganado"), b(4, "otro")
    degrade(ctx, 0, 0, W, H, "#1F2F46", "#33507A")
    v = prog(t, th - .5, tg - th + .3, "inout")
    # cielo que da la vuelta detrás del reloj
    with en(ctx, 540, 560, 1, v * TAU):
        bola(ctx, 0, -420, 74, AMA, 9)
        bola(ctx, 0, 420, 66, "#EDEFFF", 9)
    bola(ctx, 540, 560, 270, "#FFFFFF", 20)
    for k in range(12):
        a = k * TAU / 12
        linea(ctx, [(540 + 210 * cos(a), 560 + 210 * sin(a)), (540 + 238 * cos(a), 560 + 238 * sin(a))], INK, 12)
    a = v * TAU * 3 + (t - b(4)) * .1
    linea(ctx, [(540, 560), (540 + 190 * sin(a), 560 - 190 * cos(a))], NAR, 16)
    a2 = v * TAU * .25
    linea(ctx, [(540, 560), (540 + 125 * sin(a2), 560 - 125 * cos(a2))], INK, 24)
    bola(ctx, 540, 560, 22, NAR, 6)
    # marcador
    caja(ctx, 90, 960, 900, 390, "#10192A", 34, 16)
    texto(ctx, "IZQUIERDO", 310, 1030, 60, stroke=None)
    texto(ctx, "DERECHO", 770, 1030, 60, stroke=None)
    q = prog(t, tg - .2, .5)
    for x, g in ((310, q), (770, 1 - q)):
        c = tuple(lerp(p, r, g) for p, r in zip(hx("#FF8A80"), hx("#7BE495")))
        caja(ctx, x - 170, 1090, 340, 90, "#2B3A4A", 20, 7)
        caja(ctx, x - 170, 1090, max(50, 340 * lerp(.2, 1, g)), 90, c, 20, 7)
        if g > .5:
            texto(ctx, "GANA", x, 1268, 100, fill=hx("#7BE495"), stroke=None)
        else:
            texto(ctx, "PIERDE", x, 1268, 74, fill=hx("#8A95A5"), stroke=None)
    if t > to - .1:
        destello(ctx, 310, 1140, 260, t, to - .1, .5)


# ------------------------------------------------------------------ la montaña-nariz con dos túneles
def montana(ctx):
    degrade(ctx, 0, 0, W, 1300, "#5CC8F2", "#D5F2FD")
    for x, r in ((60, 330), (1010, 360)):
        elipse(ctx, x, 1290, r, 190)
        rellena(ctx, hx("#8CC96B"), 10)
    ctx.move_to(-40, 1300)
    ctx.curve_to(60, 1120, 110, 1000, 230, 880)
    ctx.curve_to(380, 720, 400, 400, 540, 330)
    ctx.curve_to(680, 400, 700, 720, 850, 880)
    ctx.curve_to(970, 1000, 1020, 1120, 1120, 1300)
    ctx.close_path()
    rellena(ctx, hx("#F0B086"), 17)
    ctx.move_to(500, 460)
    ctx.curve_to(470, 640, 450, 760, 400, 850)
    trazo(ctx, hx("#FFDDC2"), 30, .9)
    for (x, y) in ((330, 900), (760, 880), (560, 700), (640, 560)):
        ctx.move_to(x, y)
        ctx.curve_to(x + 14, y + 12, x + 30, y + 12, x + 44, y)
        trazo(ctx, hx("#C98358"), 9)
    degrade(ctx, 0, 1290, W, 630, "#6D7684", "#3C434E")
    linea(ctx, [(0, 1290), (W, 1290)], INK, 14)
    for x in (300, 780):
        poli(ctx, [(x - 120, 1300), (x + 120, 1300), (x + 210, 1920), (x - 210, 1920)], "#59626F", 5)
        for k in range(5):
            caja(ctx, x - 9 - k, 1340 + k * 110, 18 + 2 * k, 56, "#FFFFFF", 4, .01)


def tunel(ctx, x, y, abre, t, w=165):
    """Boca de túnel; abre 1 = libre, 0 = casi cerrada por paredes infladas."""
    def boca(k, col, b_=0):
        ctx.move_to(x - w * k, y)
        ctx.curve_to(x - w * k, y - 330 * k, x + w * k, y - 330 * k, x + w * k, y)
        ctx.close_path()
        rellena(ctx, hx(col), b_ or 11)
    boca(1.22, GRIS)
    for k in range(9):
        a = pi + (k + .5) * pi / 9
        linea(ctx, [(x + w * 1.02 * cos(a), y + 245 * sin(a)), (x + w * 1.2 * cos(a), y + 290 * sin(a))], "#5C6675", 8)
    boca(1.0, "#2A1512")
    ctx.save()
    ctx.move_to(x - w, y)
    ctx.curve_to(x - w, y - 330, x + w, y - 330, x + w, y)
    ctx.close_path()
    ctx.clip()
    luz(ctx, x, y - 60, 150, "#FFD9A0", .5 * abre)
    inf = 1 - abre
    lat = 1 + .03 * sin(t * 7) * inf
    for dx, dy, rr, c in ((-88, -58, 82, "#FF6B5E"), (86, -48, 78, "#FF8A6B"), (6, -168, 74, "#FF6B5E")):
        k = inf * lat
        if k > .13:
            bola(ctx, x + dx, y + dy, rr * k, c, 9)
            bola(ctx, x + dx - 24 * k, y + dy - 26 * k, 13 * k, "#FFD0C4", .01)
    ctx.restore()
    boca_ = None
    _ = boca_


TTR, TDE = b(6, "trabaja"), b(6, "descansa")
TCA = b(7, "cambian")
CAMB = [TCA - .1, b(7, "todo") - .05, b(7, "dia") + .15]


def turno(t):
    """0 = trabaja el izquierdo; 1 = trabaja el derecho."""
    v = 0.0
    for k, x in enumerate(CAMB):
        v = lerp(v, (k + 1) % 2, prog(t, x, .3))
    return v


def obrero(ctx, x, y, s, t, L, trabaja, sx):
    """Trabaja: empuja aire con un ventilador. Descansa: reposera y zzz."""
    if trabaja > .5:
        f = t * 16
        persona(ctx, x + 8 * sin(f), y, s, L, md=(96, -40 + 26 * sin(f)), mi=(70, -80 + 26 * sin(f)) if sx > 0 else (-96, -60 - 26 * sin(f)), pd=(54, 184), pi_=(-54, 184), ojos="open", boca="grin", ceja="angry", inclina=.06 * sin(f))
        with en(ctx, x + 120 * s, y + 130 * s, s):   # compresor
            caja(ctx, -56, -76, 130, 120, AMA, 14, 9)
            with en(ctx, 8, -16, 1, t * 14):
                for k in range(4):
                    with en(ctx, 0, 0, 1, k * pi / 2):
                        elipse(ctx, 0, -24, 11, 24)
                        rellena(ctx, hx("#FFFFFF"), 5)
            for dx in (-34, 46):
                bola(ctx, dx, 52, 16, INK, 2)
    else:
        poli(ctx, [(x - 130 * s, y + 60 * s), (x + 10 * s, y + 120 * s), (x + 150 * s, y + 120 * s), (x + 150 * s, y + 146 * s), (x, y + 146 * s), (x - 142 * s, y + 86 * s)], "#FFFFFF", 9)
        for dx in (-70, 110):
            linea(ctx, [(x + dx * s, y + 130 * s), (x + (dx + 16) * s, y + 210 * s)], "#8A5A34", 13, borde=5)
        persona(ctx, x + 6 * s, y + 88 * s, s, L, inclina=-.62, md=(20, -100), mi=(-60, -50), **sentado(1.15), ojos="closed", boca="o" if sin(t * 3 + sx) > 0 else "smile", cabeza=.10 * sin(t * 1.5))
        for k in range(3):
            q = (t * .55 + k / 3) % 1
            texto(ctx, "z", x - 40 * s + 110 * q, y - 250 * s - 190 * q, 60 + 50 * q, alpha=1 - q)


def d_turnos(ctx, t):
    v = turno(t)
    fijo(ctx, "montana", montana)
    # el día pasa por el cielo
    if t > b(7) - .1:
        q = clamp((t - b(7)) / (b(8) - b(7)))
        n = .5 - .5 * cos(q * TAU * 2)
        a = pi + (q * 2 % 1) * pi
        bola(ctx, 540 + 480 * cos(a), 420 + 330 * sin(a), 66, AMA if n < .5 else "#EDEFFF", 9)
        ctx.set_source_rgba(.05, .08, .3, .45 * n)
        ctx.paint()
    zi, zd = 1 - v, v
    tunel(ctx, 300, 1292, lerp(.12, 1, zi), t)
    tunel(ctx, 780, 1292, lerp(.12, 1, zd), t + 1)
    flujo(ctx, 300, 1750, 1130, 90, lerp(.05, 1, zi), t)
    flujo(ctx, 780, 1750, 1130, 90, lerp(.05, 1, zd), t + 2)
    e = prog(t, b(5) + .1, .4, "out")
    if t > b(5):
        obrero(ctx, lerp(-300, 236, e), 1190, .98, t, IZQ, 1 if t < b(6) - .1 else zi, -1)
        obrero(ctx, lerp(1380, 790, e), 1190, .98, t + .7, DER, 0 if v < .5 else 1, 1)
    for k, x in enumerate(CAMB):
        if x < t < x + .5:
            with en(ctx, 540, 640, pop(t, x, .15) * sale(t, x + .35, .15)):
                texto(ctx, "¡PIII!", 0, 0, 130, fill=hx(AMA), sw=16)
    kartel(ctx, "HACE TURNOS", 540, 215, 116, t, b(5, "turnos") - .15, t1=b(6) - .1, box=hx(AMA))
    kartel(ctx, "TRABAJA", 262, 760, 70, t, TTR - .1, t1=b(7) - .1, box=hx("#7BE495"))
    kartel(ctx, "DESCANSA", 818, 760, 70, t, TDE - .1, t1=b(7) - .1, box=hx("#FF8A80"))
    kartel(ctx, "SIN AVISARTE", 540, 215, 96, t, b(7, "avisarte") - .15, box=BLANCO)


# ------------------------------------------------------------------ adentro del túnel: se infla con sangre
def ladrillo(ctx):
    degrade(ctx, 0, 0, W, H, "#B5484F", "#7A2430")
    for y in range(0, H, 90):
        for x in range(-60, W, 180):
            rrect(ctx, x + (90 if (y // 90) % 2 else 0), y + 4, 172, 82, 12)
            ctx.set_source_rgba(1, .6, .55, .16)
            ctx.fill()


THI, TSAN, TCIE = b(8, "hinchandose"), b(9, "sangre"), b(9, "cierra")


def glob(ctx, x, y, s, t):
    with en(ctx, x, y, s, .15 * sin(t * 6)):
        elipse(ctx, 0, 0, 44, 36)
        rellena(ctx, hx("#E63946"), 7)
        elipse(ctx, 0, 0, 20, 14)
        ctx.set_source_rgb(*hx("#B71C2C"))
        ctx.fill()


def d_infla(ctx, t):
    fijo(ctx, "ladrillo", ladrillo)
    inf = .25 * prog(t, THI - .15, .5) + .75 * prog(t, TSAN - .2, TCIE + .2 - TSAN)
    lat = .02 * sin(t * 8)
    # paso de aire al medio
    ctx.rectangle(230, -20, 620, H + 40)
    ctx.set_source_rgb(*hx("#2A1512"))
    ctx.fill()
    luz(ctx, 540, 850, 700, "#FFE3B8", .35)
    for k in range(int(12 - 9 * inf)):   # aire
        q = (t * (1.5 - .8 * inf) + k * .137) % 1
        x = 540 + (300 * (1 - inf) + 10) * sin(k * 2.4)
        linea(ctx, [(x, 1950 - 2100 * q), (x, 1950 - 2100 * q + 150)], AIRE, 16 - 6 * inf, .85)
    for sx in (-1, 1):                   # caños de sangre y globos que se inflan
        for j in range(4):
            y = 330 + j * 370 + (185 if sx > 0 else 0)
            ctx.move_to(540 + sx * 620, y - 60)
            ctx.curve_to(540 + sx * 520, y - 60, 540 + sx * 440, y, 540 + sx * 330, y)
            trazo(ctx, INK, 66)
            ctx.move_to(540 + sx * 620, y - 60)
            ctx.curve_to(540 + sx * 520, y - 60, 540 + sx * 440, y, 540 + sx * 330, y)
            trazo(ctx, hx("#8E1B2C"), 46)
            if t > TSAN - .4:
                for m in range(3):
                    q = (t * 1.3 + m / 3 + j * .2) % 1
                    glob(ctx, lerp(540 + sx * 610, 540 + sx * 340, q), lerp(y - 60, y, q), .62, t + m)
    for sx in (-1, 1):
        for j in range(4):
            y = 330 + j * 370 + (185 if sx > 0 else 0)
            rr = lerp(46, 212, inf) * (1 + lat * (1 if j % 2 else -1) * 1.5)
            x = 540 + sx * (330 - rr * .62)
            bola(ctx, x, y, rr, ("#FF6B5E", "#FF8A6B")[(j + (sx > 0)) % 2], 14)
            bola(ctx, x - rr * .4, y - rr * .45, rr * .16, "#FFD6CC", .01)
            carita(ctx, x, y - rr * .05, rr * .5, rr / 130, ojos="closed", boca="o" if sin(t * 3 + j) > .4 else "smile", dy_boca=rr * .32)
    # el que descansa, con el inflador
    s_ = abs(sin(t * 7))
    if inf < .3:
        with en(ctx, 540, 1230, 1):
            caja(ctx, -34, -20, 68, 170, AMA, 14, 11)
            linea(ctx, [(0, -20), (0, -110 + 60 * s_)], GRIS, 16, borde=5)
            linea(ctx, [(-60, -110 + 60 * s_), (60, -110 + 60 * s_)], INK, 22)
    kartel(ctx, "SE HINCHA", 540, 230, 120, t, THI - .15, t1=TSAN - .2, box=hx(AMA))
    kartel(ctx, "SANGRE", 540, 230, 120, t, TSAN - .1, t1=TCIE - .15, box=hx("#E63946"), fg=BLANCO)
    kartel(ctx, "CASI CERRADO", 540, 230, 104, t, TCIE - .1, box=BLANCO)


# ------------------------------------------------------------------ para que no se reseque
TRS = b(10, "reseca")


def d_reseca(ctx, t):
    degrade(ctx, 0, 0, W, H, "#D5F2FD", "#A9E4FA")
    ta = b(10, "aire")
    for k in range(2):
        x = 280 + k * 520
        rrect(ctx, x - 230, 330, 460, 1030, 200)
        rellena(ctx, hx(GRIS), 15)
        rrect(ctx, x - 190, 370, 380, 960, 170)
        ctx.save()
        ctx.clip()
        seca = (1 - prog(t, b(10) + .3, 2.0)) if k else prog(t, ta - .4, 1.5)
        degrade(ctx, x - 200, 360, 400, 990, *[tuple(lerp(a, c, seca) for a, c in zip(hx(p), hx(q))) for p, q in (("#F28A8F", "#E8B27A"), ("#D9565F", "#C98A4E"))])
        if k == 0:                       # el que trabaja: viento sin parar
            for m in range(9):
                q = (t * 1.6 + m * .13) % 1
                xx = x + 130 * sin(m * 2.4)
                linea(ctx, [(xx, 1400 - 1100 * q), (xx, 1400 - 1100 * q + 130)], AIRE, 14, .9)
            for (dx, dy, a) in azar(int(16 * seca), (-150, 150), (430, 1290), (-1, 1), semilla=5):
                linea(ctx, [(x + dx, dy), (x + dx + 34 * a, dy + 36), (x + dx + 10, dy + 80)], "#7D4A1E", 8, seca)
        else:                            # el que descansa: se moja otra vez
            for (dx, f, r) in azar(18, (-160, 160), (0, 1), (12, 24), semilla=7):
                q = (t * .6 + f) % 1
                with en(ctx, x + dx, 380 + 960 * q, r / 24):
                    ctx.move_to(0, -34)
                    ctx.curve_to(14, -8, 26, 6, 24, 18)
                    ctx.arc(0, 16, 24, 0, pi)
                    ctx.curve_to(-26, 6, -14, -8, 0, -34)
                    ctx.close_path()
                    rellena(ctx, hx(CEL), 6)
        ctx.restore()
        ctx.new_path()
        rrect(ctx, x - 190, 370, 380, 960, 170)
        trazo(ctx, INK, 13)
    f = t * 15
    persona(ctx, 262, 1180, .95, IZQ, md=(96, -40 + 26 * sin(f)), mi=(-90, -50 - 26 * sin(f)), ojos="closed" if t > ta - .2 else "open", boca="wavy" if t > ta - .2 else "grin", ceja="worried" if t > ta - .2 else None)
    persona(ctx, 800, 1180, .95, DER, md=(70, -224), mi=(-90, 0), ojos="happy", boca="smile", rubor=True, en_mano=lambda c, k: (linea(c, [(0, 0), (0, -70)], "#8A5A34", 11, borde=4), poli(c, [(-110, -70), (110, -70), (0, -150)], CEL, 9)) if k == "d" else None)
    kartel(ctx, "TRABAJA: SE SECA", 280, 250, 52, t, TRS - .6, box=hx("#E8B27A"))
    kartel(ctx, "DESCANSA: SE MOJA", 800, 250, 50, t, TRS - .2, box=hx(CEL))


# ------------------------------------------------------------------ resfrío: el angosto se llena de moco
TRF, TANG, TMO = b(11, "resfrias"), b(12, "angosto"), b(12, "mocos")


def d_resfrio(ctx, t):
    fijo(ctx, "montana", montana)
    if t > TRF - .3:
        ctx.set_source_rgba(.45, .55, .1, .20 * prog(t, TRF - .3, .4))
        ctx.paint()
    tunel(ctx, 300, 1292, 1, t)
    tunel(ctx, 780, 1292, .12, t)
    mo = prog(t, b(12, "ademas") - .1, 1.0)
    flujo(ctx, 300, 1750, 1130, 90, .8, t)
    # autos-aire: de un lado pasan, del otro hay embotellamiento
    for k in range(3):
        q = (t * .7 + k / 3) % 1
        s_ = lerp(1.3, .35, q)
        auto(ctx, 300, lerp(1950, 1270, q), s_, (CEL, AMA, "#FFFFFF")[k], ("open", "smile"))
    if t > b(12):
        for k in range(4):
            y = (1420, 1510, 1620, 1750)[k]
            auto(ctx, 780 + 14 * sin(t * 30 + k) * .3, y, (.62, .78, .96, 1.2)[k], ("#FF8A80", CEL, AMA, "#FFFFFF")[k], ("wide", "wavy"))
    if mo > .01:                         # moco que chorrea de la boca del túnel
        ctx.move_to(612, 1292)
        ctx.curve_to(610, 1292 - 330 * mo, 950, 1292 - 330 * mo, 948, 1292)
        for k in range(6, -1, -1):
            xx = 612 + k * 56
            ctx.curve_to(xx + 40, 1292 + (60 + 60 * ((k * 5) % 3)) * mo + 9 * sin(t * 3 + k), xx + 10, 1292 + (60 + 60 * ((k * 5) % 3)) * mo + 9 * sin(t * 3 + k), xx, 1296)
        ctx.close_path()
        rellena(ctx, hx("#B6D957"), 12)
        for (dx, dy, r) in ((-90, -80, 24), (40, -130, 32), (90, -50, 20), (-20, -40, 16)):
            bola(ctx, 780 + dx, 1292 + dy * mo, r * mo, "#D8F08A", 5)
        carita(ctx, 780, 1210, 70, 1.05 * mo + .01, ojos="open", boca="grin", ceja="angry")
    if t > TRF - .3:                     # bichitos del resfrío
        for k in range(7):
            q = clamp((t - TRF + .3 - k * .08) / .6)
            a = k * .9
            x, y = lerp(540 + 900 * cos(a), 540 + 330 * cos(a + t * .4), ease(q, "out")), lerp(-200, 560 + 200 * sin(a + t * .6), ease(q, "out"))
            with en(ctx, x, y, .8, t + k):
                for j in range(8):
                    an = j * TAU / 8
                    linea(ctx, [(34 * cos(an), 34 * sin(an)), (58 * cos(an), 58 * sin(an))], "#7FA32E", 10, borde=4)
                bola(ctx, 0, 0, 40, "#A5CF45", 8)
            carita(ctx, x, y - 6, 28, .5, ojos="open", boca="grin", ceja="angry")
    kartel(ctx, "RESFRÍO", 540, 215, 130, t, TRF - .2, t1=b(12) - .1, box=hx("#B6D957"))
    kartel(ctx, "YA ESTABA ANGOSTO", 540, 215, 80, t, TANG - .3, t1=b(12, "ademas") - .15, box=hx("#FF8A80"))
    kartel(ctx, "+ MOCOS", 540, 215, 130, t, TMO - .3, box=hx("#B6D957"))


def auto(ctx, x, y, s, col, cara):
    with en(ctx, x, y, s):
        poli(ctx, [(-60, -80), (-44, -136), (44, -136), (60, -80)], "#BFEFFF", 8)
        caja(ctx, -84, -84, 168, 74, col, 22, 9)
        for sx in (-1, 1):
            caja(ctx, sx * 62 - 16, -18, 32, 30, INK, 8, 3)
        carita(ctx, 0, -56, 62, .62, ojos=cara[0], boca=cara[1], dy_boca=24)


def d_unosolo(ctx, t):
    fijo(ctx, "obra", fondo_obra)
    to = b(13, "tapa")
    g = prog(t, b(13), .6)
    carota(ctx, t, (0, 0), (.9, .03), "closed" if sin(t * 2.4) > .75 else "open", "worried", "wavy", (.8, .8), moco=(0, .55 * g), roja=.8)
    kartel(ctx, "ESTE: BIEN", 230, 300, 66, t, b(13, "sientes") - .1, box=hx("#7BE495"), rot=-4)
    if t > to - .1:
        kartel(ctx, "ESTE: TAPADO", 810, 300, 66, t, to - .1, box=hx("#FF8A80"), rot=4)
        linea(ctx, [(850, 360), (740, 900)], "#FF8A80", 18, .9 * prog(t, to - .1, .2), 6)


# ------------------------------------------------------------------ de noche: la gravedad decide
TAC, TAB, TAR = b(15, "costado"), b(15, "abajo"), b(15, "arriba")
TDV = b(16, "vuelta")


def noche(ctx):
    degrade(ctx, 0, 0, W, H, "#111B3D", "#24366E")
    for (x, y, r) in azar(50, (0, W), (0, 700), (2, 6), semilla=9):
        bola(ctx, x, y, r, "#FFFFFF", .01)
    bola(ctx, 880, 230, 84, "#F4F1DE", 9)
    caja(ctx, -40, 1030, W + 80, 380, "#EDEFFF", 90, 16)
    caja(ctx, -40, 1290, W + 80, 700, "#3E63C9", 30, 14)
    for x in range(0, W, 180):
        linea(ctx, [(x, 1300), (x, 1920)], "#5478DE", 26)


def d_noche(ctx, t):
    """Cabeza acostada de costado, con la nariz en corte: arriba un túnel, abajo el otro."""
    fijo(ctx, "noche", noche)
    gira = prog(t, TDV - .15, .6)        # se da vuelta: la cabeza rueda
    tap = prog(t, TAB - .1, .8)
    ab = prog(t, TAR - .3, .5)
    cae = prog(t, b(15) - .1, .6, "inout")
    if t < b(15) - .1:
        ang = 0.0
    else:
        ang = lerp(0, -pi / 2, cae)
    ang = lerp(ang, pi / 2, gira) if t > TDV - .15 else ang
    y = lerp(700, 800, cae) - 190 * sin(pi * gira)
    # apertura de cada lado de la cara: izq (pantalla, de pie) y der
    # acostado con -90°: la izquierda de la cara queda abajo
    if t < TDV - .15:
        ai, ad = lerp(.55, .1, tap), lerp(.55, 1, ab)
    else:
        q = prog(t, TDV + .25, .7)
        ai, ad = lerp(.1, 1, q), lerp(1, .1, q)
    r = 330
    with en(ctx, 540, y, 1.0, ang):
        for sx in (-1, 1):
            elipse(ctx, sx * r, 20, 52, 76)
            rellena(ctx, hx(PIEL), 13)
        ctx.arc(0, 0, r, 0, TAU)
        rellena(ctx, hx(PIEL), 16)
        ctx.move_to(-r - 6, -30)
        ctx.curve_to(-r - 20, -r * 1.3, r + 20, -r * 1.3, r + 6, -30)
        ctx.curve_to(r * .8, -210, -r * .8, -210, -r - 6, -30)
        rellena(ctx, hx("#4A2A1C"), 14)
        carita(ctx, 0, -86, 300, 1.9, ojos="closed", boca="")
        ctx.move_to(-46, 250)
        ctx.curve_to(-20, 274, 20, 274, 46, 250)
        trazo(ctx, INK, 13)
        # nariz en corte, dos conductos
        ctx.move_to(-60, -110)
        ctx.curve_to(-70, 0, -200, 60, -190, 150)
        ctx.curve_to(-180, 226, -60, 226, 0, 200)
        ctx.curve_to(60, 226, 180, 226, 190, 150)
        ctx.curve_to(200, 60, 70, 0, 60, -110)
        ctx.close_path()
        rellena(ctx, hx("#F0B086"), 13)
        for sx, a in ((-1, ai), (1, ad)):
            elipse(ctx, sx * 92, 136, 66, 46)
            rellena(ctx, hx("#4A1C18"), 11)
            if a < .5:                   # globo que tapa
                bola(ctx, sx * 92, 136, 60 * clamp(1.15 - a), "#FF6B5E", 8, 42 * clamp(1.15 - a))
                bola(ctx, sx * 92 - 20, 122, 9, "#FFD6CC", .01)
            for k in range(4):           # aire que pasa por el lado libre
                q = (t * 1.3 + k / 4) % 1
                if a > .4:
                    linea(ctx, [(sx * (92 + 26 * (k - 1.5) * .8), lerp(470, 170, q)), (sx * (92 + 26 * (k - 1.5) * .8), lerp(470, 170, q) + 56)], "#7FDBFF", 13, a * sin(pi * q), 4)
    # sangre que baja con la gravedad
    if t > b(15, "rato") - .1:
        for k, (dx, f) in enumerate(azar(9, (-150, 150), (0, 1), semilla=4)):
            q = (t * .9 + f) % 1
            glob(ctx, 540 + dx + 330 * (1 if gira < .5 else -1) * 0, lerp(y - 150, y + 170, q), .5 * sin(pi * q), t + k)
    kartel(ctx, "TU TURNO", 330, 250, 90, t, b(14, "turno") - .5, t1=b(15) - .1, box=hx(AMA))
    kartel(ctx, "ARRIBA: ABIERTO", 540, 330, 72, t, TAR - .1 if t < TDV else TDV + .5, t1=TDV - .2 if t < TDV else None, box=hx("#7BE495"))
    kartel(ctx, "ABAJO: TAPADO", 540, 1225, 72, t, TAB - .05 if t < TDV else TDV + .3, t1=TDV - .2 if t < TDV else None, box=hx("#FF8A80"))
    if t > TDV - .15 and t < TDV + .5:
        with en(ctx, 540, 330, pop(t, TDV - .15, .2)):
            texto(ctx, "¡MEDIA VUELTA!", 0, 0, 120, fill=hx(AMA), sw=16)
    if ang and gira in (0, 1):
        for k in range(3):
            q = (t * .5 + k / 3) % 1
            texto(ctx, "z", 850 + 90 * q, 600 - 220 * q, 60 + 50 * q, alpha=1 - q)


# ------------------------------------------------------------------ ¿cuál de los dos?
def d_cual(ctx, t):
    fijo(ctx, "montana", montana)
    td = b(17, "descansando")
    for k, x in enumerate((300, 780)):
        tunel(ctx, x, 1292, 1, t)
        # persianas bajas: no se ve quién duerme
        with en(ctx, x, 1292, 1):
            ctx.move_to(-165, 0)
            ctx.curve_to(-165, -330, 165, -330, 165, 0)
            ctx.close_path()
            ctx.save()
            ctx.clip()
            for j in range(9):
                caja(ctx, -170, -270 + j * 32, 340, 30, ("#C5CCD6", "#AEB7C4")[j % 2], 3, 5)
            ctx.restore()
        signo(ctx, "?", x, 1150, 220, t, b(17) + .1 + k * .2, col=hx(AMA))
    lado = int(t * 3) % 2
    persona(ctx, 540, 1215, 1.15, look(remera=AMA, pelo="#4A2A1C"), md=(120, -120 if lado else 0), mi=(-120, -120 if not lado else 0), mira=(1 if lado else -1, 0), cara=.5 if lado else -.5, ojos="open", ceja="up", boca="o")
    for k in range(3):                   # ronquido que no se sabe de dónde sale
        q = (t * .6 + k / 3) % 1
        texto(ctx, "z", 540 + 260 * sin(q * 7 + k * 2), 900 - 380 * q, 90 + 50 * q, alpha=1 - q)
    kartel(ctx, "UNO ESTÁ DURMIENDO", 540, 215, 78, t, td - .15, box=hx(AMA))


def d_fin(ctx, t):
    d_prueba(ctx, t - TOTAL)


S.ESCENAS = [
    (0.0, d_prueba, "corte", 0),
    (b(3) - .1, d_sano, "iris", .4),
    (b(4) - .1, d_horas, "arriba", .35),
    (b(5) - .1, d_turnos, "sale", .4),
    (b(8) - .1, d_infla, "entra", .45),
    (b(10) - .1, d_reseca, "izq", .35),
    (b(11) - .1, d_resfrio, "abajo", .35),
    (b(13) - .1, d_unosolo, "entra", .4),
    (b(14) - .1, d_noche, "fundido", .4),
    (b(17) - .1, d_cual, "arriba", .35),
    (b(18) - .05, d_fin, "entra", .4),
]


def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    ev(.05, "plop", .4)
    ev(b(0, "respira") - .1, "siseo", .55, d=1.0)
    ev(TPR - .3, "whoosh_suave", .3)
    ev(TPR + .2, "plop", .4)
    ev(TOT, "siseo", .18, d=.8)
    ev(TMJ, "ding", .45)
    for e in S.ESCENAS[1:]:
        ev(e[0], "whoosh", .28)
    ev(b(3, "resfriado") - .1, "clunk", .4)
    ev(b(3, "resfriado") + .02, "clunk", .4)
    k = b(4, "horas") - .5
    while k < b(4, "ganado"):
        ev(k, "tick", .35, f=900, d=.03)
        k += .12
    ev(b(4, "ganado"), "ding", .5)
    ev(b(5, "turnos") - .15, "clunk", .5)
    ev(TTR - .1, "pop", .35)
    ev(TDE - .1, "pop", .35)
    for x in CAMB:
        ev(x, "beep", .55)
        ev(x + .1, "whoosh", .3)
    for k in range(5):
        ev(THI - .1 + k * .28, "siseo", .25, d=.6)
    ev(TSAN - .1, "vertido", .4, d=1.6)
    ev(TCIE, "plop", .6)
    ev(TRS - .2, "vertido", .3, d=1.2)
    ev(b(10, "aire") - .2, "whoosh", .4)
    ev(TRF - .2, "alarma", .35, d=1.0)
    ev(b(12, "ademas"), "vertido", .5, d=1.2)
    for k in range(3):
        ev(TMO - .2 + k * .22, "beep", .3)
    ev(b(13, "tapa") - .1, "plop", .5)
    ev(b(15) - .05, "whoosh_suave", .4)
    ev(TAB - .05, "plop", .45)
    ev(TAR - .1, "pop", .45)
    ev(TDV - .15, "whoosh", .55)
    ev(TDV + .4, "plop", .45)
    ev(b(17) + .1, "pop", .4)
    ev(b(17) + .3, "pop", .4)
    ev(TOTAL - .4, "plop", .35)
    return E


S.eventos = eventos

if __name__ == "__main__":
    S.main()
