"""Short "Tu nariz contra un tiburón" (26/12/2026).

Mundo: naturaleza a cielo abierto. Duelo nariz contra nariz bajo el agua, piscina desde el aire, patio antes de la
tormenta y, bajo el suelo, un barrio de bacterias con cartel de neón para bichitos.
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "comun"))
from escena import *  # noqa: E402,F401,F403

NARRACION = [
    "En una sola cosa, tu nariz le gana a la de un tiburón.",                                          # 0
    "Él huele una gota de sangre en el agua, y es famoso por eso.",                                    # 1
    "Pero hay un olor que tú detectas en cantidades miles de veces más chicas.",                       # 2
    "Alcanzarían unas pocas gotas en una piscina olímpica.",                                           # 3
    "Lo conoces desde que eras niño, y seguro te gusta.",                                              # 4
    "Aparece de repente, dura poco y casi siempre hace que alguien diga la misma frase:",              # 5
    "¡Va a llover!",                                                                               # 6
    "Es el olor a tierra mojada.",                                                                     # 7
    "Lo raro es que ni el agua ni la tierra huelen así.",                                              # 8
    "Lo fabrican unas bacterias que viven en el suelo.",                                               # 9
    "Cuando caen las primeras gotas, ese olor salta al aire y el viento te lo trae,",                  # 10
    "a veces antes que la lluvia.",                                                                    # 11
    "Las bacterias no lo hacen para ti.",                                                              # 12
    "Lo usan para llamar a unos bichitos diminutos, que se acercan a comer y se llevan sus semillas pegadas al cuerpo.",
    "Es una publicidad que lleva cientos de millones de años al aire.",                                # 14
    "Tú solo la estás oliendo de colado,",                                                             # 15
    "y lo haces mejor que nadie.",                                                                     # 16
]
S = Corto(AQUI, NARRACION, cola=0.35, salida="tu_nariz_contra_un_tiburon.mp4", sub={"color_activa": "#7CF5D6"})
b, TOTAL = S.b, S.TOTAL
TIERRA = "#C98B4E"
VOS = look(remera="#FF6B4A", pantalon="#264653", pelo="#3A261C")


# ------------------------------------------------------------------ mar
def mar(ctx):
    degrade(ctx, 0, 0, W, H, "#7FE7E3", "#1FA3B5", "#0D5C7A", "#072F4A")
    for k in range(7):
        ctx.move_to(60 + k * 170, -10)
        ctx.line_to(130 + k * 170, -10)
        ctx.line_to(-100 + k * 200, 1700)
        ctx.line_to(-280 + k * 200, 1700)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, .07)
        ctx.fill()
    for (x, y, r) in azar(24, (0, W), (1600, 1920), (50, 130), semilla=2):
        bola(ctx, x, y, r, "#0B3A55", 7, r * .6)


def burbujas(ctx, t, n=20, semilla=9, a=.7):
    for (x, f, r, v) in azar(n, (20, 1060), (0, 1), (6, 24), (.12, .34), semilla=semilla):
        y = 1950 - 2000 * ((t * v + f) % 1)
        ctx.arc(x + 16 * sin(t * 2 + f * 9), y, r, 0, TAU)
        trazo(ctx, BLANCO, 4, a)


def tiburon(ctx, x, y, s, t, boca=0.3, gira=1, enojo=True, golpe=0.0, ojo_="open"):
    """De perfil, mira a la derecha. (x, y) = punta de la nariz."""
    with en(ctx, x, y, s, .03 * sin(t * 3)):
        ctx.scale(gira, 1)
        cola = 34 * sin(t * 7)
        poli(ctx, [(-820, 40), (-1010, -190 + cola), (-930, 40 + cola * .5), (-990, 230 + cola)], "#5C7C94", 12)
        poli(ctx, [(-520, -170), (-470, -380), (-330, -160)], "#5C7C94", 12)
        ctx.move_to(0, 0)
        ctx.curve_to(-120, -150, -330, -210, -520, -180)
        ctx.curve_to(-680, -150, -790, -30, -850, 30 + cola * .3)
        ctx.curve_to(-780, 110, -640, 200, -460, 210)
        ctx.line_to(-250, 190)
        ctx.close_path()
        rellena(ctx, hx("#6D93AE"), 12)
        ctx.move_to(-70, 60)
        ctx.curve_to(-280, 60, -560, 120, -820, 50)
        ctx.curve_to(-740, 130, -600, 196, -460, 202)
        ctx.line_to(-250, 184)
        ctx.close_path()
        ctx.set_source_rgb(*hx("#E7F0F4"))
        ctx.fill()
        # boca
        ab = 40 + 130 * boca
        ctx.move_to(-46, 48)
        ctx.curve_to(-120, 70, -220, 74, -300, 60)
        ctx.curve_to(-280, 60 + ab, -210, 100 + ab, -110, 92 + ab)
        ctx.curve_to(-90, 80 + ab * .6, -70, 80, -46, 48)
        ctx.close_path()
        rellena(ctx, hx("#8E2B3A"), 11)
        for k in range(6):
            xx = -92 - k * 34
            poli(ctx, [(xx, 62 + 1.2 * k), (xx - 28, 66), (xx - 14, 66 + 34 + 12 * boca)], "#FFFFFF", 5)
        for k in range(4):
            xx = -130 - k * 36
            poli(ctx, [(xx, 86 + ab), (xx - 28, 84 + ab - k * 3), (xx - 14, 54 + ab)], "#FFFFFF", 5)
        for k in range(3):
            ctx.move_to(-400 - k * 34, -40)
            ctx.curve_to(-425 - k * 34, 10, -420 - k * 34, 60, -396 - k * 34, 100)
            trazo(ctx, INK, 8)
        poli(ctx, [(-480, 130), (-640, 330 + 26 * sin(t * 3)), (-560, 150)], "#5C7C94", 11)
        ojo(ctx, -205, -62, 1.7, ojo_, (.6, .2))
        if enojo:
            linea(ctx, [(-256, -132), (-160, -98)], INK, 15)
        elipse(ctx, -42, -14, 9, 6)
        ctx.set_source_rgb(*INK)
        ctx.fill()
        if golpe > .05:
            for k in range(3):
                a = t * 5 + k * TAU / 3
                with en(ctx, -230 + 130 * cos(a), -250 + 34 * sin(a), .5):
                    poli(ctx, [(0, -50), (14, -14), (52, -12), (22, 12), (34, 50), (0, 26), (-34, 50), (-22, 12), (-52, -12), (-14, -14)], "#FFD23F", 8)


def cara_vos(ctx, x, y, s, t, nariz=1.0, aspira=0.0, ojos_="open"):
    """Cabeza de perfil, mira a la izquierda. (x, y) = punta de la nariz en reposo."""
    with en(ctx, x, y, s):
        piel = hx("#F2BE94")
        ctx.move_to(250, 700)
        ctx.curve_to(260, 520, 200, 430, 150, 400)
        ctx.curve_to(110, 380, 70, 350, 80, 300)
        ctx.curve_to(60, 280, 50, 262, 76, 240)
        ctx.curve_to(56, 226, 56, 196, 84, 180)
        n = 160 * nariz                  # la nariz
        ctx.curve_to(84, 160, 96 - n * .3, 150 + 20 * nariz, 110 - n * .92, 120 + 26 * nariz)
        ctx.curve_to(110 - n * 1.16, 70, 110 - n * .7, 40 - 24 * nariz, 112, -70)
        ctx.curve_to(104, -160, 130, -250, 210, -300)
        ctx.curve_to(420, -400, 660, -300, 680, -40)
        ctx.curve_to(690, 160, 620, 300, 600, 420)
        ctx.line_to(620, 700)
        ctx.close_path()
        rellena(ctx, piel, 12)
        ctx.move_to(120, -190)
        ctx.curve_to(150, -400, 480, -470, 640, -300)
        ctx.curve_to(760, -170, 720, 80, 640, 200)
        ctx.curve_to(600, 210, 560, 180, 556, 120)
        ctx.curve_to(560, 0, 520, -60, 430, -70)
        ctx.curve_to(380, -160, 260, -170, 120, -190)
        ctx.close_path()
        rellena(ctx, hx("#3A261C"), 12)
        elipse(ctx, 480, 80, 46, 66)
        rellena(ctx, piel, 10)
        ojo(ctx, 236, 10, 2.0, ojos_, (-.7, .1))
        linea(ctx, [(170, -88), (290, -62)] if aspira < .5 else [(170, -100), (290, -108)], INK, 17)
        ctx.move_to(92, 268)
        ctx.curve_to(130, 262 + 20, 170, 262, 196, 236)
        trazo(ctx, INK, 11)
        elipse(ctx, 118 - n * .45, 128 + 24 * nariz, 24 * nariz + 9 * aspira, 13 * nariz + 6 * aspira)
        ctx.set_source_rgb(*hx("#7A3B2E"))
        ctx.fill()


TGANA, TTIB = b(0, "gana"), b(0, "tiburon")


def d_duelo(ctx, u):
    fijo(ctx, "mar", mar)
    burbujas(ctx, u)
    g = prog(u, TGANA - .1, .22, "out")
    crece = 1 + .75 * prog(u, TGANA - .5, .45, "back" if False else "out") * (1 - prog(u, b(1) - .3, .3))
    tem = max(0, 1 - (u - TGANA) / .5) if u > TGANA else 0
    ctx.translate(16 * tem * sin(u * 83), 12 * tem * sin(u * 77))
    puja = 16 * sin(u * 15) * (1 - g)
    luz(ctx, 500, 830, 460, "#FFFFFF", .35)
    tiburon(ctx, 505 + puja - 330 * g - 60 * g * sin(u * 2), 820 + 40 * g, .92, u, .35 + .3 * sin(u * 6) * (1 - g), enojo=g < .5, golpe=g, ojo_="open" if g < .5 else "wide")
    cara_vos(ctx, 490 + puja, 760, .86, u, crece, .5 + .5 * sin(u * 8))
    if g < .5:                           # chispas del choque
        for k in range(8):
            a = k * TAU / 8 + u * 2
            r = 70 + 22 * sin(u * 21 + k)
            linea(ctx, [(500 + r * cos(a), 830 + r * sin(a)), (500 + (r + 46) * cos(a), 830 + (r + 46) * sin(a))], "#FFF3B0", 13, .95)
    destello(ctx, 470, 830, 330, u, TGANA - .05, .55)
    if u < TGANA + .3:
        with en(ctx, 540, 330, 1 + .05 * sin(u * 9)), alfa(ctx, 1 - prog(u, TGANA + .05, .2)):
            texto(ctx, "TÚ  VS  TIBURÓN", 0, 0, 104, fill=hx("#FFE066"), sw=15)
    kartel(ctx, "GANA TU NARIZ", 540, 330, 104, u, TGANA + .3, t1=b(1) - .15, box=hx("#7CF5D6"), rot=-3)


# ------------------------------------------------------------------ el famoso
def d_famoso(ctx, t):
    fijo(ctx, "mar", mar)
    burbujas(ctx, t, 14, 5)
    tf = b(1, "famoso")
    q = prog(t, b(1), b(1, "agua") - b(1) + .2)
    gx, gy = 850, 640
    if t < tf - .15:
        for k in range(3):               # nube de sangre que se estira
            pts = [(gx - j * 60, gy + 90 + 34 * sin(j * .9 + t * 2 + k)) for j in range(9)]
            linea(ctx, pts, "#D7263D", 22 - k * 6, .28)
        with en(ctx, gx, gy + 20 * sin(t * 2), 1.3 * pop(t, b(1, "gota") - .15)):
            ctx.move_to(0, -80)
            ctx.curve_to(50, -10, 60, 20, 50, 46)
            ctx.arc(0, 40, 52, .1, pi - .1)
            ctx.curve_to(-60, 20, -50, -10, 0, -80)
            ctx.close_path()
            rellena(ctx, hx("#E63946"), 10)
        tiburon(ctx, lerp(-60, 690, q), 880 + 30 * sin(t * 4), .95, t, .2 + .5 * q)
    else:
        for k, (x, y) in enumerate(((160, 480), (900, 420), (820, 1200), (200, 1260), (540, 330))):   # flashes
            f = (t * 3.1 + k * .37) % 1
            if f < .22:
                luz(ctx, x, y, 420, "#FFFFFF", .95 * (1 - f / .22))
        tiburon(ctx, 830, 860 + 16 * sin(t * 4), .82, t, .55, enojo=False, ojo_="happy")
        with en(ctx, 640, 780, 1, -.05):  # anteojos de estrella
            for dx in (-10,):
                caja(ctx, dx - 58, -14, 112, 56, "#111118", 20, 8)
                linea(ctx, [(dx - 34, 0), (dx - 14, 0)], "#FFFFFF", 8)
        for k, x in enumerate((180, 480, 800)):
            with en(ctx, x, 1330 + 12 * sin(t * 6 + k), 1):
                elipse(ctx, 0, 0, 90, 54)
                rellena(ctx, hx(("#FFB703", "#FB8500", "#F28482")[k]), 9)
                poli(ctx, [(-80, 0), (-140, -40), (-140, 40)], ("#FFB703", "#FB8500", "#F28482")[k], 9)
                caja(ctx, 34, -56, 78, 54, "#222", 8, 6)
                bola(ctx, 72, -30, 17, "#BDE0FE", 5)
                ojo(ctx, 24, -2, .7)
        kartel(ctx, "EL FAMOSO", 540, 330, 110, t, tf - .1, box=hx("#FFD23F"), rot=-3)
    kartel(ctx, "1 GOTA", 850, 440, 80, t, b(1, "gota") - .1, t1=tf - .25, box=hx("#E63946"), fg=BLANCO)


# ------------------------------------------------------------------ miles de veces menos, y la piscina
def d_escala(ctx, t):
    degrade(ctx, 0, 0, W, H, "#103B55", "#0A2437")
    tm = b(2, "miles")
    q = prog(t, tm - .15, 1.1)
    persona(ctx, 250, 1110, 1.35, VOS, md=(36, -190), ojos="closed" if t < tm else "wide", boca="smile" if t < tm else "o", cara=.5, ceja="up" if t > tm else None)
    luz(ctx, 740, 800, 520, "#2E86AB", .5)
    s_ = lerp(1, .045, q)
    # la gota del tiburón es enorme; la tuya, un punto
    olor(ctx, 740, 760, t, .9 * (1 - q), 420, 4, 40)
    if t < tm:
        kartel(ctx, "TU OLOR", 740, 1200, 64, t, b(2, "olor") - .1, t1=tm - .2, box=hx(TIERRA))
    ctx.translate(0, 14 * sin(t * 3))
    with en(ctx, 740, 780, 2.5):
        ctx.move_to(0, -110)
        ctx.curve_to(60, -20, 78, 20, 72, 56)
        ctx.arc(0, 50, 74, .1, pi - .1)
        ctx.curve_to(-78, 20, -60, -20, 0, -110)
        ctx.close_path()
        rellena(ctx, hx("#E63946"), 6)
        ctx.move_to(-40, 40)
        ctx.curve_to(-44, 74, -20, 98, 6, 98)
        trazo(ctx, BLANCO, 7, .6)
    with en(ctx, 740, 780 + 60, 2.3 * s_):
        ctx.move_to(0, -110)
        ctx.curve_to(60, -20, 78, 20, 72, 56)
        ctx.arc(0, 50, 74, .1, pi - .1)
        ctx.curve_to(-78, 20, -60, -20, 0, -110)
        ctx.close_path()
        rellena(ctx, hx(TIERRA), 6)
    if q > .85:
        for r in (0, .5):
            f = (t * 1.2 + r) % 1
            ctx.arc(740, 846, 20 + 90 * f, 0, TAU)
            trazo(ctx, hx("#7CF5D6"), 9, 1 - f)
        linea(ctx, [(880, 1180), (772, 890)], "#7CF5D6", 13, borde=4)
        kartel(ctx, "LO QUE HUELES TÚ", 700, 1220, 58, t, tm + .85, box=hx("#7CF5D6"))
    kartel(ctx, "TIBURÓN", 740, 400, 70, t, b(2) + .1, box=hx("#E63946"), fg=BLANCO)


def pileta(ctx):
    degrade(ctx, 0, 0, W, H, "#EAD7B7", "#D9BF94")
    for x in range(0, W, 90):
        linea(ctx, [(x, 0), (x, H)], "#CBAE80", 3)
    for y in range(0, H, 90):
        linea(ctx, [(0, y), (W, y)], "#CBAE80", 3)
    caja(ctx, 130, 150, 820, 1250, "#FFFFFF", 20, 12)
    degrade(ctx, 160, 180, 760, 1190, "#48CAE4", "#0096C7")
    for k in range(1, 8):
        x = 160 + k * 95
        for y in range(180, 1370, 44):
            caja(ctx, x - 7, y, 14, 30, ("#E63946", "#FFFFFF")[(y // 44) % 2], 5, 2)
    for k in range(8):
        caja(ctx, 178 + k * 95, 96, 60, 66, "#457B9D", 8, 7)
        texto(ctx, str(k + 1), 208 + k * 95, 128, 40, stroke=None)
    for x, y, c in ((40, 420, "#FF7AA2"), (40, 900, "#FFD23F"), (985, 640, "#80ED99")):
        bola(ctx, x, y, 74, c, 9)
        for k in range(4):
            a = k * pi / 4
            linea(ctx, [(x - 70 * cos(a), y - 70 * sin(a)), (x + 70 * cos(a), y + 70 * sin(a))], "#FFFFFF", 9)


def d_pileta(ctx, t):
    z = lerp(1.5, 1, prog(t, b(3) - .1, 1.6))
    zoom(ctx, z, 540, 760)
    fijo(ctx, "pileta", pileta)
    ctx.save()
    ctx.rectangle(160, 180, 760, 1190)
    ctx.clip()
    for (x, y, f) in azar(40, (170, 900), (190, 1360), (0, 6), semilla=3):
        ctx.move_to(x, y)
        ctx.curve_to(x + 20, y - 12 * sin(t * 3 + f), x + 40, y + 12 * sin(t * 3 + f), x + 64, y)
        trazo(ctx, BLANCO, 5, .5)
    tg = b(3, "gotas")
    for k in range(5):
        t0 = tg - .5 + k * .2
        for r in (0, .35):
            q = (t - t0 - .25 - r) / 1.3
            if 0 < q < 1:
                ctx.arc(540 + (k - 2) * 26, 760 + (k % 2) * 30, 300 * q, 0, TAU)
                trazo(ctx, hx("#FFF3B0"), 9, 1 - q)
        if t > t0 + .25:
            luz(ctx, 540 + (k - 2) * 26, 760 + (k % 2) * 30, 50 + 120 * clamp((t - t0) / 2), TIERRA, .8 * (1 - .6 * clamp((t - t0) / 2.5)))
        q = (t - t0) / .25
        if 0 < q < 1:
            bola(ctx, 540 + (k - 2) * 26, lerp(560, 760, q), 13, TIERRA, 5)
    for k, x in enumerate((302, 777)):   # nadadores
        y = 1250 - ((t * 120 + k * 400) % 1000)
        with en(ctx, x, y, .8):
            for sx in (-1, 1):
                a = t * 6 + (sx > 0) * pi
                linea(ctx, [(sx * 20, 0), (sx * (38 + 8 * cos(a)), -46 * sin(a))], "#F2BE94", 15, borde=5)
                linea(ctx, [(sx * 9, 60), (sx * 13, 112 + 8 * sin(t * 15 + sx))], "#F2BE94", 14, borde=5)
            elipse(ctx, 0, 28, 24, 46)
            rellena(ctx, hx("#E63946"), 6)
            bola(ctx, 0, -28, 22, ("#FFD23F", "#80ED99")[k], 6)
    ctx.restore()
    with en(ctx, 640, 520 + 10 * sin(t * 6), 1.25, .55):     # gotero
        caja(ctx, -24, -230, 48, 120, "#E63946", 24, 9)
        caja(ctx, -17, -112, 34, 100, "#DFF6FF", 8, 8)
        poli(ctx, [(-16, -14), (16, -14), (5, 34), (-5, 34)], "#DFF6FF", 7)
    n = int(clamp((t - tg + .5) / .2 + 1, 0, 5))
    if n:
        kartel(ctx, "%d GOTAS" % n if n > 1 else "1 GOTA", 540, 1060, 92, t, tg - .5, box=hx("#7CF5D6"))
    kartel(ctx, "PISCINA OLÍMPICA", 540, 1200, 74, t, b(3, "piscina") - .1, box=BLANCO)


# ------------------------------------------------------------------ patio y tormenta
def patio(ctx):
    degrade(ctx, 0, 0, W, 1100, "#8FD3FF", "#FFF1CF")
    for x, c, r in ((150, "#7FB069", 360), (640, "#6A994E", 430), (1010, "#7FB069", 330)):
        elipse(ctx, x, 1100, r, 190)
        rellena(ctx, hx(c), 8)
    caja(ctx, 690, 700, 420, 460, "#F4D8A8", 4, 11)
    poli(ctx, [(640, 720), (900, 520), (1160, 720)], "#B5533C", 11)
    caja(ctx, 770, 860, 130, 300, "#7A4A2B", 6, 9)
    caja(ctx, 950, 860, 120, 120, "#BDE0FE", 6, 9)
    degrade(ctx, 0, 1120, W, 800, "#C99257", "#9A6536", "#5F3B1C")
    for (x, y, r) in azar(40, (0, W), (1160, 1900), (5, 16), semilla=5):
        bola(ctx, x, y, r, "#A87545", 4, r * .6)
    caja(ctx, 96, 640, 60, 520, "#7A4A2B", 10, 10)
    for (x, y, r) in ((60, 600, 130), (190, 560, 150), (120, 470, 140), (260, 660, 90)):
        bola(ctx, x, y, r, "#5B8E3E", 10)


def nubarron(ctx, x, y, s, oscuro=0.0):
    col = tuple(lerp(a, c, oscuro) for a, c in zip((1, 1, 1), hx("#5B6785")))
    for paso in (0, 1):
        for (dx, dy, r) in ((-150, 20, 80), (-60, -30, 110), (60, -40, 120), (160, 20, 84), (0, 30, 100)):
            ctx.arc(x + dx * s, y + dy * s, r * s + (9 if not paso else 0), 0, TAU)
            ctx.set_source_rgb(*(INK if not paso else col))
            ctx.fill()


def olor(ctx, x, y, t, a=1.0, largo=360, n=4, w=34):
    for k in range(n):
        q = (t * .5 + k / n) % 1
        voluta(ctx, x + 70 * (k - (n - 1) / 2), y - 120 * q, largo, t + k, TIERRA, w, a * sin(pi * q), amp=40, fase=k * 2)


ABUELA = look(peinado="rodete", pelo="#E3E3EA", remera="#6D597A", vestido=True, lentes=True)
NENE = look(remera="#FFD23F", pantalon="#457B9D", zapato="#F2BE94", pelo="#3A261C")
TVA = b(6)


def lluvia_(ctx, t, a, n=70):
    for (x, f, v) in azar(n, (-60, W + 200), (0, 1), (.9, 1.5), semilla=21):
        y = ((t * v * 1.3 + f) % 1) * 2000 - 60
        linea(ctx, [(x - y * .12, y), (x - y * .12 - 9, y + 74)], "#BFE9FF", 7, a * .85)


def d_patio(ctx, t):
    fijo(ctx, "patio", patio)
    osc = prog(t, b(5) - .1, 2.4)
    if osc:
        ctx.set_source_rgba(.12, .16, .32, .5 * osc)
        ctx.paint()
    for k, (x, y, s_, v) in enumerate(((200, 260, .9, 18), (620, 190, 1.2, 26), (980, 330, .95, 14))):
        nubarron(ctx, x + v * (t - b(4)) + 340 * (1 - osc) * (1 if k else -1), y, s_, osc)
    # el nene juega con la tierra; el olor misterioso le llega
    s1 = b(4)
    f = t * 5
    sorpr = prog(t, b(5, "repente") - .1, .2)
    persona(ctx, 330, 1235, 1.05, NENE, md=(96, -40 + 26 * sin(f)) if sorpr < .5 else (36, -190), mi=(-80, -30 - 26 * sin(f)) if sorpr < .5 else (-90, 0),
            pd=(46, 184 - 16 * max(0, sin(f))), pi_=(-46, 184 - 16 * max(0, -sin(f))), ojos="happy" if sorpr < .5 else "closed", boca="grin" if sorpr < .5 else "smile", rubor=True)
    a = .9 * prog(t, b(4, "conoces") - .1, .5)
    if t > b(5) - .1:
        a = .9 * prog(t, b(5, "repente") - .1, .25) * (1 - .8 * prog(t, b(5, "poco") - .1, .5) + .8 * prog(t, b(5, "siempre"), .5))
    olor(ctx, 560, 1300, t, a, 420, 5)
    ha = prog(t, b(5, "alguien") - .15, .4, "out")
    if ha > 0:
        habla = t > TVA - .05
        persona(ctx, lerp(1250, 800, ha), 1200, 1.3, ABUELA, md=(110, -230) if habla else (100, -40), mi=(-90, 0), gira=1, ojos="closed" if not habla else "open",
                boca=("o" if sin(t * 24) > 0 else "grin") if habla and t < b(6, fin=True) else "smile", ceja="up" if habla else None, mira=(.3, -1), cabeza=-.1)
    if t < b(5) - .1:
        signo(ctx, "?", 610, 640, 260, t, s1 + .2)
    if t > TVA - .1:
        k = pop(t, TVA - .1, .25)
        with en(ctx, 400, 560, k, -.05):
            poli(ctx, [(210, 60), (330, 190), (120, 110)], "#FFFFFF", 10)
            caja(ctx, -330, -120, 660, 230, "#FFFFFF", 90, 11)
            ctx.rectangle(120, 60, 100, 44)
            ctx.set_source_rgb(1, 1, 1)
            ctx.fill()
            texto(ctx, "¡VA A LLOVER!", 0, -4, 90, fill=INK, stroke=None)
        lf = t - TVA
        if lf < .3:
            ctx.set_source_rgba(1, 1, 1, .7 * (1 - lf / .3))
            ctx.paint()
        lluvia_(ctx, t, prog(t, TVA + .5, .5))


def d_mojada(ctx, t):
    fijo(ctx, "patio", patio)
    ctx.set_source_rgba(.10, .13, .28, .5)
    ctx.paint()
    t8 = b(8)
    moj = prog(t, b(7), 1.0)
    degrade(ctx, 0, 1120, W, 800, "#6B4423", "#4A2D15", "#2D1A0B", a=moj)
    for (x, y, r, f) in azar(16, (40, 1040), (1180, 1440), (30, 74), (0, 1), semilla=4):   # charcos que saltan
        q = (t * 1.6 + f) % 1
        elipse(ctx, x, y, r * q, r * q * .32)
        trazo(ctx, hx("#BFE9FF"), 5, moj * (1 - q))
    olor(ctx, 540, 1230, t, moj * (1 if t < t8 - .1 else .35), 640, 8, 48)
    lluvia_(ctx, t, .9)
    kartel(ctx, "TIERRA MOJADA", 540, 420, 112, t, b(7, "tierra") - .1, t1=t8 - .1, box=hx(TIERRA), rot=-3)
    if t > t8 - .1:
        ta, tt = b(8, "agua"), b(8, "tierra")
        for k, (x, t0) in enumerate(((290, ta), (790, tt))):
            s_ = pop(t, t0 - .2)
            with en(ctx, x, 760, 1.5 * s_, .04 * sin(t * 3 + k)):
                if k == 0:
                    poli(ctx, [(-90, -130), (90, -130), (68, 130), (-68, 130)], "#E3F6FF", 10)
                    poli(ctx, [(-82, -60 + 6 * sin(t * 5)), (82, -60 - 6 * sin(t * 5)), (66, 122), (-66, 122)], "#48CAE4", 5)
                else:
                    ctx.move_to(-130, 110)
                    ctx.curve_to(-90, -30, -40, -120, 0, -120)
                    ctx.curve_to(50, -120, 90, -30, 130, 110)
                    ctx.close_path()
                    rellena(ctx, hx("#B07A46"), 10)
                    for (dx, dy, r) in azar(9, (-70, 70), (-40, 90), (6, 13), semilla=9):
                        bola(ctx, dx, dy, r, "#8A5A2E", 3)
            cruz_roja(ctx, x, 760, 1.25 * pop(t, t0 + .2, .2) if t > t0 + .2 else 0)
        kartel(ctx, "SOLA NO HUELE ASÍ", 540, 1090, 66, t, tt + .3, box=BLANCO)


# ------------------------------------------------------------------ bajo el suelo
def subsuelo(ctx):
    degrade(ctx, 0, 0, W, 330, "#7A8CB0", "#B9C6D8")
    degrade(ctx, 0, 330, W, 1590, "#7A4A25", "#54301A", "#2E190D")
    ctx.move_to(0, 340)
    for k in range(28):
        ctx.line_to(k * 40, 320 + 14 * (k % 3))
    ctx.line_to(W, 360)
    trazo(ctx, hx("#5B8E3E"), 34)
    for (x, y, r, k) in azar(60, (0, W), (430, 1900), (20, 66), (0, 1), semilla=14):
        bola(ctx, x, y, r, ("#6B4124", "#8A5A35", "#4A2A16")[int(k * 3)], 6, r * .8)
    for x0 in (130, 880):
        for j in range(4):
            ctx.move_to(x0, 330)
            ctx.curve_to(x0 + 30 * (j - 1.5), 520, x0 + 70 * (j - 1.5), 640, x0 + 66 * (j - 1.5), 760 + 50 * (j % 2))
            trazo(ctx, hx("#D9B98A"), 10)


BACT = [(250, 980, "#80ED99", 0), (520, 860, "#57CC99", 1.4), (800, 990, "#80ED99", 2.6), (380, 1210, "#38A3A5", 3.7), (690, 1230, "#57CC99", 5.1)]


def bacteria(ctx, x, y, s, t, col, f=0.0, ojos_="open", boca="smile"):
    with en(ctx, x, y + 9 * sin(t * 3 + f), s, .08 * sin(t * 2 + f)):
        for k in range(7):               # filamentos
            a = k * TAU / 7 + f
            pts = [(70 * cos(a) + j * 18 * cos(a + .35 * sin(t * 2 + k + j * .7)), 50 * sin(a) + j * 18 * sin(a + .35 * sin(t * 2 + k + j * .7))) for j in range(5)]
            linea(ctx, pts, col, 13, borde=5)
        elipse(ctx, 0, 0, 100, 74)
        rellena(ctx, hx(col), 10)
        carita(ctx, 0, -12, 64, .95, ojos=ojos_, boca=boca, rubor=True)


def d_fabrica(ctx, t):
    ctx.translate(0, 40 * (1 - prog(t, b(9), .6)))
    fijo(ctx, "subsuelo", subsuelo)
    luz(ctx, 540, 1040, 620, "#80ED99", .28)
    for k, (x, y, c, f) in enumerate(BACT):
        e = pop(t, b(9) - .05 + k * .1)
        bacteria(ctx, x, y, 1.2 * e, t, c, f, boca="o" if sin(t * 6 + f) > .3 else "smile")
        olor(ctx, x, y - 90, t + f, .9 * prog(t, b(9, "bacterias"), .5), 250, 2, 30)
    kartel(ctx, "BACTERIAS", 540, 600, 104, t, b(9, "bacterias") - .1, box=hx("#80ED99"))


TG10, TSALTA, TVIENTO = b(10, "gotas"), b(10, "salta"), b(10, "viento")


def d_gota(ctx, t):
    """Cámara lenta: la gota pega en la tierra y el olor salta en burbujitas."""
    degrade(ctx, 0, 0, W, 1000, "#4C5C86", "#A9B8D6")
    y0 = 1010
    imp = TSALTA - .15
    q = prog(t, b(10) - .1, imp - b(10) + .1, "in")
    degrade(ctx, 0, y0, W, 920, "#8A5A35", "#3B2212")
    for (x, y, r) in azar(50, (0, W), (y0 + 20, 1900), (12, 40), semilla=6):
        bola(ctx, x, y, r, "#734828", 5, r * .7)
    linea(ctx, [(0, y0), (W, y0)], "#5F3B1C", 22, borde=5)
    for k, (x, y, c, f) in enumerate(BACT[:4]):
        bacteria(ctx, 170 + k * 250, 1190 + 50 * (k % 2), .8, t, c, f, "wide" if t > imp else "open", "o" if t > imp else "smile")
    v = clamp((t - imp) / 1.2)
    if t < imp:
        with en(ctx, 540, lerp(-120, y0 - 110, q), 1.9):
            ctx.move_to(0, -120)
            ctx.curve_to(40, -40, 74, 0, 72, 40)
            ctx.arc(0, 40, 72, 0, pi)
            ctx.curve_to(-74, 0, -40, -40, 0, -120)
            ctx.close_path()
            rellena(ctx, hx("#7FD8FF"), 7)
            ctx.arc(-26, 40, 22, 1.6, 3.4)
            trazo(ctx, BLANCO, 9, .8)
    else:
        h_ = max(0, 1 - v * 1.6)
        elipse(ctx, 540, y0 - 60 * h_, 160 + 260 * min(1, v * 1.5), 20 + 70 * h_)
        rellena(ctx, hx("#7FD8FF"), 9, a=1 - .5 * v)
        for (vx, vy, r) in azar(26, (-460, 460), (500, 1500), (10, 26), semilla=17):
            tt = t - imp
            x, y = 540 + vx * tt, y0 - vy * tt + 900 * tt * tt
            if y < y0:
                bola(ctx, x, y, r, "#7FD8FF", 5)
        for (dx, vy, r, f) in azar(34, (-300, 300), (260, 900), (16, 38), (0, 6), semilla=23):   # burbujas de olor
            tt = max(0, t - imp - .1)
            vi = prog(t, TVIENTO - .3, .8) * (t - TVIENTO + .3)
            x = 540 + dx * min(1, tt * 2) + 30 * sin(t * 2 + f) + 900 * vi
            y = y0 - 40 - vy * (1 - 2.7 ** (-1.6 * tt))
            ctx.arc(x, y, r * min(1, tt * 4), 0, TAU)
            ctx.set_source_rgba(*hx(TIERRA), .85)
            ctx.fill_preserve()
            trazo(ctx, hx("#FFE3B8"), 5)
        destello(ctx, 540, y0 - 20, 380, t, imp, .5)
    kartel(ctx, "¡SALTA!", 540, 260, 120, t, TSALTA - .05, box=hx(TIERRA), rot=-4)


def d_viento(ctx, t):
    """El olor cruza el campo y te llega antes que la nube."""
    degrade(ctx, 0, 0, W, 1240, "#7FA8D8", "#FBE8C8")
    x0 = (t - TVIENTO) * 130
    for k in range(6):
        elipse(ctx, (k * 420 - x0 * .4) % 2520 - 500, 1240, 330, 150)
        rellena(ctx, hx(("#7FB069", "#6A994E")[k % 2]), 8)
    degrade(ctx, 0, 1230, W, 690, "#8DB255", "#48702C")
    for (x, y, h_) in azar(70, (0, W), (1260, 1800), (24, 60), semilla=8):
        linea(ctx, [(x, y), (x + 26 + 10 * sin(t * 7 + x), y - h_)], "#5B8E3E", 7)
    nubarron(ctx, 40 + 26 * (t - TVIENTO), 330, 1.35, 1)
    nubarron(ctx, 260 + 26 * (t - TVIENTO), 240, 1.0, .9)
    for (x, f, v) in azar(18, (-120, 330), (0, 1), (1, 1.5), semilla=2):
        y = 430 + ((t * v + f) % 1) * 800
        linea(ctx, [(x, y), (x - 6, y + 60)], "#BFE9FF", 7, .9)
    for k in range(5):                   # ráfagas con olor
        q = (t * .55 + k * .21) % 1
        pts = [(lerp(-300, 900, q) + j * 26, 720 + k * 80 + 34 * sin(j * .5 + t * 4 + k)) for j in range(13)]
        linea(ctx, pts, TIERRA if k % 2 == 0 else "#FFFFFF", 22 if k % 2 == 0 else 9, .8 * sin(pi * q))
    huele = prog(t, b(10, "trae") - .1, .25)
    persona(ctx, 800, 1180, 1.45, VOS, gira=-1, cara=.6, md=(lerp(80, 34, huele), lerp(14, -186, huele)), ojos="closed" if huele > .4 else "open", boca="smile", rubor=huele > .4, cabeza=.10 * huele,
            mira=(1, 0))
    kartel(ctx, "EL OLOR LLEGA", 540, 480, 82, t, b(10, "trae") - .1, t1=b(11, "lluvia") - .15, box=hx(TIERRA))
    kartel(ctx, "ANTES QUE LA LLUVIA", 540, 480, 82, t, b(11, "lluvia") - .1, box=hx("#7CF5D6"))


# ------------------------------------------------------------------ el cartel de neón
def bichito(ctx, x, y, s, t, gira=1, semillas=0, come=0.0):
    """Colémbolo: seis patas, antenas y cola de resorte."""
    with en(ctx, x, y, s):
        ctx.scale(gira, 1)
        for k in range(6):
            dx = -50 + k * 24
            linea(ctx, [(dx, 20), (dx + 12 * sin(t * 16 + k * 2), 62)], "#CDB4DB", 10, borde=4)
        ctx.move_to(-84, 22)
        ctx.curve_to(-130, 60, -70, 70, -30, 50)
        trazo(ctx, INK, 9)
        elipse(ctx, -14, 0, 92, 42)
        rellena(ctx, hx("#B8A1D9"), 9)
        for dx in (-50, -18, 14):
            linea(ctx, [(dx, -38), (dx - 6, 36)], "#8F78B8", 7)
        bola(ctx, 84, -14 + 6 * come * sin(t * 20), 40, "#CDB4DB", 9)
        for sy in (-1, 1):
            linea(ctx, [(100, -44), (128, -82 + 10 * sin(t * 9 + sy)), (160, -92 + 20 * sy + 10 * sin(t * 9))], INK, 7)
        ojo(ctx, 92, -22, .85, "happy" if come > .5 else "open", (.6, 0))
        for (dx, dy) in ((-70, -30), (-40, -44), (-6, -46), (24, -40), (-56, -8), (-16, -14), (16, -8))[:semillas]:
            bola(ctx, dx, dy, 11, "#FFD23F", 5)


TLL, TCO, TSE = b(13, "llamar"), b(13, "comer"), b(13, "semillas")


def neon(ctx, x, y, t, s=1.0):
    on = 0 if (t * 7) % 9 < .5 else 1
    with en(ctx, x, y, s):
        for dx in (-180, 180):
            linea(ctx, [(dx, 90), (dx, 360)], "#3A2A1E", 22, borde=6)
        caja(ctx, -300, -120, 600, 220, "#1A1033", 30, 12)
        if on:
            luz(ctx, 0, 0, 460, "#FF4FD8", .5)
        rrect(ctx, -276, -98, 552, 176, 22)
        trazo(ctx, hx("#FF4FD8" if on else "#5B2A55"), 10)
        texto(ctx, "COMIDA RICA", 0, -10, 84, fill=hx("#FFF36B" if on else "#6B6530"), stroke=None)
        for k in range(12):
            bola(ctx, -250 + k * 45, 60, 8, "#FFFFFF" if (int(t * 8) + k) % 3 == 0 else "#7A4A8A", .01)


def d_neon(ctx, t):
    fijo(ctx, "subsuelo", subsuelo)
    ctx.set_source_rgba(.04, .01, .10, .35)
    ctx.paint()
    if t < b(13) - .05:                  # no lo hacen para ti
        for k, (x, y, c, f) in enumerate(BACT[:3]):
            bacteria(ctx, x, y + 60, 1.35, t, c, f, "open" if sin(t * 3 + f) > -.9 else "closed", "flat")
        with en(ctx, 540, 560, 1):
            persona(ctx, 0, 120, .8, VOS, md=(110, -90), mi=(-110, -90), ojos="open", boca="smile")
            cruz_roja(ctx, 0, 40, 1.7 * pop(t, b(12, "ti") - .1, .2) if t > b(12, "ti") - .1 else 0)
        return
    e = pop(t, TLL - .5)
    neon(ctx, 540, 640, t, e)
    olor(ctx, 540, 1000, t, .8, 260, 6, 30)
    for k, (x, y, c, f) in enumerate(BACT[:3]):
        bacteria(ctx, (300, 540, 780)[k], (1080, 1060, 1080)[k], .95, t, c, f, "happy", "grin")
    for (x, y, f) in azar(16, (230, 850), (1010, 1190), (0, 6), semilla=4):    # semillas
        if t < TSE + .3:
            bola(ctx, x, y + 4 * sin(t * 4 + f), 11, "#FFD23F", 5)
    va = prog(t, TSE + .35, 1.3, "in")
    for k in range(6):
        lado = -1 if k % 2 else 1
        e = prog(t, TLL - .1 + k * .14, 1.2, "out")
        dst = 540 - lado * (120 + 110 * (k // 2))
        x = lerp(540 - lado * 760, dst, e) - lado * 900 * va
        y = 1300 - 60 * (k // 2) + 6 * sin(t * 15 + k)
        bichito(ctx, x, y, 1.0, t + k, gira=lado if va < .02 else -lado, semillas=int(7 * prog(t, TSE - .3, .7)), come=1 if TCO - .2 < t < TSE else 0)
    kartel(ctx, "¡A COMER!", 540, 380, 90, t, TCO - .1, t1=TSE - .2, box=hx("#FFD23F"), rot=-3)
    kartel(ctx, "SEMILLAS PEGADAS", 540, 380, 78, t, TSE - .1, box=hx("#80ED99"))


# ------------------------------------------------------------------ la publicidad más vieja del mundo
def epocas(ctx):
    for k, cs in enumerate((("#3D1E6D", "#B5446E", "#F4A259"), ("#1D5C63", "#5FAD8C", "#F2E8A5"), ("#2B4C7E", "#7FA8D8", "#FBE8C8"))):
        degrade(ctx, k * 1080, 0, 1080, 1250, *cs)
        degrade(ctx, k * 1080, 1240, 1080, 680, ("#5A3040", "#4F6F2F", "#6A994E")[k], "#1E1420")
        elipse(ctx, k * 1080 + 540, 1250, 560, 110)
        rellena(ctx, hx(("#6B3A4A", "#5B7F35", "#7FB069")[k]), 8)
    for x in (120, 380, 900):            # plantas primitivas
        for j in range(7):
            a = -pi / 2 + (j - 3) * .34
            linea(ctx, [(x, 1220), (x + 190 * cos(a), 1220 + 190 * sin(a))], "#2F5D3A", 18, borde=5)
    for x in (1200, 2040):
        linea(ctx, [(x, 1230), (x + 20, 760)], "#6B4A2B", 40, borde=8)
        for j in range(8):
            a = -pi + j * pi / 7
            linea(ctx, [(x + 20, 760), (x + 20 + 170 * cos(a), 760 + 90 * sin(a) + 40)], "#3C8D4E", 26, borde=6)
    for k in range(6):
        h_ = 240 + 90 * (k * 3 % 4)
        caja(ctx, 2230 + k * 160, 1230 - h_, 130, h_, ("#457B9D", "#A8DADC")[k % 2], 4, 7)


def dino(ctx, x, y, s, t):
    with en(ctx, x, y, s):
        for k, dx in enumerate((-130, -70, 70, 130)):
            linea(ctx, [(dx, 60), (dx + 34 * sin(t * 4 + k * pi / 2), 230)], "#6A994E", 56, borde=9)
        ctx.move_to(-170, 0)
        ctx.curve_to(-300, 20, -380, 80, -470, 60 + 20 * sin(t * 3))
        ctx.curve_to(-380, 130, -280, 110, -150, 90)
        ctx.close_path()
        rellena(ctx, hx("#7FB069"), 10)
        ctx.move_to(110, 20)
        ctx.curve_to(210, -80, 220, -260, 270, -330 + 14 * sin(t * 2))
        ctx.line_to(360, -300 + 14 * sin(t * 2))
        ctx.curve_to(320, -180, 300, 20, 170, 110)
        ctx.close_path()
        rellena(ctx, hx("#7FB069"), 10)
        elipse(ctx, 0, 30, 210, 120)
        rellena(ctx, hx("#7FB069"), 10)
        elipse(ctx, 350, -330 + 14 * sin(t * 2), 88, 56)
        rellena(ctx, hx("#7FB069"), 10)
        ojo(ctx, 350, -350 + 14 * sin(t * 2), .9)


def d_cartelera(ctx, t):
    tc, tm = b(14, "cientos"), b(14, "millones")
    x0 = 1080 * prog(t, tc - .1, .55) + 1080 * prog(t, b(14, "aire") - .35, .5)
    ctx.translate(-x0, 0)
    fijo(ctx, "epocas", epocas, w=3240)
    dino(ctx, 1080 + 200 + 170 * (t - tc), 1010, 1.0, t)
    ctx.translate(x0, 0)
    cola = prog(t, b(15) - .1, .4, "out")
    fin = 1 if t > b(16) - .1 else 0
    if cola > 0:                         # vos espiás desde atrás del cartel
        persona(ctx, 540 + 150, lerp(1100, 560, cola), 1.3, VOS, md=(34, -188), mi=(-80, -20), ojos="closed" if sin(t * 2.6) > -.2 else "open", boca="smile", rubor=True, cabeza=.1, mira=(-1, .4))
    for dx in (-230, 230):
        linea(ctx, [(540 + dx, 900), (540 + dx, 1330)], "#4A3524", 34, borde=8)
    caja(ctx, 150, 600, 780, 380, "#1A1033", 24, 14)
    luz(ctx, 540, 790, 520, "#FF4FD8", .3)
    rrect(ctx, 178, 628, 724, 324, 16)
    trazo(ctx, hx("#FF4FD8"), 10)
    texto(ctx, "COMIDA RICA", 540, 740, 112, fill=hx("#FFF36B"), stroke=None)
    q = prog(t, tc, max(.4, b(14, "anos") - tc))
    n = int(400 * (1 - prog(t, b(14, "aire") - .4, .5)))
    texto(ctx, "DESDE HACE %s" % ("CIENTOS DE" if q > 0 else "MUCHÍSIMOS"), 540, 840, 52, fill=hx("#7CF5D6"), stroke=None)
    texto(ctx, "MILLONES DE AÑOS", 540, 902, 60, fill=hx("#7CF5D6"), stroke=None)
    _ = (n, tm, fin)
    for k in range(4):
        bichito(ctx, 170 + k * 235, 1350 - 24 * abs(sin(t * 5 + k)), .85, t + k, gira=1 if k < 2 else -1, semillas=4, come=1)
    kartel(ctx, "DE COLADO", 330, 420, 90, t, b(15, "colado") - .1, box=hx("#FFD23F"), rot=-6)


def d_fin(ctx, t):
    d_duelo(ctx, t - TOTAL)


S.ESCENAS = [
    (0.0, d_duelo, "corte", 0),
    (b(1) - .1, d_famoso, "der", .35),
    (b(2) - .1, d_escala, "iris", .45),
    (b(3) - .1, d_pileta, "sale", .4),
    (b(4) - .1, d_patio, "abajo", .4),
    (b(7) - .05, d_mojada, "fundido", .3),
    (b(9) - .15, d_fabrica, "arriba", .5),
    (b(10) - .1, d_gota, "abajo", .4),
    (TVIENTO - .05, d_viento, "izq", .4),
    (b(12) - .1, d_neon, "arriba", .45),
    (b(14) - .1, d_cartelera, "abajo", .4),
    (b(16) - .1, d_fin, "iris", .45),
]


def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    for k in range(4):
        ev(k * .45, "vertido", .15, d=.5)
    ev(TGANA - .45, "subida", .25)
    ev(TGANA - .08, "golpe", 1.0)
    ev(TGANA + .3, "ding", .4)
    for e in S.ESCENAS[1:]:
        ev(e[0], "whoosh", .32)
    ev(b(1, "gota") - .1, "plop", .5)
    for k in range(7):
        ev(b(1, "famoso") + k * .19, "clic", .35)
    ev(b(2, "miles") - .1, "whoosh", .4)
    ev(b(2, "miles") + .85, "pop", .4)
    for k in range(5):
        ev(b(3, "gotas") - .25 + k * .2, "plop", .5)
    ev(b(4) + .2, "boing", .25)
    ev(b(5, "repente") - .1, "whoosh_suave", .5)
    ev(TVA - .02, "golpe", .9)
    ev(TVA + .5, "vertido", .4, d=1.8)
    ev(b(7) + .2, "vertido", .4, d=2.4)
    ev(b(7, "tierra") - .1, "pop", .4)
    ev(b(8, "agua") + .2, "clunk", .4)
    ev(b(8, "tierra") + .2, "clunk", .4)
    for k in range(5):
        ev(b(9) - .05 + k * .1, "pop", .3)
    ev(TSALTA - .15, "golpe", .8)
    ev(TSALTA - .1, "vertido", .5, d=1.0)
    ev(TVIENTO, "whoosh", .5)
    ev(TVIENTO + .8, "whoosh_suave", .4)
    ev(b(12, "ti") - .1, "clunk", .4)
    ev(TLL - .5, "zumbido", .25)
    ev(TLL - .5, "chispa", .3)
    ev(TCO - .1, "crunch", .3, d=.8)
    ev(TSE - .1, "pop", .4)
    ev(b(14, "cientos") - .1, "whoosh", .4)
    ev(b(14, "aire") - .35, "whoosh", .4)
    ev(b(15, "colado") - .1, "boing", .35)
    return E


S.eventos = eventos

if __name__ == "__main__":
    S.main()
