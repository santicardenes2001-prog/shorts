"""Short "El celular que vibra solo" (26/12/2026).

Mundo: historieta pop. Tramas de puntos, viñetas, onomatopeyas gigantes, un bolsillo de jean en primer plano y la
oficina de correo del cerebro, donde un empleado clasifica los avisos de la piel.
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "comun"))
from escena import *  # noqa: E402,F401,F403
import pantalla as P  # noqa: E402

NARRACION = [
    "El bolsillo te vibra.",                                                                  # 0
    "Metes la mano, sacas el celular y no hay nada.",                                         # 1
    "Ningún mensaje, ninguna llamada.",                                                       # 2
    "A veces es peor:",                                                                       # 3
    "el celular ni siquiera estaba en el bolsillo.",                                          # 4
    "Estaba en la mesa, y tú lo sentiste igual.",                                             # 5
    "En un hospital les preguntaron a los empleados si les pasaba.",                          # 6
    "Casi 7 de cada 10 dijeron que sí, y algunos lo sentían todos los días.",                 # 7
    "Todavía no se sabe con certeza por qué, pero hay una buena sospecha.",                   # 8
    "Tu piel le manda avisos al cerebro sin parar:",                                          # 9
    "el roce del pantalón, una costura, un músculo que salta.",                               # 10
    "Casi todos van directo a la basura.",                                                    # 11
    "Hasta que empezaste a llevar un teléfono ahí.",                                          # 12
    "Tu cerebro aprendió que un cosquilleo en esa pierna puede ser alguien que te busca,",    # 13
    "y prefiere equivocarse antes que perdérselo.",                                           # 14
    "Es lo mismo que te pasa en la ducha, cuando juras que alguien gritó tu nombre.",         # 15
    "El roce era real.",                                                                      # 16
    "La llamada la agregó él.",                                                               # 17
    "Y ahora que lo sabes, va a estar todavía más atento a esa pierna.",                      # 18
    "Espera un segundo…",                                                                     # 19
]
S = Corto(AQUI, NARRACION, cola=0.45, salida="el_celular_que_vibra_solo.mp4", sub={"color_activa": "#FFE600"})
b, TOTAL = S.b, S.TOTAL

AMA, ROSA, CIAN, ROJ = "#FFE600", "#FF4F9A", "#29C7F2", "#F5333F"
VOS = look(remera="#FFFFFF", pantalon="#2F6DB5", pelo="#1C1C28")


def trama(c1, c2, paso=34, desde=(0, 0)):
    """Fondo de historieta: color plano y puntos que crecen hacia abajo."""
    def f(ctx):
        ctx.set_source_rgb(*hx(c1))
        ctx.paint()
        ctx.set_source_rgb(*hx(c2))
        for j in range(int(H / paso) + 2):
            r = paso * .52 * clamp(j * paso / H) ** .8
            for i in range(int(W / paso) + 2):
                ctx.new_sub_path()
                ctx.arc(i * paso + (paso / 2 if j % 2 else 0), j * paso, r, 0, TAU)
        ctx.fill()
    return f


def rayos(ctx, x, y, col, t=0, n=18, a=1.0):
    for k in range(n):
        a0 = k * TAU / n + t
        ctx.move_to(x, y)
        ctx.line_to(x + 2400 * cos(a0), y + 2400 * sin(a0))
        ctx.line_to(x + 2400 * cos(a0 + pi / n), y + 2400 * sin(a0 + pi / n))
        ctx.close_path()
    ctx.set_source_rgba(*hx(col), a)
    ctx.fill()


def grito(ctx, txt, x, y, size, s=1.0, rot=0.0, col=AMA, borde=ROJ):
    """Onomatopeya con sombra dura."""
    with en(ctx, x, y, s, rot):
        texto(ctx, txt, 12, 14, size, fill=INK, sw=16)
        texto(ctx, txt, 0, 0, size, fill=hx(borde), sw=16)
        texto(ctx, txt, 0, 0, size, fill=hx(col), stroke=hx(borde), sw=5)


def vineta(ctx, x, y, w, h, fn, a=1.0, rot=0.0):
    with en(ctx, x + w / 2, y + h / 2, max(a, 1e-3), rot):
        ctx.translate(-w / 2, -h / 2)
        rrect(ctx, -12, -12, w + 24, h + 24, 6)
        ctx.set_source_rgb(1, 1, 1)
        ctx.fill()
        ctx.save()
        ctx.rectangle(0, 0, w, h)
        ctx.clip()
        fn(ctx)
        ctx.restore()
        ctx.rectangle(0, 0, w, h)
        trazo(ctx, INK, 12)


def telefono(ctx, x, y, s, rot=0.0, pantalla_=None, marco_="#1C1C28"):
    with en(ctx, x, y, s, rot):
        caja(ctx, -150, -290, 300, 580, marco_, 44, 10)
        ctx.save()
        rrect(ctx, -132, -272, 264, 544, 30)
        ctx.clip()
        ctx.set_source_rgb(.04, .04, .08)
        ctx.paint()
        if pantalla_:
            pantalla_(ctx)
        ctx.restore()
        caja(ctx, -40, -262, 80, 20, "#000000", 10, .01)
        ctx.move_to(-100, 200)
        ctx.line_to(60, -240)
        trazo(ctx, BLANCO, 30, .06)


# ------------------------------------------------------------------ el bolsillo
def jean(ctx):
    degrade(ctx, 0, 0, W, H, "#3E7CC4", "#2F6DB5", "#23548F")
    for k in range(-60, 130):
        ctx.move_to(k * 22, 0)
        ctx.line_to(k * 22 + 700, H)
    trazo(ctx, hx("#5B95D6"), 3, .35)
    for k in range(0, 140):
        ctx.move_to(0, k * 15)
        ctx.line_to(W, k * 15)
    trazo(ctx, hx("#1D4A80"), 2, .28)
    # cinturón
    caja(ctx, -20, -20, W + 40, 150, "#7A4326", 4, 12)
    linea(ctx, [(0, 14), (W, 14)], "#E2A35B", 5)
    linea(ctx, [(0, 104), (W, 104)], "#E2A35B", 5)
    for x in (210, 860):
        caja(ctx, x, -30, 74, 210, "#2F6DB5", 8, 10)
    linea(ctx, [(1010, 130), (1030, 1920)], "#1D4A80", 16)
    for y in range(170, 1920, 40):
        linea(ctx, [(984, y), (985, y + 22)], "#F2A33A", 7)


def bolsillo(ctx, abre=0.0, forro=0.0, bulto=1.0):
    """Bolsillo de parche, centrado en (500, 900)."""
    if forro > .01:
        ctx.move_to(250, 520)
        ctx.curve_to(230, 520 - 330 * forro, 330, 470 - 400 * forro, 500, 450 - 330 * forro)
        ctx.curve_to(690, 470 - 400 * forro, 770, 520 - 330 * forro, 750, 520)
        ctx.close_path()
        rellena(ctx, hx("#F4F1DE"), 11)
    ctx.move_to(160, 500)
    ctx.curve_to(340, 500 + 90 * abre, 660, 500 + 90 * abre, 840, 500)
    ctx.line_to(826, 1130)
    ctx.line_to(500, 1300)
    ctx.line_to(174, 1130)
    ctx.close_path()
    rellena(ctx, hx("#3A78C0"), 14)
    if bulto > .05:                      # se adivina el teléfono
        rrect(ctx, 350, 590, 300, 560, 44)
        ctx.set_source_rgba(*hx("#6FA6E3"), .55 * bulto)
        ctx.fill_preserve()
        trazo(ctx, hx("#1D4A80"), 9, bulto)
    ctx.set_dash([26, 16])
    for m in (30, 56):
        ctx.move_to(160 + m, 500 + 34 + 60 * abre * .5)
        ctx.line_to(174 + m, 1130 - m * .5)
        ctx.line_to(500, 1300 - m * 1.12)
        ctx.line_to(826 - m, 1130 - m * .5)
        ctx.line_to(840 - m, 500 + 34 + 60 * abre * .5)
        trazo(ctx, hx("#F2A33A"), 8)
    ctx.move_to(170, 560)
    ctx.curve_to(340, 560 + 90 * abre, 660, 560 + 90 * abre, 830, 560)
    trazo(ctx, hx("#F2A33A"), 8)
    ctx.set_dash([])
    for x in (186, 814):
        bola(ctx, x, 526, 20, "#D98B4A", 7)


def manota(ctx, x, y, s=1.0, cierra=0.0, rot=0.0):
    """Mano grande que baja desde arriba (dedos hacia abajo)."""
    with en(ctx, x, y, s, rot):
        caja(ctx, -110, -900, 220, 620, "#FFFFFF", 40, 12)
        caja(ctx, -86, -330, 172, 200, "#F2BE94", 40, 11)
        for k in range(4):
            caja(ctx, -118 + k * 60, -40, 54, 230 - 60 * cierra - (20 if k in (0, 3) else 0), "#F2BE94", 27, 10)
        with en(ctx, -120, -70, 1, .5 - .4 * cierra):
            caja(ctx, -34, -20, 64, 190, "#F2BE94", 32, 10)
        caja(ctx, -132, -180, 264, 210, "#F2BE94", 70, 11)
        ctx.rectangle(-112, -30, 224, 50)
        ctx.set_source_rgb(*hx("#F2BE94"))
        ctx.fill()


TMETE, TSACA, TNADA = b(1, "metes"), b(1, "sacas"), b(1, "nada")


def zumba(u):
    """Dos pulsos de vibración, como un teléfono de verdad."""
    c = u % .95
    return 1.0 if c < .55 else .06


def d_bolsillo(ctx, u):
    vib = zumba(u) if -.12 < u < TMETE + .1 else 0
    ctx.save()
    ctx.translate(20 * vib * sin(u * 190), 13 * vib * sin(u * 170))
    zoom(ctx, 1.06 + .03 * vib, 500, 900)
    fijo(ctx, "jean", jean)
    met = prog(u, TMETE - .1, .45, "out")
    sac = prog(u, TSACA - .05, .5, "inout")
    if vib > .5:
        for k in range(3):
            q = ((u * 2.6) + k / 3) % 1
            rrect(ctx, 350 - 260 * q, 590 - 260 * q, 300 + 520 * q, 560 + 520 * q, 60 + 120 * q)
            trazo(ctx, hx(AMA), 22 * (1 - q) + 3, 1 - q)
    hy = lerp(-200, 640, met) - 1100 * sac
    if met > 0 and sac < 1:
        if sac > 0:
            telefono(ctx, 500, lerp(870, -200, sac), 1.0)
        manota(ctx, 500, hy, 1.15, met * .4)
    bolsillo(ctx, met * (1 - sac), 0, 1 - prog(u, TSACA - .05, .2))
    ctx.restore()
    if -.12 < u < TMETE + .1:
        for k, (x, y, r, sz) in enumerate(((270, 350, -.18, 210), (800, 1370, .12, 190))):
            v = (u + .12 + .16 * k) % .95
            if v < .6:
                grito(ctx, "BZZZ", x + 10 * sin(u * 120 + k), y, sz, pop(v, 0, .12), r, AMA if k == 0 else CIAN)


def d_nada(ctx, t):
    fijo(ctx, "cian", trama("#8BE3FF", CIAN))
    ctx.save()
    rayos(ctx, 540, 820, "#FFFFFF", t * .12, a=.35)
    ctx.restore()
    e = prog(t, TSACA + .2, .4, "out")

    def pant(c):
        texto(c, "18:47", 0, -170, 78, stroke=None)
        for k, (tx, w_) in enumerate((("0 MENSAJES", "mensaje"), ("0 LLAMADAS", "llamada"))):
            t0 = b(2, w_) - .1
            if t > t0:
                with en(c, 0, -40 + k * 110, pop(t, t0)):
                    caja(c, -114, -40, 228, 80, "#2B2D42", 18, 4)
                    texto(c, tx, 0, 0, 36, stroke=None)
        if t > TNADA - .1:               # telaraña y arañita
            for a in (.1, .5, .9, 1.3):
                linea(c, [(-132, -272), (-132 + 190 * cos(a), -272 + 190 * sin(a))], "#9AA6BC", 3)
            for r in (60, 110, 160):
                c.arc(-132, -272, r, 0, pi / 2)
                trazo(c, hx("#9AA6BC"), 3)
            y = 120 + 60 * sin(t * 2)
            linea(c, [(80, -272), (80, y)], "#9AA6BC", 3)
            bola(c, 80, y, 17, "#FFFFFF", 3)

    telefono(ctx, 560, lerp(1900, 820, e) + 12 * sin(t * 3), 1.75, .06 * sin(t * 2.2), pant)
    with en(ctx, 560, lerp(1900, 820, e) + 12 * sin(t * 3), 1.75, .06 * sin(t * 2.2)):   # dedos que lo sostienen
        for k in range(4):
            caja(ctx, 118, -40 + k * 58, 84, 48, "#F2BE94", 24, 7)
        caja(ctx, -204, 40, 96, 60, "#F2BE94", 30, 7)
    if t < b(2) + .1 and t > TNADA - .1:
        grito(ctx, "¿NADA?", 540, 250, 190, pop(t, TNADA - .1), -.08, "#FFFFFF", ROJ)


# ------------------------------------------------------------------ peor: ni siquiera estaba ahí
def living(ctx):
    trama("#FFB3D1", ROSA, 38)(ctx)
    degrade(ctx, 0, 1220, 2160, 700, "#5B2A86", "#3A1A5E")
    caja(ctx, -20, 1206, 2200, 30, INK, 1, 1)
    caja(ctx, 1360, 900, 640, 50, "#FFB703", 8, 12)
    for x in (1410, 1910):
        caja(ctx, x, 948, 44, 300, "#E08E00", 6, 11)


def d_peor(ctx, t):
    tm = b(5, "mesa")
    x0 = 1080 * prog(t, tm - .35, .45)
    ctx.translate(-x0, 0)
    fijo(ctx, "living", living, w=2160)
    ctx.set_source_rgb(*hx("#FFB3D1"))
    busca = t * 11
    vacio = prog(t, b(4, "siquiera") - .1, .3, "out")
    if x0 < 1079:
        sus = prog(t, b(3, "peor") - .1, .2)
        rayos(ctx, 540, 800, "#FFFFFF", t * .1, a=.25)
        if vacio < .5:
            persona(ctx, 540, 1110, 1.7, VOS, md=(66 + 10 * sin(busca), 16 + 22 * cos(busca)), mi=(-66 + 10 * sin(busca), 16 - 22 * cos(busca)), ojos="wide" if sus > .5 else "open",
                    ceja="worried", boca="wavy", cabeza=.08 * sin(busca * .5), mira=(sin(busca * .5), .7))
        else:
            persona(ctx, 540, 1110, 1.7, VOS, md=(110, 30), mi=(-110, 30), ojos="wide", ceja="up", boca="o", mira=(0, .8))
            for sx in (-1, 1):           # forros dados vuelta
                with en(ctx, 540 + sx * 128, 1150, 1.2 * vacio, sx * -.5 + .08 * sin(t * 7)):
                    poli(ctx, [(-34, -20), (34, -20), (44, 90), (0, 116), (-44, 90)], "#FFFFFF", 10)
        if t > b(3, "peor") - .1:
            grito(ctx, "¡PEOR!", 540, 270, 200, pop(t, b(3, "peor") - .1) * sale(t, b(4, "siquiera") - .2), -.06, AMA, ROJ)
        if t > b(4, "siquiera") - .1:
            grito(ctx, "¡VACÍO!", 540, 270, 180, pop(t, b(4, "siquiera") - .1), .05, "#FFFFFF", "#5B2A86")
    if x0 > 1:
        luz(ctx, 1680, 780, 460, "#FFFFFF", .8)
        with en(ctx, 1680, 868, 1.0):
            ctx.scale(1, .42)
            telefono(ctx, 0, 0, .95, pi / 2)
        for k in range(3):
            q = (t * .55 + k / 3) % 1
            texto(ctx, "z", 1760 + 110 * q, 760 - 240 * q, 80 + 50 * q, alpha=1 - q)
        kartel(ctx, "DURMIENDO", 1630, 1100, 74, t, tm + .05, box=BLANCO)
        ti = b(5, "sentiste")
        if t > ti - .15:                 # y vos, en la otra punta, sentís el zumbido
            e = prog(t, ti - .15, .3, "out")
            with en(ctx, lerp(900, 1225, e), 1100, 1):
                persona(ctx, 0, 0, 1.0, VOS, md=(48, 60), ojos="wide", boca="o", ceja="up")
                grito(ctx, "BZZ", 60, 130, 84, 1 + .1 * sin(t * 40), .1, CIAN)


# ------------------------------------------------------------------ hospital en viñetas
MEDICOS = [look(remera=c, piel=p, pelo=h, peinado=k, manga="corta", guardapolvo=g, lentes=l) for c, p, h, k, g, l in (
    ("#57CC99", "#F2BE94", "#33261F", "corto", 0, 0), ("#FFFFFF", "#8D5A3B", "#151515", "rulos", 1, 1), ("#48CAE4", "#F6CFAE", "#C0632B", "largo", 0, 0),
    ("#FFFFFF", "#D9A074", "#CCCCCC", "calvo", 1, 0), ("#57CC99", "#A9714B", "#222222", "rodete", 0, 0), ("#48CAE4", "#F2BE94", "#E9C46A", "largo", 0, 1),
    ("#FFFFFF", "#F6CFAE", "#5A3825", "corto", 1, 0), ("#57CC99", "#6F4A32", "#111111", "corto", 0, 1), ("#48CAE4", "#F2BE94", "#8A8A8A", "calvo", 0, 0), ("#FFFFFF", "#E6B08A", "#3A261C", "rulos", 1, 0))]
SINO = (1, 1, 0, 1, 1, 1, 0, 1, 0, 1)


def d_hospital(ctx, t):
    fijo(ctx, "hosp", trama("#FFFFFF", "#FFC4CF"))
    ts = b(7, "7")
    tdia = b(7, "dias")
    k7 = 0
    for k, L in enumerate(MEDICOS):
        cx, cy = 38 + (k % 3) * 338, 310 + (k // 3) * 264
        if k == 9:
            cx = 38 + 338
        si = 0
        if SINO[k]:
            si = prog(t, ts - .05 + k7 * .08, .15)
            k7 += 1
        e = pop(t, b(6) - .1 + k * .05, .25)
        c1 = ("#9BF6FF", "#FDFFB6", "#FFC6FF")[k % 3]

        def dib(c, k=k, L=L, si=si, c1=c1):
            c.set_source_rgb(*hx(AMA if si > .5 else c1))
            c.paint()
            if si > .5:
                rayos(c, 160, 140, "#FFFFFF", t * .8, 12, .7)
            vib = si * (1 if zumba(t + k * .13) > .5 else 0)
            persona(c, 160 + 7 * vib * sin(t * 170 + k), 420, 1.0, L, md=(lerp(80, 84, si), lerp(14, -238, si)), ojos="wide" if si > .5 else pestanea(t, fase=k), boca="grin" if si > .5 else "flat",
                    mira=(0, 0))
        if e > .01:
            vineta(ctx, cx, cy, 316, 240, dib, e, .02 * sin(k * 5))
    n = sum(1 for k in range(7) if t > ts - .05 + k * .08)
    if t < ts - .1:
        kartel(ctx, "¿TE PASA?", 540, 190, 120, t, b(6, "preguntaron") - .1, box=hx(CIAN))
    elif t < tdia - .5:
        with en(ctx, 540, 190, 1 + .1 * max(0, 1 - (t - ts - .6) * 4) if t > ts + .6 else 1):
            grito(ctx, "%d DE CADA 10" % n, 0, 0, 130, 1, -.03, "#FFFFFF", ROJ)
    else:
        grito(ctx, "¡TODOS LOS DÍAS!", 540, 190, 118, pop(t, tdia - .5), .03, AMA, ROJ)


# ------------------------------------------------------------------ pizarra de detective
def corcho(ctx):
    ctx.set_source_rgb(*hx("#D9A066"))
    ctx.paint()
    for (x, y, r) in azar(700, (0, W), (0, H), (2, 7), semilla=2):
        ctx.arc(x, y, r, 0, TAU)
        ctx.set_source_rgba(*hx("#B07A46"), .6)
        ctx.fill()
    for r in ((0, 0, W, 40), (0, 0, 40, H), (W - 40, 0, 40, H)):
        ctx.rectangle(*r)
        rellena(ctx, hx("#6B4226"), 8)


def d_sospecha(ctx, t):
    ts = b(8, "sospecha")
    zoom(ctx, 1 + .05 * (t - b(8)) / 3, 540, 800)
    fijo(ctx, "corcho", corcho)

    def foto(x, y, fn, t0, rot):
        if t < t0:
            return
        k = lerp(1.7, 1, prog(t, t0, .16, "in"))
        with en(ctx, x, y, k, rot):
            caja(ctx, -170, -200, 340, 420, "#FFFFFF", 6, 10)
            ctx.save()
            ctx.rectangle(-146, -176, 292, 310)
            ctx.clip()
            fn(ctx)
            ctx.restore()
            bola(ctx, 0, -196, 19, ROJ, 6)

    def pierna(c):
        c.set_source_rgb(*hx("#9BF6FF"))
        c.paint()
        for col, w_ in ((INK, 118), (hx("#2F6DB5"), 100)):
            c.move_to(-60, -200)
            c.line_to(10, -20)
            c.line_to(-30, 160)
            trazo(c, col, w_)
        rrect(c, -80, -150, 84, 90, 10)
        trazo(c, hx("#F2A33A"), 7)

    def cer(c):
        c.set_source_rgb(*hx("#FFC6FF"))
        c.paint()
        P.cerebro(c, 0, -20, .62)

    def tel(c):
        c.set_source_rgb(*hx("#FDFFB6"))
        c.paint()
        telefono(c, 0, -20, .5, .1)

    ps = [(270, 520, pierna, b(8) + .1, -.08), (800, 470, tel, b(8, "certeza") - .1, .07), (540, 1090, cer, ts - .5, -.03)]
    for f in ps:
        foto(*f)
    q = prog(t, ts - .35, .6)
    if q > 0:
        cam = [(270, 324), (800, 274), (540, 894), (270, 324)]
        tot = q * 3
        for k in range(3):
            f = clamp(tot - k)
            if f > 0:
                a, c = cam[k], cam[k + 1]
                linea(ctx, [a, (lerp(a[0], c[0], f), lerp(a[1], c[1], f))], ROJ, 11, borde=3)
    if t < ts - .5:
        signo(ctx, "?", 540, 1080, 420, t, b(8) + .35, col=hx("#FFFFFF"))
    with en(ctx, 540 + 250 * sin(t * 1.7), 800 + 170 * cos(t * 1.3), 1):      # lupa
        linea(ctx, [(92, 92), (210, 230)], "#1C1C28", 46, borde=8)
        ctx.arc(0, 0, 125, 0, TAU)
        ctx.set_source_rgba(.8, .97, 1, .28)
        ctx.fill_preserve()
        trazo(ctx, INK, 24)


# ------------------------------------------------------------------ la piel manda cartas
def sobre(ctx, x, y, s, rot=0.0, col="#FFFFFF", sello_=None):
    with en(ctx, x, y, s, rot):
        caja(ctx, -80, -54, 160, 108, col, 8, 8)
        linea(ctx, [(-76, -50), (0, 14), (76, -50)], INK, 7)
        if sello_:
            bola(ctx, 0, 14, 22, sello_, 6)


def d_piel(ctx, t):
    """Primer plano de la pierna: cada cosa que la toca dispara una carta hacia arriba por el nervio."""
    fijo(ctx, "amarillo", trama("#FFF59D", AMA))
    tr = [b(10, "roce"), b(10, "costura"), b(10, "musculo")]
    # nervio como tubo de correo
    for col, w_ in ((INK, 176), (hx("#BDE0FE"), 152)):
        ctx.move_to(800, 1500)
        ctx.curve_to(860, 1000, 700, 700, 790, -60)
        trazo(ctx, col, w_)
    for k in range(9):
        q = (t * .75 + k / 9) % 1
        y = lerp(1480, -80, q)
        x = 800 + 40 * sin(q * 5) - 26 * q
        sobre(ctx, x, y, .72, .3 * sin(t * 4 + k), ("#FFFFFF", "#FFC6FF", "#CAFFBF")[k % 3])
    nom = ("ROCE", "COSTURA", "MÚSCULO")
    for k, t0 in enumerate(tr):
        t0 = t0 - .12
        if t < t0:
            continue

        def dib(c, k=k, t0=t0):
            c.set_source_rgb(*hx(("#29C7F2", "#FF8FB8", "#FF9F6B")[k]))
            c.paint()
            degrade(c, 0, 250, 560, 120, "#F2BE94", "#D9976B")
            linea(c, [(0, 250), (560, 250)], INK, 9)
            if k == 0:                   # tela que va y viene
                dx = 60 * sin(t * 9)
                caja(c, -80 + dx, 150, 720, 88, "#2F6DB5", 4, 9)
                for j in range(16):
                    linea(c, [(-60 + dx + j * 44, 160), (-40 + dx + j * 44, 230)], "#5B95D6", 5)
                for j in range(5):
                    linea(c, [(80 + j * 100, 262), (110 + j * 100, 262 + 14 * abs(sin(t * 9)))], ROJ, 9)
            elif k == 1:                 # costura que pincha
                y = 214 + 24 * sin(t * 12)
                caja(c, -20, 100, 600, 60, "#2F6DB5", 4, 9)
                for j in range(8):
                    linea(c, [(30 + j * 70, 160), (56 + j * 70, y), (82 + j * 70, 160)], "#F2A33A", 13, borde=5)
            else:                        # músculo que salta
                h_ = 74 * max(0, sin(t * 13)) ** 2
                c.move_to(60, 330)
                c.curve_to(160, 250 - h_ * 1.6, 400, 250 - h_ * 1.6, 500, 330)
                c.close_path()
                rellena(c, hx("#E5383B"), 10)
                for j in range(3):
                    c.move_to(130 + j * 40, 316)
                    c.curve_to(200 + j * 30, 280 - h_, 340 + j * 14, 280 - h_, 420 + j * 14, 316)
                    trazo(c, hx("#FFB3B3"), 6)
            texto(c, nom[k], 280, 60, 78, sw=11)
        vineta(ctx, 60, 200 + k * 400, 560, 350, dib, pop(t, t0, .22), (-.03, .02, -.02)[k])
    if t < tr[0] - .2:
        with en(ctx, 340, 800, pop(t, b(9) - .05), -.04):
            texto(ctx, "PIEL", 0, -70, 200, sw=16)
            texto(ctx, "AL CEREBRO", 0, 110, 96, fill=hx(AMA), sw=14)


# ------------------------------------------------------------------ la oficina de correo del cerebro
def oficina(ctx):
    trama("#C8B6FF", "#9D7BFF", 36)(ctx)
    for x in range(40, W, 172):          # casilleros
        for y in range(170, 620, 112):
            caja(ctx, x, y, 156, 98, "#5A3FA8", 6, 8)
            if (x // 172 + y // 112) % 3:
                caja(ctx, x + 24, y + 44, 90, 46, "#FFFFFF", 3, 5)
    degrade(ctx, 0, 1260, W, 660, "#3B2A73", "#1F1547")
    caja(ctx, -20, 1244, W + 40, 26, INK, 1, 1)


TBAS, TTEL = b(11, "basura"), b(12, "telefono")
TCOS, TBUS = b(13, "cosquilleo"), b(13, "busca")


def empleado(ctx, x, y, s, t, ojos_="open", boca="smile", ceja=None, mira=(0, 0), md=(150, 40), mi=(-150, 40), salto=0.0):
    """El cerebro, con visera de cartero y guantes."""
    y -= 90 * salto
    for sx, m in ((1, md), (-1, mi)):
        ax, ay = x + sx * 120 * s, y + 30 * s
        mx, my = x + m[0] * s, y + m[1] * s
        for col, w_ in ((INK, 34), (hx("#FF9EBB"), 22)):
            ctx.move_to(ax, ay)
            ctx.curve_to(ax + sx * 60 * s, ay + 50 * s, mx + sx * 40 * s, my + 40 * s, mx, my)
            trazo(ctx, col, w_ * s)
    for sx in (-1, 1):
        linea(ctx, [(x + sx * 46 * s, y + 120 * s), (x + sx * 50 * s, y + 220 * s + 90 * salto * .3)], "#FF9EBB", 24 * s, borde=6)
        elipse(ctx, x + sx * 60 * s, y + 226 * s + 90 * salto * .3, 36 * s, 18 * s)
        rellena(ctx, INK, 4)
    P.cerebro(ctx, x, y, s)
    carita(ctx, x - 10 * s, y - 6 * s, 92 * s, 1.15 * s, ojos=ojos_, boca=boca, ceja=ceja, look=mira, dy_boca=50 * s)
    with en(ctx, x - 6 * s, y - 118 * s, s, -.05):   # gorra de cartero
        ctx.move_to(-104, 0)
        ctx.curve_to(-96, -96, 96, -96, 104, 0)
        ctx.close_path()
        rellena(ctx, hx("#1D4ED8"), 9)
        elipse(ctx, 0, 6, 134, 20)
        rellena(ctx, hx("#153A9E"), 8)
        sobre(ctx, 0, -40, .32)
    for m in (md, mi):
        bola(ctx, x + m[0] * s, y + m[1] * s, 25 * s, "#FFFFFF", 7)


def d_oficina(ctx, t):
    fijo(ctx, "oficina", oficina)
    vel = 330
    tel = t > TTEL - .15
    # tacho
    with en(ctx, 860, 1160, 1.0 + .06 * max(0, sin(t * 9)) * (t < b(12))):
        for (dx, dy, r) in ((-60, -150, .5), (10, -176, -.4), (60, -146, .9), (-20, -200, .1)):
            sobre(ctx, dx, dy, .7, r, ("#FFFFFF", "#CAFFBF")[dx > 0])
        poli(ctx, [(-120, -140), (120, -140), (92, 130), (-92, 130)], "#8D99AE", 12)
        for dx in (-60, 0, 60):
            linea(ctx, [(dx, -120), (dx * .8, 112)], "#5C677D", 10)
        caja(ctx, -134, -160, 268, 34, "#ADB5BD", 12, 10)
    # cinta
    caja(ctx, -40, 1010, 640, 60, "#2B2D42", 28, 11)
    for k in range(9):
        x = (k * 80 + t * vel) % 720 - 60
        if x < 570:
            linea(ctx, [(x, 1016), (x + 24, 1064)], "#8D99AE", 8)
    for x in (60, 480):
        caja(ctx, x, 1068, 44, 190, "#5C677D", 6, 10)
    per = .62
    if t < b(12) - .1:                   # los avisos comunes van volando al tacho
        for k in range(3):
            x = 500 - k * vel * per + ((t % per)) * vel
            if x < 505:
                sobre(ctx, x, 950, .85, 0, ("#FFFFFF", "#FFC6FF", "#CAFFBF")[int(t / per - k) % 3])
        q = (t % per) / per
        sobre(ctx, lerp(500, 860, q), 950 - 330 * sin(pi * q) - 0 * q, .85, q * 5, ("#FFFFFF", "#FFC6FF", "#CAFFBF")[int(t / per - 1) % 3])
        m = sin(pi * clamp(q * 1.6))
        empleado(ctx, 560, 760, 1.0, t, "tired" if False else "closed" if (t % 2.4) < .9 else "open", "flat", None, (-.6, .8), md=(150 + 60 * m, 40 - 90 * m), mi=(-60, 170))
        kartel(ctx, "¡A LA BASURA!", 540, 110, 90, t, TBAS - .35, box=hx("#8D99AE"), fg=BLANCO, rot=-2)
        return
    # llega el teléfono: ahora la carta de la pierna es importante
    al = prog(t, TCOS - .1, .15)
    if t < b(13) - .1:
        xt = lerp(-160, 470, prog(t, TTEL - .4, .7, "out"))
        telefono(ctx, xt, 860, .5, .08 * sin(t * 5))
        empleado(ctx, 640, 780, 1.0, t, "wide", "o", "up", (-1, .4), md=(140, 60), mi=(-130, 20))
        kartel(ctx, "ALGO NUEVO EN LA PIERNA", 540, 110, 68, t, TTEL - .2, box=hx(CIAN))
        return
    _ = tel
    xs = lerp(-140, 330, prog(t, TCOS - .5, .5))
    if t > TCOS - .5:
        luz(ctx, xs, 940, 300, AMA, .8 * al)
        sobre(ctx, xs + 6 * al * sin(t * 60), 940, 1.35, .05 * sin(t * 30) * al, AMA, ROJ)
        texto(ctx, "PIERNA", xs, 900 - 70, 56, sw=9)
    with en(ctx, 220, 500, 1.0, -.05):    # afiche
        caja(ctx, -170, -200, 340, 400, "#FFFFFF", 8, 11)
        texto(ctx, "ATENCIÓN", 0, -140, 62, fill=hx(ROJ), stroke=None)
        with en(ctx, 0, 0, .3, .2):
            telefono(ctx, 0, 0, 1)
        texto(ctx, "PIERNA", 0, 150, 66, fill=INK, stroke=None)
    sal = abs(sin(t * 8)) * al
    empleado(ctx, 700, 800, 1.05, t, "wide" if al > .5 else "open", "o" if al > .5 else "smile", "up" if al > .5 else None, (-.8, .6), md=(150, -120 - 60 * sal), mi=(-190, 40), salto=.6 * sal)
    if t > TBUS - .3:
        grito(ctx, "¿TE BUSCAN?", 620, 200, 130, pop(t, TBUS - .3), -.05, AMA, ROJ)


# ------------------------------------------------------------------ prefiere equivocarse
def d_balanza(ctx, t):
    fijo(ctx, "rosa", trama("#FFC2DD", ROSA))
    te, tp = b(14, "equivocarse"), b(14, "perderselo")
    a = -.05 + .06 * sin(t * 4) * (1 - prog(t, tp, .4))
    a = lerp(a, .24, prog(t, tp - .1, .35, "back" if False else "out"))
    linea(ctx, [(540, 560), (540, 1290)], "#FFB703", 38, borde=9)
    caja(ctx, 380, 1270, 320, 60, "#FFB703", 16, 11)
    with en(ctx, 540, 560, 1, a):
        linea(ctx, [(-330, 0), (330, 0)], "#FFB703", 30, borde=9)
    bola(ctx, 540, 560, 34, "#FFFFFF", 10)
    for sx, t0 in ((-1, te), (1, tp)):
        px, py = 540 + sx * 330 * cos(a), 560 + sx * 330 * sin(a)
        for dx in (-130, 130):
            linea(ctx, [(px, py), (px + dx, py + 300)], INK, 7)
        ctx.move_to(px - 160, py + 300)
        ctx.curve_to(px - 120, py + 390, px + 120, py + 390, px + 160, py + 300)
        ctx.close_path()
        rellena(ctx, hx("#FFD166"), 10)
        if t > t0 - .15:
            y = lerp(-100, py + 200, prog(t, t0 - .15, .25, "in"))
            if sx < 0:
                bola(ctx, px, y + 30, 74, "#FFFFFF", 9)
                texto(ctx, "UPS", px, y + 32, 62, fill=INK, stroke=None)
            else:
                caja(ctx, px - 120, y - 110, 240, 200, "#1C1C28", 30, 9)
                texto(ctx, "LLAMADA", px, y - 46, 50, stroke=None)
                texto(ctx, "PERDIDA", px, y + 16, 50, fill=hx(ROJ), stroke=None)
    kartel(ctx, "FALSA ALARMA", 280, 330, 62, t, te - .1, box=BLANCO, rot=-4)
    kartel(ctx, "MUCHO PEOR", 800, 400, 66, t, tp + .1, box=hx(ROJ), fg=BLANCO, rot=4)
    empleado(ctx, 540, 1080, .85, t, "wide" if t > tp - .1 else "open", "o" if t > tp - .1 else "smile", "worried" if t > tp - .1 else None, (1 if t > tp - .1 else -1, -.6), md=(160, -60), mi=(-160, -60))


# ------------------------------------------------------------------ la ducha
def banio(ctx):
    ctx.set_source_rgb(*hx("#CFF6FF"))
    ctx.paint()
    for x in range(0, W, 120):
        for y in range(0, 1340, 120):
            rrect(ctx, x + 5, y + 5, 110, 110, 8)
            ctx.set_source_rgb(*hx(("#A7E8FA", "#B9EEFC")[(x // 120 + y // 120) % 2]))
            ctx.fill()
    caja(ctx, -20, 1330, W + 40, 110, "#FFFFFF", 20, 12)
    degrade(ctx, 0, 1440, W, 480, "#29A7CF", "#176B87")
    linea(ctx, [(860, 0), (860, 250), (640, 250)], "#ADB5BD", 34, borde=9)
    poli(ctx, [(560, 250), (720, 250), (770, 330), (510, 330)], "#CED4DA", 11)


def d_ducha(ctx, t):
    fijo(ctx, "banio", banio)
    tg = b(15, "grito")
    oye = prog(t, tg - .12, .12)
    for (dx, f, v) in azar(44, (-1, 1), (0, 1), (1.5, 2.2), semilla=6):
        q = (t * v + f) % 1
        x0 = 640 + dx * 110
        linea(ctx, [(x0 + dx * 170 * q, 335 + 1000 * q), (x0 + dx * 170 * (q + .05), 335 + 1000 * (q + .05))], "#29C7F2", 9, .8)
    pel = look(remera="#F2BE94", pantalon="#F2BE94", zapato="#F2BE94", pelo="#1C1C28")
    f = t * 10
    y = 1090
    persona(ctx, 600, y, 1.55, pel, md=(46 + 16 * sin(f), -268) if oye < .5 else (112, -150), mi=(-46 + 16 * cos(f), -268) if oye < .5 else (-112, -150),
            ojos="closed" if oye < .5 else "wide", boca="grin" if oye < .5 else "o", ceja="up" if oye > .5 else None, cara=-.7 * oye, cabeza=-.08 * oye + .05 * sin(f * .5) * (1 - oye))
    if oye < .5:
        for (dx, dy, r) in azar(12, (-90, 90), (-60, 26), (22, 44), semilla=3):
            bola(ctx, 600 + dx * 1.2, y - 480 + dy + 6 * sin(t * 9 + dx), r, "#FFFFFF", 7)
    # cortina con lunares
    ctx.move_to(-20, 90)
    ctx.line_to(1100, 90)
    ctx.line_to(1100, 1010)
    for k in range(12, -1, -1):
        ctx.curve_to(k * 90 + 70, 1050, k * 90 + 30, 1050, k * 90 - 10, 1000 + 12 * sin(t * 3 + k))
    ctx.close_path()
    # solo tapa del pecho para abajo
    ctx.save()
    ctx.new_path()
    ctx.restore()
    pts = [(-20, 900)] + [(k * 90, 900 + 12 * sin(t * 2.4 + k)) for k in range(13)] + [(1100, 1470), (-20, 1470)]
    poli(ctx, pts, ROSA, 12)
    for x, yy in [(60 + 160 * i + (80 if j % 2 else 0), 985 + 120 * j) for i in range(7) for j in range(4)]:
        bola(ctx, x, yy, 24, "#FFFFFF", .01)
    if t > tg - .1:
        with en(ctx, 190, 560, pop(t, tg - .1), -.12 + .03 * sin(t * 30)):
            grito(ctx, "¡TÚUU!", 60, 0, 150, 1, 0, AMA, ROJ)
        kartel(ctx, "NO TE LLAMÓ NADIE", 540, 190, 74, t, b(15, "nombre") - .05, box=BLANCO)


# ------------------------------------------------------------------ lo real y lo agregado
def d_dibuja(ctx, t):
    fijo(ctx, "vio", trama("#E9DDFF", "#B79CFF"))
    ta = b(17, "agrego")

    def arriba(c):
        c.set_source_rgb(*hx(CIAN))
        c.paint()
        rayos(c, 500, 300, "#FFFFFF", t * .15, a=.3)
        degrade(c, 0, 420, 1010, 160, "#F2BE94", "#D9976B")
        linea(c, [(0, 420), (1010, 420)], INK, 10)
        dx = 70 * sin(t * 9)
        caja(c, -120 + dx, 270, 1260, 130, "#2F6DB5", 4, 11)
        for j in range(26):
            linea(c, [(-90 + dx + j * 48, 286), (-60 + dx + j * 48, 384)], "#5B95D6", 6)
        texto(c, "ROCE", 380, 140, 150, sw=14)
        if t > b(16, "real") - .1:
            tilde(c, 780, 140, 2.0 * pop(t, b(16, "real") - .1))

    def abajo(c):
        c.set_source_rgb(*hx(AMA))
        c.paint()
        sobre(c, 330, 330, 2.3, 0)
        q = prog(t, ta - .35, .7)        # el cerebro dibuja un teléfono arriba de la carta
        tray = [(250, 170), (410, 170), (410, 470), (250, 470), (250, 170), (300, 430), (360, 430)]
        n = q * (len(tray) - 1)
        pos = tray[0]
        for k in range(len(tray) - 1):
            f = clamp(n - k)
            if f > 0:
                a, d = tray[k], tray[k + 1]
                pos = (lerp(a[0], d[0], f), lerp(a[1], d[1], f))
                linea(c, [a, pos], ROJ, 20, borde=5)
        empleado(c, 740, 300, .85, t, "open" if q < 1 else "happy", "smile" if q < 1 else "grin", None, (-1, .2), md=(120, 120), mi=((pos[0] + 34 - 740) / .85, (pos[1] - 34 - 300) / .85))
        with en(c, pos[0], pos[1], 1, .7):
            caja(c, -14, -120, 28, 104, ROJ, 6, 7)
            poli(c, [(-12, -18), (12, -18), (0, 6)], "#1C1C28", 4)
        if q >= 1:
            grito(c, "¡LLAMADA!", 380, 80, 110, 1 + .04 * sin(t * 30), -.04, "#FFFFFF", ROJ)

    vineta(ctx, 36, 120, 1008, 570, arriba, 1, 0)
    if t > b(17) - .15:
        vineta(ctx, 36, 740, 1008, 620, abajo, pop(t, b(17) - .15, .25), 0)


def d_atento(ctx, t):
    """La pierna ocupa todo y el cerebro la vigila con una lupa cada vez más grande."""
    fijo(ctx, "jean", jean)
    q = prog(t, b(18), b(19) - b(18))
    bolsillo(ctx)
    ctx.set_source_rgba(0, 0, .1, .35)
    ctx.paint()
    n = 1 + int(clamp((t - b(18, "todavia")) / .28, 0, 4)) if t > b(18, "todavia") else 1
    for k in range(n):                   # ojos que se suman
        x, y = ((500, 1130), (200, 980), (840, 960), (260, 640), (790, 620))[k]
        s_ = pop(t, b(18) + .1 if k == 0 else b(18, "todavia") + (k - 1) * .28)
        if k == 0:
            empleado(ctx, 540, 720, 1.5, t, "wide", "flat", "angry", (.3 * sin(t * 5), .9), md=(170, 150), mi=(-150, 130))
            with en(ctx, 540, 1040, 1.1 + .3 * q):
                linea(ctx, [(120, 100), (250, 240)], "#1C1C28", 44, borde=8)
                ctx.arc(0, 0, 155, 0, TAU)
                ctx.set_source_rgba(.85, .98, 1, .45)
                ctx.fill_preserve()
                trazo(ctx, INK, 26)
                ojo(ctx, 0, 0, 3.2, "wide", (.5 * sin(t * 6), .4))
        else:
            with en(ctx, x, y, s_):
                ojo(ctx, 0, 0, 3.0, "wide", (clamp((540 - x) / 300, -1, 1), .6))
    kartel(ctx, "MODO: MUY ATENTO", 540, 270, 84, t, b(18, "mas") - .1, box=hx(ROJ), fg=BLANCO)


def d_fin(ctx, t):
    d_bolsillo(ctx, t - TOTAL)
    u = t - TOTAL
    a = prog(t, b(19) - .05, .3) * (1 - prog(u, -.22, .1))
    if a > .01:                          # silencio: se cierra el foco sobre el bolsillo
        ctx.push_group()
        ctx.set_source_rgba(0, 0, .08, .75 * a)
        ctx.paint()
        ctx.set_operator(cairo.OPERATOR_DEST_OUT)
        ctx.arc(500, 880, lerp(900, 430, a), 0, TAU)
        ctx.fill()
        ctx.pop_group_to_source()
        ctx.paint()


S.ESCENAS = [
    (0.0, d_bolsillo, "corte", 0),
    (TSACA + .3, d_nada, "abajo", .3),
    (b(3) - .1, d_peor, "izq", .3),
    (b(6) - .1, d_hospital, "arriba", .35),
    (b(8) - .1, d_sospecha, "iris", .4),
    (b(9) - .1, d_piel, "entra", .45),
    (b(11) - .12, d_oficina, "arriba", .4),
    (b(14) - .1, d_balanza, "izq", .3),
    (b(15) - .1, d_ducha, "abajo", .35),
    (b(16) - .1, d_dibuja, "der", .3),
    (b(18) - .1, d_atento, "entra", .4),
    (b(19) - .1, d_fin, "sale", .4),
]


def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    c = 0.0
    while c < TMETE:
        ev(c, "zumbido", .55)
        c += .95
    for e in S.ESCENAS[1:-1]:
        ev(e[0], "whoosh", .3)
    ev(TMETE - .1, "whoosh_suave", .4)
    ev(TSACA, "whoosh", .4)
    ev(TNADA - .1, "golpe", .5)
    ev(b(2, "mensaje") - .1, "pop", .35)
    ev(b(2, "llamada") - .1, "pop", .35)
    ev(b(3, "peor") - .1, "golpe", .6)
    ev(b(4, "siquiera") - .1, "plop", .5)
    ev(b(5, "mesa") - .3, "whoosh", .4)
    ev(b(5, "sentiste") - .1, "zumbido", .4)
    for k in range(10):
        ev(b(6) - .1 + k * .05, "tick", .25, f=900 + 60 * k, d=.03)
    for k in range(7):
        ev(b(7, "7") - .05 + k * .08, "pop", .35)
    ev(b(7, "dias") - .5, "golpe", .5)
    for x in (b(8) + .1, b(8, "certeza") - .1, b(8, "sospecha") - .5):
        ev(x + .14, "clunk", .5)
    ev(b(8, "sospecha") - .35, "escaneo", .15)
    for w_ in ("roce", "costura", "musculo"):
        ev(b(10, w_) - .1, "pop", .45)
    c = b(11)
    while c < b(12) - .2:
        ev(c, "whoosh_suave", .22)
        ev(c + .4, "plop", .22)
        c += .62
    ev(TTEL - .2, "ding", .4)
    ev(TCOS - .1, "alarma", .4, d=1.2)
    ev(TBUS - .3, "golpe", .5)
    ev(b(14, "equivocarse") + .1, "clunk", .4)
    ev(b(14, "perderselo") + .1, "golpe", .8)
    ev(b(15), "vertido", .35, d=b(15, "grito") - b(15))
    ev(b(15, "grito") - .1, "golpe", .5)
    ev(b(16, "real") - .1, "ding", .35)
    ev(b(17, "agrego") - .3, "crunch", .15, d=.6)
    ev(b(17, "agrego") + .35, "boing", .35)
    for k in range(4):
        ev(b(18, "todavia") + k * .28, "pop", .4)
    ev(TOTAL - .1, "zumbido", .5)
    return E


S.eventos = eventos

if __name__ == "__main__":
    S.main()
