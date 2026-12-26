"""Short "La canción que no se va" (26/12/2026).

Mundo: teatro de variedades de los 70 (mostaza, bordó, petróleo) montado adentro de una cabeza con tapa. Un cerebro
cantante que no se calla, un disco que salta, un videojuego de plataformas y una melodía propia que se corta siempre
en el mismo lugar.
"""
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "comun"))
from escena import *  # noqa: E402,F401,F403
import pantalla as P  # noqa: E402

NARRACION = [
    "Tienes una canción sonando en la cabeza, y nadie le dio play.",                                  # 0
    "Ni siquiera es la canción entera.",                                                              # 1
    "Es un pedacito, de 15 o 30 segundos, que llega al final y vuelve a empezar.",                    # 2
    "Puede que ni te guste.",                                                                         # 3
    "Y cuanto más intentas callarla, más fuerte suena.",                                              # 4
    "Lo curioso es que tu cerebro no la está escuchando.",                                            # 5
    "La está cantando.",                                                                              # 6
    "Usa la misma voz interna con la que lees un mensaje en silencio,",                               # 7
    "y como esa voz es tuya, no tienes dónde bajar el volumen.",                                      # 8
    "¿Y por qué justo ese pedazo?",                                                                   # 9
    "Una idea es que tu cerebro odia dejar cosas por la mitad.",                                      # 10
    "Se acuerda del estribillo, no sabe cómo sigue y vuelve al principio a ver si esta vez le sale.",  # 11
    "Es una serie que siempre se corta en el mismo capítulo.",                                        # 12
    "Por eso a algunos les sirve escucharla completa, hasta el final.",                               # 13
    "Y hay un truco más ridículo, que probaron en una universidad: mascar chicle.",                   # 14
    "Con la boca ocupada, a la voz de adentro le cuesta cantar.",                                     # 15
    "Funciona un rato.",                                                                              # 16
    "Después te quedas en silencio, tranquilo, sin pensar en nada, y…",                               # 17
]
S = Corto(AQUI, NARRACION, cola=0.45, salida="la_cancion_que_no_se_va.mp4", sub={"color_activa": "#FFC145"})
b, TOTAL = S.b, S.TOTAL

MOS, BOR, PET, CRE, NAR = "#F4B63F", "#8E1B3A", "#17697A", "#FFF0D0", "#EE6C35"
PIEL = "#F2BE94"
VOS = look(remera=NAR, pantalon="#3B2F4A", pelo="#2E1F18")
BEAT = .24                               # paso de la melodía (corchea)


def pulso(t):
    """0..1 con cada tiempo de la melodía."""
    return max(0, sin(pi * ((t / (2 * BEAT)) % 1))) ** 1.5


def nota(ctx, x, y, s, col, rot=0.0, a=1.0, doble=False):
    if a <= .01 or s <= .01:
        return
    with en(ctx, x, y, s, rot), alfa(ctx, a):
        for c, w_ in ((INK, 24), (hx(col), 12)):
            ctx.move_to(24, 0)
            ctx.line_to(24, -110)
            if doble:
                ctx.line_to(100, -126)
                ctx.line_to(100, -16)
            else:
                ctx.curve_to(40, -80, 70, -80, 62, -44)
            trazo(ctx, c, w_)
        for dx, dy in ((0, 0),) + (((76, -16),) if doble else ()):
            with en(ctx, dx, dy, 1, -.35):
                elipse(ctx, 0, 0, 34, 24)
                rellena(ctx, hx(col), 7)


def lluvia_notas(ctx, x, y, t, n=9, r=560, a=1.0, semilla=5):
    for k, (an, f, v) in enumerate(azar(n, (-pi * .95, -pi * .05), (0, 1), (.35, .6), semilla=semilla)):
        q = (t * v + f) % 1
        nota(ctx, x + r * q * cos(an), y + r * q * sin(an) + 26 * sin(t * 4 + k), .55 + .4 * q, (MOS, NAR, "#7FD1C7", "#FF8FA3")[k % 4], .3 * sin(t * 3 + k), a * min(1, 3 * (1 - q)), k % 3 == 0)


def cantante(ctx, x, y, s, t, canta=1.0, ojos_=None, boca=None, ceja=None, mira=(0, 0), micro=True, md=None, mi=None, galera=True, moño=True, baile=1.0, extra=None):
    """El cerebro estrella: galera, moño y micrófono."""
    p = pulso(t)
    y = y - 26 * p * baile * s
    rot = .10 * sin(t * pi / (2 * BEAT)) * baile
    with en(ctx, x, y, s, rot):
        md = md or ((70, 30) if micro else (190, -40 - 60 * p))
        mi = mi or (-196, -60 - 70 * p)
        for sx in (-1, 1):
            linea(ctx, [(sx * 44, 120), (sx * 50, 206 + 26 * p * baile)], "#FF9EBB", 24, borde=6)
            elipse(ctx, sx * 62, 214 + 26 * p * baile, 40, 19)
            rellena(ctx, INK, 4)
        for sx, m in ((-1, mi), (1, md)):
            for c, w_ in ((INK, 36), (hx("#FF9EBB"), 23)):
                ctx.move_to(sx * 130, 30)
                ctx.curve_to(sx * 200, 70, m[0] + sx * 50, m[1] + 50, *m)
                trazo(ctx, c, w_)
        P.cerebro(ctx, 0, 0, 1.0)
        ab = canta * (1 if sin(t * 19) > -.2 else 0)
        carita(ctx, -8, -20, 96, 1.2, ojos=ojos_ or ("happy" if ab else "closed"), boca=boca or ("grin" if ab else "o"), ceja=ceja, look=mira, dy_boca=52)
        if moño:
            for sx in (-1, 1):
                poli(ctx, [(0, 116), (sx * 58, 88), (sx * 58, 146)], BOR, 8)
            bola(ctx, 0, 116, 15, MOS, 6)
        if galera:
            with en(ctx, -10, -132, 1, -.10):
                caja(ctx, -66, -120, 132, 126, "#22182B", 10, 9)
                caja(ctx, -66, -34, 132, 26, MOS, 2, 6)
                elipse(ctx, 0, 4, 116, 20)
                rellena(ctx, hx("#22182B"), 9)
        if micro:
            with en(ctx, md[0], md[1], 1, -.5):
                linea(ctx, [(0, 0), (0, 70)], "#33333B", 20, borde=5)
                bola(ctx, 0, -14, 28, "#CED4DA", 7)
                for k in range(-1, 2):
                    linea(ctx, [(-20, -14 + k * 11), (20, -14 + k * 11)], "#8D99AE", 4)
        for m in (md, mi):
            bola(ctx, *m, 24, "#FFFFFF", 7)
        if extra:
            extra(ctx)


def rayado(c1, c2, n=20, cx=540, cy=860):
    def f(ctx):
        ctx.set_source_rgb(*hx(c1))
        ctx.paint()
        for k in range(n):
            a = k * TAU / n
            ctx.move_to(cx, cy)
            ctx.arc(cx, cy, 2200, a, a + pi / n)
            ctx.close_path()
        ctx.set_source_rgb(*hx(c2))
        ctx.fill()
    return f


def telon(ctx, ab, y0=0, y1=1330, borde=True):
    """Telón bordó; ab 0 = cerrado, 1 = abierto."""
    for sx in (-1, 1):
        an = lerp(560, 130, ab)
        x = 0 if sx < 0 else W
        ctx.move_to(x, y0)
        ctx.line_to(x - sx * an, y0)
        ctx.curve_to(x - sx * an, y0 + 400, x - sx * lerp(560, 90, ab), y0 + 700, x - sx * lerp(556, 150, ab), y1)
        ctx.line_to(x, y1)
        ctx.close_path()
        rellena(ctx, hx(BOR), 12)
        for k in range(1, 6):
            q = k / 6
            ctx.move_to(x - sx * an * q, y0)
            ctx.curve_to(x - sx * an * q, y0 + 400, x - sx * lerp(560, 90, ab) * q, y0 + 700, x - sx * lerp(556, 150, ab) * q, y1)
            trazo(ctx, hx("#5E0F25"), 9)
    if borde:
        for k in range(10):
            ctx.arc(54 + k * 108, y0 + 60, 62, 0, pi)
            ctx.close_path()
            rellena(ctx, hx("#A92548"), 9)
        caja(ctx, -20, y0 - 30, W + 40, 100, MOS, 4, 10)


# ------------------------------------------------------------------ la cabeza con tapa
def d_cabeza(ctx, u):
    """Cabeza gigante de frente; la tapa se abre y adentro hay un escenario."""
    fijo(ctx, "ray1", rayado(PET, "#1F7F92", 22, 540, 760))
    tp = b(0, "play")
    ab = prog(u, -.42, .3, "out")
    p = pulso(u) if u > -.15 else 0
    ctx.save()
    zoom(ctx, 1 + .012 * p, 540, 1000)
    cy = 1130
    # hueco con escenario
    ctx.save()
    ctx.move_to(170, cy - 170)
    ctx.curve_to(170, 560 - 200 * ab, 910, 560 - 200 * ab, 910, cy - 170)
    ctx.close_path()
    if ab > .02:
        luz(ctx, 540, 620, 640, MOS, .55 * ab)
    ctx.restore()
    if ab > .05:                         # el cantante sale por arriba
        sube = lerp(420, 0, prog(u, -.3, .28, "out"))
        ctx.save()
        ctx.rectangle(-200, -400, 1500, cy - 170 + 400 + 34)
        ctx.clip()
        for sx in (-1, 1):               # haces de luz
            a = -pi / 2 + sx * (.35 + .12 * sin(u * S.per(2)))
            ctx.move_to(540 + sx * 300, cy - 150)
            ctx.line_to(540 + sx * 300 + 1100 * cos(a - .12), cy - 150 + 1100 * sin(a - .12))
            ctx.line_to(540 + sx * 300 + 1100 * cos(a + .12), cy - 150 + 1100 * sin(a + .12))
            ctx.close_path()
            ctx.set_source_rgba(1, .93, .6, .25)
            ctx.fill()
        cantante(ctx, 540, 720 + sube, 1.12, u, 1)
        ctx.restore()
        lluvia_notas(ctx, 540, 620, u, 9, 640, ab)
    # cara
    ctx.move_to(170, cy - 170)
    ctx.line_to(910, cy - 170)
    ctx.curve_to(920, cy + 130, 800, cy + 330, 540, cy + 330)
    ctx.curve_to(280, cy + 330, 160, cy + 130, 170, cy - 170)
    ctx.close_path()
    rellena(ctx, hx(PIEL), 15)
    for sx in (-1, 1):
        elipse(ctx, 540 + sx * 390, cy + 10, 52, 74)
        rellena(ctx, hx(PIEL), 13)
    # borde del hueco, con pelo
    ctx.move_to(150, cy - 150)
    for k in range(12):
        ctx.line_to(150 + k * 65 + 32, cy - 96 - 14 * (k % 2))
        ctx.line_to(150 + (k + 1) * 65, cy - 150)
    ctx.line_to(934, cy - 214)
    ctx.line_to(146, cy - 214)
    ctx.close_path()
    rellena(ctx, hx("#2E1F18"), 12)
    # la tapa
    with en(ctx, 918, cy - 200, 1, 1.75 * ab + .04 * sin(u * S.per(5)) * ab):
        ctx.move_to(-772, 0)
        ctx.curve_to(-780, -420, 10, -420, 0, 0)
        ctx.close_path()
        rellena(ctx, hx("#2E1F18"), 14)
        ctx.move_to(-650, -130)
        ctx.curve_to(-580, -240, -470, -280, -380, -290)
        trazo(ctx, hx("#5A4034"), 16)
    caja(ctx, 884, cy - 226, 60, 50, MOS, 10, 8)
    mol = u > b(0, "sonando") or u < 0
    look_ = (.5 * sin(u * S.per(1.4)), -1)
    carita(ctx, 540, cy + 40, 250, 2.3, ojos="wide" if u < 1.0 and u > -.4 else ("open" if (u % 2.9) > .13 else "closed"), boca="flat" if mol else "o", ceja="worried" if mol else "up", look=look_, dy_boca=150)
    ctx.move_to(520, cy + 100)
    ctx.curve_to(560, cy + 110, 560, cy + 140, 512, cy + 136)
    trazo(ctx, INK, 11)
    ctx.restore()
    if u > tp - .35:                     # botón de play lleno de telarañas
        with en(ctx, 540, 330, pop(u, tp - .35)):
            bola(ctx, 0, 0, 170, CRE, 14)
            poli(ctx, [(-52, -84), (96, 0), (-52, 84)], NAR, 13)
            for a in (.2, .6, 1.0, 1.4):
                linea(ctx, [(-150, -130), (-150 + 210 * cos(a), -130 + 210 * sin(a))], "#8D99AE", 5)
            for r in (70, 130, 190):
                ctx.arc(-150, -130, r, .15, 1.45)
                trazo(ctx, hx("#8D99AE"), 5)
        cruz_roja(ctx, 540, 330, 1.4 * pop(u, tp, .2) if u > tp else 0)


# ------------------------------------------------------------------ el disco que salta
def d_disco(ctx, t):
    fijo(ctx, "ray2", rayado(MOS, "#F7C75F", 24, 540, 820))
    te, t15, t30, tf, tv = b(1, "entera"), b(2, "15"), b(2, "30"), b(2, "final"), b(2, "vuelve")
    R = 430
    c0, c1 = -pi / 2 - .55, -pi / 2 + .55          # el pedacito
    foco = prog(t, b(2) - .1, .5)
    giro = t * 1.9 * (1 - foco)
    with en(ctx, 540, 820, 1 + .02 * pulso(t)):
        elipse(ctx, 14, 26, R, R)
        ctx.set_source_rgba(.3, .15, 0, .35)
        ctx.fill()
        bola(ctx, 0, 0, R, "#241A2E", 16)
        for r in range(170, R, 26):
            ctx.arc(0, 0, r, 0, TAU)
            trazo(ctx, hx("#3D2F4D"), 4)
        for a in (0, pi):
            ctx.move_to(0, 0)
            ctx.arc(0, 0, R - 8, giro + a, giro + a + .4)
            ctx.close_path()
            ctx.set_source_rgba(1, 1, 1, .08)
            ctx.fill()
        if t > te - .3:                  # solo se prende una porción
            q = prog(t, te - .3, .3)
            ctx.move_to(0, 0)
            ctx.arc(0, 0, R - 6, c0, lerp(c0, c1, q))
            ctx.close_path()
            rellena(ctx, hx(NAR), 11)
            for r in range(190, R - 10, 40):
                ctx.arc(0, 0, r, c0 + .04, lerp(c0, c1, q) - .04)
                trazo(ctx, hx("#FFD08A"), 5)
        with en(ctx, 0, 0, 1, giro):
            bola(ctx, 0, 0, 140, CRE, 11)
            carita(ctx, 0, -14, 80, 1.1, ojos="open", boca="smile" if t < tv else "wavy", dy_boca=44)
        bola(ctx, 0, 60, 12, INK, 1)
    # púa que va de c0 a c1 y salta
    per = 1.25
    fase = ((t - t15) % per) / per
    q = fase if t > t15 - .1 else 0
    a = lerp(c0 + .06, c1 - .06, clamp(q / .82))
    sal = max(0, sin(pi * clamp((q - .82) / .18))) if q > .82 else 0
    if q > .82:
        a = lerp(c1 - .06, c0 + .06, (q - .82) / .18)
    px, py = 540 + (R - 70) * cos(a), 820 + (R - 70) * sin(a) - 130 * sal
    if t > te - .1:
        linea(ctx, [(990, 250), (930, 180), (px, py - 26)], "#CED4DA", 22, borde=7)
        with en(ctx, px, py - 14, 1, .3):
            caja(ctx, -28, -40, 56, 70, BOR, 10, 8)
        bola(ctx, 990, 250, 52, "#CED4DA", 11)
    if t > t15 - .15:                    # contador
        seg = int(lerp(15, 30, prog(t, t30 - .25, .3))) if t < tf else int(lerp(0, 30, clamp(q / .82)))
        with en(ctx, 540, 1335, pop(t, t15 - .15)):
            caja(ctx, -330, -52, 660, 104, "#241A2E", 30, 10)
            caja(ctx, -300, -14, 390, 28, "#3D2F4D", 14, 4)
            caja(ctx, -300, -14, max(28, 390 * clamp(q / .82)), 28, NAR, 14, 4)
            texto(ctx, "0:%02d" % seg, 210, 2, 80, fill=hx(MOS), stroke=None)
    kartel(ctx, "LA CANCIÓN ENTERA", 540, 230, 76, t, b(1) + .1, t1=te - .35 if False else b(2) - .15, box=hx(CRE))
    kartel(ctx, "UN PEDACITO", 480, 230, 92, t, b(2, "pedacito") - .1, t1=tv - .1, box=hx(NAR), fg=BLANCO)
    if t > tv - .1:
        kartel(ctx, "OTRA VEZ", 460, 230, 110, t, tv - .1, box=hx(BOR), fg=BLANCO, rot=4 * sin(t * 9))


# ------------------------------------------------------------------ no te gusta; más la callás, más fuerte
def escenario(ctx):
    rayado("#2A1B3D", "#362450", 26, 540, 700)(ctx)
    degrade(ctx, 0, 1240, W, 680, "#A9652F", "#5C3315", "#2E180A")
    for x in range(-200, W + 400, 130):
        linea(ctx, [(540 + (x - 540) * .7, 1240), (540 + (x - 540) * 1.6, 1920)], "#6F3F1B", 6)
    linea(ctx, [(0, 1240), (W, 1240)], INK, 12)


def d_feo(ctx, t):
    fijo(ctx, "esc", escenario)
    luz(ctx, 540, 800, 560, MOS, .45)
    cantante(ctx, 540, 930, 1.35, t, 1)
    telon(ctx, 1)
    lluvia_notas(ctx, 540, 720, t, 7, 520, 1, 8)
    tg = b(3, "guste")
    for k, (x0, y1, dx) in enumerate(((60, 860, -110), (1010, 940, 120), (300, 760, 30), (820, 1050, -40))):    # tomates
        t0 = b(3) + .15 + k * .22
        q = (t - t0) / .32
        if 0 < q < 1:
            bola(ctx, lerp(x0, 540 + dx, q), lerp(1700, y1, q) - 160 * sin(pi * q), 58 - 14 * q, "#D7263D", 9)
        elif q >= 1:
            with en(ctx, 540 + dx, y1 + 60 * min(1, (q - 1) * .3), 1, k):
                for j in range(9):
                    a = j * TAU / 9
                    bola(ctx, 58 * cos(a), 46 * sin(a), 24, "#D7263D", .01)
                bola(ctx, 0, 0, 56, "#D7263D", .01, 46)
                bola(ctx, -10, -8, 20, "#FF6B6B", .01)
    kartel(ctx, "¡BUUU!", 540, 250, 130, t, tg - .2, box=hx(CRE), rot=-4)


def d_callar(ctx, t):
    tc, tm, ts = b(4, "callarla"), b(4, "mas", n=1), b(4, "suena")
    f = prog(t, tm - .3, ts + .2 - tm)
    tem = 12 * f
    fijo(ctx, "ray3", rayado(BOR, "#A3274B", 20, 540, 760))
    ctx.translate(tem * sin(t * 79), tem * sin(t * 67))
    for k in range(5):                   # ondas que crecen
        q = (t * 1.5 + k / 5) % 1
        ctx.arc(540, 620, 160 + 760 * q * (.4 + .6 * f), 0, TAU)
        trazo(ctx, hx(MOS), 10 + 14 * f, (1 - q) * (.3 + .6 * f))
    for sx in (-1, 1):                   # parlantes
        x = 540 + sx * lerp(700, 400, prog(t, tm - .3, .3, "out"))
        caja(ctx, x - 130, 260, 260, 560, "#241A2E", 24, 13)
        for y, r in ((410, 80), (660, 104)):
            rr = r * (1 + .10 * pulso(t * 2) * f)
            bola(ctx, x, y, rr, "#3D2F4D", 10)
            bola(ctx, x, y, rr * .45, MOS, 8)
    cantante(ctx, 540, 660 - 60 * f, lerp(.8, 1.35, f), t * (1 + 0 * f), 1)
    emp = 14 * sin(t * 26) * (1 - f)
    # vos, con la almohada en la cabeza
    persona(ctx, 540, 1270, 1.45, VOS, md=(76, -262 + emp), mi=(-76, -262 + emp), ojos="closed" if t < tm else "wide", boca="flat" if t < tm else "o", ceja="angry" if t < tm else "worried", cabeza=.05 * sin(t * 24))
    with en(ctx, 540, 860 + emp, 1, .03 * sin(t * 20)):
        caja(ctx, -210, -60, 420, 130, "#FFFFFF", 60, 12)
    n = int(lerp(3, 10, f))
    for k in range(10):
        caja(ctx, 960, 1330 - k * 48, 76, 36, (("#7FD1C7", MOS, "#E63946")[min(2, k // 4)]) if k < n else "#5E0F25", 8, 6)
    kartel(ctx, "¡SHHH!", 540, 200, 110, t, tc - .3, t1=tm - .2, box=BLANCO)


# ------------------------------------------------------------------ no la escucha: la canta
def d_canta(ctx, t):
    tc = b(6)
    fijo(ctx, "esc", escenario)
    ab = prog(t, tc - .15, .35, "out")
    if t < tc - .1:
        luz(ctx, 540, 800, 420, "#7FD1C7", .35)
        with en(ctx, 540, 1100, 1):      # sillón y auriculares
            caja(ctx, -300, -260, 600, 330, PET, 90, 13)
            caja(ctx, -250, -40, 500, 150, "#1F7F92", 44, 11)

        def auris(c):
            c.arc(-6, -20, 178, pi * 1.08, pi * 1.92)
            trazo(c, INK, 36)
            c.arc(-6, -20, 178, pi * 1.08, pi * 1.92)
            trazo(c, hx(NAR), 20)
            for sx in (-1, 1):
                caja(c, -6 + sx * 180 - 34, -50, 68, 116, NAR, 28, 9)
        cantante(ctx, 540, 890, 1.2, t, 0, "closed", "smile", None, micro=False, galera=False, baile=.4, md=(150, 110), mi=(-150, 110), extra=auris)
        kartel(ctx, "¿ESCUCHANDO?", 540, 260, 104, t, b(5, "curioso") - .1, box=hx(CRE))
        te = b(5, "escuchando")
        if t > te:
            cruz_roja(ctx, 540, 860, 2.4 * pop(t, te, .2))
        return
    for k in range(3):                   # reflectores
        x = 180 + k * 360
        a = .2 * sin(t * 2.4 + k * 2)
        ctx.move_to(x, -40)
        ctx.line_to(x + 1400 * sin(a - .14), 1400)
        ctx.line_to(x + 1400 * sin(a + .14), 1400)
        ctx.close_path()
        ctx.set_source_rgba(1, .92, .55, .22)
        ctx.fill()
    for sx in (-1, 1):                   # coro
        cantante(ctx, 540 + sx * 340, 1010, .62, t + sx * .1, 1, micro=False, galera=False)
    cantante(ctx, 540, 900, 1.5, t, 1)
    lluvia_notas(ctx, 540, 700, t, 11, 640, 1, 3)
    telon(ctx, ab)
    with en(ctx, 540, 260, pop(t, b(6, "cantando") - .15, .2), -.03):
        if t > b(6, "cantando") - .15:
            texto(ctx, "¡CANTANDO!", 0, 0, 160, fill=hx(MOS), sw=18)


# ------------------------------------------------------------------ la voz con la que leés
def d_mensaje(ctx, t):
    fijo(ctx, "ray4", rayado("#7FD1C7", "#93DBD2", 24, 540, 900))
    tl, tm, ts = b(7, "lees"), b(7, "mensaje"), b(7, "silencio")
    e = prog(t, b(7) - .1, .4, "out")
    x0 = lerp(1500, 400, e)
    with en(ctx, x0, 850, 1, -.03 + .01 * sin(t * 3)):
        caja(ctx, -290, -560, 580, 1080, "#241A2E", 70, 15)
        caja(ctx, -256, -520, 512, 1000, CRE, 44, 6)
        caja(ctx, -256, -520, 512, 120, PET, 40, 6)
        bola(ctx, -190, -460, 38, NAR, 7)
        texto(ctx, "MAMÁ", -40, -460, 60, stroke=None)
        frases = (("HOLA, HIJO", b(7) + .3), ("¿YA COMISTE?", tl - .25), ("ABRÍGATE", tm + .1))
        for k, (tx, t0) in enumerate(frases):
            if t > t0:
                with en(ctx, -50, -300 + k * 190, pop(t, t0, .22)):
                    act = t0 < t < (frases[k + 1][1] if k < 2 else 1e9)
                    caja(ctx, -190, -64, 400, 128, "#FFFFFF" if not act else "#FFE3A0", 44, 9)
                    texto(ctx, tx, 10, 0, 56, fill=INK, stroke=None)
    # adentro, el mismo cantante lee en voz alta
    with en(ctx, 830, 1080, prog(t, b(7) + .2, .3, "out")):
        for k in range(3):
            bola(ctx, -150 - 40 * k, 60 + 60 * k, 34 - 9 * k, "#FFFFFF", 8)
        cantante(ctx, 40, -20, .92, t, 1, "open", None, None, (-1, -.4), baile=.5)
    kartel(ctx, "LA MISMA VOZ", 540, 200, 96, t, b(7, "misma") - .1, box=hx(MOS), rot=-2)
    if t > ts - .1:
        with en(ctx, 830, 700, pop(t, ts - .1)):
            caja(ctx, -170, -60, 340, 120, "#FFFFFF", 50, 9)
            texto(ctx, "¡A-BRÍ-GA-TE!", 0, 0, 44, fill=INK, stroke=None)


def d_volumen(ctx, t):
    fijo(ctx, "ray3", rayado(BOR, "#A3274B", 20, 540, 760))
    tt, td, tv = b(8, "tuya"), b(8, "donde"), b(8, "volumen")
    # control remoto enorme, sin tecla de volumen
    with en(ctx, 700, 830, 1, .10 + .03 * sin(t * 4)):
        caja(ctx, -190, -520, 380, 1060, "#241A2E", 70, 15)
        bola(ctx, 0, -420, 44, "#E63946", 8)
        for j in range(3):
            for i in range(3):
                bola(ctx, -100 + i * 100, -290 + j * 96, 36, CRE, 7)
                texto(ctx, str(j * 3 + i + 1), -100 + i * 100, -288 + j * 96, 42, fill=INK, stroke=None)
        texto(ctx, "VOL", 0, 60, 74, fill=hx(MOS), stroke=None)
        ctx.set_dash([20, 14])
        for y in (170, 330):             # huecos: las teclas no están
            rrect(ctx, -90, y - 54, 180, 108, 30)
            trazo(ctx, hx("#8D7BA3"), 9)
        ctx.set_dash([])
    q = prog(t, td - .2, .3)
    f = sin(t * 14) * q
    persona(ctx, 260, 1160, 1.45, VOS, md=(lerp(110, 190, q), -150 + 70 * f), mi=(-84, 0) if t < tv else (-60, -240), cara=.7, mira=(1, -.3 + f * .6), ojos="open" if t < tv else "wide", boca="flat" if t < tv else "o", ceja="worried")
    # y en la cabeza, el cantante feliz
    with en(ctx, 260, 590, 1):
        for k in range(2):
            bola(ctx, 0, 110 - 60 * k, 16 + 10 * k, "#FFFFFF", 7)
        cantante(ctx, 0, -120, .72, t, 1)
    if t > tv - .05:
        with en(ctx, 730, 1080, pop(t, tv - .05), .1):
            texto(ctx, "¿?", 0, 0, 190, fill=hx(MOS), sw=16)
    kartel(ctx, "ES TU VOZ", 660, 190, 96, t, tt - .15, t1=td - .15, box=hx(CRE))
    kartel(ctx, "NO HAY BOTÓN", 660, 190, 88, t, b(8, "bajar") - .1, box=hx("#E63946"), fg=BLANCO)


# ------------------------------------------------------------------ odia lo que queda por la mitad
def d_mitad(ctx, t):
    fijo(ctx, "ray2b", rayado(MOS, "#F7C75F", 24, 540, 1000))
    tj, to, tm = b(9, "justo"), b(10, "odia"), b(10, "mitad")
    if t < b(10) - .1:                   # ¿por qué ese pedazo?
        with en(ctx, 540, 780, 1 + .03 * pulso(t), .05 * sin(t * 3)):
            ctx.move_to(0, 330)
            ctx.arc(0, 330, 640, -pi / 2 - .55, -pi / 2 + .55)
            ctx.close_path()
            rellena(ctx, hx("#241A2E"), 15)
            for r in range(200, 630, 44):
                ctx.arc(0, 330, r, -pi / 2 - .5, -pi / 2 + .5)
                trazo(ctx, hx("#4A3A5C"), 5)
            carita(ctx, 0, 0, 110, 1.5, ojos="open", boca="smile", look=(sin(t * 4), 0))
        signo(ctx, "?", 850, 420, 330, t, tj - .15, col=hx(NAR))
        return
    enojo = prog(t, to - .1, .2)
    cosas = ("CASA", "PUZZLE", "TORTA", "CUADRO")
    for k in range(4):
        x, y = (270, 810, 270, 810)[k], (430, 430, 800, 800)[k]
        t0 = b(10) + k * .22
        with en(ctx, x, y, 1.05 * pop(t, t0), .05 * sin(t * 22 + k) * enojo):
            caja(ctx, -200, -160, 400, 320, CRE, 20, 11)
            if k == 0:
                poli(ctx, [(-120, -20), (0, -110), (0, 120), (-120, 120)], NAR, 9)
                ctx.set_dash([14, 12])
                ctx.move_to(0, -110)
                ctx.line_to(120, -20)
                ctx.line_to(120, 120)
                ctx.line_to(0, 120)
                trazo(ctx, hx("#8D7BA3"), 7)
                ctx.set_dash([])
            elif k == 1:
                for i in range(4):
                    for j in range(3):
                        if i < 2:
                            caja(ctx, -130 + i * 66, -100 + j * 66, 62, 62, (PET, "#7FD1C7", MOS)[(i + j) % 3], 8, 6)
                bola(ctx, 90, 70, 30, MOS, 6)
            elif k == 2:
                caja(ctx, -130, -10, 130, 110, "#C98B5B", 10, 9)
                caja(ctx, -138, -50, 142, 56, "#FF8FA3", 18, 9)
                linea(ctx, [(-70, -50), (-70, -100)], "#FFFFFF", 14, borde=5)
            else:
                caja(ctx, -130, -110, 260, 220, "#FFFFFF", 4, 11)
                bola(ctx, 0, 0, 78, PIEL, 1)
                ctx.rectangle(2, -104, 122, 208)
                ctx.set_source_rgb(1, 1, 1)
                ctx.fill()
                bola(ctx, -30, -14, 10, INK, 1)
                linea(ctx, [(-40, 34), (-2, 42)], INK, 7)
    _ = cosas
    cantante(ctx, 540, 1200, .95, t, 0, "wide" if enojo > .5 else "open", "wavy" if enojo > .5 else "flat", "angry" if enojo > .5 else None, (sin(t * 5), -1), micro=False, galera=False, moño=False, baile=.3 + enojo,
             md=(170, -120 - 40 * enojo * abs(sin(t * 12))), mi=(-170, -120 - 40 * enojo * abs(sin(t * 12 + 1))))
    if enojo > .5:
        for sx in (-1, 1):
            q = (t * 1.6 + (sx > 0) * .5) % 1
            bola(ctx, 540 + sx * (150 + 100 * q), 1050 - 60 * q, 34 * (1 - q) + 6, "#FFFFFF", 6)
    kartel(ctx, "A LA MITAD", 540, 190, 110, t, tm - .3, box=hx(BOR), fg=BLANCO, rot=-3)


# ------------------------------------------------------------------ videojuego: corre, llega al hueco, vuelve
TES, TNO, TVU, TSA = b(11, "estribillo"), b(11, "no"), b(11, "vuelve"), b(11, "sale")


def nivel(ctx):
    degrade(ctx, 0, 0, 2160, H, "#1B2A5C", "#3B2F7A", "#B4456E")
    for (x, y, r) in azar(60, (0, 2160), (120, 900), (4, 8), semilla=3):
        ctx.rectangle(x, y, r, r)
        ctx.set_source_rgba(1, 1, .8, .8)
        ctx.fill()
    for k in range(9):
        ctx.rectangle(k * 250, 1010 - 40 * (k % 3), 170, 500)
        ctx.set_source_rgba(.1, .06, .25, .5)
        ctx.fill()


ESC_ = [(0, 0), (1, -1), (2, -2), (3, -1), (4, -2), (5, -3), (6, -4)]       # alturas = melodía


def d_juego(ctx, t):
    # recorrido: ida (b11 .. TNO), se frena, cae y vuelve; repite más rápido
    if t < TNO - .1:
        q = clamp((t - b(11)) / (TNO - .1 - b(11)))
        cae = 0
    elif t < TVU:
        q, cae = 1, prog(t, TVU - .45, .45, "in")
    else:
        q = clamp((t - TVU - .45) / max(.3, TSA + .1 - TVU - .45)) if t > TVU + .45 else 0
        cae = 0
    pos = q * 6
    i = min(5, int(pos))
    f = pos - i
    paso, x00, y00 = 230, 210, 1240
    hx_ = lambda k: x00 + k * paso  # noqa: E731
    hy = lambda k: y00 + ESC_[k][1] * 92  # noqa: E731
    px = lerp(hx_(i), hx_(i + 1), f)
    py = lerp(hy(i), hy(i + 1), f) - 130 * sin(pi * f)
    vuelta = t > TVU and t < TVU + .45
    if vuelta:                           # rebobinado
        r = prog(t, TVU, .42)
        px, py = lerp(hx_(6), hx_(0), r), lerp(hy(6), hy(0), r) - 420 * sin(pi * r)
    cam = clamp(px - 440, 0, 980)
    ctx.save()
    ctx.translate(-cam, 0)
    ctx.save()
    ctx.translate(cam * .5, 0)
    fijo(ctx, "nivel", nivel, w=2160)
    ctx.restore()
    for k in range(7):                   # bloques-nota
        toc = abs(px - hx_(k)) < 60 and not vuelta
        y = hy(k) + (12 if toc else 0)
        ctx.rectangle(hx_(k) - 92, y + 6, 184, 1400)
        rellena(ctx, hx("#241A2E"), 9)
        caja(ctx, hx_(k) - 100, y, 200, 74, (MOS, NAR, "#7FD1C7", "#FF8FA3")[k % 4] if not toc else "#FFFFFF", 8, 10)
        nota(ctx, hx_(k) - 16, y + 52, .42, "#FFFFFF" if not toc else NAR)
    # el hueco y lo que falta
    ctx.set_dash([24, 18])
    for k in (7, 8):
        rrect(ctx, hx_(k) - 100, y00 - 420 + 40 * (k - 7), 200, 74, 8)
        trazo(ctx, BLANCO, 9, .75)
    ctx.set_dash([])
    if t > TNO - .3:
        for k in (7, 8):
            texto(ctx, "?", hx_(k), y00 - 510 + 40 * (k - 7) + 10 * sin(t * 7 + k), 170, fill=hx(MOS), sw=14)
    yy = py - 175 * .66 + 760 * cae
    xx = px + 190 * (prog(t, TVU - .6, .5) if t > TNO and t < TVU else 0)
    with en(ctx, xx, yy, 1, (t * 14 if vuelta else 0) + 1.2 * cae):
        asus = t > TNO - .1 and t < TVU + .45
        cantante(ctx, 0, 0, .66, t, 0 if asus else 1, "wide" if asus else None, "o" if asus else None, "worried" if asus else None, micro=not asus, baile=0)
    ctx.restore()
    n = 1 if t < TVU else 2
    caja(ctx, 60, 150, 960, 110, "#241A2E", 16, 9)
    texto(ctx, "INTENTO %d" % (n if n == 1 else 347), 290, 206, 64, fill=hx(MOS), stroke=None)
    texto(ctx, "ESTRIBILLO" if t < TNO - .1 else ("¿Y AHORA?" if t < TVU else "DE NUEVO"), 760, 206, 64, stroke=None)


# ------------------------------------------------------------------ la serie que se corta
def d_serie(ctx, t):
    fijo(ctx, "ray1", rayado(PET, "#1F7F92", 22, 540, 760))
    tc, tcap = b(12, "corta"), b(12, "capitulo")
    corta = [tc - .05, tcap - .1]
    cort = any(x < t < x + .42 for x in corta) or t > tcap + .3
    with en(ctx, 540, 660, 1.0):
        linea(ctx, [(-60, -330), (-170, -480)], "#CED4DA", 13, borde=5)
        linea(ctx, [(60, -330), (170, -480)], "#CED4DA", 13, borde=5)
        caja(ctx, -420, -340, 840, 660, "#8A4A22", 50, 16)
        caja(ctx, -370, -290, 600, 550, "#241A2E", 60, 12)
        for k in range(2):
            bola(ctx, 320, -180 + k * 130, 46, MOS, 9)
            linea(ctx, [(320, -180 + k * 130), (320 + 30 * cos(t * 2 + k), -180 + k * 130 + 30 * sin(t * 2 + k))], INK, 9)
        for k in range(5):
            linea(ctx, [(270, 90 + k * 30), (370, 90 + k * 30)], "#5C3315", 9)
        ctx.save()
        rrect(ctx, -358, -278, 576, 526, 50)
        ctx.clip()
        if cort:
            for (x, y, w_, g) in azar(260, (-360, 220), (-280, 250), (10, 60), (0, 1), semilla=int(t * 30)):
                ctx.rectangle(x, y, w_, 9)
                ctx.set_source_rgb(g, g, g)
                ctx.fill()
            texto(ctx, "CONTINUARÁ", -70, 0, 92, fill=hx(MOS), sw=14)
        else:                            # una escena de suspenso: ella, él y un secreto
            degrade(ctx, -360, -280, 580, 540, "#EE6C35", "#F4B63F", "#8E1B3A")
            bola(ctx, -70, -40, 120, CRE, .01)
            persona(ctx, -210, 190, .95, look(peinado="largo", pelo="#22182B", remera="#8E1B3A", vestido=True), md=(100, -100 + 10 * sin(t * 8)), ojos="open", mira=(1, 0), cara=.6, boca="o" if sin(t * 20) > 0 else "smile", ceja="worried")
            persona(ctx, 80, 190, .95, look(remera="#22182B", pelo="#5A3825", barba="#5A3825"), mi=(-60, -190), ojos="wide", mira=(-1, 0), cara=-.6, boca="flat", ceja="up")
            texto(ctx, "EL ASESINO ES...", -70, -210, 58)
        ctx.restore()
        for dx in (-280, 280):
            linea(ctx, [(dx, 320), (dx * 1.15, 420)], "#5C3315", 34, borde=8)
    # cerebro en el sillón, de espaldas al público no: de frente, indignado
    cantante(ctx, 540, 1230, .82, t, 0, "wide" if cort else "open", "wavy" if cort else "smile", "angry" if cort else None, (0, -1), micro=False, galera=False, moño=False, baile=.2 + cort * .8,
             md=(190, -150) if cort else (150, 60), mi=(-190, -150) if cort else (-150, 60))
    kartel(ctx, "CAPÍTULO 7, OTRA VEZ", 540, 170, 66, t, tcap - .1, box=hx(CRE))


# ------------------------------------------------------------------ hasta el final
def d_completa(ctx, t):
    tc, tf = b(13, "completa"), b(13, "final")
    fijo(ctx, "esc", escenario)
    q = clamp((t - b(13)) / (tf + .1 - b(13)))
    cierra = prog(t, tf + .15, .5)
    luz(ctx, 540, 800, 620, MOS, .5)
    cantante(ctx, 540, 900, 1.4, t, 1 if t < tf else 0, None if t < tf else "happy", None if t < tf else "smile", mi=None if t < tf else (-60, 90), baile=1 if t < tf else .1)
    lluvia_notas(ctx, 540, 700, t, 9, 620, 1 - cierra, 7)
    if t > tf - .05:                     # flores
        for (x, f, v) in azar(12, (140, 940), (0, .4), (.8, 1.2), semilla=6):
            p = clamp((t - tf - f) * 2 * v)
            if p > 0:
                xx, yy = lerp(540 + (x - 540) * 1.5, x, p), lerp(1800, 1240, p) - 420 * sin(pi * p)
                for j in range(5):
                    a = j * TAU / 5 + t * 2 * (1 - p)
                    bola(ctx, xx + 20 * cos(a), yy + 20 * sin(a), 15, "#FF8FA3", 4)
                bola(ctx, xx, yy, 12, MOS, 3)
    telon(ctx, 1 - cierra)
    with en(ctx, 540, 1345, 1):          # barra que por fin llega al final
        caja(ctx, -440, -50, 880, 100, "#241A2E", 30, 10)
        caja(ctx, -400, -16, 560, 32, "#3D2F4D", 16, 4)
        caja(ctx, -400, -16, max(32, 560 * q), 32, "#7FD1C7" if q >= 1 else NAR, 16, 4)
        seg = int(192 * q)
        texto(ctx, "%d:%02d" % (seg // 60, seg % 60), 300, 2, 76, fill=hx(MOS), stroke=None)
    kartel(ctx, "COMPLETA", 540, 260, 116, t, tc - .15, t1=tf - .05, box=hx("#7FD1C7"))
    with en(ctx, 540, 640, pop(t, tf + .3)):
        if t > tf + .3:
            texto(ctx, "FIN", 0, 0, 280, fill=hx(MOS), sw=20)


# ------------------------------------------------------------------ chicle
def birrete(ctx):
    caja(ctx, -58, -112, 116, 52, "#22182B", 6, 7)
    poli(ctx, [(-120, -116), (0, -158), (120, -116), (0, -76)], "#22182B", 8)
    linea(ctx, [(0, -116), (96, -100), (100, -40)], MOS, 8)


def facultad(ctx):
    degrade(ctx, 0, 0, W, 1260, "#7FC8E8", "#FFF0D0")
    poli(ctx, [(90, 560), (540, 330), (990, 560)], CRE, 13)
    caja(ctx, 90, 556, 900, 60, CRE, 4, 11)
    texto(ctx, "UNIVERSIDAD", 540, 500, 74, fill=hx(BOR), stroke=None)
    for k in range(6):
        caja(ctx, 130 + k * 152, 616, 62, 560, "#FFFFFF", 6, 9)
    caja(ctx, 60, 1170, 960, 90, CRE, 4, 11)
    degrade(ctx, 0, 1256, W, 664, "#8DB255", "#48702C")


CHI = "#FF6FA8"


def globo_chicle(ctx, x, y, r):
    if r < 3:
        return
    bola(ctx, x, y, r, CHI, 9)
    ctx.arc(x - r * .3, y - r * .35, r * .22, 0, TAU)
    ctx.set_source_rgba(1, 1, 1, .7)
    ctx.fill()


def d_chicle(ctx, t):
    fijo(ctx, "facu", facultad)
    tm, tc = b(14, "mascar"), b(14, "chicle")
    G = (look(peinado="largo", pelo="#C0632B", remera=PET), look(peinado="rulos", pelo="#22222A", piel="#8D5A3B", remera=MOS), look(remera=BOR, pelo="#5A3825", lentes=True))
    for k, L in enumerate(G):
        x = 210 + k * 330
        e = prog(t, b(14) + .1 + k * .12, .4, "out")
        mas = t > tm - .15
        f = sin(t * 13 + k * 2)
        r = 74 * clamp((t - tc + .25 - k * .12) / .5) if mas else 0
        pum = tc + .75 + k * .14
        if t > pum:
            r = 0
        persona(ctx, x, lerp(1700, 1120, e), 1.2, {**L, "gorro": birrete}, md=(84, 0), mi=(-84, 0), ojos="wide" if r > 40 else pestanea(t, fase=k), boca=("o" if f > 0 else "flat") if mas else "smile", ceja="up" if r > 20 else None,
                cabeza=.04 * f if mas else 0)
        globo_chicle(ctx, x, 1120 - 1.2 * 196, r)
        destello(ctx, x, 1120 - 235, 150, t, pum, .4)
    kartel(ctx, "TRUCO RIDÍCULO", 540, 200, 90, t, b(14, "ridiculo") - .15, t1=tm - .15, box=hx(MOS), rot=-3)
    kartel(ctx, "CHICLE", 540, 200, 140, t, tc - .15, box=hx(CHI), fg=BLANCO, rot=3)


def d_mascar(ctx, t):
    """Arriba, el cantante con la boca pegada; abajo, los dientes que mascan."""
    tb_, tc = b(15, "boca"), b(15, "cuesta")
    fijo(ctx, "esc", escenario)
    m = abs(sin(t * 8.5))
    luz(ctx, 540, 520, 480, MOS, .4)
    peg = prog(t, b(15, "voz") - .2, .35)

    def moco(c):
        if peg > .05:
            for k in range(3):
                c.move_to(-60 + 40 * k, 34)
                c.curve_to(-40 + 40 * k, 60 + 40 * m, 30 + 16 * k, 60 + 40 * m, 60 + 8 * k, 26)
                trazo(c, hx(CHI), 17 * peg)
            elipse(c, -8, 34, 62 * peg, (26 + 10 * m) * peg)
            rellena(c, hx(CHI), 7)
    cantante(ctx, 540, 560, 1.15, t, 1 - peg, "wide" if peg > .5 else None, "flat" if peg > .5 else None, "worried" if peg > .5 else None, baile=1 - .9 * peg, extra=moco, mi=(-190, -90 * (1 - peg) + 40 * sin(t * 20) * peg))
    lluvia_notas(ctx, 540, 400, t, 6, 420, 1 - peg, 4)
    if t > tc - .1:
        for k in range(3):               # notas que se caen
            q = clamp((t - tc + .1 - k * .16) / .7)
            nota(ctx, 300 + k * 240, 330 + 560 * q * q, .8, "#8D7BA3", 1.6 * q, 1 - q * .4)
    # boca gigante
    y = 1130
    ctx.move_to(120, y)
    ctx.curve_to(300, y - 200, 780, y - 200, 960, y)
    ctx.curve_to(780, y + 210 + 70 * m, 300, y + 210 + 70 * m, 120, y)
    ctx.close_path()
    rellena(ctx, hx("#E05A6B"), 15)
    ctx.move_to(190, y)
    ctx.curve_to(340, y - 130, 740, y - 130, 890, y)
    ctx.curve_to(740, y + 130 + 80 * m, 340, y + 130 + 80 * m, 190, y)
    ctx.close_path()
    ctx.save()
    ctx.set_source_rgb(*hx("#4A0F1C"))
    ctx.fill_preserve()
    ctx.clip()
    for k in range(7):
        caja(ctx, 236 + k * 88, y - 130, 82, 100, "#FFFFFF", 16, 7)
        caja(ctx, 236 + k * 88, y + 30 + 78 * m, 82, 110, "#FFFFFF", 16, 7)
    elipse(ctx, 540 + 60 * sin(t * 4), y + 8 + 34 * m, 170, 34 + 34 * m)
    rellena(ctx, hx(CHI), 10)
    ctx.restore()
    kartel(ctx, "BOCA OCUPADA", 540, 1395, 74, t, tb_ - .1, box=hx(CHI), fg=BLANCO)


# ------------------------------------------------------------------ silencio... y
def calma(ctx):
    degrade(ctx, 0, 0, W, 1250, "#BDE6E0", "#FFF0D0")
    bola(ctx, 820, 360, 100, "#FFFFFF", .01)
    for x, r, c in ((180, 420, "#A8CFA0"), (820, 520, "#8FBF8A")):
        elipse(ctx, x, 1250, r, 170)
        rellena(ctx, hx(c), 8)
    degrade(ctx, 0, 1240, W, 680, "#7FB07A", "#4A7A4E")


def d_calma(ctx, t):
    fijo(ctx, "calma", calma)
    ts = b(17, "silencio")
    for x in (110, 970):                 # hamaca entre dos árboles
        caja(ctx, x - 34, 520, 68, 800, "#8A5A34", 12, 11)
        for (dx, dy, r) in ((-80, 480, 120), (70, 450, 130), (0, 360, 130)):
            bola(ctx, x + dx, dy, r, "#6FA86A", 10)
    s_ = 22 * sin(t * 1.5)
    ctx.move_to(130, 800)
    ctx.curve_to(300 + s_, 1230, 780 + s_, 1230, 950, 800)
    ctx.curve_to(780 + s_, 1090, 300 + s_, 1090, 130, 800)
    ctx.close_path()
    persona(ctx, 610 + s_, 985, 1.15, VOS, rot=-pi / 2 + .10, md=(70, -10), mi=(-64, -30), pd=(30, 176), pi_=(-20, 180), ojos="closed", boca="smile", rubor=True)
    ctx.move_to(130, 800)
    ctx.curve_to(300 + s_, 1250, 780 + s_, 1250, 950, 800)
    ctx.curve_to(790 + s_, 1090, 300 + s_, 1090, 130, 800)
    ctx.close_path()
    rellena(ctx, hx(MOS), 12)
    for k in range(3):                   # un pajarito, hojas que caen
        q = (t * .22 + k / 3) % 1
        with en(ctx, 200 + 330 * k + 60 * sin(t * 1.3 + k), 500 + 780 * q, 1, t + k):
            elipse(ctx, 0, 0, 24, 11)
            rellena(ctx, hx("#8FBF8A"), 5)
    kartel(ctx, "FUNCIONÓ", 540, 220, 110, t, b(16) + .05, t1=ts - .3, box=hx("#7FD1C7"))
    if t > ts - .15:                     # el pensamiento: telón cerrado
        k = pop(t, ts - .15)
        with en(ctx, 540, 400, k):
            for j, (dx, dy, r) in enumerate(((-190, 330, 22), (-150, 260, 34))):
                bola(ctx, dx, dy, r, "#FFFFFF", 8)
            caja(ctx, -300, -210, 600, 420, "#FFFFFF", 160, 12)
            ctx.save()
            rrect(ctx, -270, -180, 540, 360, 130)
            ctx.clip()
            ctx.translate(-270, -180)
            ctx.scale(.5, .29)
            ctx.set_source_rgb(*hx("#241A2E"))
            ctx.paint()
            esp = .05 * max(0, sin(t * 6)) if t > b(17, "pensar") else 0
            telon(ctx, esp + .32 * prog(t, TOTAL - 1.0, .5))
            if t > b(17, "nada"):        # dos ojos espían por el medio
                for sx in (-1, 1):
                    elipse(ctx, 540 + sx * 52, 640, 40, 76)
                    rellena(ctx, (1, 1, 1), 9)
                    bola(ctx, 540 + sx * 52 + 10 * sin(t * 6), 660, 17, INK, 1, 32)
            ctx.restore()


def d_fin(ctx, t):
    d_cabeza(ctx, t - TOTAL)


S.ESCENAS = [
    (0.0, d_cabeza, "corte", 0),
    (b(1) - .1, d_disco, "iris", .4),
    (b(3) - .1, d_feo, "abajo", .35),
    (b(4) - .1, d_callar, "entra", .35),
    (b(5) - .1, d_canta, "arriba", .35),
    (b(7) - .1, d_mensaje, "izq", .35),
    (b(8) - .1, d_volumen, "izq", .35),
    (b(9) - .1, d_mitad, "iris", .4),
    (b(11) - .1, d_juego, "arriba", .35),
    (b(12) - .1, d_serie, "sale", .4),
    (b(13) - .1, d_completa, "abajo", .35),
    (b(14) - .1, d_chicle, "izq", .35),
    (b(15) - .1, d_mascar, "entra", .4),
    (b(16) - .1, d_calma, "iris", .5),
    (TOTAL - .5, d_fin, "entra", .22),
]


def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    for e in S.ESCENAS[1:-1]:
        ev(e[0], "whoosh", .28)
    ev(b(0, "play") - .35, "pop", .4)
    ev(b(0, "play"), "clunk", .5)
    ev(b(1, "entera") - .2, "pop", .4)
    k = b(2, "15") + 1.03
    while k < b(3) - .1:
        ev(k, "chispa", .3)
        ev(k + .2, "clic", .5)
        k += 1.25
    for k in range(4):
        ev(b(3) + .47 + k * .22, "plop", .55)
    ev(b(3, "guste") - .2, "golpe", .4)
    ev(b(4, "callarla") - .3, "siseo", .4, d=.8)
    ev(b(4, "mas", n=1) - .3, "subida", .5)
    ev(b(4, "suena"), "golpe", .7)
    ev(b(5, "escuchando"), "clunk", .6)
    ev(b(6) - .1, "ding", .5)
    for x in (b(7) + .3, b(7, "lees") - .25, b(7, "mensaje") + .1):
        ev(x, "pop", .45)
    ev(b(8, "volumen") - .3, "boing", .4)
    ev(b(9, "justo") - .15, "pop", .4)
    for k in range(4):
        ev(b(10) + k * .22, "pop", .35)
    ev(b(10, "mitad") - .3, "golpe", .5)
    ev(TVU - .45, "whoosh", .5)
    ev(TVU, "subida", .4)
    ev(b(12, "corta") - .05, "siseo", .5, d=.5)
    ev(b(12, "capitulo") - .1, "siseo", .5, d=.5)
    ev(b(13, "final") + .15, "whoosh", .5)
    ev(b(13, "final") + .3, "ding", .6)
    ev(b(14, "ridiculo") - .15, "pop", .4)
    for k in range(3):
        ev(b(14, "chicle") + .75 + k * .14, "golpe", .45)
    k = b(15)
    while k < b(16) - .2:
        ev(k, "plop", .25)
        k += .37
    ev(b(16) + .05, "ding", .3)
    ev(TOTAL - .45, "golpe", .5)
    return E


S.eventos = eventos

# ------------------------------------------------------------------ la melodía (propia): sube, sube y se corta
NOTAS = [67, 71, 74, 71, 76, 74, None, 71, 69, 71, 74, 78, 79, None, None, None]
SR = 48000


def _campana(midi, d=.42):
    n = int(d * SR)
    x = np.arange(n) / SR
    f = 440 * 2 ** ((midi - 69) / 12)
    y = np.sin(TAU * f * x) + .45 * np.sin(TAU * 2 * f * x) * np.exp(-x * 9) + .22 * np.sin(TAU * 4 * f * x) * np.exp(-x * 22)
    return y * np.exp(-x * 7) * np.minimum(1, x / .004)


def melodia(t0, t1, vol, n, fase=0.0, tono=0):
    """Repite la frase entre t0 y t1; vol puede ser un par (inicio, fin)."""
    mix = np.zeros(n, np.float32)
    v0, v1 = vol if isinstance(vol, tuple) else (vol, vol)
    k = 0
    while t0 + k * BEAT < t1 - .02:
        m = NOTAS[(k + int(fase)) % len(NOTAS)]
        if m is not None:
            s = _campana(m + tono)
            i = int((t0 + k * BEAT) * SR)
            j = min(n, i + len(s))
            if i < n:
                mix[i:j] += (s[:j - i] * lerp(v0, v1, k * BEAT / max(.1, t1 - t0))).astype(np.float32)
        k += 1
    return mix


_efectos = S.pista_efectos


def pista():
    x = _efectos()
    n = len(x)
    m = melodia(0, b(1) - .1, .10, n) + melodia(b(2), b(3) - .1, .08, n) + melodia(b(3), b(4), .08, n)
    m += melodia(b(4), b(5) - .1, (.05, .17), n, tono=0) + melodia(b(6) - .1, b(7) - .1, .13, n)
    m += melodia(b(8), b(9) - .15, .07, n)
    paso = (TNO - .1 - b(11)) / 6        # en el juego, una nota por bloque
    for k, q in enumerate((67, 71, 74, 71, 74, 76, 79)):
        for t0 in (b(11) + k * paso, TVU + .45 + k * max(.3, TSA + .1 - TVU - .45) / 6):
            s = _campana(q)
            i = int(t0 * SR)
            j = min(n, i + len(s))
            if i < n:
                m[i:j] += (s[:j - i] * .13).astype(np.float32)
    m += melodia(b(13), b(13, "final"), .08, n) + melodia(b(15), b(15, "voz") - .1, .08, n)
    for k, q in enumerate((79, 83, 86)):  # el acorde que por fin la termina
        s = _campana(q, 1.2)
        i = int((b(13, "final") + .05 + k * .09) * SR)
        j = min(n, i + len(s))
        m[i:j] += (s[:j - i] * .13).astype(np.float32)
    f = int(.03 * SR)
    m[-f:] *= np.linspace(1, 0, f)
    return x + m


S.pista_efectos = pista

if __name__ == "__main__":
    S.main()
