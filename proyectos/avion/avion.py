"""Short "El misterio del jugo de tomate" (26/12/2026).

Mundo: afiche de viajes de los años 60. Naranja, crema y petróleo, formas planas, un avión cortado al medio y una
investigación con rueda de sospechosos.
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "comun"))
from escena import *  # noqa: E402,F401,F403

NARRACION = [
    "En los aviones de una aerolínea alemana se toma casi tanto jugo de tomate como cerveza.",        # 0
    "En tierra, esa misma gente ni lo mira.",                                                         # 1
    "La empresa se dio cuenta y quiso saber qué estaba pasando allá arriba.",                         # 2
    "Metieron personas en una cabina, bajaron la presión como en un vuelo y les sirvieron comida.",   # 3
    "Los mismos platos tenían menos gusto.",                                                          # 4
    "A lo salado le faltaba sal, y a lo dulce, azúcar.",                                              # 5
    "Una parte es culpa del aire, que es tan seco que te apaga la nariz,",                            # 6
    "y sin nariz casi no hay sabor.",                                                                 # 7
    "Pero faltaba el sospechoso más raro: el ruido.",                                                 # 8
    "En otro experimento, hicieron probar sabores a 48 personas mientras escuchaban el rugido de un avión.",
    "Lo dulce se apagó,",                                                                             # 10
    "y un solo sabor se volvió más fuerte: el de la carne, el queso y el tomate.",                    # 11
    "O sea que el cocinero del avión no es tan malo.",                                                # 12
    "Está cocinando para alguien que perdió la mitad del equipo.",                                    # 13
    "Después aterrizas, pruebas ese jugo en tu casa y no entiendes por qué te gustó tanto.",          # 14
    "Hasta que vuelves a subir.",                                                                     # 15
]
S = Corto(AQUI, NARRACION, cola=0.35, salida="el_misterio_del_jugo_de_tomate.mp4", sub={"color_activa": "#FF8C61"})
b, TOTAL = S.b, S.TOTAL

NAR, CRE, PET, TOM, AMB = "#F26B38", "#FFF1D6", "#1F6F78", "#D7263D", "#F2A541"
PAX = [look(remera="#F2A541", pantalon="#33415C", pelo="#5A3825", peinado="largo"),
       look(remera="#1F6F78", pantalon="#33415C", pelo="#2B2B33", barba="#2B2B33"),
       look(remera="#F26B38", pantalon="#33415C", pelo="#E0E0E0", peinado="rodete", lentes=True),
       look(remera="#7A9E7E", pantalon="#33415C", pelo="#1B1B1B", peinado="rulos", piel="#8D5A3B")]
VOS = look(remera="#F26B38", pantalon="#33415C", pelo="#3A261C")


def vaso(ctx, x, y, s=1.0, lleno=1.0, t=0.0, cara=None):
    """Vaso de jugo de tomate con apio; base en (x, y)."""
    with en(ctx, x, y, s):
        linea(ctx, [(14, -120), (46, -250)], "#8BC34A", 20, borde=6)
        for (dx, dy) in ((46, -256), (66, -236), (30, -248)):
            bola(ctx, dx, dy, 17, "#6BA53A", 5)
        pts = [(-62, -170), (62, -170), (50, 0), (-50, 0)]
        poli(ctx, pts, "#FFFFFF", 9)
        h = 150 * lleno
        w0, w1 = 45, 45 + 12 * h / 170
        poli(ctx, [(-w1, -8 - h), (w1, -8 - h), (w0, -8), (-w0, -8)], TOM, 1)
        linea(ctx, [(-34, -h + 10), (-28, -28)], "#FF8A8A", 9, .8)
        if cara:
            carita(ctx, 0, -92, 44, .62, ojos=cara[0], boca=cara[1], ceja=cara[2] if len(cara) > 2 else None, dy_boca=28)


def jarra(ctx, x, y, s=1.0):
    with en(ctx, x, y, s):
        ctx.arc(66, -80, 36, -1.5, 1.5)
        trazo(ctx, INK, 26)
        ctx.arc(66, -80, 36, -1.5, 1.5)
        trazo(ctx, hx("#FFFFFF"), 13)
        caja(ctx, -62, -160, 124, 160, "#F6B93B", 12, 9)
        for dx in (-30, 0, 30):
            linea(ctx, [(dx, -124), (dx, -24)], "#FFD87A", 9)
        for (dx, r) in ((-46, 26), (-10, 32), (32, 28)):
            bola(ctx, dx, -166, r, "#FFFFFF", 7)


def cielo(ctx, t, c1="#F9C784", c2="#FCE8C8"):
    fijo(ctx, "cielo" + c1, lambda c: (degrade(c, 0, 0, W, H, PET, "#5FA8A0", c1, c2), bola(c, 830, 420, 150, "#FFF7E3", .01),
                                       [(c.arc(830, 420, 150 + 70 * k, 0, TAU), c.set_source_rgba(1, .97, .88, .16), c.fill()) for k in (1, 2, 3)]))
    for k, (x, y, s_, v) in enumerate(((100, 250, 1.0, 70), (700, 160, .7, 45), (400, 1480, 1.5, 150), (1100, 1620, 1.8, 190), (900, 1420, 1.1, 120))):
        xx = (x - t * v) % 1700 - 300
        for r in ((0, 0, 330, 60), (60, -44, 200, 60), (-60, 40, 300, 50)):
            rrect(ctx, xx + r[0] * s_, y + r[1] * s_, r[2] * s_, r[3] * s_, 30 * s_)
            ctx.set_source_rgba(1, .98, .93, .95)
            ctx.fill()


# ------------------------------------------------------------------ el avión cortado al medio
def fuselaje(ctx):
    """Capa fija de 1500 x 900: avión visto de costado, abierto."""
    poli(ctx, [(1180, 250), (1400, -10), (1490, -10), (1430, 300)], NAR, 14)
    ctx.move_to(40, 420)
    ctx.curve_to(70, 200, 260, 120, 460, 120)
    ctx.line_to(1130, 130)
    ctx.curve_to(1320, 160, 1430, 260, 1470, 330)
    ctx.curve_to(1330, 560, 1200, 640, 960, 660)
    ctx.line_to(330, 660)
    ctx.curve_to(140, 640, 40, 560, 40, 420)
    ctx.close_path()
    rellena(ctx, hx(CRE), 16)
    ctx.save()
    ctx.move_to(40, 520)
    ctx.line_to(1420, 520)
    ctx.line_to(1300, 590)
    ctx.line_to(80, 590)
    ctx.close_path()
    ctx.set_source_rgb(*hx(NAR))
    ctx.fill()
    ctx.restore()
    poli(ctx, [(84, 330), (170, 230), (250, 230), (250, 330)], "#9ADBE8", 11)
    rrect(ctx, 300, 176, 900, 400, 60)
    rellena(ctx, hx("#8A4A2F"), 14)
    degrade(ctx, 316, 192, 868, 300, "#F7D9A8", "#EFBF7A")
    for x in range(360, 1180, 132):
        caja(ctx, x, 214, 66, 84, "#9ADBE8", 26, 8)
    rrect(ctx, 300, 176, 900, 400, 60)
    trazo(ctx, INK, 14)


T_JUGO, T_CERV, T_TANTO = b(0, "jugo"), b(0, "cerveza"), b(0, "tanto")


def d_avion(ctx, u):
    cielo(ctx, u - 0 if u > 0 else u + 0)
    cerca = 1 - prog(u, .55, 1.0) if u > 0 else prog(u, -.55, .5)
    z = 1 + .03 * sin(u * S.per(.7)) + .95 * cerca
    zoom(ctx, z, 430, 930)
    dy = 14 * sin(u * S.per(1.5))
    ctx.save()
    ctx.translate(0, dy)
    ctx.rotate(.012 * sin(u * S.per(1.0)))
    x0, y0, k = -235, 570, 1.06
    ctx.translate(x0, y0)
    ctx.scale(k, k)
    fijo(ctx, "fuselaje", fuselaje, 0, 0, 1510, 900)
    ctx.save()
    rrect(ctx, 306, 182, 888, 388, 56)
    ctx.clip()
    for i, L in enumerate((PAX[0], PAX[1], PAX[2], PAX[3])):
        x = 410 + i * 205
        caja(ctx, x - 78, 330, 52, 190, PET, 18, 8)
        caja(ctx, x - 78, 470, 130, 50, PET, 16, 8)
        q = max(0, sin(u * S.per(2.4) + i * 1.6))
        persona(ctx, x - 14, 470, .74, L, md=(lerp(88, 40, q), lerp(-70, -192, q)), mi=(-60, -30), **sentado(), ojos="happy" if q > .5 else pestanea(u, fase=i), boca="smile", cara=.4,
                en_mano=lambda c, m, q=q: vaso(c, 0, 34, .42, 1 - .3 * q) if m == "d" else None)
    # carrito
    xc = lerp(250, 1290, ((u + .9) / 5.2) % 1)
    persona(ctx, xc - 96, 440, .74, look(remera=PET, pantalon="#1D3B40", peinado="rodete", pelo="#C0632B", vestido=True), **{**anda(u * 9, 30), "md": (90, -70), "mi": (84, -60)}, cara=.7, boca="grin", ojos="happy")
    caja(ctx, xc - 30, 360, 130, 170, "#CED4DA", 10, 9)
    for i in range(3):
        vaso(ctx, xc + i * 40 - 4, 362, .42)
    for dx in (0, 74):
        bola(ctx, xc + dx, 540, 15, "#33333B", 5)
    ctx.restore()
    # ala y turbina
    poli(ctx, [(560, 600), (960, 600), (700, 850), (560, 850)], "#E9D8B4", 14)
    caja(ctx, 500, 700, 230, 116, NAR, 58, 12)
    with en(ctx, 510, 758, 1):
        ctx.scale(.34, 1)
        bola(ctx, 0, 0, 54, "#33333B", 8)
        for j in range(6):
            a = u * 22 + j * pi / 3
            linea(ctx, [(0, 0), (46 * cos(a), 46 * sin(a))], "#ADB5BD", 9)
    ctx.restore()
    # la carrera: vasos contra jarras
    nj = clamp((u - T_JUGO + .15) / (T_CERV - T_JUGO + .1)) if u > 0 else 0
    if u > T_JUGO - .15:
        for i in range(6):
            t0 = T_JUGO - .15 + i * .16
            if u > t0:
                y = 560 - i * 0
                vaso(ctx, 96 + i * 78, lerp(-60, y - 20, prog(u, t0, .22, "in")), .74)
        for i in range(6):
            t0 = T_CERV - .5 + i * .1
            if u > t0:
                jarra(ctx, 610 + i * 80, lerp(-60, 540, prog(u, t0, .22, "in")), .66)
        kartel(ctx, "JUGO DE TOMATE", 290, 300, 54, u, T_JUGO - .1, box=hx(TOM), fg=BLANCO)
        kartel(ctx, "CERVEZA", 810, 300, 54, u, T_CERV - .1, box=hx("#F6B93B"))
    _ = nj


# ------------------------------------------------------------------ en tierra
def super_(ctx):
    degrade(ctx, 0, 0, W, H, "#FCE8C8", "#F9D9A6")
    for y in (330, 690, 1050):
        caja(ctx, 40, y, 1000, 34, PET, 4, 10)
        r = azar(14, (0, 1), (.8, 1.1), semilla=y)
        x = 66
        for k, (c, h_) in enumerate(r):
            if y == 690 and 380 < x < 700:
                x += 70
                continue
            hh = 190 * h_
            caja(ctx, x, y - hh, 58, hh, (AMB, "#7A9E7E", "#5FA8A0", "#F7C59F", "#8D6A9F")[int(c * 5)], 12, 7)
            caja(ctx, x + 8, y - hh * .6, 42, hh * .3, CRE, 3, 4)
            x += 70
    caja(ctx, 30, 130, 26, 1160, "#134E55", 4, 9)
    caja(ctx, 1024, 130, 26, 1160, "#134E55", 4, 9)
    degrade(ctx, 0, 1290, W, 630, "#C9743B", "#7D3F1B")


def d_super(ctx, t):
    fijo(ctx, "super", super_)
    tm = b(1, "mira")
    luz(ctx, 540, 600, 260, "#FFFFFF", .8)
    vaso(ctx, 540, 690, 1.05, 1, t, ("open" if t < tm else "closed", "smile" if t < tm - .3 else "wavy", "worried"))
    if t > tm - .4:                      # telaraña
        a_ = prog(t, tm - .4, .4)
        for a in (2.0, 2.4, 2.8, 3.1):
            linea(ctx, [(700, 370), (700 + 210 * cos(a), 370 + 210 * sin(a))], "#8D99AE", 4, a_)
        for r in (70, 130, 190):
            ctx.arc(700, 370, r, 1.95, 3.15)
            trazo(ctx, hx("#8D99AE"), 4, a_)
    for k, L in enumerate((PAX[1], PAX[0], PAX[2])):
        x = lerp(-240, 1350, clamp((t - b(1) + .45 - k * .5) / 2.4))
        persona(ctx, x, 1190, 1.35, L, **{**anda(t * 11 + k * 2, 46), "mi": (-20, 10)}, cara=.8, ojos="closed", boca="flat", cabeza=-.12)
        caja(ctx, x + 60, 1200, 150, 90, "#CED4DA", 10, 8)


# ------------------------------------------------------------------ la empresa investiga
def terraza(ctx):
    degrade(ctx, 0, 0, W, 1300, "#134E55", "#3E8E8B", "#F9C784")
    for (x, y, r) in azar(26, (0, W), (0, 520), (2, 5), semilla=4):
        bola(ctx, x, y, r, "#FFFFFF", .01)
    for k in range(8):
        h_ = 200 + 110 * (k * 3 % 4)
        caja(ctx, k * 145 - 30, 1310 - h_, 130, h_, ("#0F3B40", "#17555C")[k % 2], 2, 6)
    caja(ctx, 40, 1180, 1000, 800, "#F2D3A7", 6, 14)
    caja(ctx, 0, 1150, 1080, 56, NAR, 8, 12)
    texto(ctx, "AEROLÍNEA", 540, 1290, 100, fill=hx(PET), stroke=None)


def avioncito(ctx, x, y, s, t, rot=0.0):
    with en(ctx, x, y, s, rot):
        poli(ctx, [(120, -20), (190, -110), (226, -110), (190, 0)], NAR, 9)
        ctx.move_to(-200, 20)
        ctx.curve_to(-190, -40, -110, -52, -40, -52)
        ctx.line_to(130, -48)
        ctx.curve_to(180, -40, 200, -20, 210, -8)
        ctx.curve_to(160, 40, 100, 48, 40, 50)
        ctx.line_to(-110, 50)
        ctx.curve_to(-170, 48, -200, 40, -200, 20)
        ctx.close_path()
        rellena(ctx, hx(CRE), 10)
        for dx in range(-100, 120, 44):
            bola(ctx, dx, -10, 12, "#9ADBE8", 5)
        poli(ctx, [(-40, 20), (60, 20), (20, 120), (-26, 120)], NAR, 9)


def d_empresa(ctx, t):
    fijo(ctx, "terraza", terraza)
    ta = b(2, "arriba")
    q = clamp((t - b(2)) / (b(3) - b(2)))
    ax, ay = lerp(1000, 330, q), 330 - 60 * sin(pi * q)
    for k in range(7):
        rrect(ctx, ax + 230 + k * 70, ay - 14 + 6 * k, 50, 12, 6)
        ctx.set_source_rgba(1, 1, 1, .7 - .09 * k)
        ctx.fill()
    avioncito(ctx, ax, ay, 1.0, t)
    jefe = look(remera="#33415C", pantalon="#33415C", manga="larga", pelo="#555", peinado="calvo", barba="#666", panza=10)
    a = math.atan2(ay - 860, ax - 520)
    persona(ctx, 430, 1010, 1.25, jefe, md=(86, -150), mi=(-20, -120), ojos="open", mira=(.6, -1), ceja="up", boca="o" if t > ta - .3 else "flat", cabeza=-.08)
    persona(ctx, 830, 1010, 1.2, look(remera="#F2A541", peinado="rodete", pelo="#5A3825", vestido=True), md=(100, -210 + 8 * sin(t * 8)), mi=(-50, -60), ojos="wide", mira=(-.8, -1), boca="o", ceja="up",
            en_mano=lambda c, k: caja(c, -40, -60, 86, 110, "#FFFFFF", 6, 7) if k == "i" else None)
    with en(ctx, 540, 830, 1, a + pi if False else a):
        for sx, w_, l0, l1 in ((1, 74, 10, 140), (1, 56, 130, 240), (1, 90, 230, 330)):
            caja(ctx, l0, -w_ / 2, l1 - l0, w_, ("#B08D57", "#D9B36C", "#B08D57")[(l0 > 100) + (l0 > 200)], 10, 9)
    linea(ctx, [(560, 850), (500, 1150)], "#6B4226", 18, borde=6)
    linea(ctx, [(560, 850), (640, 1150)], "#6B4226", 18, borde=6)
    signo(ctx, "?", 640, 560, 220, t, b(2, "saber") - .1, col=hx("#FFE8A3"))


# ------------------------------------------------------------------ cabina de prueba
def hangar(ctx):
    degrade(ctx, 0, 0, W, 1300, "#2B4A57", "#4C7A82")
    for x in range(0, W, 180):
        linea(ctx, [(x, 0), (x, 1300)], "#24404B", 12)
    degrade(ctx, 0, 1300, W, 620, "#7C8B90", "#3B474B")
    caja(ctx, 90, 470, 900, 760, CRE, 150, 18)
    caja(ctx, 90, 470, 900, 760, CRE, 150, 18)
    for x in (260, 760):
        caja(ctx, x, 1230, 80, 90, "#5C677D", 6, 11)
    caja(ctx, 160, 560, 760, 480, "#EFBF7A", 90, 14)


def d_cabina(ctx, t):
    fijo(ctx, "hangar", hangar)
    tb_, tc = b(3, "bajaron"), b(3, "sirvieron")
    q = prog(t, tb_ - .1, 1.0)
    vib = 3 * q * sin(t * 70) * (1 - prog(t, tb_ + 1.2, .5))
    ctx.translate(vib, 0)
    ctx.save()
    rrect(ctx, 167, 567, 746, 466, 84)
    ctx.clip()
    for i, L in enumerate((PAX[0], PAX[3], PAX[1])):
        x = 300 + i * 240
        e = prog(t, b(3) + .05 + i * .16, .5, "out")
        com = prog(t, tc + .2 + i * .1, .2)
        persona(ctx, x, lerp(1400, 960, e), .98, L, md=(64, -90 + 20 * sin(t * 6 + i) * com), mi=(-64, -40), pd=(50, 104), pi_=(-50, 104), ojos=pestanea(t, fase=i), boca="flat",
                ceja="worried" if q > .5 and not com else None, en_mano=lambda c, k, com=com: linea(c, [(0, 0), (20, -50)], "#CED4DA", 9, borde=4) if k == "d" and com > .5 else None)
    if q > 0:                            # aire que se escapa
        for (x, y, f) in azar(18, (180, 900), (590, 1000), (0, 1), semilla=3):
            k = (t * 1.3 + f) % 1
            linea(ctx, [(x, y - 160 * k), (x, y - 160 * k - 50)], "#FFFFFF", 7, .7 * (1 - k) * (1 - prog(t, tc, .3)))
    ctx.restore()
    caja(ctx, 150, 1010, 780, 44, "#8A4A2F", 14, 11)
    for i in range(3):                   # bandejas
        t0 = tc - .15 + i * .12
        if t > t0:
            y = lerp(700, 1006, prog(t, t0, .22, "in"))
            x = 300 + i * 240
            elipse(ctx, x, y, 86, 18)
            rellena(ctx, hx("#FFFFFF"), 8)
            bola(ctx, x - 26, y - 22, 26, "#C1693C", 7)
            bola(ctx, x + 28, y - 18, 22, "#8BC34A", 7)
    # manómetro
    with en(ctx, 540, 300, 1):
        bola(ctx, 0, 0, 160, "#FFFFFF", 16)
        for k in range(9):
            a = -2.4 + k * .6
            linea(ctx, [(122 * sin(a), -122 * cos(a)), (142 * sin(a), -142 * cos(a))], INK, 9)
        ctx.arc(0, 0, 108, pi * .75, pi * 1.2)
        trazo(ctx, hx(TOM), 18)
        a = lerp(1.7, -1.7, q) + .05 * sin(t * 30) * q
        linea(ctx, [(0, 0), (104 * sin(a), -104 * cos(a))], TOM, 14)
        bola(ctx, 0, 0, 18, INK, 1)
        texto(ctx, "PRESIÓN", 0, 78, 42, fill=INK, stroke=None)
    for sx in (-1, 1):                   # puertas que se cierran
        o = 1 - prog(t, tb_ - .5, .3, "in")
        _ = (sx, o)


# ------------------------------------------------------------------ menos gusto
def d_platos(ctx, t):
    cielo(ctx, t * .3, "#F7B267", "#FCE8C8")
    ctx.set_source_rgba(*hx(PET), .88)
    ctx.paint()
    for k in range(9):
        a = k * TAU / 9 + t * .15
        ctx.move_to(540, 860)
        ctx.arc(540, 860, 1500, a, a + pi / 9)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, .07)
        ctx.fill()
    tg, ts, ta = b(4, "gusto"), b(5, "sal"), b(5, "azucar")
    if t < b(5) - .1:
        for i, (x, tit) in enumerate(((290, "EN TIERRA"), (790, "EN VUELO"))):
            e = pop(t, b(4) - .1 + i * .25)
            g = prog(t, tg - .2, .5) if i else 0
            with en(ctx, x, 850, 1.0 * e):
                bola(ctx, 0, 60, 215, "#FFFFFF", 12, 215)
                bola(ctx, 0, 60, 165, "#F3EAD7", 5, 165)
                gris = lambda c, g=g: tuple(lerp(v, .62, g) for v in hx(c))  # noqa: E731
                bola(ctx, -46, 30, 84, gris("#B5532A"), 10, 66)
                for k in range(3):
                    linea(ctx, [(-96 + k * 40, 4), (-76 + k * 40, 56)], gris("#7A3216"), 10)
                for (dx, dy, r) in azar(9, (20, 110), (70, 150), (15, 24), semilla=4):
                    bola(ctx, dx, dy, r, gris("#7CB342"), 6)
                for (dx, dy, r) in azar(6, (-110, -10), (120, 180), (18, 26), semilla=6):
                    bola(ctx, dx, dy, r, gris("#F2A541"), 6)
                for k in range(3):
                    voluta(ctx, -60 + k * 60, -40, 210, t + k, "#FFFFFF", 26, .85 * (1 - g))
            kartel(ctx, tit, x, 480, 66, t, b(4) - .1 + i * .25, box=hx(CRE))
        kartel(ctx, "MENOS GUSTO", 790, 1230, 72, t, tg - .1, box=hx(TOM), fg=BLANCO, rot=-3)
        return
    for i, (x, t0, tit) in enumerate(((290, ts, "SALADO"), (790, ta, "DULCE"))):
        tin = b(5, "salado") if i == 0 else b(5, "dulce")
        e = pop(t, tin - .15)
        g = prog(t, t0 - .15, .35)
        with en(ctx, x, 760 + 6 * sin(t * 3 + i), 1.35 * e, (.12 if g > .5 else 0) * sin(t * 18) * (1 - prog(t, t0 + .4, .3))):
            if i == 0:
                caja(ctx, -70, -60, 140, 210, "#FFFFFF", 26, 11)
                ctx.move_to(-70, -56)
                ctx.curve_to(-60, -150, 60, -150, 70, -56)
                ctx.close_path()
                rellena(ctx, hx("#8D99AE"), 11)
                for dx in (-26, 0, 26):
                    bola(ctx, dx, -96, 7, INK, 1)
                h_ = lerp(160, 36, g)
                caja(ctx, -56, 138 - h_, 112, h_, "#DCE9F2", 14, 5)
            else:
                caja(ctx, -110, 0, 220, 130, "#C98B5B", 14, 10)
                caja(ctx, -122, -40, 244, 66, tuple(lerp(v, .7, g) for v in hx("#FF9EC7")), 30, 10)
                bola(ctx, 0, -62, 30, tuple(lerp(v, .6, g) for v in hx(TOM)), 8)
            carita(ctx, 0, 60 if i == 0 else 66, 56, .85, ojos="open" if g < .5 else "closed", boca="smile" if g < .5 else "wavy", ceja="worried" if g > .5 else None)
        if t > t0 - .15:                 # barra que baja
            for k in range(6):
                caja(ctx, x - 130, 1290 - k * 44, 260, 34, (TOM if k < 2 else AMB) if k < lerp(6, 2, g) else "#24505A", 8, 6)
        kartel(ctx, tit, x, 430, 76, t, tin - .1, box=hx(CRE))


# ------------------------------------------------------------------ la nariz es un desierto
def desierto(ctx):
    degrade(ctx, 0, 0, W, 1300, "#F26B38", "#F9A857", "#FFE1A8")
    bola(ctx, 780, 380, 150, "#FFF1C9", .01)
    for x, y, r, c in ((200, 1180, 460, "#E08E45"), (820, 1200, 520, "#D9803A")):
        elipse(ctx, x, y, r, 170)
        rellena(ctx, hx(c), 9)
    degrade(ctx, 0, 1200, W, 720, "#D9803A", "#8F4A1C")
    for (x, y, l, a) in azar(30, (0, W), (1260, 1880), (30, 90), (-.5, .5), semilla=5):
        linea(ctx, [(x, y), (x + l * cos(a), y + l * sin(a)), (x + l * 1.4, y + l * .7)], "#7D3F1B", 6, .6)


def d_desierto(ctx, t):
    fijo(ctx, "desierto", desierto)
    ts, tn = b(6, "seco"), b(6, "apaga")
    ap = prog(t, tn - .05, .2)
    for k in range(3):                   # calor
        ctx.move_to(0, 1080 + k * 40)
        for j in range(1, 28):
            ctx.line_to(j * 40, 1080 + k * 40 + 8 * sin(j + t * 6 + k))
        trazo(ctx, BLANCO, 5, .25)
    # cactus y planta rodadora
    for x, s_ in ((130, 1.0), (960, .8)):
        with en(ctx, x, 1290, s_):
            for col, w_ in ((INK, 72), (hx("#5B8E3E"), 54)):
                for pts in ([(0, 0), (0, -300)], [(0, -120), (80, -120), (80, -210)], [(0, -160), (-70, -160), (-70, -240)]):
                    ctx.move_to(*pts[0])
                    for p in pts[1:]:
                        ctx.line_to(*p)
                    trazo(ctx, col, w_)
    xr = 1250 - ((t - b(6)) * 330) % 1500
    with en(ctx, xr, 1330 - 60 * abs(sin(t * 5)), 1, -t * 5):
        for k in range(7):
            elipse(ctx, 0, 0, 62 - k * 3, 26 + k * 6)
            ctx.save()
            ctx.rotate(k * .6)
            ctx.restore()
            trazo(ctx, hx("#8A5A2E"), 7)
    # una nariz enorme, plantada en la arena
    with en(ctx, 540, 1270, 1.15, .015 * sin(t * 2)):
        ctx.move_to(-250, 0)
        ctx.curve_to(-330, -160, -170, -200, -130, -300)
        ctx.curve_to(-90, -430, -80, -620, 0, -630)
        ctx.curve_to(80, -620, 90, -430, 130, -300)
        ctx.curve_to(170, -200, 330, -160, 250, 0)
        ctx.curve_to(170, 50, 70, 30, 0, 40)
        ctx.curve_to(-70, 30, -170, 50, -250, 0)
        ctx.close_path()
        rellena(ctx, tuple(lerp(a, .58, ap * .75) for a in hx("#F2BE94")), 15)
        for sx in (-1, 1):
            elipse(ctx, sx * 116, -26, 56, 34)
            rellena(ctx, hx("#7A3B2E"), 9)
        for (pts) in ([(-60, -240), (-20, -300), (-50, -360)], [(70, -200), (40, -260), (80, -330), (50, -390)], [(-150, -110), (-110, -150), (-130, -190)]):
            linea(ctx, pts, "#A9653F", 9, prog(t, ts - .1, .4))
        carita(ctx, 0, -450, 90, 1.1, ojos="closed" if ap > .5 else "open", boca="flat", ceja="worried", dy_boca=70)
        # llave de luz
        caja(ctx, -56, -210, 112, 150, "#FFFFFF", 14, 9)
        caja(ctx, -24, -186 + 50 * ap, 48, 54, TOM if ap > .5 else "#6BCB77", 8, 7)
    kartel(ctx, "AIRE MUY SECO", 540, 290, 92, t, ts - .15, t1=tn - .1, box=hx(CRE))
    kartel(ctx, "NARIZ APAGADA", 540, 290, 92, t, tn, box=hx("#33415C"), fg=BLANCO)


def d_sinnariz(ctx, t):
    degrade(ctx, 0, 0, W, H, PET, "#134E55")
    tn = b(7, "nariz")
    ap = prog(t, tn - .1, .25)
    for k in range(10):
        a = k * TAU / 10 + t * .25
        ctx.move_to(540, 830)
        ctx.arc(540, 830, 1400, a, a + pi / 10)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, .05)
        ctx.fill()
    persona(ctx, 540, 1180, 1.8, VOS, md=(20, -222) if ap > .4 else (90, -40), mi=(-90, 0), ojos="open", ceja="worried" if ap > .4 else None, boca="flat" if ap > .4 else "smile")
    for k, c in enumerate((TOM, AMB, "#7CB342", "#FF9EC7", "#8D6A9F", "#F7D070")):    # sabores que giran y se borran
        a = k * TAU / 6 + t * 1.3
        r = 400 + 30 * sin(t * 3 + k)
        s_ = 1 - .85 * prog(t, b(7, "casi") - .1 + k * .1, .3)
        bola(ctx, 540 + r * cos(a), 770 + r * .95 * sin(a), 68 * s_, tuple(lerp(v, .55, 1 - s_) for v in hx(c)), 9)
    kartel(ctx, "SIN NARIZ, CASI NADA", 540, 230, 76, t, b(7, "casi") - .1, box=hx(CRE))


# ------------------------------------------------------------------ rueda de sospechosos
def d_rueda(ctx, t):
    degrade(ctx, 0, 0, W, H, "#D9C7A3", "#BFA877")
    for k in range(9):
        y = 420 + k * 104
        linea(ctx, [(0, y), (W, y)], "#8C7A53", 5 if k % 2 else 9)
        texto(ctx, "%d" % (200 - k * 20), 60, y - 24, 40, fill=hx("#8C7A53"), stroke=None)
    degrade(ctx, 0, 1300, W, 620, "#5C4B2E", "#2B2214")
    tr = b(8, "ruido")
    def aire(c):
        nube_ = ((-60, 0, 60), (0, -40, 80), (66, 0, 62), (0, 30, 76))
        for (dx, dy, r) in nube_:
            bola(c, dx, dy, r, "#FFE1A8", 9)
        for (dx, dy, r) in nube_:
            c.arc(dx, dy, r - 5, 0, TAU)
            c.set_source_rgb(*hx("#FFE1A8"))
            c.fill()

    def pres(c):
        bola(c, 0, 0, 104, "#FFFFFF", 12)
        a = -1.5 + .2 * sin(t * 5)
        linea(c, [(0, 0), (66 * sin(a), -66 * cos(a) - 0)], TOM, 11)

    def ruido(c):
        bola(c, 0, 0, 140, "#5C677D", 14)
        for j in range(12):
            a = t * 9 + j * TAU / 12
            linea(c, [(34 * cos(a), 34 * sin(a)), (118 * cos(a + .3), 118 * sin(a + .3))], "#ADB5BD", 17, borde=4)
        bola(c, 0, 0, 62, NAR, 9)

    for k, (x, fn, nom) in enumerate(((210, aire, "AIRE SECO"), (540, pres, "PRESIÓN"), (860, ruido, "¿?"))):
        e = prog(t, b(8) - .1 + k * .12, .35, "out")
        es = k == 2
        yb = 960 + 500 * (1 - e)
        for sx in (-1, 1):
            linea(ctx, [(x + sx * 30, yb + 90), (x + sx * 34, yb + 330)], "#33333B", 22, borde=6)
            elipse(ctx, x + sx * 44, yb + 336, 40, 18)
            rellena(ctx, INK, 4)
        with en(ctx, x, yb - (16 * abs(sin(t * 12)) if es and t > tr else 0), 1):
            fn(ctx)
            carita(ctx, 0, -14, 66, 1.0, ojos="open", boca="flat" if not es else "grin", ceja="worried" if not es else "angry")
        if not es and t > b(8, "sospechoso"):
            sello(ctx, "CÓMPLICE", x, 640, 50, t, b(8, "sospechoso") + k * .12)
        elif es:
            kartel(ctx, "EL RUIDO", x - 30, 640, 76, t, tr - .1, box=hx(TOM), fg=BLANCO)
    q = prog(t, b(8, "raro") - .2, .4)
    if q > 0:
        ctx.push_group()
        ctx.set_source_rgba(.06, .04, .02, .72 * q)
        ctx.paint()
        ctx.set_operator(cairo.OPERATOR_DEST_OUT)
        ctx.move_to(700, -50)
        ctx.line_to(1000, -50)
        ctx.line_to(1120, 1360)
        ctx.line_to(640, 1360)
        ctx.close_path()
        ctx.fill()
        ctx.pop_group_to_source()
        ctx.paint()
        kartel(ctx, "EL RUIDO", 830, 640, 76, t, tr - .1, box=hx(TOM), fg=BLANCO)
    if t > tr:
        for k in range(4):
            f = (t * 2 + k / 4) % 1
            ctx.arc(860, 960, 150 + 420 * f, 0, TAU)
            trazo(ctx, hx(NAR), 12, .7 * (1 - f))


# ------------------------------------------------------------------ 48 personas con auriculares
def d_auris(ctx, t):
    degrade(ctx, 0, 0, W, H, "#F9C784", "#F26B38")
    t48, tr = b(9, "48"), b(9, "rugido")
    z = lerp(2.5, 1.0, prog(t, t48 - .3, .8))
    ru = prog(t, tr - .15, .25)
    ctx.save()
    zoom(ctx, z, 540, 860)
    ctx.translate(9 * ru * sin(t * 80), 7 * ru * sin(t * 67))
    pieles, pelos = ("#F2BE94", "#8D5A3B", "#F6CFAE", "#A9714B"), ("#33261F", "#C0632B", "#E9C46A", "#222", "#DDD")
    rem = (PET, "#7A9E7E", AMB, "#8D6A9F", CRE)
    for j in range(8):
        for i in range(6):
            k = j * 6 + i
            L = look(piel=pieles[k * 7 % 4], pelo=pelos[k * 5 % 5], remera=rem[k * 3 % 5], peinado=("corto", "largo", "rulos", "calvo", "rodete")[k * 7 % 5])
            x, y = 105 + i * 174, 370 + j * 142
            pr = max(0, sin(t * 5 + k * 1.7))
            persona(ctx, x, y, .46, L, md=(lerp(80, 30, pr), lerp(0, -176, pr)), ojos=("wide" if ru > .5 else pestanea(t, fase=k * .37)), boca="o" if pr > .6 else "flat", ceja="worried" if ru > .5 else None,
                    pd=(20, 60), pi_=(-20, 60))
            for sx in (-1, 1):
                caja(ctx, x + sx * 40 - 11, y - 122, 22, 38, "#22222A", 9, 4)
            ctx.arc(x, y - 104, 42, pi * 1.12, pi * 1.88)
            trazo(ctx, hx("#22222A"), 9)
            caja(ctx, x - 70, y + 10, 140, 34, "#8A4A2F", 6, 5)
    ctx.restore()
    if ru > 0:
        for k in range(5):
            f = (t * 1.8 + k / 5) % 1
            ctx.move_to(-20, 300 + 900 * f)
            for j in range(1, 24):
                ctx.line_to(j * 48, 300 + 900 * f + 34 * sin(j * 1.3 + t * 30))
            trazo(ctx, BLANCO, 13, .5 * ru * sin(pi * f))
        avioncito(ctx, lerp(1400, -300, clamp((t - tr + .2) / 1.7)), 250, 1.15, t, .02 * sin(t * 40))
    kartel(ctx, "48 PERSONAS", 540, 220, 92, t, t48 - .1, t1=tr - .25, box=hx(CRE))


# ------------------------------------------------------------------ consola de sabores
SAB = (("DULCE", "#FF9EC7"), ("SALADO", "#DCE9F2"), ("ÁCIDO", "#D4E157"), ("AMARGO", "#8D6A4F"), ("UMAMI", TOM))


def d_consola(ctx, t):
    degrade(ctx, 0, 0, W, H, "#24303F", "#111821")
    tap, tf = b(10, "apago"), b(11, "fuerte")
    sub = prog(t, tf - .35, .6, "out")
    baj = prog(t, tap - .25, .5)
    if sub > 0:
        luz(ctx, 890, 700, 700, TOM, .55 * sub * (.8 + .2 * sin(t * 12)))
    caja(ctx, 50, 380, 980, 920, "#3B4A5F", 40, 14)
    for k, (nom, c) in enumerate(SAB):
        x = 148 + k * 196
        v = .55 + .02 * sin(t * 5 + k)
        if k == 0:
            v = lerp(v, .1, baj)
        if k == 4:
            v = lerp(v, 1.0, sub) + .02 * sub * sin(t * 25)
        caja(ctx, x - 13, 480, 26, 640, "#111821", 13, 5)
        for j in range(15):              # luces
            on = j / 15 < v
            caja(ctx, x + 40, 1100 - j * 42, 34, 28, c if on else "#26313F", 5, 3)
        y = 1110 - 620 * v
        caja(ctx, x - 58, y - 38, 116, 76, "#F1F3F8", 16, 9)
        linea(ctx, [(x - 40, y), (x + 40, y)], c, 12)
        texto(ctx, nom, x + 6, 1210, 46, stroke=None, fill=BLANCO if k != 0 or baj < .5 else hx("#6C757D"))
    kartel(ctx, "DULCE: APAGADO", 380, 270, 70, t, tap - .1, t1=b(11, "volvio") - .1, box=hx("#FF9EC7"))
    kartel(ctx, "¡SUBE!", 850, 270, 100, t, tf - .15, t1=b(11, "carne") - .3, box=hx(TOM), fg=BLANCO, rot=5)
    # los tres que ganan
    for k, w_ in enumerate(("carne", "queso", "tomate")):
        t0 = b(11, w_) - .12
        if t < t0:
            continue
        x, y = 210 + k * 330, 250
        with en(ctx, x, y, 1.15 * pop(t, t0), .07 * sin(t * 6 + k)):
            luz(ctx, 0, 0, 170, "#FFE8A3", .6)
            if k == 0:
                ctx.move_to(-100, 10)
                ctx.curve_to(-100, -90, 60, -100, 100, -20)
                ctx.curve_to(120, 50, 20, 90, -40, 70)
                ctx.curve_to(-80, 60, -100, 50, -100, 10)
                rellena(ctx, hx("#B5383B"), 11)
                bola(ctx, 40, -14, 24, "#FFF1E0", 7)
            elif k == 1:
                poli(ctx, [(-110, 40), (90, -80), (110, 40)], "#FFD54F", 11)
                poli(ctx, [(-110, 40), (110, 40), (110, 90), (-110, 90)], "#FFC107", 11)
                for (dx, dy, r) in ((40, 0, 18), (-20, 62, 15), (70, 64, 18)):
                    bola(ctx, dx, dy, r, "#E0A100", 5)
            else:
                bola(ctx, 0, 10, 92, TOM, 11, 82)
                for j in range(5):
                    a = -pi / 2 + (j - 2) * .6
                    linea(ctx, [(0, -62), (56 * cos(a), -62 + 50 * sin(a) + 26)], "#5B8E3E", 16, borde=5)
            carita(ctx, 0, 16 if k != 1 else 30, 52, .75, ojos="happy", boca="grin")
        destello(ctx, x, y, 170, t, t0, .5)


# ------------------------------------------------------------------ el cocinero y su equipo
CHEF = look(remera="#FFFFFF", manga="larga", pantalon="#33415C", piel="#E6B08A", pelo="#4A2C1D", barba="#4A2C1D", panza=16)


def gorro_chef(ctx):
    for (dx, r) in ((-48, 40), (0, 50), (48, 40)):
        bola(ctx, dx, -138, r, "#FFFFFF", 7)
    caja(ctx, -66, -138, 132, 76, "#FFFFFF", 8, 7)
    caja(ctx, -58, -146, 116, 40, "#FFFFFF", 14, .01)


CHEF["gorro"] = gorro_chef


def d_chef(ctx, t):
    degrade(ctx, 0, 0, W, 1300, "#CBD5DB", "#EAF0F2")
    for x in range(30, W, 210):
        caja(ctx, x, 250, 190, 250, "#AAB7BF", 14, 10)
        caja(ctx, x + 70, 360, 50, 16, "#6C757D", 8, 5)
    degrade(ctx, 0, 1300, W, 620, "#5C677D", "#2B2D42")
    tm = b(12, "malo")
    al = prog(t, tm - .2, .25)
    f = t * 9
    persona(ctx, 540, 1080, 1.6, CHEF, md=(110, -70 + 16 * sin(f)), mi=(-106, -60), ojos="happy" if al > .5 else "open", boca="grin" if al > .5 else "wavy", ceja=None if al > .5 else "worried",
            cabeza=.05 * sin(t * 4), rubor=al > .5)
    caja(ctx, -20, 1090, W + 40, 60, "#8D99AE", 6, 11)
    caja(ctx, -20, 1150, W + 40, 270, "#6C7A89", 4, 11)
    with en(ctx, 780, 1040 + 8 * sin(f), 1, .08 * sin(f)):
        linea(ctx, [(-60, 0), (-190, -30)], "#33333B", 24, borde=5)
        ctx.move_to(-80, -20)
        ctx.curve_to(-70, 60, 110, 60, 120, -20)
        ctx.close_path()
        rellena(ctx, hx("#33333B"), 9)
        for k in range(5):
            y = -40 - 100 * abs(sin(f * .5 + k * .5))
            bola(ctx, -40 + k * 34, y, 17, (TOM, "#7CB342", AMB)[k % 3], 6)
    for k in range(3):
        voluta(ctx, 220 + k * 60, 1060, 260, t + k, "#FFFFFF", 34, .9)
    caja(ctx, 180, 1030, 190, 66, NAR, 20, 10)
    for k, (x, tt) in enumerate(((210, b(12) + .1), (870, b(12, "cocinero")))):     # quejas que se tachan
        if t > tt:
            with en(ctx, x, 620 - 20 * k, pop(t, tt), -.06 + .12 * k):
                caja(ctx, -140, -70, 280, 140, "#FFFFFF", 50, 9)
                texto(ctx, ("¡PUAJ!", "¡SOSO!")[k], 0, 2, 70, fill=INK, stroke=None)
            cruz_roja(ctx, x, 620 - 20 * k, .95 * pop(t, tm - .15 + k * .1, .2) if t > tm - .15 + k * .1 else 0)


def cancha(ctx):
    degrade(ctx, 0, 0, W, 700, "#5FA8A0", "#F9C784")
    for (x, y, c) in [(20 + 54 * i + 27 * (j % 2), 300 + j * 52, (i * 7 + j * 3) % 5) for i in range(21) for j in range(8)]:
        bola(ctx, x, y, 21, ("#F26B38", "#FFF1D6", "#1F6F78", "#F2A541", "#33415C")[int(c)], 4)
    caja(ctx, -20, 700, W + 40, 90, PET, 4, 10)
    texto(ctx, "LOS SABORES F.C.", 540, 745, 60, stroke=None)
    for k in range(10):
        ctx.rectangle(0, 790 + k * 113, W, 113)
        ctx.set_source_rgb(*hx(("#6A994E", "#7FB069")[k % 2]))
        ctx.fill()
    linea(ctx, [(0, 1360), (W, 1360)], "#FFFFFF", 12)


def d_equipo(ctx, t):
    fijo(ctx, "cancha", cancha)
    tm = b(13, "perdio")
    # camisetas con cara de sabor: la mitad ve la roja
    cs = ("#FF9EC7", "#DCE9F2", "#F2BE94", "#D4E157", "#8D6A4F", TOM)
    noms = ("DULCE", "SAL", "NARIZ", "ÁCIDO", "AMARGO", "UMAMI")
    e = prog(t, tm - .5, .3, "out")
    if e > 0:                            # árbitro: el avión
        persona(ctx, lerp(1300, 600, e), 830, 1.05, look(remera="#22222A", pantalon="#22222A", pelo="#777"), md=(70, -258), mi=(-90, 0), ojos="wide", boca="o", ceja="angry",
                en_mano=lambda c, k: caja(c, -26, -92, 56, 84, TOM, 6, 7) if k == "d" else None)
    for k in range(6):
        x, y = 120 + k * 168, 1170 - 40 * (k % 2)
        va = prog(t, tm - .05 + k * .1, .55, "in") if k < 3 else 0
        y -= 14 * abs(sin(t * 7 + k)) * (1 - va)
        with alfa(ctx, 1 - va):
            with en(ctx, x - 500 * va, y + 60 * va, 1, -.6 * va):
                for sx in (-1, 1):
                    linea(ctx, [(sx * 26, 90), (sx * 28, 190)], cs[k], 20, borde=6)
                    elipse(ctx, sx * 34, 196, 30, 14)
                    rellena(ctx, INK, 3)
                bola(ctx, 0, 30, 80, cs[k], 10, 90)
                carita(ctx, 0, 0, 50, .8, ojos="open" if va == 0 else "wide", boca="smile" if t < tm else ("o" if k < 3 else "wavy"), ceja="worried" if t > tm else None)
                texto(ctx, noms[k], 0, 82, 30, sw=5)
    kartel(ctx, "MEDIO EQUIPO AFUERA", 540, 200, 76, t, b(13, "mitad") - .1, box=hx(TOM), fg=BLANCO)


# ------------------------------------------------------------------ en casa no es lo mismo, y otra vez arriba
def d_casa(ctx, t):
    ta, tj = b(14, "aterrizas"), b(14, "pruebas")
    if t < tj - .25:
        cielo(ctx, t)
        degrade(ctx, 0, 1300, W, 620, "#5C677D", "#2B2D42")
        for k in range(8):
            x = (k * 200 - t * 900) % 1600 - 200
            caja(ctx, x, 1560, 120, 20, "#FFFFFF", 6, 1)
        q = prog(t, b(14) - .1, ta + .2 - b(14), "out")
        x, y = 560, lerp(560, 1130, q)
        toca = t - ta - .1
        avioncito(ctx, x, y + (10 * sin(t * 50) * max(0, 1 - toca * 2) if toca > 0 else 0), 2.1, t, -.10 * (1 - q))
        if toca > 0:
            for (dx, vy, r, f) in azar(10, (0, 460), (20, 120), (24, 60), (0, 1), semilla=3):
                k = (toca * 1.6 + f) % 1
                bola(ctx, x + dx + 200 * k, 1310 - vy * k, r * k, "#FFFFFF", 5)
        return
    degrade(ctx, 0, 0, W, 1260, "#F7E3BE", "#F2C98A")
    for k in range(7):
        for j in range(6):
            with en(ctx, 80 + k * 160, 120 + j * 190, 1, pi / 4):
                caja(ctx, -34, -34, 68, 68, (AMB, "#E8B878")[(k + j) % 2], 14, .01)
    caja(ctx, 740, 300, 230, 260, PET, 10, 12)
    avioncito(ctx, 855, 430, .42, t)
    degrade(ctx, 0, 1260, W, 660, "#8A4A2F", "#4A2414")
    caja(ctx, 180, 850, 720, 330, PET, 90, 13)
    caja(ctx, 230, 1070, 620, 160, "#2A8791", 40, 11)
    tn = b(14, "entiendes")
    beb = prog(t, tj, .3) * (1 - prog(t, tn - .5, .25))
    dud = prog(t, tn - .25, .2)
    persona(ctx, 540, 1090, 1.6, VOS, md=(lerp(100, 26, beb), lerp(-60, -178, beb)), mi=(-70, 0) if dud < .5 else (-52, -262), pd=(60, 112), pi_=(-60, 112), ojos="closed" if beb > .5 else ("wide" if dud > .5 else "open"),
            boca="wavy" if dud > .5 else ("flat" if beb > .5 else "smile"), ceja="up" if dud > .5 else None, cabeza=.14 * dud - .1 * beb,
            en_mano=lambda c, k: vaso(c, 0, 50, .68, 1 - .4 * prog(t, tj + .2, .5)) if k == "d" else None)
    signo(ctx, "?", 830, 640, 230, t, tn - .1, col=hx(TOM))
    kartel(ctx, "¿Y ESTO ME GUSTABA?", 540, 190, 76, t, b(14, "gusto") - .3, box=hx(CRE))


def d_sube(ctx, t):
    u = t - TOTAL
    cielo(ctx, u)
    degrade(ctx, 0, 1360, W, 560, "#5C677D", "#2B2D42", a=1)
    q = prog(t, b(15), TOTAL - .75 - b(15), "in")
    ctx.save()
    ctx.translate(0, -60 * q)
    ctx.translate(-120, 700)
    ctx.scale(.95, .95)
    fijo(ctx, "fuselaje", fuselaje, 0, 0, 1510, 900)
    caja(ctx, 590, 330, 130, 250, "#33415C", 20, 12)
    ctx.restore()
    for k in range(9):
        caja(ctx, 40 + k * 46, 1370 - k * 20 - 24, 60, 26, "#CED4DA", 3, 7)
    x = lerp(60, 520, clamp((t - b(15)) / (TOTAL - .7 - b(15))))
    persona(ctx, x, 1200 - (x - 60) * .34, .95, VOS, **anda(t * 12, 34), cara=.7, ojos="happy", boca="grin")
    kartel(ctx, "OTRA VEZ ARRIBA", 540, 300, 90, t, b(15) + .05, box=hx(CRE))


def d_fin(ctx, t):
    d_avion(ctx, t - TOTAL)


S.ESCENAS = [
    (0.0, d_avion, "corte", 0),
    (b(1) - .1, d_super, "abajo", .35),
    (b(2) - .1, d_empresa, "izq", .35),
    (b(3) - .1, d_cabina, "iris", .4),
    (b(4) - .1, d_platos, "entra", .4),
    (b(6) - .1, d_desierto, "izq", .35),
    (b(7) - .1, d_sinnariz, "sale", .35),
    (b(8) - .1, d_rueda, "arriba", .35),
    (b(9) - .1, d_auris, "iris", .4),
    (b(10) - .1, d_consola, "entra", .35),
    (b(12) - .1, d_chef, "abajo", .35),
    (b(13) - .1, d_equipo, "izq", .35),
    (b(14) - .1, d_casa, "arriba", .35),
    (b(15) - .1, d_sube, "der", .35),
    (TOTAL - .75, d_fin, "entra", .4),
]


def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    ev(0, "vertido", .3, d=1.0)
    for i in range(6):
        ev(T_JUGO - .02 + i * .16, "plop", .35)
        ev(T_CERV - .36 + i * .1, "clunk", .28)
    for e in S.ESCENAS[1:]:
        ev(e[0], "whoosh", .3)
    ev(b(1, "mira") - .3, "boing", .2)
    ev(b(2, "saber") - .1, "pop", .4)
    ev(b(3, "bajaron") - .1, "siseo", .5, d=1.4)
    for i in range(3):
        ev(b(3, "sirvieron") + .07 + i * .12, "clunk", .35)
    ev(b(4, "gusto") - .15, "whoosh_suave", .4)
    ev(b(5, "sal") - .1, "clunk", .4)
    ev(b(5, "azucar") - .1, "clunk", .4)
    ev(b(6, "seco") - .1, "siseo", .3, d=.9)
    ev(b(6, "apaga"), "clic", .8)
    for k in range(6):
        ev(b(7, "casi") - .1 + k * .1, "plop", .25)
    for k in range(2):
        ev(b(8, "sospechoso") + .14 + k * .12, "golpe", .5)
    ev(b(8, "ruido") - .05, "zumbido", .7)
    ev(b(9, "48") - .1, "whoosh", .4)
    ev(b(9, "rugido") - .15, "zumbido", .6)
    ev(b(9, "rugido"), "siseo", .5, d=1.6)
    ev(b(10, "apago") - .15, "clic", .7)
    ev(b(11, "fuerte") - .35, "subida", .4)
    for w_ in ("carne", "queso", "tomate"):
        ev(b(11, w_) - .1, "ding", .35)
    ev(b(12, "malo") - .1, "clunk", .4)
    ev(b(12, "malo") + .05, "clunk", .4)
    ev(b(13, "perdio") - .2, "beep", .5)
    for k in range(3):
        ev(b(13, "perdio") + k * .1, "whoosh_suave", .3)
    ev(b(14, "aterrizas") + .1, "frenada", .3)
    ev(b(14, "pruebas") + .15, "trago", .4)
    ev(b(14, "entiendes") - .1, "boing", .35)
    ev(b(15) + .1, "subida", .25)
    return E


S.eventos = eventos

if __name__ == "__main__":
    S.main()
