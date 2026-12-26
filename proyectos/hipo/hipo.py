"""Short "El hombre que tuvo hipo 68 años" (26/12/2026).

Mundo: película vieja que envejece. Campo de 1922 en sepia, los años corren como un contador, y de ahí a la garganta
(una puerta), la panza de mamá, el agua de los renacuajos y una cocina de hoy. Cada "hic" mueve toda la imagen.
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "comun"))
from escena import *  # noqa: E402,F401,F403

NARRACION = [
    "En 1922, un hombre empezó con hipo.",                                                            # 0
    "Se le pasó en 1990.",                                                                            # 1
    "Se llamaba Charles Osborne y vivió 68 años así: comiendo, trabajando y durmiendo entre un salto y el siguiente.",
    "Lo increíble es que nadie pudo decirle para qué servía.",                                        # 3
    "Porque el hipo no te ayuda a respirar, ni a tragar, ni a nada.",                                 # 4
    "Es una bocanada de aire que tu cuerpo toma de golpe y se arrepiente al instante:",               # 5
    "la garganta se cierra de un portazo, y ese portazo es el \"hic\".",                              # 6
    "Y no lo aprendiste de grande.",                                                                  # 7
    "Ya tenías hipo antes de nacer, flotando en la panza de tu mamá.",                                # 8
    "Algunos científicos creen que viene de mucho más atrás.",                                        # 9
    "Los renacuajos hacen casi el mismo movimiento: toman agua y cierran la garganta para que no les llegue a los pulmones.",
    "Así respiran.",                                                                                  # 11
    "Si tienen razón, cada vez que te da hipo, tu cuerpo repite un truco de cuando nuestros antepasados vivían en el agua.",
    "Por suerte, casi siempre se va solo en unos minutos.",                                           # 13
    "Casi siempre.",                                                                                  # 14
]
S = Corto(AQUI, NARRACION, cola=0.25, salida="el_hombre_que_tuvo_hipo_68_anos.mp4", sub={"color_activa": "#FFB52E"})
b, TOTAL = S.b, S.TOTAL


def salto(t, t0, d=0.34):
    q = (t - t0) / d
    return sin(pi * q) if 0 < q < 1 else 0.0


def globo_hic(ctx, x, y, t, t0, s=1.0, txt="¡HIC!", d=0.7):
    if not t0 <= t < t0 + d:
        return
    k = pop(t, t0, 0.22) * sale(t, t0 + d - 0.18, 0.18) * s
    with en(ctx, x, y - 40 * (t - t0), k, 0.1 * sin(t0 * 7)):
        n = 11
        ctx.new_path()
        for j in range(2 * n):
            r = (150, 104)[j % 2]
            ctx.line_to(r * 1.25 * cos(j * pi / n), r * 0.78 * sin(j * pi / n))
        ctx.close_path()
        rellena(ctx, hx("#FFF3C9"), 8)
        texto(ctx, txt, 0, 4, 66, fill=ROJO, stroke=None)


# ------------------------------------------------------------------ Charles
def sombrero(ctx):
    elipse(ctx, 0, -66, 112, 20)
    rellena(ctx, hx("#E9C46A"), 6)
    ctx.move_to(-56, -70)
    ctx.curve_to(-54, -140, 54, -140, 56, -70)
    ctx.close_path()
    rellena(ctx, hx("#E9C46A"), 6)
    linea(ctx, [(-54, -78), (54, -78)], "#8A3B2A", 14)


JOVEN = look(pelo="#6B4226", remera="#C8553D", manga="larga", pantalon="#3D5A80", tiradores="#3D5A80", gorro=sombrero)
MEDIO = look(pelo="#8D8279", remera="#5B8E7D", manga="larga", pantalon="#4A4238", tiradores="#4A4238", panza=10)
VIEJO = look(pelo="#E6E6E6", peinado="calvo", remera="#7D6B91", manga="larga", pantalon="#4A4A55", barba="#E6E6E6",
             lentes=True, panza=14)


def chancho(ctx, x, y, s, t, rot=0.0, susto=0.0):
    with en(ctx, x, y, s, rot):
        for k, dx in enumerate((-95, -55, 60, 100)):
            linea(ctx, [(dx, 40), (dx + 14 * sin(t * 18 + k * 2) * (0.35 + susto), 112)], "#F2A0A8", 26, borde=6)
        elipse(ctx, 0, 0, 150, 84)
        rellena(ctx, hx("#F7B2B7"), 8)
        ctx.move_to(-148, -14)
        ctx.curve_to(-190, -30, -170, -74, -196, -58)
        trazo(ctx, INK, 9)
        for dx in (110, 158):
            poli(ctx, [(dx - 20, -62), (dx + 6, -112), (dx + 24, -58)], "#F2A0A8", 7)
        elipse(ctx, 138, -12, 66, 62)
        rellena(ctx, hx("#F7B2B7"), 8)
        carita(ctx, 142, -26, 46, 0.6, ojos="wide" if susto > 0.2 else "open", boca="flat", dy_boca=62)
        elipse(ctx, 156, 8, 32, 22)
        rellena(ctx, hx("#F28C98"), 6)
        for dx in (146, 166):
            elipse(ctx, dx, 8, 4, 7)
            ctx.set_source_rgb(*INK)
            ctx.fill()


def campo(ctx):
    degrade(ctx, 0, 0, W, 1240, "#F3C77B", "#F9E0AE", "#FBEFD0")
    luz(ctx, 830, 330, 330, "#FFFFFF", 0.8)
    bola(ctx, 830, 330, 74, "#FFF3C4", 0.01)
    for (x, y, r, c) in ((180, 1240, 420, "#C9A25A"), (760, 1290, 520, "#B98F48")):
        elipse(ctx, x, y, r * 1.5, r * 0.55)
        ctx.set_source_rgb(*hx(c))
        ctx.fill()
    # granero
    poli(ctx, [(60, 1180), (60, 800), (190, 680), (320, 800), (320, 1180)], "#A8432F", 9)
    poli(ctx, [(36, 812), (190, 664), (344, 812), (318, 836), (190, 712), (62, 836)], "#5E3023", 8)
    caja(ctx, 128, 980, 124, 200, "#7C2F22", 4, 7)
    linea(ctx, [(128, 980), (252, 1180)], "#F6E3C1", 9)
    linea(ctx, [(252, 980), (128, 1180)], "#F6E3C1", 9)
    caja(ctx, 158, 800, 64, 72, "#3B1E18", 6, 6)
    degrade(ctx, 0, 1180, W, 760, "#C99E52", "#8A6430", "#5A3F1E")
    for (x, y, h_) in azar(130, (0, W), (1210, 1900), (14, 40), semilla=4):
        linea(ctx, [(x, y), (x + 5, y - h_)], "#7D5A2A", 5, 0.5)
    # torre del molino
    for x0, x1 in ((880, 925), (990, 945)):
        linea(ctx, [(x0, 1190), (x1, 800)], "#6B4A2B", 14, borde=5)
    for y in (900, 1000, 1100):
        linea(ctx, [(913 - (y - 850) * 0.09, y), (957 + (y - 850) * 0.09, y)], "#6B4A2B", 9)
    for k in range(-1, 14):          # cerca
        caja(ctx, k * 88 + 20, 1130, 20, 96, "#D9B47A", 4, 5)
    linea(ctx, [(0, 1158), (W, 1158)], "#D9B47A", 12, borde=4)
    linea(ctx, [(0, 1196), (W, 1196)], "#D9B47A", 12, borde=4)


def molino(ctx, t):
    with en(ctx, 935, 800, 1, t * 2.1):
        for k in range(8):
            with en(ctx, 0, 0, 1, k * TAU / 8):
                poli(ctx, [(-8, -24), (-26, -128), (26, -128), (8, -24)], "#EFE3CC", 6)
        bola(ctx, 0, 0, 20, "#A8432F", 6)


def contador(ctx, x, y, anio, s=1.0, giro=0.0):
    """Números de solapa, como los relojes viejos."""
    with en(ctx, x, y, s):
        caja(ctx, -270, -100, 540, 200, "#3A2C22", 26, 9)
        for k, c in enumerate(str(int(anio))):
            cx = -192 + k * 128
            caja(ctx, cx - 54, -76, 108, 152, "#14110F", 14, 5)
            dy = -26 * giro if k > 1 else 0
            texto(ctx, c, cx, 6 + dy, 138, fill=hx("#FFE9B8"), stroke=None)
            linea(ctx, [(cx - 54, 0), (cx + 54, 0)], "#3A2C22", 6)


H0 = -0.1
T1922, T1990, TPASO = b(0, "1922"), b(1, "1990"), b(1, "paso")


def d_campo(ctx, u):
    hics = [H0, 1.25, b(0, "hipo"), TPASO - 0.2] if u > -0.4 else []
    j = sum(salto(u, h) for h in hics)
    env = prog(u, b(1) - 0.05, T1990 + 0.35 - b(1), "inout")     # 0 = 1922, 1 = 1990
    anio = 1922 + 68 * env
    ctx.translate(0, -16 * j)
    fijo(ctx, "campo", campo)
    if 0 < env < 1:                      # los días pasan volando
        f = 0.5 + 0.5 * sin(env * 46)
        ctx.set_source_rgba(0.06, 0.08, 0.25, 0.42 * f)
        ctx.paint()
    molino(ctx, u + env * 14)
    L = JOVEN if env < 0.34 else MEDIO if env < 0.72 else VIEJO
    y = 1080 - 120 * j
    elipse(ctx, 520, 1376, 210 - 50 * j, 28)
    ctx.set_source_rgba(0.2, 0.1, 0, 0.35)
    ctx.fill()
    tiene = 1 - prog(u, b(1) - 0.1, 0.25)
    cx, cy = 500, y - 60
    ab = 24 * j
    persona(ctx, cx, y, 1.6, L, md=(128, -60 - 60 * j), mi=(-10 if tiene > 0.5 else -96, -46 - 40 * j),
            pd=(44 + ab, 184 - 14 * j), pi_=(-44 - ab, 184 - 14 * j), ojos="wide" if j > 0.15 else pestanea(u),
            boca="o" if j > 0.1 else ("smile" if env > 0.98 else "flat"), ceja="up" if j > 0.1 else "worried",
            cabeza=-0.12 * j)
    if tiene > 0.01:
        vuelo = prog(u, b(1) - 0.1, 0.5, "in")
        chancho(ctx, cx + 175 + 700 * vuelo, cy + 40 - 60 * j - 260 * sin(pi * vuelo), 1.05, u, 0.12 * j - vuelo * 2, j)
    for h in hics:
        globo_hic(ctx, 250, 560, u, h, 1.05)
    giro = (env * 68) % 1 if 0 < env < 1 else 0
    contador(ctx, 540, 250, anio, 1.0 + 0.06 * salto(u, T1990 + 0.3, 0.3), giro)
    if u > 0:                            # rayas de película
        for (x, f0) in azar(5, (0, W), (0, 1), semilla=int(u * 12)):
            if f0 > 0.6:
                linea(ctx, [(x, 0), (x, H)], "#FFF6DD", 2, 0.35)


# ------------------------------------------------------------------ comiendo, trabajando, durmiendo: una sola tira
TC, TT, TD, TS = b(2, "comiendo"), b(2, "trabajando"), b(2, "durmiendo"), b(2, "salto")
T68 = b(2, "68")
HT = [b(2) + 0.35, b(2, "osborne") + .2, T68 + 0.1, TC + 0.42, TT + 0.5, TD + 0.5, TS]


def tira(ctx):
    degrade(ctx, 0, 0, 3240, 1240, "#7FA99B", "#C9DCC2")
    for k in range(0, 3240, 90):
        linea(ctx, [(k, 0), (k, 1240)], "#6F9A8C", 10, 0.5)
    degrade(ctx, 1080, 0, 1080, 1240, "#D88C4A", "#F2C48D")
    for (x, y) in ((1130, 300), (1290, 300), (1450, 300)):
        caja(ctx, x, y, 110, 26, "#5A3A22", 4, 5)
    for k in range(9):
        linea(ctx, [(1140 + k * 48, 326), (1140 + k * 48, 410 + 24 * (k % 3))], ("#8D99AE", "#5A3A22")[k % 2], 14, borde=4)
    degrade(ctx, 2160, 0, 1080, 1240, "#1C2550", "#3B4A8A")
    for (x, y, r) in azar(40, (2180, 3200), (60, 700), (2, 6), semilla=3):
        ctx.arc(x, y, r, 0, TAU)
        ctx.set_source_rgba(1, 1, 0.85, 0.8)
        ctx.fill()
    degrade(ctx, 0, 1240, 3240, 700, "#8A5A34", "#4A2F1B")
    for x in range(0, 3240, 160):
        linea(ctx, [(x, 1240), (x - 90, 1920)], "#5E3C22", 5, 0.7)
    for x in (1080, 2160):
        caja(ctx, x - 24, -20, 48, 1300, "#3A2417", 4, 8)
    caja(ctx, 640, 330, 270, 300, "#BFE3EE", 14, 12)
    linea(ctx, [(775, 330), (775, 630)], "#FFF", 14, borde=4)


def d_tira(ctx, t):
    x = lerp(0, 1080, prog(t, TT - 0.22, 0.42)) + 1080 * prog(t, TD - 0.22, 0.42)
    j = sum(salto(t, h, 0.3) for h in HT)
    ctx.translate(-x, -14 * j)
    fijo(ctx, "tira", tira, w=3240)
    # comer
    persona(ctx, 500, 1030 - 70 * j, 1.5, JOVEN, md=(120, -96 - 60 * j + 14 * sin(t * 6)), mi=(-110, -70), **sentado(),
            ojos="wide" if j > .1 else "open", boca="o" if j > .1 else "smile", mira=(0, .7), ceja="up" if j > .1 else None,
            en_mano=lambda c, k: linea(c, [(-10, 10), (34, -44)], "#D7DEE8", 11, borde=4) if k == "d" else None)
    caja(ctx, 150, 1000, 760, 44, "#A86B3C", 10, 9)
    for dx in (200, 830):
        caja(ctx, dx, 1040, 36, 300, "#8A5430", 6, 8)
    elipse(ctx, 540, 992, 130, 26)
    rellena(ctx, hx("#F4F1DE"), 8)
    elipse(ctx, 540, 986, 96, 14)
    rellena(ctx, hx("#E07A3F"), 5)
    for h in HT[:4]:
        q = (t - h) / 0.55
        if 0 < q < 1:
            for (vx, vy, r) in azar(9, (-260, 260), (320, 620), (9, 22), semilla=int(h * 10)):
                bola(ctx, 540 + vx * q, 976 - vy * q + 720 * q * q, r, "#E07A3F", 5)
    # trabajar
    g = 0.5 + 0.5 * sin(t * 11)
    persona(ctx, 1540, 1040 - 80 * j, 1.6, MEDIO, md=(140, -120 - 90 * (1 - g) - 60 * j), mi=(-60, -40), pd=(50, 184), pi_=(-50, 184),
            ojos="wide" if j > .1 else "open", boca="o" if j > .1 else "flat", mira=(1, .6), cara=.6,
            en_mano=lambda c, k: (linea(c, [(-8, 34), (10, -90)], "#8A5430", 15, borde=5), caja(c, -44, -122, 104, 46, "#6C7686", 8, 6)) if k == "d" else None)
    caja(ctx, 1690, 1090, 320, 60, "#6C7686", 10, 9)
    poli(ctx, [(1760, 1150), (1940, 1150), (1975, 1340), (1725, 1340)], "#4B5362", 9)
    if TT - .3 < t < TD + .3 and g < .12:
        destello(ctx, 1830, 1080, 110, .2, 0, .5)
    # dormir
    caja(ctx, 2230, 820, 50, 500, "#6B4226", 14, 9)
    caja(ctx, 2250, 1120, 900, 170, "#8A5430", 20, 9)
    caja(ctx, 2270, 1060, 860, 100, "#F4F1DE", 30, 8)
    yj = 130 * j
    caja(ctx, 2300, 990 - yj * .4, 230, 110, "#FFFFFF", 44, 8)
    persona(ctx, 2790, 1040 - yj, 1.45, VIEJO, rot=-pi / 2, md=(60, 0), mi=(-60, 0), ojos="wide" if j > .15 else "closed",
            boca="o" if j > .15 else "flat", ceja="up" if j > .15 else None)
    ctx.move_to(2720, 1140 - yj)
    ctx.curve_to(2720, 930 - yj, 2800, 930 - yj * 1.3, 2900, 960 - yj)
    ctx.line_to(3130, 1000 - yj * .4)
    ctx.line_to(3130, 1160)
    ctx.line_to(2720, 1160)
    ctx.close_path()
    rellena(ctx, hx("#C8553D"), 9)
    for k in range(3):
        q = (t * .6 + k / 3) % 1
        if j < .1:
            texto(ctx, "z", 2440 + 90 * q, 860 - 220 * q, 60 + 40 * q, alpha=1 - q)
    ctx.translate(x, 0)
    for k, h in enumerate(HT):
        globo_hic(ctx, (800, 260, 800, 770, 190, 790, 300)[k], 560, t, h, 1.0)
    kartel(ctx, "CHARLES OSBORNE", 540, 215, 78, t, b(2, "charles") - .1, t1=T68 - .25, box=hx("#FFF3C9"))
    n = len([h for h in HT if t >= h])
    if t >= T68 - .1:
        kartel(ctx, "68 AÑOS CON HIPO", 540, 215, 78, t, T68 - .1, box=hx("#FFB52E"), rot=-2 + .6 * n % 3)


# ------------------------------------------------------------------ nadie supo para qué servía
def consultorio(ctx):
    degrade(ctx, 0, 0, W, 1060, "#BFD8D2", "#E9F2EC")
    for x in range(0, W, 120):
        for y in range(460, 1060, 120):
            rrect(ctx, x + 5, y + 5, 110, 110, 6)
            ctx.set_source_rgba(1, 1, 1, .5)
            ctx.fill()
    degrade(ctx, 0, 1060, W, 860, "#5C8374", "#2F4B43")


def d_doctores(ctx, t):
    fijo(ctx, "consultorio", consultorio)
    tn = b(3, "nadie")
    Ls = [look(peinado="calvo", pelo="#BBB", remera="#FFF", manga="larga", guardapolvo=True, lentes=True),
          look(peinado="rodete", pelo="#A0522D", remera="#FFF", manga="larga", guardapolvo=True),
          look(peinado="rulos", pelo="#222", piel="#9C6644", remera="#FFF", manga="larga", guardapolvo=True)]
    for k, L in enumerate(Ls):
        t0 = tn - .15 + k * .16
        e = prog(t, b(3) - .1 + k * .1, .4, "out")
        up = prog(t, t0, .22, "out") * (1 - prog(t, b(4) + .3, .3))
        persona(ctx, 190 + k * 350, 850 + 500 * (1 - e) - 14 * up, 1.25, L, md=(lerp(80, 122, up), lerp(14, -92, up)),
                mi=(lerp(-80, -122, up), lerp(14, -92, up)), ojos=pestanea(t, fase=k), ceja="up" if up > .3 else None,
                boca="wavy" if up > .3 else "flat", cabeza=.16 * up * (1, -1, 1)[k], mira=((1 - k) * .8, .6))
        if up > .1:
            signo(ctx, "?", 190 + k * 350, 390 - 20 * sin(t * 5 + k), 150, t, t0, t1=b(4) - .1)
    j = sum(salto(t, h) for h in (b(3) + .55, b(4, "respirar") - .3, b(4, "nada")))
    persona(ctx, 540, 1200 - 90 * j, 1.25, VIEJO, ojos="wide" if j > .1 else "open", boca="o" if j > .1 else "flat",
            ceja="worried", mira=(0, -1), md=(100, -30 * j), mi=(-100, -30 * j))
    for h in (b(3) + .55, b(4, "respirar") - .3, b(4, "nada")):
        globo_hic(ctx, 830, 990, t, h, .8)
    for k, (tx, w_) in enumerate((("RESPIRAR", "respirar"), ("TRAGAR", "tragar"), ("NADA", "nada"))):
        tt = b(4, w_)
        kartel(ctx, tx, (230, 540, 860)[k], 300 + (0, 60, 0)[k], 62, t, tt - .1, box=hx("#FFF3C9"), rot=(-4, 2, 5)[k])
        if tx != "NADA" and t > tt + .12:
            cruz_roja(ctx, (230, 540)[k], 300 + (0, 60)[k], .55 * pop(t, tt + .12, .2))


# ------------------------------------------------------------------ la garganta es una puerta
TB, TG, TA = b(5, "bocanada"), b(5, "golpe"), b(5, "arrepiente")
TPZ = b(6, "portazo")
THIC = b(6, "hic")


def d_garganta(ctx, t):
    degrade(ctx, 0, 0, W, H, "#5B1A2E", "#8E2B3A", "#4A1226")
    golpes = [TPZ, b(6, "portazo", n=1), THIC]
    tira_ = prog(t, TB - .1, .35) * (1 - prog(t, TPZ - .02, .3))
    tira2 = salto(t, THIC - .22, .5)
    baja = max(tira_, tira2)
    tem = sum(max(0, 1 - (t - g) / .3) for g in golpes if t >= g)
    ctx.translate(12 * tem * sin(t * 90), 9 * tem * sin(t * 77) - 90)
    # tejido y tubo
    for k in range(9):
        y = (k * 230 + 40 * sin(t + k)) % 2000
        elipse(ctx, 40 + 1000 * (k % 2), y, 130, 60)
        ctx.set_source_rgba(1, .5, .55, .1)
        ctx.fill()
    rrect(ctx, 330, -160, 420, 1000, 60)
    rellena(ctx, hx("#F4978E"), 14)
    rrect(ctx, 370, -160, 340, 1000, 40)
    ctx.set_source_rgb(*hx("#2A0A16"))
    ctx.fill()
    for y in range(76, 420, 76):
        for x0 in (338, 714):
            caja(ctx, x0, y, 28, 44, "#FFC9B9", 10, 5)
    # pulmones
    inf = 1 + .14 * baja
    for sx in (-1, 1):
        with en(ctx, 540 + sx * 40, 830, 1):
            ctx.scale(sx * inf, inf)
            ctx.move_to(10, 0)
            ctx.curve_to(120, -110, 330, -20, 370, 220)
            ctx.curve_to(390, 340, 330, 400, 220, 380)
            ctx.curve_to(90, 370, 20, 330, 10, 220)
            ctx.close_path()
            rellena(ctx, hx("#F08080"), 12)
            for (a, c) in ((130, 90), (200, 190), (150, 270)):
                ctx.move_to(20, 60)
                ctx.curve_to(60, 80, a - 40, c - 30, a, c)
                trazo(ctx, hx("#C9546A"), 10)
    # diafragma: tira de golpe hacia abajo
    yd = 1290 + 110 * baja
    ctx.move_to(60, 1390)
    ctx.curve_to(260, yd - 90, 820, yd - 90, 1020, 1390)
    ctx.line_to(1020, 1450)
    ctx.curve_to(820, yd + 10, 260, yd + 10, 60, 1450)
    ctx.close_path()
    rellena(ctx, hx("#C1121F"), 12)
    if baja > .1:
        for x in (330, 540, 750):
            linea(ctx, [(x, yd + 20), (x, yd + 90 * baja)], "#FFE066", 16, borde=5)
            poli(ctx, [(x - 32, yd + 74 * baja), (x + 32, yd + 74 * baja), (x, yd + 130 * baja)], "#FFE066", 6)
    # aire que entra
    for (x, f, r) in azar(26, (390, 690), (0, 1), (8, 20), semilla=8):
        q = (t * 1.9 + f) % 1
        a = tira_ if t < TPZ else 0
        yy = lerp(-100, 900, q)
        if a > .05:
            linea(ctx, [(x, yy), (x, yy - 90)], "#BFEFFF", r * .7, a * .9)
    # la puerta: dos hojas en el tubo, a la altura de las cuerdas vocales
    cierre = 0.0
    if t >= TPZ - .09:
        cierre = prog(t, TPZ - .09, .09, "in")
        for g in golpes[1:]:
            if g - .5 < t < g - .09:
                cierre = 1 - .85 * prog(t, g - .5, .2)
            elif g - .09 <= t:
                cierre = max(prog(t, g - .09, .09, "in"), .15)
    for sx in (-1, 1):
        ctx.save()
        ctx.translate(540 + sx * 170, 560)
        ctx.scale(-sx * lerp(.16, 1, cierre), 1)
        poli(ctx, [(0, -140), (168, -140 + 26 * (1 - cierre)), (168, 140 - 26 * (1 - cierre)), (0, 140)], "#C07A3E", 10)
        caja(ctx, 26, -108, 116, 90, "#A6632D", 8, 6)
        caja(ctx, 26, 18, 116, 90, "#A6632D", 8, 6)
        bola(ctx, 146, 0, 13, "#FFD23F", 5)
        ctx.restore()
    for g in golpes:
        destello(ctx, 540, 560, 330, t, g, .4)
    kartel(ctx, "AIRE", 880, 250, 78, t, TB - .05, t1=TA - .2, box=hx("#BFEFFF"), rot=6)
    kartel(ctx, "¡MEJOR NO!", 850, 330, 70, t, TA, t1=TPZ + .5, box=hx("#FFF3C9"), rot=-6)
    globo_hic(ctx, 540, 400, t, THIC, 1.9, d=1.2)


# ------------------------------------------------------------------ antes de nacer
def d_panza(ctx, t):
    degrade(ctx, 0, 0, W, H, "#FFB5A7", "#F28482", "#B5525C")
    luz(ctx, 540, 800, 900, "#FFE5D9", .7)
    hs = [b(8, "hipo"), b(8, "nacer") + .2, b(8, "panza") + .1]
    j = sum(salto(t, h, .4) for h in hs)
    lat = 1 + .02 * sin(t * 7)
    with en(ctx, 540, 820, lat):
        for r, a in ((560, .14), (500, .2)):
            ctx.arc(0, 0, r + 12 * sin(t * 2), 0, TAU)
            ctx.set_source_rgba(1, 1, 1, a)
            ctx.fill()
        ctx.arc(0, 0, 440, 0, TAU)
        rellena(ctx, hx("#E5737F"), 16, hx("#8E2B3A"))
        luz(ctx, -120, -150, 420, "#FFD6BA", .6)
        for (x, y, r, f) in azar(16, (-330, 330), (-330, 330), (6, 18), (0, 6), semilla=2):
            ctx.arc(x + 14 * sin(t + f), y - 20 * sin(t * .7 + f), r, 0, TAU)
            ctx.set_source_rgba(1, 1, 1, .28)
            ctx.fill()
        # cordón y bebé
        ctx.move_to(60, 90)
        ctx.curve_to(190, 260, 300, 60, 330, 250)
        trazo(ctx, hx("#8E2B3A"), 40)
        ctx.move_to(60, 90)
        ctx.curve_to(190, 260, 300, 60, 330, 250)
        trazo(ctx, hx("#F6BD60"), 24)
        with en(ctx, 10 * sin(t), 14 * sin(t * 1.3) - 70 * j, 1.0, -.25 + .12 * sin(t * .9) + .2 * j):
            piel = hx("#F9C9A8")
            for (p) in (((40, 90), (150, 60 - 40 * j), (110, 170)), ((0, 110), (110, 130 - 40 * j), (50, 210))):
                for col, w_ in ((INK, 66), (piel, 52)):
                    ctx.move_to(*p[0])
                    ctx.line_to(*p[1])
                    ctx.line_to(*p[2])
                    trazo(ctx, col, w_)
            elipse(ctx, 0, 40, 105, 125)
            rellena(ctx, piel, 9)
            for col, w_ in ((INK, 50), (piel, 36)):
                ctx.move_to(-30, -10)
                ctx.line_to(80, 30 - 50 * j)
                ctx.line_to(60, -40 - 60 * j)
                trazo(ctx, col, w_)
            ctx.arc(-10, -150, 150, 0, TAU)
            rellena(ctx, piel, 10)
            carita(ctx, 30, -140, 100, 1.25, ojos="wide" if j > .1 else "closed", boca="o" if j > .1 else "smile", rubor=True)
            ctx.move_to(-20, -298)
            ctx.curve_to(-10, -340, 40, -330, 20, -300)
            trazo(ctx, INK, 9)
    for h in hs:
        globo_hic(ctx, 820, 390, t, h, 1.0, "¡hic!")
    kartel(ctx, "ANTES DE NACER", 540, 210, 80, t, b(8, "antes") - .1, box=hx("#FFF3C9"))


# ------------------------------------------------------------------ renacuajos
def renacuajo(ctx, x, y, s, t, abre=0.0, corte=False, gira=1, agua=0.0):
    with en(ctx, x, y, s):
        ctx.scale(gira, 1)
        pts = [(-120 - k * 34, 26 * sin(t * 9 - k * .75) * (k / 8)) for k in range(11)]
        for col, dw in ((INK, 16), (hx("#588157"), 0)):
            for k in range(10):
                ctx.move_to(*pts[k])
                ctx.line_to(*pts[k + 1])
                trazo(ctx, col, max(6, 74 - k * 7) + dw)
        elipse(ctx, 0, 0, 160, 116)
        rellena(ctx, hx("#6A994E"), 10)
        elipse(ctx, 10, 44, 116, 60)
        ctx.set_source_rgba(*hx("#A7C957"), .9)
        ctx.fill()
        if corte:
            # boca -> garganta -> agallas; más atrás, el pulmón con su puerta
            rrect(ctx, 20, -4, 134, 46, 20)
            rellena(ctx, hx("#1D3557"), 6)
            elipse(ctx, -72, 14, 52, 38)
            rellena(ctx, hx("#F4978E"), 6)
            caja(ctx, -18, lerp(-48, -14, abre), 16, 62, "#C07A3E", 4, 5)
            for k in range(3):
                q = (t * 1.5 + k / 3) % 1
                if agua > .05:
                    ctx.arc(lerp(170, 40, min(1, q * 1.4)), 18 + max(0, q - .7) * 230, 10, 0, TAU)
                    ctx.set_source_rgba(*hx("#BFEFFF"), agua)
                    ctx.fill()
        ojo(ctx, 86, -52, 1.15, "open", (.6, 0))
        elipse(ctx, 152, 12, 10, 8 + 20 * abre)
        rellena(ctx, hx("#3A0A14"), 5)


def laguna(ctx):
    degrade(ctx, 0, 0, W, H, "#9AD9C9", "#3E9C9A", "#17616B", "#0B3640")
    for k in range(6):
        poli_ = [(120 + k * 190, -10), (190 + k * 190, -10), (40 + k * 190, 1500), (-120 + k * 190, 1500)]
        ctx.move_to(*poli_[0])
        for p in poli_[1:]:
            ctx.line_to(*p)
        ctx.set_source_rgba(1, 1, .85, .07)
        ctx.fill()
    degrade(ctx, 0, 1500, W, 420, "#2C4A3B", "#13251F")
    for (x, y, r) in azar(26, (0, W), (1470, 1600), (30, 80), semilla=6):
        bola(ctx, x, y, r, "#35544A", 6, r * .6)


def algas(ctx, t):
    for k, x in enumerate((60, 150, 930, 1020)):
        pts = [(x + 34 * sin(t * 1.4 + k + j * .5) * j / 7, 1540 - j * (110 + 14 * k)) for j in range(8)]
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        trazo(ctx, INK, 40)
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        trazo(ctx, hx(("#386641", "#6A994E")[k % 2]), 27)


def burbujas(ctx, t, n=18, semilla=9):
    for (x, f, r, v) in azar(n, (40, 1040), (0, 1), (6, 22), (.1, .3), semilla=semilla):
        y = 1500 - 1500 * ((t * v + f) % 1)
        ctx.arc(x + 14 * sin(t * 2 + f * 9), y, r, 0, TAU)
        trazo(ctx, BLANCO, 4, .55)


TR, TM, TCI, TPU = b(10), b(10, "movimiento"), b(10, "cierran"), b(10, "pulmones")
TAG = b(10, "agua")


def d_laguna(ctx, t):
    fijo(ctx, "laguna", laguna)
    algas(ctx, t)
    burbujas(ctx, t)
    if t < TR + .1:                      # viaje hacia atrás: reloj que gira al revés
        q = prog(t, b(9) + .1, .5)
        with en(ctx, 540, 720, 1.0 * pop(t, b(9) + .05) * sale(t, TR - .2)):
            bola(ctx, 0, 0, 250, "#F4F1DE", 16)
            for k in range(12):
                a = k * TAU / 12
                linea(ctx, [(200 * cos(a), 200 * sin(a)), (226 * cos(a), 226 * sin(a))], "#222", 10)
            v = -(t - b(9)) ** 2 * 5
            linea(ctx, [(0, 0), (180 * sin(v * 3), -180 * cos(v * 3))], "#C1121F", 14)
            linea(ctx, [(0, 0), (120 * sin(v), -120 * cos(v))], "#222", 20)
            bola(ctx, 0, 0, 20, "#222", 1)
        _ = q
    e = prog(t, TR - .25, .5, "out")
    for k, (x, y, s_, f) in enumerate(((260, 380, .5, 0), (820, 1230, .55, 2), (300, 1290, .4, 4), (830, 420, .38, 5))):
        dx = 120 * sin(t * .7 + f)
        renacuajo(ctx, x + dx - 700 * (1 - e) * (1 if k % 2 else -1) * -1, y + 24 * sin(t * 1.3 + f), s_, t + f, gira=1 if cos(t * .7 + f) > 0 else -1)
    z = lerp(1.35, 2.1, prog(t, TM - .1, .6))
    abre = prog(t, TAG - .2, .3) * (1 - prog(t, TCI - .1, .12)) if t < TCI + .2 else .5 + .5 * sin((t - TCI) * 5)
    cerr = prog(t, TCI - .06, .1) if t < TPU else 1
    if t > TR - .25:
        ab = cerr if t < b(11) else .5 + .5 * sin((t - b(11)) * 9)
        renacuajo(ctx, 560 + 1100 * (1 - e), 820 + 16 * sin(t * 2), z, t, ab, corte=t > TM - .1, agua=1.0 if t > TAG - .2 else 0)
        _ = abre
    if t > TPU - .15:
        kartel(ctx, "PULMÓN: CERRADO", 420, 1160, 58, t, TPU - .15, box=hx("#F4978E"), t1=b(11) - .1)
    kartel(ctx, "TOMA AGUA", 780, 540, 62, t, TAG - .15, t1=TCI - .1, box=hx("#BFEFFF"), rot=5)
    kartel(ctx, "¡CIERRA!", 560, 520, 84, t, TCI - .08, t1=b(11) - .1, box=hx("#C07A3E"), fg=BLANCO, rot=-4)
    kartel(ctx, "ASÍ RESPIRAN", 540, 250, 92, t, b(11) - .05, box=hx("#A7C957"))


# ------------------------------------------------------------------ el antepasado y vos hacen lo mismo
def bicho(ctx, x, y, s, t, j=0.0):
    """Antepasado de agua, con patas cortas y cola de pez."""
    with en(ctx, x, y - 70 * j, s, -.12 - .1 * j):
        ctx.move_to(-180, 0)
        ctx.curve_to(-300, -60 + 20 * sin(t * 5), -380, 40 * sin(t * 5), -430, -70 + 40 * sin(t * 5))
        ctx.line_to(-440, 80 + 40 * sin(t * 5))
        ctx.curve_to(-360, 70, -280, 90, -180, 70)
        ctx.close_path()
        rellena(ctx, hx("#4F772D"), 10)
        for k, dx in enumerate((-120, 90)):
            linea(ctx, [(dx, 50), (dx + 30 * sin(t * 5 + k * 2), 130), (dx + 56 + 30 * sin(t * 5 + k * 2), 140)], "#4F772D", 38, borde=8)
        elipse(ctx, 0, 20, 230, 100)
        rellena(ctx, hx("#6A994E"), 10)
        elipse(ctx, 220, -20, 130, 84)
        rellena(ctx, hx("#6A994E"), 10)
        for (dx, dy) in ((-120, -40), (-40, -60), (50, -50), (-80, 10)):
            elipse(ctx, dx, dy, 24, 14)
            ctx.set_source_rgba(*hx("#31572C"), .8)
            ctx.fill()
        ojo(ctx, 240, -74, 1.2, "wide" if j > .1 else "open", (.4, 0))
        elipse(ctx, 330, 0, 14, 5 + 26 * j)
        rellena(ctx, hx("#3A0A14"), 6)


HOY = look(remera="#3A86FF", pelo="#3B2A22")


def d_dos(ctx, t):
    fijo(ctx, "laguna", laguna)
    burbujas(ctx, t, 10, 4)
    hs = [b(12, "hipo"), b(12, "truco"), b(12, "antepasados") + .25, b(12, "agua")]
    j = sum(salto(t, h, .36) for h in hs)
    yc = 830
    ctx.save()                           # arriba, hoy
    pts = [(0, 0), (W, 0)] + [(W - k * 60, yc + 16 * sin(t * 2.4 + k * .8)) for k in range(19)]
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    ctx.clip()
    degrade(ctx, 0, 0, W, 900, "#FFD6A5", "#FFADAD")
    luz(ctx, 250, 260, 380, "#FFFFFF", .7)
    persona(ctx, 540, 690 - 90 * j, 1.5, HOY, md=(110, -30 - 40 * j), mi=(-110, -30 - 40 * j), ojos="wide" if j > .1 else pestanea(t),
            boca="o" if j > .1 else "smile", ceja="up" if j > .1 else None)
    ctx.restore()
    ctx.move_to(*pts[2])
    for p in pts[3:]:
        ctx.line_to(*p)
    trazo(ctx, BLANCO, 12, .85)
    bicho(ctx, 520, 1190, 1.15, t, j)
    for h in hs:
        globo_hic(ctx, 860, 330, t, h, .9)
        globo_hic(ctx, 830, 960, t, h, .9)
    kartel(ctx, "TÚ", 180, 200, 80, t, b(12, "tu") - .1, box=hx("#FFB52E"))
    kartel(ctx, "TU ANTEPASADO", 300, 1400, 60, t, b(12, "antepasados") - .1, box=hx("#A7C957"))


# ------------------------------------------------------------------ hoy se va solo
def cocina(ctx):
    degrade(ctx, 0, 0, W, 1240, "#FFE8D6", "#FFD7BA")
    for x in range(0, W, 108):
        for y in range(620, 1000, 108):
            rrect(ctx, x + 4, y + 4, 100, 100, 8)
            ctx.set_source_rgba(1, 1, 1, .6)
            ctx.fill()
    for x in (40, 700):
        caja(ctx, x, 250, 340, 300, "#6B9080", 14, 9)
        linea(ctx, [(x + 170, 250), (x + 170, 550)], "#4F6F62", 8)
    caja(ctx, -20, 1000, W + 40, 60, "#F6F4EF", 6, 9)
    caja(ctx, -20, 1060, W + 40, 300, "#6B9080", 6, 9)
    for x in (250, 540, 830):
        linea(ctx, [(x, 1060), (x, 1360)], "#4F6F62", 8)
    degrade(ctx, 0, 1360, W, 560, "#B08968", "#7F5539")


def d_cocina(ctx, t):
    fijo(ctx, "cocina", cocina)
    ts = b(13, "solo")
    hs = [b(13) + .15, b(13, "casi")]
    j = salto(t, hs[0]) + .7 * salto(t, hs[1])
    with en(ctx, 540, 330, 1):
        bola(ctx, 0, 0, 130, "#FFFFFF", 12)
        for k in range(12):
            a = k * TAU / 12
            linea(ctx, [(96 * cos(a), 96 * sin(a)), (110 * cos(a), 110 * sin(a))], "#222", 7)
        a = (t - b(13)) * 3.4
        linea(ctx, [(0, 0), (92 * sin(a), -92 * cos(a))], "#C1121F", 9)
        linea(ctx, [(0, 0), (54 * sin(a / 12 + 1), -54 * cos(a / 12 + 1))], "#222", 13)
    toma = prog(t, b(13, "casi") + .3, .3) * (1 - prog(t, ts - .1, .25))

    def vaso(c, k):
        if k == "d":
            rrect(c, -26, -66, 52, 78, 8)
            c.set_source_rgba(.75, .93, 1, .85)
            c.fill_preserve()
            trazo(c, INK, 6)

    persona(ctx, 540, 1090 - 80 * j, 1.6, HOY, md=(lerp(104, 34, toma), lerp(-50, -196, toma)), en_mano=vaso, cabeza=-.12 * toma,
            ojos="happy" if t > ts else ("closed" if toma > .6 else "wide" if j > .1 else "open"),
            boca="grin" if t > ts else ("flat" if toma > .5 else "o" if j > .1 else "smile"), ceja="worried" if t < ts else "up")
    globo_hic(ctx, 830, 620, t, hs[0], 1.0)
    globo_hic(ctx, 830, 640, t, hs[1], .65, "hic")
    if t > ts:
        tilde(ctx, 850, 660, 1.6 * pop(t, ts))


def d_fin(ctx, t):
    d_campo(ctx, t - TOTAL)


S.ESCENAS = [
    (0.0, d_campo, "corte", 0),
    (b(2) - .1, d_tira, "izq", .35),
    (b(3) - .12, d_doctores, "abajo", .35),
    (b(5) - .15, d_garganta, "entra", .45),
    (b(7) - .1, d_panza, "iris", .5),
    (b(9) - .1, d_laguna, "sale", .5),
    (b(12) - .1, d_dos, "arriba", .4),
    (b(13) - .1, d_cocina, "arriba", .4),
    (b(14) - .06, d_fin, "corte", 0),
]


def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    for h in [H0, 1.25, b(0, "hipo"), TPASO - .2] + HT + [b(3) + .55, b(4, "respirar") - .3, b(4, "nada"), b(12, "hipo"), b(12, "truco"),
              b(12, "antepasados") + .25, b(12, "agua"), b(13) + .15]:
        ev(h, "boing", .3)
        ev(h + .06, "pop", .4)
    for k in range(18):
        ev(b(1) + k * (T1990 + .35 - b(1)) / 18, "tick", .22, f=900, d=.03)
    ev(T1990 + .3, "ding", .4)
    ev(b(1) - .1, "whoosh", .35)
    for x in (b(2) - .1, TT - .22, TD - .22, b(3) - .12, b(5) - .15, b(9) - .1, b(12) - .1, b(13) - .1):
        ev(x, "whoosh", .3)
    for x in (b(4, "respirar") + .12, b(4, "tragar") + .12):
        ev(x, "clunk", .35)
    ev(TB - .1, "whoosh", .5)
    for g in (TPZ, b(6, "portazo", n=1), THIC):
        ev(g - .02, "golpe", .9)
        ev(g, "clunk", .7)
    for h in (b(8, "hipo"), b(8, "nacer") + .2, b(8, "panza") + .1):
        ev(h, "plop", .5)
    ev(b(9) + .1, "subida", .25)
    ev(TAG - .15, "vertido", .25)
    ev(TCI - .06, "clunk", .6)
    ev(b(13, "casi") + .35, "trago", .3)
    ev(b(13, "solo"), "ding", .4)
    return E


S.eventos = eventos

if __name__ == "__main__":
    S.main()
