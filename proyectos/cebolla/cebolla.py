"""Short "La cebolla te está atacando" (26/12/2026).

Mundo: película de vaqueros en la cocina. Atardecer rojo, una cebolla forajida con pistolas de agua, duelo con
cuchillo, laboratorio en cámara lenta y un final con cinco pares de ojos en la oscuridad.
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "comun"))
from escena import *  # noqa: E402,F401,F403

NARRACION = [
    "Cada cebolla de tu cocina está armada.",                                                          # 0
    "Parece tranquila, pero la diseñaron millones de años de animales que intentaron morderla.",       # 1
    "Adentro guarda dos ingredientes separados, como en una bomba de película.",                       # 2
    "Mientras nadie la toque, no pasa nada.",                                                          # 3
    "Entonces llegas tú con el cuchillo,",                                                             # 4
    "rompes la pared que los separaba, se mezclan y se forma un gas que irrita los ojos.",             # 5
    "En 2025, unos científicos filmaron ese momento en cámara súper lenta, con una guillotina en miniatura.",
    "Vieron que la cebolla dispara.",                                                                  # 7
    "Cada capa está apretada por dentro y, cuando el filo la perfora, sale un chorro de gotitas que puede ir a más de 100 kilómetros por hora.",
    "Tus ojos sienten el ataque y hacen lo único que saben hacer: lavarse.",                           # 9
    "Por eso lloras sin estar triste.",                                                                # 10
    "También probaron enfriarla antes, el truco de la abuela, y no sirvió.",                           # 11
    "Lo que sí funcionó fue un cuchillo bien afilado y cortar despacio,",                              # 12
    "porque el cuchillo sin filo la aplasta y la hace disparar más.",                                  # 13
    "Ganaste.",                                                                                        # 14
    "Guardas la otra mitad en la heladera y cierras la puerta.",                                       # 15
    "Pero en la bolsa quedan cinco.",                                                                  # 16
]
S = Corto(AQUI, NARRACION, cola=0.4, salida="la_cebolla_te_esta_atacando.mp4", sub={"color_activa": "#FFC93C"})
b, TOTAL = S.b, S.TOTAL

GAS = "#B5E550"
VOS = look(remera="#3A5A8C", pantalon="#2B2D42", pelo="#2E1F18", manga="larga")


# ------------------------------------------------------------------ la forajida
def sombrero(ctx, y=-150, s=1.0):
    with en(ctx, 0, y, s, -.06):
        elipse(ctx, 0, 0, 170, 30)
        rellena(ctx, hx("#5B3420"), 9)
        ctx.move_to(-88, -4)
        ctx.curve_to(-96, -120, -50, -130, -8, -100)
        ctx.curve_to(40, -136, 96, -120, 88, -4)
        ctx.close_path()
        rellena(ctx, hx("#6F4128"), 9)
        linea(ctx, [(-86, -18), (86, -18)], "#C1121F", 18)


def pistola(ctx, s=1.0, t=0.0):
    """Pistola de agua de juguete, apunta a +x."""
    with en(ctx, 0, 0, s):
        caja(ctx, -30, -34, 130, 46, "#29C7F2", 14, 7)
        poli(ctx, [(-26, 6), (20, 6), (8, 74), (-38, 74)], "#FF7A00", 7)
        elipse(ctx, 26, -48, 42, 26)
        rellena(ctx, hx("#9EE8FF"), 7)
        caja(ctx, 94, -22, 26, 22, "#FF7A00", 5, 6)


def cebolla(ctx, x, y, s, t=0.0, cara=("open", "flat", "angry"), gorro=True, panuelo=True, rot=0.0, aplasta=0.0, brazos=None, col="#E0913A", mira=(0, 0), color2="#C26F22"):
    """Cebolla parada en (x, y). brazos: función(ctx, lado) para dibujar lo que tiene en cada mano."""
    with en(ctx, x, y, s, rot):
        ctx.scale(1 + .3 * aplasta, 1 - .35 * aplasta)
        for k in range(7):               # raíces
            dx = -36 + k * 12
            linea(ctx, [(dx, -8), (dx * 1.4, 14 + 6 * (k % 2))], "#E9D8A6", 6, borde=2)
        for sx in (-1, 1):
            linea(ctx, [(sx * 52, -20), (sx * 58, 30)], "#8A4B14", 20, borde=6)
            elipse(ctx, sx * 70, 34, 34, 16)
            rellena(ctx, hx("#4A2413"), 6)
        for k in range(3):               # brote
            ctx.move_to(-10 + k * 10, -330)
            ctx.curve_to(-26 + k * 22, -380, -40 + k * 38, -390, -50 + k * 48, -420)
            trazo(ctx, INK, 20)
            ctx.move_to(-10 + k * 10, -330)
            ctx.curve_to(-26 + k * 22, -380, -40 + k * 38, -390, -50 + k * 48, -420)
            trazo(ctx, hx("#C9A86A"), 10)
        ctx.move_to(0, -350)
        ctx.curve_to(30, -300, 180, -270, 180, -140)
        ctx.curve_to(180, -30, 90, 0, 0, 0)
        ctx.curve_to(-90, 0, -180, -30, -180, -140)
        ctx.curve_to(-180, -270, -30, -300, 0, -350)
        ctx.close_path()
        rellena(ctx, hx(col), 12)
        for dx in (-120, -62, 62, 120):
            ctx.move_to(dx * .1, -330)
            ctx.curve_to(dx * 1.2, -270, dx * 1.35, -90, dx * .3, -8)
            trazo(ctx, hx(color2), 7, .85)
        ctx.move_to(-130, -210)
        ctx.curve_to(-110, -260, -80, -274, -50, -290)
        trazo(ctx, hx("#FFD9A0"), 13, .8)
        carita(ctx, 0, -176, 104, 1.35, ojos=cara[0], boca=cara[1], ceja=cara[2], look=mira, dy_boca=60)
        if panuelo:
            ctx.move_to(-160, -132)
            ctx.curve_to(-80, -104, 80, -104, 160, -132)
            ctx.curve_to(120, -70, 50, -34, 0, -14)
            ctx.curve_to(-50, -34, -120, -70, -160, -132)
            ctx.close_path()
            rellena(ctx, hx("#C1121F"), 9)
            for (dx, dy) in ((-70, -92), (0, -80), (70, -92), (-34, -58), (34, -58)):
                bola(ctx, dx, dy, 8, "#FFFFFF", .01)
        if gorro:
            sombrero(ctx, -262, 1.15)
        if brazos:
            for sx in (-1, 1):
                mx, my = sx * 236, -150 + 6 * sin(t * 6 + sx)
                for c, w_ in ((INK, 36), (hx("#8A4B14"), 22)):
                    ctx.move_to(sx * 168, -120)
                    ctx.curve_to(sx * 210, -90, sx * 236, -100, mx, my)
                    trazo(ctx, c, w_)
                ctx.save()
                ctx.translate(mx, my)
                brazos(ctx, sx)
                ctx.restore()
                bola(ctx, mx, my, 21, "#FFFFFF", 7)


def cocina_oeste(ctx):
    degrade(ctx, 0, 0, W, 1240, "#5A0F1E", "#B7311F", "#F07B24", "#FFC75A")
    bola(ctx, 540, 830, 270, "#FFE39A", .01)
    bola(ctx, 540, 830, 230, "#FFF2C7", .01)
    # mesetas que en realidad son electrodomésticos
    for x, y, w_, h_, c in ((-40, 560, 250, 700, "#7A1E22"), (870, 640, 260, 620, "#7A1E22"), (210, 900, 150, 360, "#93291F")):
        caja(ctx, x, y, w_, h_, c, 12, 10)
    linea(ctx, [(30, 660), (30, 860)], "#4A1015", 16)       # heladera
    linea(ctx, [(-40, 880), (210, 880)], "#4A1015", 9)
    for k in range(4):
        bola(ctx, 920 + k * 46, 700, 14, "#4A1015", 2)
    caja(ctx, 905, 760, 190, 180, "#4A1015", 12, 6)
    caja(ctx, 238, 840, 94, 60, "#93291F", 14, 9)
    linea(ctx, [(332, 900), (380, 860)], "#93291F", 24, borde=7)
    degrade(ctx, 0, 1230, W, 690, "#D88A3D", "#8A4A1C", "#4A230E")
    linea(ctx, [(0, 1230), (W, 1230)], INK, 13)
    for k in range(10):
        ctx.move_to(0, 1290 + k * 60)
        ctx.curve_to(300, 1270 + k * 64, 700, 1320 + k * 58, W, 1290 + k * 62)
        trazo(ctx, hx("#8A4A1C"), 5, .6)


def rodadora(ctx, x, y, t):
    with en(ctx, x, y, 1, -t * 6):       # plantita rodante de perejil
        for k in range(8):
            a = k * TAU / 8
            linea(ctx, [(0, 0), (50 * cos(a), 50 * sin(a))], "#7A9E3A", 9, borde=3)
            bola(ctx, 56 * cos(a), 56 * sin(a), 14, "#8DB13F", 4)


def franjas(ctx, a=1.0):
    ctx.set_source_rgb(0, 0, 0)
    ctx.rectangle(0, 0, W, 130 * a)
    ctx.rectangle(0, H - 130 * a, W, 130 * a)
    ctx.fill()


TARM = b(0, "armada")


def chorro(ctx, x0, y0, x1, y1, q, t, w=16, col="#9EE8FF"):
    if q <= 0:
        return
    n = 14
    for k in range(n):
        f = k / n
        if f > q:
            break
        x, y = lerp(x0, x1, f), lerp(y0, y1, f) - 60 * sin(pi * f)
        bola(ctx, x + 5 * sin(t * 30 + k), y + 5 * cos(t * 27 + k), w * (.6 + .6 * f), col, 5)


def d_armada(ctx, u):
    fijo(ctx, "oeste", cocina_oeste)
    rodadora(ctx, 1200 - ((u + 1.2) * 420) % 1500, 1215 - 50 * abs(sin(u * 5)), u)
    saca = 1 if u < .5 and u > -.6 else (1 - prog(u, .5, .25) if u < TARM - .3 else prog(u, TARM - .22, .16, "out"))
    if u < -.6:
        saca = 0
    disp = u > TARM - .02
    tem = max(0, 1 - (u - TARM) / .5) if disp else 0
    ctx.save()
    ctx.translate(14 * tem * sin(u * 85), 10 * tem * sin(u * 73))
    z = 1.0 + .10 * prog(u, 0, TARM) + .12 * prog(u, TARM - .1, .15)
    zoom(ctx, z, 540, 1050)
    elipse(ctx, 540, 1390, 270, 34)
    ctx.set_source_rgba(.2, .05, 0, .4)
    ctx.fill()

    def arma(c, sx):
        if saca > .1:
            with en(c, sx * 6, -6, 1.25 * saca):
                c.scale(sx, 1)
                c.rotate(lerp(1.2, -.12, saca) + .05 * sin(u * 8))
                pistola(c)

    br = 8 * sin(u * 4)
    cebolla(ctx, 540, 1350 + br * .3, 1.36, u, ("open" if (u % 2.2) > .12 or u < .5 or u > TARM - .4 else "closed", "flat", "angry"), brazos=arma, mira=(.7 * sin(u * 2.6), .1), rot=.02 * sin(u * 3))
    ctx.restore()
    if disp:
        q = clamp((u - TARM) / .25)
        for sx in (-1, 1):
            chorro(ctx, 540 + sx * 500, 1130, 540 + sx * 900, 900, q, u, 20)
        for (x, y, r, f) in azar(16, (60, 1020), (180, 1400), (16, 60), (0, .3), semilla=9):    # salpica la cámara
            e = pop(u, TARM + .05 + f, .15)
            if e:
                with en(ctx, x, y + 90 * max(0, u - TARM - f - .2) ** 2 * 4, e):
                    elipse(ctx, 0, 0, r, r * 1.15)
                    ctx.set_source_rgba(.75, .93, 1, .55)
                    ctx.fill_preserve()
                    trazo(ctx, BLANCO, 5, .9)
    franjas(ctx)
    if u > TARM - .1:
        with en(ctx, 540, 330, pop(u, TARM - .1, .2), -.03):
            texto(ctx, "ARMADA", 0, 0, 210, fill=hx("#FFC93C"), sw=20)


# ------------------------------------------------------------------ millones de años de mordiscones
def pradera(ctx):
    for k, (a, c, p1, p2) in enumerate((("#7A5CA8", "#F2B5A0", "#8A6F4E", "#4A3726"), ("#3E8E8B", "#F9E2A5", "#7FA35B", "#3F5B2B"), ("#4C6FB5", "#FFD9A0", "#B88A4A", "#5F4320"))):
        degrade(ctx, k * W, 0, W, 1260, a, c)
        for x in (150, 620, 980):
            elipse(ctx, k * W + x, 1260, 330, 130 + 40 * k)
            rellena(ctx, hx(p1), 8)
        degrade(ctx, k * W, 1250, W, 670, p1, p2)


def bestia(ctx, x, y, s, t, tipo, muerde=0.0, llora=0.0):
    """Tres épocas: ratoncito, ciervo y oso, todos de frente a la cebolla (miran a la derecha)."""
    col = ("#A39BA8", "#B9773F", "#6B4A35")[tipo]
    with en(ctx, x, y, s, -.12 * llora):
        paso = 10 * sin(t * 13) * (1 - muerde)
        for dx in (-110, -60, 40, 90):
            linea(ctx, [(dx, -90), (dx + paso * (1 if dx > 0 else -1), 0)], col, 34, borde=8)
        elipse(ctx, -10, -140, 170, 96)
        rellena(ctx, hx(col), 10)
        if tipo == 0:
            ctx.move_to(-170, -130)
            ctx.curve_to(-260, -150, -260, -250, -330, -220 + 20 * sin(t * 6))
            trazo(ctx, INK, 16)
        hxx, hy = 170 + 34 * muerde - 30 * llora, -230 + 20 * muerde - 30 * llora
        with en(ctx, hxx, hy, 1):
            if tipo == 1:
                for sx in (-1, 1):
                    linea(ctx, [(sx * 30, -60), (sx * 60, -160), (sx * 40, -220)], "#7A4A22", 14, borde=5)
                    linea(ctx, [(sx * 52, -130), (sx * 100, -170)], "#7A4A22", 13, borde=5)
            r = (60, 34, 40)[tipo]
            for sx in (-1, 1):
                bola(ctx, sx * 66 - 14, -62, r, col, 8)
            bola(ctx, 0, 0, 92, col, 10)
            elipse(ctx, 62, 26, 58, 44 + 14 * muerde)
            rellena(ctx, hx("#EAD7C0"), 8)
            elipse(ctx, 104, 4, 18, 13)
            ctx.set_source_rgb(*INK)
            ctx.fill()
            ab = 10 + 40 * muerde * abs(sin(t * 12)) + 26 * llora
            elipse(ctx, 70, 44, 30, ab * .6)
            rellena(ctx, hx("#8E2B3A"), 6)
            carita(ctx, 16, -26, 60, .95, ojos="closed" if llora > .3 else "open", boca="", ceja="worried" if llora > .3 else "angry")
            if llora > .3:
                for k in range(4):
                    q = (t * 2 + k / 4) % 1
                    bola(ctx, -14 + 62 * (k % 2), -10 + 180 * q, 13, "#7FD8FF", 5)


def d_animales(ctx, t):
    tm = b(1, "millones")
    ti = [b(1) - .2, tm - .1, b(1, "animales") - .1]
    x0 = W * (prog(t, ti[1], .4) + prog(t, ti[2], .4))
    ctx.translate(-x0, 0)
    fijo(ctx, "pradera", pradera, w=3 * W)
    fin = b(2)
    for k in range(3):
        cx = k * W
        t0 = ti[k]
        t1 = ti[k + 1] if k < 2 else fin
        if k == 0:
            t0 = b(1) - .1
        m = prog(t, t0 + (t1 - t0) * .35, .25)
        ll = prog(t, t0 + (t1 - t0) * .62, .2)
        if k == 2:
            tmu = b(1, "morderla") - .1
            m, ll = prog(t, tmu - .35, .3), prog(t, tmu + .25, .15)
        n = 1 + k
        cebolla(ctx, cx + 770, 1330, .95 + .1 * k, t, ("open" if ll > .3 else "closed", "smile" if ll < .3 else "grin", None if ll < .3 else "angry"), gorro=False, panuelo=False,
                col=("#C9A86A", "#D49A48", "#E0913A")[k], rot=.05 * sin(t * 30) * (1 if 0 < m and ll < .2 else 0))
        bestia(ctx, cx + lerp(150, 380, m) - 90 * ll, 1350, (.8, 1.1, 1.35)[k], t, k, m, ll)
        if ll > .1:                      # la defensa
            for j in range(4 + 3 * n):
                a = -pi + .1 + j * (pi * .9) / (4 + 3 * n)
                q = (t * 1.6 + j * .27) % 1
                nube(ctx, cx + 740 + 330 * q * cos(a), 1090 + 330 * q * sin(a), .5 + .5 * q, t, GAS, .6 * (1 - q) * ll)
    ctx.translate(x0, 0)
    franjas(ctx)
    kartel(ctx, "MILLONES DE AÑOS", 540, 270, 84, t, tm - .1, box=hx("#FFC93C"))


def nube(ctx, x, y, s, t, col, a=.5):
    for k, (dx, dy, r) in enumerate(((-60, 10, 50), (0, -20, 64), (60, 6, 52), (8, 30, 54))):
        ctx.new_sub_path()
        ctx.arc(x + (dx + 7 * sin(t * 3 + k)) * s, y + (dy + 5 * cos(t * 2.4 + k)) * s, r * s, 0, TAU)
    ctx.set_source_rgba(*hx(col), a)
    ctx.fill()


# ------------------------------------------------------------------ la bomba por dentro
def d_bomba(ctx, t):
    """Corte de la cebolla: dos tanques, una pared, un reloj parado. Después baja el cuchillo."""
    degrade(ctx, 0, 0, W, H, "#1A0D12", "#3A1420", "#12080C")
    tp, tr, tmz, tgas = b(2, "separados"), b(5, "rompes"), b(5, "mezclan"), b(5, "gas")
    roto = prog(t, tr - .05, .12)
    mez = prog(t, tmz - .25, .7)
    tem = max(0, 1 - (t - tr) / .45) if t > tr else 0
    ctx.save()
    ctx.translate(16 * tem * sin(t * 88), 12 * tem * sin(t * 71))
    z = 1 + .06 * sin(t * .9)
    zoom(ctx, z, 540, 850)
    for k, (r, c) in enumerate(((520, "#C26F22"), (468, "#F6E3C0"), (430, "#E6C48E"), (392, "#FBF0DA"), (352, "#E6C48E"), (314, "#FFF8E8"))):
        ctx.arc(540, 850, r, 0, TAU)
        rellena(ctx, hx(c), 9)
    # tanques
    for sx, c, c2, nom in ((-1, "#E63946", "#FF8A92", "A"), (1, "#3FA34D", "#9BE29F", "B")):
        x = 540 + sx * 150
        caja(ctx, x - 116, 660, 232, 380, "#2B2D42", 40, 12)
        ctx.save()
        rrect(ctx, x - 98, 678, 196, 344, 28)
        ctx.clip()
        nivel = 740 + 9 * sin(t * 4 + sx) + 210 * mez
        ctx.move_to(x - 98, nivel)
        for j in range(9):
            ctx.line_to(x - 98 + j * 25, nivel + 9 * sin(t * 6 + j + sx))
        ctx.line_to(x + 98, 1030)
        ctx.line_to(x - 98, 1030)
        ctx.close_path()
        ctx.set_source_rgb(*hx(c))
        ctx.fill()
        for (dx, f, r) in azar(8, (-80, 80), (0, 1), (6, 16), semilla=3 + sx):
            q = (t * .5 + f) % 1
            ctx.arc(x + dx, lerp(1020, nivel, q), r, 0, TAU)
            ctx.set_source_rgba(*hx(c2), .8)
            ctx.fill()
        ctx.restore()
        texto(ctx, nom, x, 850, 130)
        linea(ctx, [(x, 660), (x, 600), (540 + sx * 60, 560)], c, 14, borde=5)
    # la pared
    for sx in (-1, 1):
        with en(ctx, 540 + sx * 60 * roto, 850 + 90 * roto * (sx > 0), 1, sx * .35 * roto):
            for j in range(6):
                caja(ctx, -34 if sx < 0 else 0, -200 + j * 66, 34, 60, "#8D99AE", 5, 6)
    # reloj y luz
    caja(ctx, 400, 480, 280, 110, "#111118", 18, 11)
    prende = (t * 2.4) % 1 < .5
    texto(ctx, "00:07" if t < tr else "¡BUM!", 540, 536, 84, fill=hx("#FF3B3B"), stroke=None)
    bola(ctx, 700, 520, 20, "#FF3B3B" if prende else "#5A1015", 6)
    if mez > 0:
        for (dx, vy, r, f) in azar(26, (-260, 260), (.5, 1.1), (50, 120), (0, 1), semilla=12):
            q = ((t - tmz) * vy + f) % 1
            if t - tmz + .25 > f * .5:
                nube(ctx, 540 + dx * (1 + q), 1010 - 1050 * q, r / 60 * (.5 + q), t + f, GAS, .62 * (1 - q) * mez)
    ctx.restore()
    kartel(ctx, "2 INGREDIENTES", 540, 260, 88, t, b(2, "dos") - .1, t1=b(2, "bomba") - .1, box=hx("#FFC93C"))
    kartel(ctx, "UNA BOMBA", 540, 260, 104, t, b(2, "bomba") - .05, t1=b(3) - .1, box=hx("#E63946"), fg=BLANCO, rot=-3)
    kartel(ctx, "QUIETA: NO PASA NADA", 540, 260, 74, t, b(3, "nadie") - .05, t1=tr - .3, box=hx("#9BE29F"))
    kartel(ctx, "GAS", 540, 260, 150, t, tgas - .05, box=hx(GAS), rot=-4)
    if b(3) - .1 < t < b(4):             # un dedo que se arrepiente
        q = prog(t, b(3), b(3, "toque") - b(3)) - 1.2 * prog(t, b(3, "toque") + .15, .25)
        with en(ctx, lerp(1500, 1010, q), 850 + 5 * sin(t * 22), 1.2, -.05):
            caja(ctx, 150, -110, 600, 220, "#3A5A8C", 40, 12)
            caja(ctx, 20, -90, 190, 180, "#F2BE94", 70, 11)
            caja(ctx, -170, -72, 260, 62, "#F2BE94", 31, 11)
            for k in range(3):
                caja(ctx, 0, -14 + k * 34, 90, 46, "#F2BE94", 23, 9)
    # el filo
    if t > tr - .3:
        y = lerp(-900, 190, prog(t, tr - .22, .17, "in")) - 700 * prog(t, tr + .5, .5)
        with en(ctx, 540, y, 1):
            poli(ctx, [(-90, -700), (90, -700), (90, 380), (0, 560), (-90, 380)], "#DDE4EC", 13)
            poli(ctx, [(0, -700), (90, -700), (90, 380), (0, 560)], "#B8C3CF", 1)
    # al final, el gas llega a los ojos
    te = b(5, "ojos") - .25
    if t > te:
        e = prog(t, te, .3, "out")
        for sx in (-1, 1):
            ojo(ctx, 540 + sx * 190, lerp(2100, 1180, e), 5.0, "wide", (sin(t * 9) * .5, -.7))
        ctx.set_source_rgba(*hx(GAS), .25 * e)
        ctx.paint()
    franjas(ctx)


def d_duelo(ctx, t):
    """Vos en la puerta, con el cuchillo; la cebolla de espaldas en primer plano."""
    fijo(ctx, "oeste", cocina_oeste)
    tc = b(4, "cuchillo")
    q = clamp((t - b(4)) / (b(5) - b(4)))
    zoom(ctx, 1 + .22 * q, 540, 820)
    # puertas vaivén
    for sx in (-1, 1):
        with en(ctx, 540 + sx * 250, 900, 1):
            ctx.scale(-sx * (.45 + .35 * abs(sin(t * 5)) * (1 - q)), 1)
            caja(ctx, 0, -170, 240, 330, "#8A4A1C", 16, 11)
            for j in range(6):
                linea(ctx, [(26, -130 + j * 50), (214, -130 + j * 50)], "#5F3212", 13)
    luz(ctx, 540, 850, 420, "#FFF6DC", .8)
    alza = prog(t, tc - .3, .25, "out")
    persona(ctx, 540, 1010, lerp(1.0, 1.25, q), VOS, md=(lerp(104, 116, alza), lerp(0, -170, alza)), mi=(-104, 0), pd=(56, 184), pi_=(-56, 184), ojos="open", boca="flat", ceja="angry",
            en_mano=lambda c, k: (poli(c, [(-16, -30), (16, -30), (24, -170), (-10, -210), (-16, -170)], "#E8EDF2", 7), caja(c, -15, -34, 30, 66, "#33333B", 8, 6)) if k == "d" else None)
    if alza > .9:
        destello(ctx, 700, 560, 120, t, tc - .05, .45)
    for sx in (-1, 1):                   # siluetas de cadera de la forajida
        _ = sx
    with en(ctx, 170, 1640, 2.0):
        ctx.move_to(0, -350)
        ctx.curve_to(30, -300, 180, -270, 180, -140)
        ctx.curve_to(180, 0, -180, 0, -180, -140)
        ctx.curve_to(-180, -270, -30, -300, 0, -350)
        ctx.close_path()
        ctx.set_source_rgb(*hx("#1E0B0F"))
        ctx.fill()
    ctx.identity_matrix()
    franjas(ctx)


# ------------------------------------------------------------------ laboratorio 2025
def labo(ctx):
    degrade(ctx, 0, 0, W, 1300, "#C7E3EA", "#EEF7F9")
    for x in range(0, W, 135):
        linea(ctx, [(x, 0), (x, 1300)], "#B3D4DC", 4)
    for y in range(0, 1300, 135):
        linea(ctx, [(0, y), (W, y)], "#B3D4DC", 4)
    caja(ctx, -20, 1290, W + 40, 60, "#FFFFFF", 6, 12)
    degrade(ctx, 0, 1350, W, 570, "#6C8C98", "#2E444D")


def guillotina(ctx, x, y, s, baja):
    with en(ctx, x, y, s):
        caja(ctx, -230, -30, 460, 46, "#8A5A2E", 8, 10)
        for sx in (-1, 1):
            caja(ctx, sx * 190 - 24, -720, 48, 700, "#B07A46", 8, 10)
        caja(ctx, -240, -760, 480, 60, "#8A5A2E", 10, 10)
        yy = lerp(-660, -260, baja)
        linea(ctx, [(0, -730), (0, yy)], "#5F3B1C", 9)
        poli(ctx, [(-164, yy), (164, yy), (164, yy + 90), (-164, yy + 170)], "#E1E8EE", 11)
        caja(ctx, -164, yy - 34, 328, 50, "#5C677D", 6, 9)


CIENT = look(peinado="largo", pelo="#8A4B2A", remera="#FFFFFF", manga="larga", guardapolvo=True, lentes=True)
CIENT2 = look(peinado="corto", pelo="#1D1D1D", piel="#D9A074", remera="#FFFFFF", manga="larga", guardapolvo=True)
TGUI, TDISP = b(6, "guillotina"), b(7, "dispara")


def d_labo(ctx, t):
    zoom(ctx, 1 + .10 * clamp((t - b(6)) / (TDISP - b(6))), 540, 1100)
    fijo(ctx, "labo", labo)
    tl = b(6, "lenta")
    corte = prog(t, TDISP - .35, .25, "in")
    persona(ctx, 175, 1110, 1.1, CIENT, md=(90, -120), mi=(-70, 0), cara=.6, ojos="wide" if t > TDISP else pestanea(t), boca="o" if t > TDISP else "smile", mira=(1, 0))
    persona(ctx, 935, 1110, 1.1, CIENT2, md=(60, -60), mi=(-88, -120), cara=-.6, ojos="wide" if t > TDISP else pestanea(t, fase=2), boca="o" if t > TDISP else "smile", mira=(-1, 0))
    cg = pop(t, TGUI - .25) if t < b(7) else 1
    if t > TGUI - .25:
        guillotina(ctx, 540, 1290, .95 * cg, corte)
    cebolla(ctx, 540, 1262, .62, t, ("wide" if t > b(7) else "open", "o" if t > b(7) else "flat", "worried" if TGUI < t < TDISP - .2 else "angry"), mira=(0, -1 if TGUI < t else 0), panuelo=False, gorro=t < TGUI)
    if t > TDISP - .12:
        qq = t - TDISP + .12
        for (a, v, r) in azar(60, (-pi * .97, -pi * .03), (350, 1300), (7, 18), semilla=13):
            d = v * (1 - 2.7 ** (-1.3 * qq))
            bola(ctx, 540 + d * cos(a), 1080 + d * sin(a) + 90 * qq * qq, r, GAS, 5)
        for k in range(14):
            a = -pi * .95 + k * pi * .9 / 13
            r1 = 1000 * min(1, qq * 2.4)
            linea(ctx, [(540 + 120 * cos(a), 1080 + 120 * sin(a)), (540 + r1 * cos(a), 1080 + r1 * sin(a))], "#F3FFD0", 8, max(0, .8 - qq * .5))
    ctx.identity_matrix() if False else zoom(ctx, 1 / (1 + .10 * clamp((t - b(6)) / (TDISP - b(6)))), 540, 1100)
    # visor de cámara
    for (cx, cy, sx, sy) in ((70, 190, 1, 1), (1010, 190, -1, 1), (70, 1400, 1, -1), (1010, 1400, -1, -1)):
        linea(ctx, [(cx, cy + 110 * sy), (cx, cy), (cx + 110 * sx, cy)], "#FFFFFF", 14, borde=5)
    if (t * 1.6) % 1 < .6:
        bola(ctx, 150, 260, 22, "#FF2D2D", 6)
    texto(ctx, "REC", 240, 262, 64, sw=9)
    texto(ctx, "2025", 900, 262, 64, sw=9)
    kartel(ctx, "CÁMARA SÚPER LENTA", 540, 420, 78, t, tl - .4, t1=TGUI - .3, box=hx("#FFC93C"))
    if t > TDISP - .05:
        with en(ctx, 540, 420, pop(t, TDISP - .05, .2), -.04):
            texto(ctx, "¡DISPARA!", 0, 0, 170, fill=hx("#FFC93C"), sw=18)


# ------------------------------------------------------------------ una capa a presión, y la ruta
TPER, TCH, T100 = b(8, "perfora"), b(8, "chorro"), b(8, "100")


def d_capa(ctx, t):
    if t < T100 - .75:
        degrade(ctx, 0, 0, W, H, "#F3D9A4", "#D9A050")
        inf = prog(t, b(8, "apretada") - .2, .8) * (1 - .55 * prog(t, TPER, .6))
        q = prog(t, TPER - .3, .25, "in")
        yc = 1000
        lat = .04 * sin(t * 20) * inf * (t < TPER)
        alto = 170 + 90 * inf
        for k in (1, 2):                 # capas vecinas
            y = yc + k * 250
            ctx.move_to(-40, y)
            ctx.curve_to(300, y - 60, 780, y - 60, 1120, y)
            ctx.line_to(1120, y + 190)
            ctx.curve_to(780, y + 130, 300, y + 130, -40, y + 190)
            ctx.close_path()
            rellena(ctx, hx("#EFD9A8"), 11)
        ctx.move_to(-40, yc)
        ctx.curve_to(260, yc - alto * (1 + lat), 820, yc - alto * (1 + lat), 1120, yc)
        ctx.line_to(1120, yc + 190)
        ctx.curve_to(820, yc + 130, 260, yc + 130, -40, yc + 190)
        ctx.close_path()
        rellena(ctx, hx("#D6EE8C"), 16)
        for (x, y, r, f) in azar(34, (40, 1040), (yc - 50, yc + 110), (26, 44), (0, 6), semilla=5):   # celulitas apretadas
            bola(ctx, x + 6 * inf * sin(t * 18 + f), y + 5 * inf * cos(t * 15 + f), r * (1 + .15 * inf), "#B5D957", 6)
        for (x, y) in ((260, yc + 20), (540, yc), (820, yc + 20)):
            carita(ctx, x, y, 60, .9, ojos="closed" if inf > .5 and t < TPER else "wide", boca="wavy" if t < TPER else "o", ceja="worried")
        if t < TPER - .2:
            for sx, x in ((1, 90), (-1, 990)):
                for j in range(2):
                    linea(ctx, [(x, yc + 40 + j * 70), (x + sx * (90 + 14 * sin(t * 9)), yc + 40 + j * 70)], "#E63946", 22, inf, 6)
        if t > TPER - .3:
            y = lerp(-500, yc - alto * .72 - 330, q)
            poli(ctx, [(480, y - 900), (600, y - 900), (600, y + 230), (540, y + 380), (480, y + 230)], "#DDE4EC", 13)
        if t > TPER - .05:               # chorro
            qq = t - TPER + .05
            for sx in (-1, 1):
                for (v, f, r) in azar(30, (.8, 1.25), (0, 1), (9, 26), semilla=20 + sx):
                    k = (qq * v * 2.4 + f) % 1
                    if qq * 2.4 > f:
                        bola(ctx, 540 + sx * (30 + 520 * k * (.5 + f * .6)), yc - alto * .7 - 1050 * k * (1.1 - f * .5), r * (.5 + k), GAS, 5)
        kartel(ctx, "A PRESIÓN", 540, 300, 110, t, b(8, "apretada") - .1, t1=TPER - .3, box=hx("#E63946"), fg=BLANCO)
        franjas(ctx)
        return
    # la carrera: gota contra auto
    degrade(ctx, 0, 0, W, 900, "#5A0F1E", "#F07B24", "#FFC75A")
    v = (t - T100 + .75)
    for k in range(7):
        x = (k * 260 - v * 900) % 1820 - 300
        caja(ctx, x, 640 - 60 * (k % 3), 130, 300 + 60 * (k % 3), "#7A1E22", 6, 8)
    degrade(ctx, 0, 900, W, 1020, "#4A4A55", "#22222A")
    for k in range(7):
        x = (k * 300 - v * 2600) % 2100 - 300
        caja(ctx, x, 1180, 180, 26, "#FFFFFF", 6, .01)
    for (y, f) in azar(16, (500, 1400), (0, 1), semilla=3):
        x = 1300 - ((v * 3 + f) % 1) * 1800
        linea(ctx, [(x, y), (x + 260, y)], "#FFFFFF", 7, .5)
    xa = lerp(620, 90, prog(t, T100 - .3, 1.0))
    with en(ctx, xa + 160, 1080 + 5 * sin(t * 50), 1.1):     # auto que se queda atrás
        caja(ctx, -170, -70, 340, 90, "#29C7F2", 30, 11)
        poli(ctx, [(-100, -66), (-60, -140), (60, -140), (110, -66)], "#9EE8FF", 11)
        for dx in (-100, 100):
            bola(ctx, dx, 24, 42, "#22222A", 9)
            bola(ctx, dx, 24, 17, "#CED4DA", 5)
        with en(ctx, 0, -104, .5):
            carita(ctx, 0, 0, 60, 1, ojos="wide", boca="o")
    xg = lerp(200, 780, prog(t, T100 - .5, .9, "out"))
    for k in range(9):
        bola(ctx, xg - 60 - k * 62, 1290 + 10 * sin(t * 40 + k), 34 - k * 3.4, GAS, 6)
    with en(ctx, xg, 1290 + 6 * sin(t * 45), 1.5):
        ctx.move_to(90, 0)
        ctx.curve_to(80, -54, 0, -60, -90, 0)
        ctx.curve_to(0, 60, 80, 54, 90, 0)
        rellena(ctx, hx(GAS), 8)
        carita(ctx, 30, -10, 44, .75, ojos="open", boca="grin", ceja="angry", look=(1, 0), dy_boca=26)
    kmh = int(lerp(0, 100, prog(t, T100 - .6, .6)))
    with en(ctx, 540, 400, 1):
        ctx.arc(0, 60, 250, pi, 0)
        ctx.close_path()
        rellena(ctx, hx("#1A0D12"), 15)
        for k in range(11):
            a = pi + k * pi / 10
            linea(ctx, [(200 * cos(a), 60 + 200 * sin(a)), (232 * cos(a), 60 + 232 * sin(a))], "#FF3B3B" if k > 7 else "#FFFFFF", 9)
        a = pi + pi * (kmh / 128) + .03 * sin(t * 50)
        linea(ctx, [(0, 60), (190 * cos(a), 60 + 190 * sin(a))], "#FFC93C", 15)
        bola(ctx, 0, 60, 26, "#FFC93C", 6)
        texto(ctx, "%s%d km/h" % ("+" if kmh >= 100 else "", kmh), 0, 140, 110, fill=hx("#FFC93C"), sw=14)
    franjas(ctx)


# ------------------------------------------------------------------ los ojos se lavan
def d_ojos(ctx, t):
    ctx.set_source_rgb(*hx("#F2BE94"))
    ctx.paint()
    degrade(ctx, 0, 0, W, 330, "#2E1F18", "#2E1F18")
    for k in range(12):
        poli(ctx, [(k * 100 - 40, 320), (k * 100 + 60, 320), (k * 100 + 10, 440 + 40 * (k % 2))], "#2E1F18", 1)
    ta, tl = b(9, "ataque"), b(9, "lavarse")
    lav = prog(t, tl - .25, .3)
    rojo = prog(t, b(9, "sienten"), .8)
    for sx in (-1, 1):
        x = 540 + sx * 250
        ap = 1 - .55 * rojo * (.6 + .4 * abs(sin(t * 9))) * (1 - lav)
        elipse(ctx, x, 830, 200, 190 * max(.1, ap))
        rellena(ctx, tuple(lerp(1, c, rojo * .8) for c in (1, .72, .72)), 14)
        ctx.save()
        elipse(ctx, x, 830, 194, 184 * max(.1, ap))
        ctx.clip()
        for k in range(8):
            a = k * TAU / 8 + .3
            linea(ctx, [(x + 190 * cos(a), 830 + 180 * sin(a)), (x + 130 * cos(a + .1), 830 + 120 * sin(a + .1)), (x + 110 * cos(a - .1), 830 + 96 * sin(a - .1))], "#E63946", 7, rojo)
        px, py = x + 30 * sin(t * 7), 830 + 14 * cos(t * 5)
        bola(ctx, px, py, 92, "#7A4A22", 10)
        bola(ctx, px, py, 48, INK, 1)
        bola(ctx, px - 30, py - 34, 20, "#FFFFFF", .01)
        if lav > 0:                      # limpiaparabrisas
            a = -pi / 2 + 1.0 * sin(t * 9)
            linea(ctx, [(x, 1040), (x + 300 * cos(a), 1040 + 300 * sin(a))], "#22222A", 24, lav)
        ctx.restore()
        linea(ctx, [(x - 150, 580 + 24 * rojo * (sx > 0) - 0), (x + 150, 580 + 24 * rojo * (sx < 0))], "#2E1F18", 44)
        if lav > 0:
            for k in range(12):          # lágrimas
                q = (t * 1.5 + k / 12) % 1
                xx = x + (k % 4 - 1.5) * 70
                with en(ctx, xx + 10 * sin(t * 6 + k), 980 + 900 * q * q, .9 * lav):
                    ctx.move_to(0, -46)
                    ctx.curve_to(16, -10, 34, 6, 30, 24)
                    ctx.arc(0, 22, 30, 0, pi)
                    ctx.curve_to(-34, 6, -16, -10, 0, -46)
                    ctx.close_path()
                    rellena(ctx, hx("#7FD8FF"), 6)
    ctx.move_to(500, 1130)
    ctx.curve_to(540, 1180, 600, 1170, 590, 1110)
    trazo(ctx, INK, 13)
    if t < tl:
        for (x, y, r, f) in azar(24, (0, W), (0, 1), (10, 30), (0, 1), semilla=8):       # gotas que llegan
            q = (t * 1.5 + f) % 1
            sx = 1 if x > 540 else -1
            bola(ctx, lerp(x, 540 + sx * 250, q), lerp(1700, 850, q), r * (1.6 - q), GAS, 5)
    kartel(ctx, "¡ATAQUE!", 540, 210, 120, t, ta - .1, t1=tl - .3, box=hx("#E63946"), fg=BLANCO, rot=-3)
    kartel(ctx, "MODO LAVADO", 540, 210, 104, t, tl - .2, box=hx("#7FD8FF"))


def d_llora(ctx, t):
    fijo(ctx, "oeste", cocina_oeste)
    f = t * 12
    tt = b(10, "triste")
    persona(ctx, 540, 1080, 1.75, VOS, md=(110, -130 - 14 * sin(f * .5)), mi=(-90, -20), ojos="closed", boca="grin", rubor=True, cabeza=.05 * sin(f * .4),
            en_mano=lambda c, k: (caja(c, -15, -34, 30, 66, "#33333B", 8, 6), poli(c, [(-16, -30), (16, -30), (24, -150), (-10, -180), (-16, -150)], "#E8EDF2", 7)) if k == "d" else None)
    for sx in (-1, 1):
        for k in range(9):
            q = (t * 1.8 + k / 9) % 1
            bola(ctx, 540 + sx * (54 + 240 * q), 690 - 130 * sin(pi * q * .8) + 420 * q * q, 13 + 5 * sin(k), "#7FD8FF", 5)
    kartel(ctx, "TRISTE", 540, 300, 110, t, tt - .15, box=BLANCO)
    if t > tt + .1:
        cruz_roja(ctx, 540, 300, 1.1 * pop(t, tt + .1, .2))
    franjas(ctx)


# ------------------------------------------------------------------ el truco de la abuela
ABUELA = look(peinado="rodete", pelo="#E3E3EA", remera="#8D5A97", vestido=True, lentes=True)


def d_frio(ctx, t):
    ta, ts = b(11, "abuela"), b(11, "sirvio")
    degrade(ctx, 0, 0, W, 1300, "#BFE6F2", "#EAF8FC")
    degrade(ctx, 0, 1300, W, 620, "#7FA8B5", "#3E5C66")
    caja(ctx, 470, 230, 560, 1110, "#FFFFFF", 40, 15)
    degrade(ctx, 510, 270, 480, 1030, "#A5DDF0", "#DDF5FC")
    for y in (560, 930):
        caja(ctx, 510, y, 480, 26, "#FFFFFF", 4, 7)
    for (x, y, c, r) in ((590, 520, "#E63946", 40), (690, 510, "#7CB342", 50), (880, 500, "#F2A541", 56)):
        bola(ctx, x, y, r, c, 8)
    disp = t > ts - .05
    tem = 5 * sin(t * 60) if not disp else 0
    cebolla(ctx, 750 + tem, 1255, .95, t, ("open", "wavy" if not disp else "grin", "worried" if not disp else "angry"), panuelo=True, gorro=True, col="#C9B48A" if not disp else "#D9A45A")
    for (x, y, f) in azar(16, (520, 980), (290, 1250), (0, 6), semilla=6):     # nieve
        yy = 290 + (y - 290 + t * 130) % 980
        for a in (0, pi / 3, 2 * pi / 3):
            linea(ctx, [(x - 13 * cos(a), yy - 13 * sin(a)), (x + 13 * cos(a), yy + 13 * sin(a))], "#FFFFFF", 5)
    persona(ctx, 240, 1130, 1.3, ABUELA, md=(112, -110) if not disp else (60, -230), mi=(-84, 0) if not disp else (-60, -230), cara=.5, ojos="happy" if not disp else "wide", boca="smile" if not disp else "o", ceja=None if not disp else "up")
    if disp:
        for (a, v, r, f) in azar(40, (-pi * 1.02, -pi * .55), (300, 1000), (10, 24), (0, 1), semilla=5):
            q = ((t - ts) * 1.6 + f * .3) % 1
            bola(ctx, 740 + v * q * cos(a), 1050 + v * q * sin(a), r * (1 - .4 * q), GAS, 5)
    kartel(ctx, "TRUCO DE LA ABUELA", 540, 160, 76, t, ta - .5, t1=ts - .1, box=hx("#E6CCF2"))
    sello(ctx, "NO SIRVE", 300, 480, 116, t, ts)


# ------------------------------------------------------------------ con filo y sin filo
def d_filo(ctx, t):
    ta, td, tn, tap, tm = b(12, "afilado"), b(12, "despacio"), b(13, "sin"), b(13, "aplasta"), b(13, "disparar")
    seg = prog(t, b(13) - .1, .3)
    # arriba: afilado; abajo: sin filo
    for k in range(2):
        ctx.save()
        y0 = 0 if k == 0 else 960
        alto = 1920
        if k == 1:
            y0 = lerp(1920, 830, seg)
        ctx.rectangle(0, y0, W, alto + 200)
        ctx.clip()
        degrade(ctx, 0, y0, W, alto + 200, *(("#BFE8C6", "#E9F9EC") if k == 0 else ("#F7B0A5", "#FBDAD2")))
        if k == 0:
            esc, base = lerp(1.35, .86, seg), lerp(1310, 720, seg)
        else:
            esc, base = .86, y0 + 570
        caja(ctx, -20, base, W + 40, 60, "#C98B4A", 4, 12)
        if k == 0:
            q = clamp((t - b(12, "cuchillo") + .1) / (b(13) - b(12, "cuchillo")))
            x_c = 540
            sep = 34 * q
            for sx in (-1, 1):           # se abre limpia
                with en(ctx, x_c + sx * sep, base, esc, sx * .05 * q):
                    ctx.rectangle(-400 if sx < 0 else 0, -700, 400, 800)
                    ctx.clip()
                    cebolla(ctx, 0, 0, 1, t, ("closed" if q > .3 else "open", "flat", None), gorro=False, panuelo=False)
            with en(ctx, x_c, base - lerp(620, 190, q) * esc, esc, 0):
                poli(ctx, [(-22, -420), (22, -420), (20, 40), (0, 120), (-20, 40)], "#F4F8FB", 9)
                caja(ctx, -30, -580, 60, 180, "#33333B", 16, 9)
                f = (t * 1.1) % 1.4
                if f < .4:
                    with en(ctx, 10, -300 + 700 * f, 1, t * 3):
                        for a in range(4):
                            linea(ctx, [(0, 0), (40 * cos(a * pi / 2), 40 * sin(a * pi / 2))], "#FFFFFF", 10)
            for j in range(3):
                p = (t * .5 + j / 3) % 1
                bola(ctx, x_c + (j - 1) * 60 * esc, base - 340 * esc - 90 * p, 9, GAS, 4)
        else:
            ap = prog(t, tap - .15, .2) * (.75 + .25 * abs(sin(t * 9)))
            cebolla(ctx, 540, base, esc, t, ("wide", "o", "worried"), gorro=False, panuelo=False, aplasta=ap)
            with en(ctx, 540, base - lerp(470, 225, ap) * esc, esc * 1.05, .08 * sin(t * 25) * ap):
                poli(ctx, [(-34, -330), (34, -330), (34, 50), (22, 66), (6, 48), (-12, 70), (-34, 50)], "#A9ADB3", 9)
                for (dx, dy) in ((10, -200), (-14, -90), (14, -10)):
                    bola(ctx, dx, dy, 10, "#B5651D", 3)
                caja(ctx, -40, -480, 80, 170, "#5B3420", 16, 9)
            if t > tap - .05:
                fz = 1.0 if t < tm else 1.7
                for (a, v, r, f) in azar(int(38 * fz), (-pi * 1.02, .02), (300, 900), (11, 26), (0, 1), semilla=15):
                    p = ((t - tap) * 2.1 + f) % 1
                    bola(ctx, 540 + v * fz * .8 * p * cos(a), base - 200 + v * .8 * p * sin(a), r * (1 - .3 * p), GAS, 5)
        ctx.restore()
    if seg > .01:
        linea(ctx, [(0, lerp(1920, 830, seg)), (W, lerp(1920, 830, seg))], "#FFFFFF", 16, borde=6)
    kartel(ctx, "CON FILO", 210, 230, 74, t, ta - .15, box=BLANCO)
    kartel(ctx, "DESPACIO", 850, 230, 74, t, td - .15, box=BLANCO)
    if t > td + .1:
        tilde(ctx, 210, 370, 1.5 * pop(t, td + .1))
    kartel(ctx, "SIN FILO", 210, 940, 74, t, tn - .1, box=BLANCO)
    if t > tap:
        cruz_roja(ctx, 880, 960, .6 * pop(t, tap, .2))


# ------------------------------------------------------------------ ganaste... o no
def d_gana(ctx, t):
    fijo(ctx, "oeste", cocina_oeste)
    for k in range(16):
        a = k * TAU / 16 + t * .3
        ctx.move_to(540, 800)
        ctx.arc(540, 800, 1500, a, a + pi / 16)
        ctx.close_path()
    ctx.set_source_rgba(1, .95, .7, .35)
    ctx.fill()
    j = abs(sin(t * 8))
    persona(ctx, 540, 1090 - 40 * j, 1.7, VOS, md=(96, -252), mi=(-96, -252), ojos="happy", boca="grin", rubor=True, pd=(48, 184 - 14 * j), pi_=(-48, 184 - 14 * j))
    for (x, f, v, c) in azar(50, (0, W), (0, 1), (.3, .7), (0, 4), semilla=4):
        y = 2000 * ((t * v + f) % 1) - 40
        with en(ctx, x, y, 1, t * 5 + f * 9):
            caja(ctx, -14, -8, 28, 16, ("#FFC93C", "#E63946", "#29C7F2", "#9BE29F")[int(c) % 4], 3, 4)
    with en(ctx, 540, 270, pop(t, b(14) - .05, .2)):
        texto(ctx, "¡GANASTE!", 0, 0, 170, fill=hx("#FFC93C"), sw=18)
    franjas(ctx)


def d_heladera(ctx, t):
    tc = b(15, "cierras")
    degrade(ctx, 0, 0, W, H, "#7A1E22", "#3A0D14")
    caja(ctx, 130, 190, 820, 1180, "#F4F8FB", 44, 16)
    degrade(ctx, 180, 240, 720, 1080, "#BFE6F2", "#EAF8FC")
    for y in (560, 900):
        caja(ctx, 180, y, 720, 28, "#FFFFFF", 4, 7)
    for (x, y, r, c) in ((290, 500, 56, "#7CB342"), (430, 512, 44, "#E63946"), (760, 490, 66, "#F2A541"), (300, 850, 50, "#8D5A97")):
        bola(ctx, x, y, r, c, 9)
    e = prog(t, b(15) - .05, .5, "out")
    with en(ctx, lerp(1300, 580, e), 900, .92):   # media cebolla, vendada
        ctx.rectangle(-400, -700, 410, 800)
        ctx.save()
        ctx.clip()
        cebolla(ctx, 0, 0, 1, t, ("open", "flat", "angry"), gorro=False, panuelo=False)
        ctx.restore()
        ctx.new_path()
        ctx.move_to(8, -350)
        ctx.curve_to(60, -230, 60, -100, 8, 0)
        ctx.close_path()
        rellena(ctx, hx("#FBF0DA"), 9)
        with en(ctx, -90, -250, 1, -.5):
            caja(ctx, -60, -18, 120, 36, "#F6CFAE", 14, 6)
            caja(ctx, -20, -18, 40, 36, "#E8B48C", 2, 4)
    if e < 1:
        with en(ctx, lerp(1300, 580, e) + 130, 800, 1):
            caja(ctx, 40, -30, 600, 90, "#3A5A8C", 40, 11)
            bola(ctx, 30, 14, 56, "#F2BE94", 10)
    q = prog(t, tc - .15, .4, "in")
    if q > 0:
        ctx.save()
        ctx.translate(960, 0)
        ctx.scale(max(.02, q), 1)
        caja(ctx, -840, 180, 840, 1200, "#FFFFFF", 44, 16)
        caja(ctx, -790, 640, 44, 330, "#ADB5BD", 20, 9)
        caja(ctx, -520, 330, 180, 130, "#FFC93C", 6, 8)
        ctx.restore()
    franjas(ctx)


def d_bolsa(ctx, t):
    """Oscuridad, una bolsa de red y ojos que se abren de a uno."""
    tc = b(16, "cinco")
    luzq = prog(t, tc - .1, .35)
    fijo(ctx, "oeste", cocina_oeste)
    ctx.set_source_rgba(.03, .0, .03, .86 - .36 * luzq)
    ctx.paint()
    pos = ((400, 1330, .84), (690, 1330, .84), (300, 1090, .78), (545, 1080, .84), (790, 1090, .78))
    with alfa(ctx, .25 + .75 * luzq):
        for k, (x, y, s_) in enumerate(pos):
            cebolla(ctx, x, y, s_, t, ("closed", "flat", None), gorro=False, panuelo=False, rot=(.1, -.08, -.15, .04, .15)[k])
    for k, (x, y, s_) in enumerate(pos):
        t0 = b(16) + .1 + k * (tc - b(16)) / 5
        if t > t0:
            r = (.1, -.08, -.15, .04, .15)[k]
            with en(ctx, x, y, s_, r):
                luz(ctx, 0, -170, 170, "#FFC93C", .35)
                ap = pop(t, t0, .18)
                carita(ctx, 0, -176, 104, 1.45 * ap, ojos="open", boca="flat", ceja="angry", look=(clamp((540 - x) / 200, -1, 1), .1), dy_boca=62)
    ctx.save()                           # red
    ctx.move_to(540, 640)
    ctx.curve_to(700, 720, 1010, 900, 990, 1240)
    ctx.curve_to(980, 1400, 760, 1400, 540, 1400)
    ctx.curve_to(320, 1400, 100, 1400, 90, 1240)
    ctx.curve_to(70, 900, 380, 720, 540, 640)
    ctx.close_path()
    p = ctx.copy_path()
    ctx.clip()
    for k in range(-20, 40):
        ctx.move_to(k * 62 - 400, 500)
        ctx.line_to(k * 62 + 600, 1500)
        ctx.move_to(k * 62 + 600, 500)
        ctx.line_to(k * 62 - 400, 1500)
    trazo(ctx, hx("#E63946"), 6, .55)
    ctx.restore()
    ctx.append_path(p)
    trazo(ctx, hx("#E63946"), 14)
    linea(ctx, [(470, 640), (610, 640)], "#FFFFFF", 34, borde=8)
    for k in range(3):
        linea(ctx, [(520 + k * 20, 630), (480 + k * 60, 540)], "#E63946", 12, borde=4)
    franjas(ctx)
    if t > tc - .1:
        with en(ctx, 540, 330, pop(t, tc - .1, .2)):
            texto(ctx, "CINCO", 0, 0, 200, fill=hx("#FF3B3B"), sw=20)


def d_fin(ctx, t):
    d_armada(ctx, t - TOTAL)


S.ESCENAS = [
    (0.0, d_armada, "corte", 0),
    (b(1) - .1, d_animales, "izq", .3),
    (b(2) - .1, d_bomba, "entra", .45),
    (b(4) - .1, d_duelo, "corte", 0),
    (b(5) - .12, d_bomba, "entra", .3),
    (b(6) - .1, d_labo, "abajo", .35),
    (b(8) - .1, d_capa, "entra", .4),
    (b(9) - .1, d_ojos, "iris", .35),
    (b(10) - .1, d_llora, "sale", .4),
    (b(11) - .1, d_frio, "izq", .35),
    (b(12) - .1, d_filo, "arriba", .35),
    (b(14) - .08, d_gana, "iris", .3),
    (b(15) - .1, d_heladera, "abajo", .35),
    (b(16) - .1, d_bolsa, "corte", 0),
    (TOTAL - .42, d_fin, "entra", .3),
]


def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    ev(0, "whoosh", .3)
    ev(TARM - .2, "clic", .6)
    ev(TARM - .02, "siseo", .6, d=.8)
    ev(TARM - .02, "golpe", .7)
    for k in range(5):
        ev(TARM + .1 + k * .06, "plop", .3)
    for e in S.ESCENAS[1:]:
        ev(e[0], "whoosh", .28)
    ev(b(1, "millones") - .1, "whoosh", .35)
    ev(b(1, "animales") - .1, "whoosh", .35)
    ev(b(1, "morderla") - .1, "crunch", .7, d=.4)
    ev(b(1, "morderla") + .25, "siseo", .4, d=.7)
    k = b(2, "bomba")
    while k < b(4) - .15:
        ev(k, "beep", .28)
        k += .55
    ev(b(4), "crunch", .15, d=.5)
    ev(b(4, "cuchillo") - .1, "chispa", .5)
    ev(b(5, "rompes") - .05, "golpe", 1.0)
    ev(b(5, "rompes"), "clunk", .8)
    ev(b(5, "mezclan") - .2, "vertido", .5, d=1.2)
    ev(b(5, "gas") - .1, "siseo", .6, d=1.3)
    ev(b(6, "2025") - .1, "beep", .35)
    ev(TGUI - .2, "clunk", .5)
    ev(TDISP - .15, "golpe", 1.0)
    ev(TDISP - .1, "siseo", .7, d=1.1)
    ev(b(8, "apretada") - .2, "subida", .35)
    ev(TPER - .08, "crunch", .6, d=.25)
    ev(TPER, "siseo", .6, d=1.4)
    ev(T100 - .7, "subida", .4)
    ev(T100 - .1, "zumbido", .4)
    ev(b(9, "ataque") - .1, "alarma", .4, d=1.0)
    ev(b(9, "lavarse") - .2, "vertido", .6, d=1.3)
    ev(b(10, "triste") + .1, "clunk", .5)
    ev(b(11, "sirvio") - .05, "siseo", .5, d=.9)
    ev(b(11, "sirvio") + .1, "golpe", .7)
    ev(b(12, "afilado") - .15, "chispa", .4)
    ev(b(12, "despacio") + .1, "ding", .4)
    ev(b(13, "aplasta") - .1, "plop", .7)
    ev(b(13, "aplasta"), "siseo", .6, d=1.6)
    ev(b(14) - .05, "ding", .5)
    ev(b(14) + .1, "golpe", .5)
    ev(b(15, "cierras") + .22, "golpe", .8)
    for k in range(5):
        ev(b(16) + .1 + k * (b(16, "cinco") - b(16)) / 5, "pop", .5)
    ev(b(16, "cinco") - .1, "golpe", .8)
    return E


S.eventos = eventos

if __name__ == "__main__":
    S.main()
