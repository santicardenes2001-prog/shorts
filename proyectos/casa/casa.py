"""Short "¿A qué huele tu casa?" (26/12/2026).

Mundo: casa de muñecas en colores cálidos. El olor es un personaje: hilos de color que flotan y que el dueño no ve.
La cámara va de sala en sala y se mete en la cabina de control de la nariz.
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "comun"))
from escena import *  # noqa: E402,F401,F403

NARRACION = [
    "Tu casa tiene un olor.",                                                             # 0
    "Todos los que entran lo notan, menos tú.",                                           # 1
    "Piensa en la casa de tu mejor amigo cuando eras chico.",                             # 2
    "Olía a algo, ¿verdad? A comida, a madera, a perro.",                                 # 3
    "Él jamás lo sintió.",                                                                # 4
    "Y cuando iba a la tuya, le pasaba lo mismo.",                                        # 5
    "Pero nadie te lo dijo.",                                                             # 6
    "Tu nariz funciona perfecto.",                                                        # 7
    "Lo que pasa es que tu cerebro la usa como una alarma, y a una alarma solo le importa lo que cambia.",  # 8
    "Cuando aparece un olor nuevo, le presta atención, revisa si es peligroso y, si no pasa nada, le baja el volumen.",
    "En apenas un minuto ya lo sientes la mitad.",                                        # 10
    "Por eso te pones más perfume del que hace falta:",                                   # 11
    "tú dejaste de olerlo, pero el resto del ascensor no.",                               # 12
    "Hay una sola forma de descubrir a qué huele tu casa: irte.",                         # 13
    "Después de una o dos semanas de viaje, abres la puerta y ahí está,",                 # 14
    "como si entraras a la casa de otro.",                                                # 15
    "Dura muy poco.",                                                                     # 16
    "Dejas la valija, te sientas en el sillón y desaparece.",                             # 17
    "Pero sigue ahí.",                                                                    # 18
]
S = Corto(AQUI, NARRACION, cola=0.3, salida="a_que_huele_tu_casa.mp4", sub={"color_activa": "#C6F68D"})
b, TOTAL = S.b, S.TOTAL

OLOR = "#8BC34A"
OLOR2 = "#B388EB"
DUENO = look(remera="#2A9D8F", pelo="#4A2C1D", pantalon="#5C677D")
AMIGA = look(peinado="largo", pelo="#B5542A", remera="#F4A261", pantalon="#264653")
ABUELA = look(peinado="rodete", pelo="#D9D9E3", remera="#9D4EDD", vestido=True, lentes=True)
TIO = look(peinado="rulos", pelo="#1D1D1D", piel="#A9714B", remera="#E76F51", panza=12)


def hilos(ctx, t, fuentes, a=1.0, largo=420):
    for k, (x, y, c) in enumerate(fuentes):
        for j in range(3):
            q = (t * .32 + k * .37 + j / 3) % 1
            voluta(ctx, x + 34 * (j - 1) + 30 * sin(t * .8 + k), y - 150 * q, largo * (.55 + .5 * q), t + k, c, 40, a * min(1, 1.6 * sin(pi * q)),
                   amp=34, rot=.12 * sin(t * .5 + k), fase=j * 2 + k)


def nube(ctx, x, y, s, t, col, a=.5):
    for k, (dx, dy, r) in enumerate(((-70, 10, 56), (0, -24, 74), (72, 6, 60), (10, 34, 62))):
        ctx.arc(x + (dx + 8 * sin(t * 2 + k)) * s, y + (dy + 6 * cos(t * 1.7 + k)) * s, r * s, 0, TAU)
        ctx.set_source_rgba(*hx(col), a)
        ctx.fill()


# ------------------------------------------------------------------ la sala
def sala(ctx):
    degrade(ctx, 0, 0, W, 1230, "#F6E7CB", "#F2D3A7")
    for x in range(0, W, 72):
        for y in range(40, 1200, 96):
            elipse(ctx, x + (36 if (y // 96) % 2 else 0), y, 9, 15)
            ctx.set_source_rgba(*hx("#E9BE86"), .55)
            ctx.fill()
    caja(ctx, -20, 1180, W + 40, 50, "#FFFFFF", 4, 7)
    degrade(ctx, 0, 1230, W, 690, "#B5763F", "#7A4A25")
    for x in range(-200, W + 400, 150):
        linea(ctx, [(x, 1230), (x - 160, 1920)], "#8F5A2E", 5, .7)
    # cuadros, estante y lámpara
    caja(ctx, 80, 420, 210, 260, "#8D5B3B", 8, 9)
    degrade(ctx, 100, 440, 170, 220, "#90E0EF", "#CAF0F8")
    poli(ctx, [(100, 660), (170, 540), (220, 600), (270, 520), (270, 660)], "#52B788", 5)
    caja(ctx, 330, 470, 150, 150, "#E9C46A", 8, 8)
    with en(ctx, 405, 548, .5):
        carita(ctx, 0, -14, 60, 1.3, boca="grin")
    elipse(ctx, 470, 1330, 420, 70)
    rellena(ctx, hx("#E76F51"), 8)
    elipse(ctx, 470, 1330, 340, 50)
    trazo(ctx, hx("#FFD6A5"), 8)
    caja(ctx, 585, 830, 18, 420, "#3A3A3A", 6, 6)
    poli(ctx, [(530, 840), (658, 840), (630, 700), (558, 700)], "#FFE08A", 8)
    luz(ctx, 594, 800, 300, "#FFF1B8", .55)


def sillon(ctx, x=330, y=1090):
    caja(ctx, x - 270, y - 190, 540, 260, "#3D8B99", 70, 10)
    caja(ctx, x - 300, y - 60, 100, 220, "#4FA3B1", 44, 10)
    caja(ctx, x + 200, y - 60, 100, 220, "#4FA3B1", 44, 10)
    caja(ctx, x - 205, y - 6, 410, 130, "#4FA3B1", 26, 9)
    for dx in (-230, 230):
        caja(ctx, x + dx - 14, y + 150, 28, 40, "#5E3C22", 6, 6)


def puerta(ctx, x, y, ab, afuera="#BDE0FE"):
    """Marco en (x, y) = base al centro; ab 0..1."""
    caja(ctx, x - 150, y - 660, 300, 670, "#FFFFFF", 10, 10)
    degrade(ctx, x - 126, y - 636, 252, 640, afuera, "#E8F7FF")
    rrect(ctx, x - 126, y - 636, 252, 640, 4)
    trazo(ctx, INK, 7)
    ctx.save()
    ctx.translate(x + 126, y)
    ctx.transform(cairo.Matrix(lerp(1, .16, ab), .10 * ab, 0, 1, 0, 0))
    caja(ctx, -252, -636, 252, 640, "#C8553D", 6, 9)
    for yy in (-580, -290):
        caja(ctx, -212, yy, 172, 230, "#AF4430", 8, 6)
    bola(ctx, -222, -310, 15, "#FFD23F", 6)
    ctx.restore()


F_SALA = [(140, 1270, OLOR), (560, 1290, OLOR2), (790, 1250, OLOR), (330, 900, OLOR)]
VISITAS = [(AMIGA, -.55, 1), (ABUELA, b(1) - .15, 0), (TIO, b(1, "entran"), 2)]


def d_sala(ctx, u):
    tm = b(1, "menos")
    z = prog(u, tm - .1, .5)
    ctx.save()
    zoom(ctx, 1 + .75 * z, 330 - 130 * z, 900)
    fijo(ctx, "sala", sala)
    ab = prog(u, -.6, .35, "out")
    puerta(ctx, 880, 1240, ab)
    sillon(ctx)
    hilos(ctx, u, F_SALA, .95)
    # dueño, en paz con su mate
    persona(ctx, 330, 1080, 1.35, DUENO, md=(60, -70 - 10 * sin(u * 2)), mi=(-96, -20), pd=(66, 116), pi_=(-66, 116), rd=-1, ri=1,
            ojos="happy", boca="smile", rubor=True, cabeza=.05 * sin(u * 1.6),
            en_mano=lambda c, k: (caja(c, -22, -40, 44, 46, "#FFD166", 8, 6), voluta(c, 0, -44, 70, u, "#FFFFFF", 9, .7, amp=8)) if k == "d" else None)
    for k, (L, t0, orden) in enumerate(VISITAS):
        e = prog(u, t0, .55, "out")
        if u < t0:
            continue
        ol = prog(u, t0 + .45, .2)
        x = lerp(900, (800, 960, 640)[k], e)
        f = (u - t0) * 13
        P_ = anda(f, 26 * (1 - e), 16) if e < .97 else dict(md=(40, -196 + 5 * sin(u * 9)), mi=(-86, 0))
        persona(ctx, x, 1170 + (20, 70, 100)[k], (1.2, 1.15, 1.25)[k], L, **P_, gira=-1, ojos="wide" if ol > .5 else "open",
                boca="wavy" if ol > .5 else "smile", ceja="up" if ol > .5 else None, cabeza=-.1 * ol, mira=(-.3, -.6 * ol))
        if ol > .1:
            signo(ctx, "!", x, 1170 - 440, 130, u, t0 + .45, col=hx("#C6F68D"))
    if z > .02:                          # le pasa el olor por la nariz y nada
        q = clamp((u - tm + .1) / 1.2)
        nube(ctx, lerp(640, 60, q), 760 + 20 * sin(u * 5), .9, u, OLOR, .75 * sin(pi * min(1, q + .15)))
    ctx.restore()
    if u > b(0, "olor") - .1:
        kartel(ctx, "OLOR", 420, 250, 120, u, b(0, "olor") - .1, t1=tm - .1, box=hx(OLOR), rot=-4)
    kartel(ctx, "¿QUÉ OLOR?", 560, 280, 90, u, b(1, "tu") - .1, box=hx("#FFF7E0"), rot=3)


# ------------------------------------------------------------------ dos casas de chicos, una al lado de la otra
def casitas(ctx):
    for k, (c1, c2, piso) in enumerate((("#A8DADC", "#DFF3F0", "#6D8B74"), ("#F6E7CB", "#F2D3A7", "#B5763F"))):
        x = k * 1080
        degrade(ctx, x, 0, W, 1240, c1, c2)
        degrade(ctx, x, 1240, W, 680, piso, "#3E3A2F")
        caja(ctx, x - 20, 1200, W + 40, 44, "#FFF", 2, 6)
    for (x, y, w_, h_, c) in ((70, 330, 300, 360, "#FFF"), (1700, 360, 260, 300, "#FFF")):
        caja(ctx, x, y, w_, h_, c, 12, 10)
        degrade(ctx, x + 20, y + 20, w_ - 40, h_ - 40, "#8ECAE6", "#CFF0FF")
        linea(ctx, [(x + w_ / 2, y), (x + w_ / 2, y + h_)], "#FFF", 14, borde=4)
    caja(ctx, 620, 560, 380, 26, "#8D5B3B", 6, 7)
    for k in range(7):
        caja(ctx, 640 + k * 48, 560 - 110 - 12 * (k % 3), 38, 110 + 12 * (k % 3), ("#E63946", "#F4A261", "#457B9D", "#2A9D8F")[k % 4], 4, 5)
    caja(ctx, 1056, -20, 48, 1270, "#8D5B3B", 4, 9)


def perro(ctx, x, y, s, t):
    with en(ctx, x, y, s):
        linea(ctx, [(-90, 0), (-140, -50 + 24 * sin(t * 16))], "#C68642", 22, borde=6)
        for dx in (-66, -36, 40, 70):
            linea(ctx, [(dx, 30), (dx, 92)], "#C68642", 24, borde=6)
        elipse(ctx, 0, 8, 100, 54)
        rellena(ctx, hx("#C68642"), 8)
        with en(ctx, 96, -52 + 5 * sin(t * 8), 1, .08 * sin(t * 5)):
            bola(ctx, 0, 0, 58, "#D79A5B", 8)
            for sx in (-1, 1):
                elipse(ctx, sx * 54, 8, 20, 42)
                rellena(ctx, hx("#8A5A2B"), 7)
            carita(ctx, 6, -10, 42, .62, boca="grin", dy_boca=32)
            elipse(ctx, 6, 10, 13, 9)
            ctx.set_source_rgb(*INK)
            ctx.fill()


NENE = look(remera="#2A9D8F", pelo="#4A2C1D", pantalon="#5C677D")
AMIGO = look(remera="#E63946", pelo="#E9A23B", pantalon="#1D3557", peinado="rulos")


def d_amigo(ctx, t):
    t5 = b(5) - .1
    x0 = 1080 * prog(t, t5, .55)
    ctx.translate(-x0, 0)
    fijo(ctx, "casitas", casitas, w=2160)
    tc, tma, tp = b(3, "comida"), b(3, "madera"), b(3, "perro")
    # casa del amigo
    if x0 < 1079:
        ent = prog(t, b(2) - .1, .7, "out")
        with en(ctx, 530, 1080, .9 * pop(t, tc - .1)):
            for dx in (-90, 90):
                caja(ctx, dx - 12, 110, 24, 140, "#8D5B3B", 4, 6)
            caja(ctx, -150, 78, 300, 36, "#B07D4F", 8, 7)
            for dx in (-60, 0, 60):
                voluta(ctx, dx, -80, 210, t + dx, "#FF9F1C", 20, .9)
            caja(ctx, -120, -70, 240, 150, "#ADB5BD", 26, 9)
            caja(ctx, -136, -92, 272, 34, "#CED4DA", 14, 8)
        with en(ctx, 540, 790, .9 * pop(t, tma - .1), -.12):
            voluta(ctx, 0, -30, 220, t, "#A0522D", 22, .9)
            caja(ctx, -130, -34, 260, 68, "#B07D4F", 14, 9)
            elipse(ctx, 120, 0, 20, 32)
            rellena(ctx, hx("#E0B07C"), 6)
        if t > tp - .1:
            px = lerp(-200, 520, prog(t, tp - .1, .5, "out"))
            voluta(ctx, px, 1260, 330, t, "#8D6E63", 26, .9, amp=50)
            perro(ctx, px, 1330, 1.15, t)
        hu = prog(t, b(3) - .1, .3)
        persona(ctx, lerp(-150, 260, ent), 1140, 1.05, NENE, **(anda(t * 12, 30) if ent < .95 else dict(md=(36, -188), mi=(-84, 0)) if hu > .5 else {}),
                ojos="closed" if .5 < hu and t < tc else pestanea(t), boca="o" if hu > .5 else "smile", ceja="up" if hu > .5 else None, cara=.4, mira=(.7, 0))
        jam = prog(t, b(4, "jamas") - .1, .25)
        persona(ctx, 800, 1200, 1.1, AMIGO, md=(lerp(80, 126, jam), lerp(14, -94, jam)), mi=(lerp(-80, -126, jam), lerp(14, -94, jam)), ojos=pestanea(t, fase=2),
                boca="flat" if jam > .4 else "smile", ceja="up" if jam > .4 else None, cabeza=.14 * jam, cara=-.4, mira=(-.7, 0))
        kartel(ctx, "LA CASA DE TU AMIGO", 540, 230, 74, t, b(2, "casa") - .1, t1=b(3) - .1, box=hx("#A8DADC"))
        kartel(ctx, "¿OLOR? NO", 780, 500, 66, t, b(4, "jamas") - .05, box=hx("#FFF7E0"), rot=4)
    # tu casa
    if x0 > 1:
        hilos(ctx, t, [(1250, 1300, OLOR), (1620, 1320, OLOR2), (1980, 1300, OLOR)], .9)
        n = prog(t, b(6, "nadie") - .1, .25)
        persona(ctx, 1450, 1180, 1.12, AMIGO, md=(lerp(36, 14, n), lerp(-188, -186, n)), mi=(-84, 0), ojos="wide", boca="flat" if n > .5 else "o",
                ceja="up", cara=.4, mira=(.8 - 1.4 * n, -.3), cabeza=.08 * sin(t * 6) * n)
        persona(ctx, 1840, 1180, 1.12, NENE, ojos="happy", boca="grin", md=(110, -100 + 12 * sin(t * 7)), rubor=True, cabeza=.06 * sin(t * 4))
        kartel(ctx, "LA TUYA", 1620, 230, 90, t, b(5, "tuya") - .1, t1=b(6) - .1, box=hx("#F2D3A7"))
        kartel(ctx, "...", 1450, 700, 100, t, b(6, "nadie") - .1, box=BLANCO)


# ------------------------------------------------------------------ cabina de control: el cerebro escucha la alarma
def cabina(ctx):
    degrade(ctx, 0, 0, W, H, "#2B2D55", "#3F3D7A", "#1B1B38")
    for x in range(40, W, 200):
        for y in (60, 1180):
            caja(ctx, x, y, 170, 60, "#34366B", 10, 5)
            for k in range(4):
                bola(ctx, x + 30 + k * 36, y + 30, 8, ("#FF6B6B", "#FFD23F", "#6BCB77", "#4D96FF")[(k + x // 200) % 4], 3)
    caja(ctx, 90, 330, 900, 430, "#11132B", 30, 14)
    caja(ctx, -20, 1000, W + 40, 200, "#5B5F97", 20, 12)
    degrade(ctx, 0, 1210, W, 710, "#24264D", "#0F1024")


T8, T9 = b(8), b(9)
TCAM, TNUEVO, TREV, TBAJA = b(8, "cambia"), b(9, "nuevo"), b(9, "revisa"), b(9, "baja")


def senal(t):
    """Intensidad del olor en la pantalla."""
    if t < TNUEVO:
        return .12
    s = prog(t, TNUEVO - .1, .25, "out")
    s = lerp(s, .5, prog(t, TBAJA, b(10, "mitad") - TBAJA, "inout"))
    return s


def d_cabina(ctx, t):
    fijo(ctx, "cabina", cabina)
    v = senal(t)
    alerta = prog(t, TNUEVO - .1, .15) * (1 - prog(t, TBAJA - .3, .3)) + salto_(t, TCAM)
    # pantalla: la señal corre
    ctx.save()
    rrect(ctx, 104, 344, 872, 402, 22)
    ctx.clip()
    for k in range(9):
        linea(ctx, [(104 + k * 109, 344), (104 + k * 109, 746)], "#2A2F63", 3)
    pts = []
    for k in range(110):
        x = 104 + k * 8
        tt = t - (976 - x) / 420
        am = senal(tt) + .8 * salto_(tt, TCAM)
        pts.append((x, 560 - am * 150 * sin(x * .06 + t * 9) * (1 if am > .13 else .35)))
    linea(ctx, pts, "#C6F68D" if alerta < .3 else "#FF6B6B", 11)
    ctx.restore()
    # sirena
    with en(ctx, 540, 250, 1 + .1 * alerta):
        if alerta > .05:
            for sx in (0, pi):
                a = t * 9 + sx
                ctx.move_to(0, 0)
                ctx.arc(0, 0, 900, a - .28, a + .28)
                ctx.close_path()
                ctx.set_source_rgba(1, .25, .25, .3 * min(1, alerta))
                ctx.fill()
        ctx.arc(0, 0, 66, pi, 0)
        ctx.close_path()
        rellena(ctx, hx("#FF3B3B" if alerta > .1 else "#8E3B46"), 10)
        caja(ctx, -84, 0, 168, 36, "#CED4DA", 8, 8)
    # operador: un cerebro con auriculares
    import pantalla as P
    asusta = alerta > .4
    by = 960 + (6 * sin(t * 3) if not asusta else -14 * abs(sin(t * 14)))
    P.cerebro(ctx, 480, by, .98)
    carita(ctx, 470, by + 6, 90, 1.15, ojos="wide" if asusta else pestanea(t) if t > T8 else "happy", boca="o" if asusta else "smile",
           ceja="up" if asusta else None, look=(0, -.8), dy_boca=48)
    # nariz que manda el olor por un tubo
    q = prog(t, TNUEVO - .5, .6)
    if t > TNUEVO - .5:
        nube(ctx, lerp(1150, 850, q), lerp(700, 870, q), .8 * (1 - .5 * prog(t, TBAJA, 2.5)), t, OLOR, .85)
    if TREV - .1 < t < TBAJA + .2:
        with en(ctx, 850 + 30 * sin(t * 7), 860 + 16 * cos(t * 7), pop(t, TREV - .1) * sale(t, TBAJA)):
            linea(ctx, [(60, 60), (130, 140)], "#8D5B3B", 28, borde=6)
            ctx.arc(0, 0, 84, 0, TAU)
            ctx.set_source_rgba(.8, .95, 1, .35)
            ctx.fill_preserve()
            trazo(ctx, INK, 16)
    caja(ctx, 60, 1040, 960, 190, "#7A7FC0", 26, 12)
    # perilla de volumen
    vol = 1 - .5 * prog(t, TBAJA, max(.5, b(10, "mitad") - TBAJA)) if t > TNUEVO else 1
    with en(ctx, 850, 1130, 1):
        for k in range(11):
            a = -2.3 + k * .46
            bola(ctx, 92 * sin(a), -92 * cos(a) + 6, 9, "#C6F68D" if k <= vol * 10 else "#3B3E73", 3)
        with en(ctx, 0, 6, 1, -2.3 + vol * 4.6):
            bola(ctx, 0, 0, 62, "#F1F3F8", 9)
            linea(ctx, [(0, -16), (0, -50)], "#FF6B6B", 13)
    for k in range(4):
        bola(ctx, 150 + k * 100, 1130, 30, ("#FF6B6B", "#FFD23F", "#6BCB77", "#4D96FF")[k] if (int(t * 5) + k) % 4 else "#FFFFFF", 8)
    kartel(ctx, "NARIZ: PERFECTA", 540, 545, 78, t, b(7) + .1, t1=T8 - .1, box=hx("#C6F68D"))
    kartel(ctx, "NADA NUEVO", 540, 660, 60, t, b(8, "alarma") - .1, t1=TCAM - .1, box=hx("#5B5F97"), fg=BLANCO)
    kartel(ctx, "¡CAMBIO!", 540, 420, 90, t, TCAM - .05, t1=T9 - .1, box=hx("#FF6B6B"), fg=BLANCO)
    kartel(ctx, "¡OLOR NUEVO!", 540, 420, 84, t, TNUEVO - .05, t1=TREV - .1, box=hx("#FF6B6B"), fg=BLANCO)
    kartel(ctx, "¿PELIGRO?", 540, 420, 84, t, TREV - .05, t1=b(9, "pasa") - .1, box=hx("#FFD23F"))
    sello(ctx, "NO PASA NADA", 540, 420, 76, t, b(9, "pasa"), t1=b(10) - .1, col=hx("#2A9D8F"))
    if t > b(10) - .05:
        kartel(ctx, "%d%%" % round(lerp(100, 50, prog(t, b(10), b(10, "mitad") + .2 - b(10)))), 540, 440, 150, t, b(10) - .05, box=hx("#C6F68D"))
        kartel(ctx, "1 MINUTO", 540, 660, 60, t, b(10, "minuto") - .1, box=BLANCO)


def salto_(t, t0, d=.7):
    q = (t - t0) / d
    return sin(pi * q) if 0 < q < 1 else 0.0


# ------------------------------------------------------------------ ascensor
def d_ascensor(ctx, t):
    degrade(ctx, 0, 0, W, H, "#6D597A", "#355070")
    ti = b(12, "tu")
    cierra = 1 - prog(t, b(12, "resto") - .5, .4)
    # caja del ascensor
    caja(ctx, 90, 330, 900, 1080, "#B8C0CC", 18, 14)
    degrade(ctx, 116, 356, 848, 1030, "#E2E8F0", "#94A3B8")
    linea(ctx, [(116, 980), (964, 980)], "#64748B", 16, borde=5)
    piso = 1 + int(max(0, t - b(11)) * 1.6) % 9
    caja(ctx, 430, 196, 220, 116, "#1E1E2A", 16, 9)
    texto(ctx, "%d" % piso, 540 + 34, 256, 84, fill=hx("#FF8C42"), stroke=None)
    poli(ctx, [(462, 280), (510, 280), (486, 236)], "#FF8C42", 1)
    dens = prog(t, b(11), 2.2)
    gente = [(AMIGA, 235, -1), (TIO, 860, 1), (ABUELA, 730, 1)]
    mal = prog(t, b(12, "resto") - .15, .25)
    for k, (L, x, g) in enumerate(gente):
        L2 = {**L, "piel": "#B9D08B"} if mal > .5 else L
        persona(ctx, x, 1170 + 14 * (k == 2), 1.22, L2, md=(30, -184) if mal > .3 else None, ojos=("closed", "wide", "wide")[k] if mal > .3 else pestanea(t, fase=k),
                boca="wavy" if mal > .3 else "flat", ceja="worried" if mal > .3 else None, mira=(.6 * -g, 0), cabeza=.1 * mal * g + .03 * sin(t * 9 + k) * mal)
    # vos rociándote
    rocia = 1 if t < b(12) - .05 else 0
    p = abs(sin(t * 8)) * rocia

    def frasco(c, k):
        if k == "d":
            caja(c, -30, -60, 60, 72, "#FF9EC7", 12, 6)
            caja(c, -13, -86 + 8 * p, 26, 26, "#FFD23F", 4, 5)
    persona(ctx, 480, 1250, 1.4, DUENO, md=(100, -150), mi=(-88, 0), ojos="happy" if t > ti else "closed", boca="smile", rubor=True, en_mano=frasco,
            cabeza=-.12 + .08 * sin(t * 3))
    if rocia:
        for (a, v, f) in azar(26, (-.5, .5), (60, 240), (0, 1), semilla=5):
            q = (t * 2.2 + f) % 1
            ctx.arc(590 - cos(a) * v * q, 930 + sin(a) * v * q - 40 * q, 9 * (1 - q) + 3, 0, TAU)
            ctx.set_source_rgba(*hx("#FFC8DD"), .95 * (1 - q))
            ctx.fill()
    for k, (x, y, s_) in enumerate(azar(9, (180, 900), (460, 1250), (.8, 1.6), semilla=11)):
        nube(ctx, x + 40 * sin(t * .8 + k), y + 24 * cos(t + k), s_ * dens, t + k, "#FF9EC7", .2 * dens)
    # puertas que se abren para mostrar al resto
    if t < b(11) + .5:
        o = prog(t, b(11) - .05, .45)
        for sx in (-1, 1):
            caja(ctx, 540 - (424 if sx < 0 else 0) + sx * 424 * o, 356, 424, 1030, "#CBD5E1", 4, 9)
    n = 1 + int(clamp((t - b(11, "mas")) / .28, 0, 3)) if t > b(11, "mas") else 0
    if n:
        kartel(ctx, "MÁS" + " Y MÁS" * (n - 1), 540, 440, 62, t, b(11, "mas") - .05, t1=b(12) - .1, box=hx("#FF9EC7"))
    kartel(ctx, "TÚ: NADA", 480, 720, 66, t, b(12, "dejaste") - .05, t1=b(12, "resto") - .2, box=BLANCO)
    kartel(ctx, "¡AYUDA!", 540, 450, 96, t, b(12, "ascensor") - .1, box=hx("#B9D08B"), rot=-4)


# ------------------------------------------------------------------ irse
def calle(ctx):
    degrade(ctx, 0, 0, 2160, 1300, "#7BDFF2", "#EFF7F6")
    bola(ctx, 1650, 320, 90, "#FFE066", 8)
    for k in range(12):
        h_ = 300 + 90 * ((k * 7) % 4)
        caja(ctx, 900 + k * 130, 1240 - h_, 120, h_, ("#B8C0FF", "#A9DEF9", "#C8E7D5", "#FFC8DD")[k % 4], 4, 6)
        for y in range(int(1270 - h_), 1200, 70):
            for x in (22, 66):
                caja(ctx, 900 + k * 130 + x, y, 28, 38, "#FFF7C2", 3, 3)
    # la casa
    caja(ctx, 90, 760, 700, 500, "#F6E7CB", 6, 12)
    poli(ctx, [(30, 780), (440, 420), (850, 780)], "#C8553D", 12)
    caja(ctx, 610, 440, 80, 170, "#A44A3F", 4, 9)
    caja(ctx, 170, 880, 170, 170, "#BDE0FE", 8, 10)
    linea(ctx, [(255, 880), (255, 1050)], "#FFF", 10, borde=3)
    degrade(ctx, 0, 1256, 2160, 664, "#8AC926", "#4E8018")
    caja(ctx, -20, 1330, 2200, 120, "#C9CBA3", 2, 6)


def d_irte(ctx, t):
    ti = b(13, "irte")
    x0 = clamp(330 + (t - ti) * 330 - 480, 0, 1080) if t > ti else 0
    ctx.translate(-x0, 0)
    fijo(ctx, "calle", calle, w=2160)
    caja(ctx, 500, 930, 190, 326, "#C8553D", 6, 10)
    bola(ctx, 526, 1100, 11, "#FFD23F", 5)
    nota = 1 - prog(t, ti - .1, .3)
    if nota > .01:                       # olfatea pegado a la pared: así no
        s_ = 26 * sin(t * 8)
        persona(ctx, 330 + s_, 1190, 1.25, DUENO, md=(100, -120), mi=(-90, -120), ojos="closed", boca="flat", ceja="worried", cabeza=.12 * sin(t * 8))
        signo(ctx, "?", 330, 700, 170, t, b(13, "huele") - .1, t1=ti - .1)
    else:
        xx = 330 + (t - ti) * 330
        persona(ctx, xx, 1190, 1.25, look(**{**DUENO, "lentes": True}), **{**anda(t * 11, 46), "md": (-80 + 20, 20)}, atras=("d",), ojos="happy", boca="grin", cara=.7)
        with en(ctx, xx - 150, 1310, 1, .1 * sin(t * 22)):
            caja(ctx, -70, -110, 140, 150, "#F4A261", 16, 9)
            linea(ctx, [(-24, -110), (-24, 40)], "#E76F51", 12)
            linea(ctx, [(24, -110), (24, 40)], "#E76F51", 12)
            linea(ctx, [(20, -110), (70, -170)], "#444", 10)
            for dx in (-46, 46):
                bola(ctx, dx, 48, 14, "#222", 4)
    ctx.translate(x0, 0)
    kartel(ctx, "IRTE", 540, 260, 150, t, ti - .05, t1=b(14) - .1, box=hx("#FFD23F"), rot=-3)
    if t > b(14) - .05:                  # almanaque
        d = 1 + int(13 * prog(t, b(14), b(14, "viaje") + .3 - b(14)))
        with en(ctx, 540, 330, pop(t, b(14) - .05)):
            caja(ctx, -150, -140, 300, 300, "#FFFFFF", 20, 10)
            caja(ctx, -150, -140, 300, 80, "#E63946", 20, 10)
            texto(ctx, "DÍA", 0, -98, 54, stroke=None)
            texto(ctx, "%d" % d, 0, 56, 160, fill=INK, stroke=None)


TAB = b(14, "abres")


def d_vuelta(ctx, t):
    """Desde adentro: se abre la puerta y el olor te pega en la cara."""
    degrade(ctx, 0, 0, W, H, "#F2D3A7", "#D9A066")
    ab = prog(t, TAB, .4, "out")
    caja(ctx, 170, 180, 740, 1250, "#FFFFFF", 14, 14)
    degrade(ctx, 210, 220, 660, 1200, "#BDE0FE", "#E8F7FF")
    pega = prog(t, b(14, "ahi") - .15, .2, "out")
    persona(ctx, 540, 1125 + 10 * sin(t * 3), 1.6, DUENO, md=(lerp(84, 118, pega), lerp(0, -110, pega)), mi=(lerp(-84, -118, pega), lerp(0, -110, pega)),
            ojos="wide" if pega > .3 else "open", boca="o" if pega > .3 else "smile", ceja="up" if pega > .3 else None, cabeza=-.12 * pega + .02 * sin(t * 20) * pega)
    ctx.save()
    ctx.translate(870, 1430)
    ctx.transform(cairo.Matrix(lerp(1, .12, ab), .06 * ab, 0, 1, 0, 0))
    caja(ctx, -660, -1210, 660, 1210, "#C8553D", 6, 12)
    for yy in (-1110, -560):
        caja(ctx, -560, yy, 460, 460, "#AF4430", 12, 8)
    bola(ctx, -600, -600, 30, "#FFD23F", 9)
    ctx.restore()
    fz = pega * (1 - .25 * prog(t, b(16), .6))
    for k, (x, f) in enumerate(azar(12, (60, 1020), (0, 1), semilla=3)):
        q = (t * .7 + f) % 1
        voluta(ctx, x + 60 * sin(t + k), 1500 - 200 * q, 620, t + k, (OLOR, OLOR2)[k % 2], 34, fz * sin(pi * q), amp=60, fase=k)
    if pega > .05:
        nube(ctx, 540, 720, 2.2 * pega, t, OLOR, .35 * fz)
    kartel(ctx, "¡AH, ERA ESTO!", 540, 300, 88, t, b(14, "esta") - .05, t1=b(15) - .05, box=hx(OLOR), rot=-3)
    kartel(ctx, "¿CASA DE QUIÉN?", 540, 300, 80, t, b(15, "casa") - .1, t1=b(16) - .1, box=hx("#FFF7E0"), rot=3)
    kartel(ctx, "DURA MUY POCO", 540, 300, 84, t, b(16) - .05, box=hx("#FFD23F"))


def d_sienta(ctx, t):
    tv, ts, td, tc = b(17, "valija"), b(17, "sientas"), b(17, "desaparece"), b(18)
    fijo(ctx, "sala", sala)
    puerta(ctx, 880, 1240, 0)
    sillon(ctx)
    a = 1 - prog(t, td - .15, .6)
    a = max(a, .95 * prog(t, tc - .05, .4))
    hilos(ctx, t - TOTAL, F_SALA, .95 * a)
    e = prog(t, ts - .35, .55)
    cam = clamp((t - b(17) + .1) / max(.1, ts - .35 - b(17) + .1))
    x = lerp(lerp(860, 560, cam), 330, e)
    y = lerp(1160, 1080, e) - 90 * sin(pi * e)
    deja = t > tv
    with en(ctx, 720 if deja else x + 120, 1290, 1):
        caja(ctx, -70, -110, 140, 150, "#F4A261", 16, 9)
        for dx in (-24, 24):
            linea(ctx, [(dx, -110), (dx, 40)], "#E76F51", 12)
    u = t - TOTAL
    if e < .02:
        persona(ctx, x, y, 1.3, DUENO, **anda(t * 11, 34), cara=-.6, ojos="open", boca="smile")
    else:
        persona(ctx, x, y, lerp(1.3, 1.35, e), DUENO, md=(60, -70 - 10 * sin(u * 2)), mi=(-96, -20), pd=(lerp(30, 66, e), lerp(184, 116, e)),
                pi_=(lerp(-30, -66, e), lerp(184, 116, e)), rd=-1, ri=1, ojos="happy", boca="smile", rubor=True, cabeza=.05 * sin(u * 1.6),
                en_mano=lambda c, k: (caja(c, -22, -40, 44, 46, "#FFD166", 8, 6), voluta(c, 0, -44, 70, u, "#FFFFFF", 9, .7, amp=8)) if k == "d" and e > .9 else None)
    kartel(ctx, "YA NO LO HUELES", 540, 260, 80, t, td - .05, t1=tc - .1, box=hx("#FFF7E0"))


def d_fin(ctx, t):
    d_sala(ctx, t - TOTAL)


S.ESCENAS = [
    (0.0, d_sala, "corte", 0),
    (b(2) - .12, d_amigo, "sale", .5),
    (b(7) - .1, d_cabina, "entra", .5),
    (b(11) - .1, d_ascensor, "abajo", .35),
    (b(13) - .1, d_irte, "der", .35),
    (TAB - .45, d_vuelta, "iris", .4),
    (b(17) - .1, d_sienta, "sale", .4),
    (TOTAL - .85, d_fin, "fundido", .25),
]


def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    ev(.02, "whoosh", .3)
    for (_, t0, _o) in VISITAS:
        ev(max(0, t0), "whoosh_suave", .25)
        ev(t0 + .45, "boing", .28)
    ev(b(0, "olor") - .1, "pop", .4)
    ev(b(1, "tu") - .1, "pop", .4)
    for e in S.ESCENAS[1:-1]:
        ev(e[0], "whoosh", .3)
    for w_ in ("comida", "madera", "perro"):
        ev(b(3, w_) - .1, "pop", .45)
    ev(b(4, "jamas") - .05, "boing", .25)
    ev(b(5) - .1, "whoosh", .35)
    ev(b(6, "nadie"), "pop", .25)
    ev(TCAM, "alarma", .35, d=.7)
    ev(TNUEVO - .05, "alarma", .4, d=1.3)
    ev(b(9, "pasa"), "golpe", .5)
    for k in range(9):
        ev(TBAJA + k * (b(10, "mitad") - TBAJA) / 9, "tick", .3, f=1200 - 70 * k, d=.03)
    k = b(11, "te")
    while k < b(12) - .15:
        ev(k, "siseo", .22, d=.22)
        k += .39
    ev(b(12, "ascensor") - .1, "boing", .4)
    ev(b(13, "irte"), "ding", .4)
    for k in range(13):
        ev(b(14) + k * (b(14, "viaje") + .3 - b(14)) / 13, "tick", .22, f=800, d=.03)
    ev(TAB, "clunk", .5)
    ev(b(14, "ahi") - .15, "whoosh", .6)
    ev(b(17, "valija"), "clunk", .35)
    ev(b(17, "sillon"), "plop", .35)
    ev(b(17, "desaparece"), "whoosh_suave", .3)
    ev(TOTAL - .6, "clic", .4)
    return E


S.eventos = eventos

if __name__ == "__main__":
    S.main()
