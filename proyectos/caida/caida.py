"""Short "Por qué te caes justo antes de dormirte" (26/12/2026).

Mundo: noche violeta, la cama vista desde el techo y un piso que se abre. Tu cuerpo es un edificio con ventanas
encendidas y en el altillo trabaja un guardia nervioso.
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "comun"))
from escena import *  # noqa: E402,F401,F403

NARRACION = [
    "Te estás quedando dormido y, de golpe, te caes.",                                        # 0
    "Das una patada, abres los ojos y sigues en tu cama, con el corazón a mil.",              # 1
    "Nadie te empujó.",                                                                       # 2
    "Le pasa a unas 7 de cada 10 personas, y siempre en el mismo lugar:",                     # 3
    "la frontera entre estar despierto y estar dormido.",                                     # 4
    "Cruzarla lleva un rato, porque tu cuerpo no se apaga con un botón.",                     # 5
    "Se apaga por partes, como una casa donde alguien va cerrando las luces.",                # 6
    "Primero la respiración, después los brazos, después las piernas.",                       # 7
    "Pero queda un guardia despierto en tu cerebro.",                                         # 8
    "Y ese guardia nota algo horrible:",                                                      # 9
    "los músculos que te sostenían ya no te sostienen.",                                      # 10
    "Una de las explicaciones más conocidas dice que ahí se confunde y cree que te estás cayendo de verdad.",  # 11
    "Así que hace lo que harías si te resbalaras de un árbol:",                               # 12
    "tensa todo de un golpe para que te agarres.",                                            # 13
    "Con café, estrés o mucho cansancio, el guardia se pone más nervioso.",                   # 14
    "Ya pasó.",                                                                               # 15
    "Fue una falsa alarma.",                                                                  # 16
    "Acomodas la almohada, respiras lento, se aflojan las piernas…",                          # 17
]
S = Corto(AQUI, NARRACION, cola=0.35, salida="por_que_te_caes_antes_de_dormirte.mp4", sub={"color_activa": "#B9A6FF"})
b, TOTAL = S.b, S.TOTAL

VOS = look(remera="#7B8CFF", pantalon="#7B8CFF", manga="larga", zapato="#F2BE94", pelo="#33261F")
LUNA = "#CFC7FF"


def gorra(ctx):
    ctx.move_to(-80, -44)
    ctx.curve_to(-96, -130, 96, -130, 80, -44)
    ctx.close_path()
    rellena(ctx, hx("#1D3557"), 7)
    ctx.move_to(-84, -46)
    ctx.curve_to(-40, -22, 40, -22, 84, -46)
    ctx.line_to(76, -62)
    ctx.line_to(-76, -62)
    ctx.close_path()
    rellena(ctx, hx("#0F1C2E"), 6)
    bola(ctx, 0, -84, 14, "#FFD23F", 5)


GUARDIA = look(remera="#2F5D8C", manga="larga", pantalon="#1D3557", gorro=gorra, piel="#E0A67A", pelo="#22222A")


# ------------------------------------------------------------------ dormitorio visto desde arriba
def piso(ctx):
    degrade(ctx, 0, 0, W, H, "#3A3166", "#2A2350", "#1C1838")
    for x in range(0, W, 135):
        linea(ctx, [(x, 0), (x, H)], "#221C44", 6)
        for k in range(5):
            y = (x * 3 + k * 430) % 2100
            linea(ctx, [(x, y), (x + 135, y)], "#221C44", 5)
    elipse(ctx, 540, 900, 520, 640)
    ctx.set_source_rgb(*hx("#5A4A9C"))
    ctx.fill()
    elipse(ctx, 540, 900, 470, 585)
    trazo(ctx, hx("#7A69C7"), 12)
    poli_l = [(-60, 260), (420, 60), (1180, 900), (1180, 1500)]
    ctx.move_to(*poli_l[0])
    for p in poli_l[1:]:
        ctx.line_to(*p)
    ctx.set_source_rgba(.8, .78, 1, .10)
    ctx.fill()


def velador(ctx, x, y):
    caja(ctx, x - 95, y - 95, 190, 190, "#6B4A8A", 18, 9)
    bola(ctx, x - 22, y - 10, 52, "#FFE9A8", 8)
    bola(ctx, x - 22, y - 10, 16, "#D9B95C", 5)
    caja(ctx, x + 34, y + 12, 44, 62, "#22223B", 8, 5)


def cama(ctx, tapa=0.0, vuela=0.0):
    """Cama desde arriba, centrada en (0, 0). tapa: cuánto cubre la manta (0..1); vuela: la manta salta."""
    caja(ctx, -300, -560, 600, 1130, "#6B4A8A", 40, 12)
    caja(ctx, -268, -500, 536, 1040, "#E9E4FF", 30, 9)
    caja(ctx, -200, -480, 400, 240, "#FFFFFF", 70, 10)


def manta(ctx, y0, vuela=0.0, t=0.0):
    if vuela >= .99:
        return
    with en(ctx, 300 * vuela, y0 - 300 * vuela, 1 + .5 * vuela, .9 * vuela), alfa(ctx, clamp(3 - 3 * vuela)):
        ctx.move_to(-286, 0)
        for k in range(1, 9):
            ctx.line_to(-286 + k * 71.5, 14 * sin(k * 1.9 + t * 1.4))
        ctx.line_to(286, 560)
        ctx.curve_to(100, 590, -100, 590, -286, 560)
        ctx.close_path()
        rellena(ctx, hx("#FF7AA2"), 11)
        for k in range(3):
            linea(ctx, [(-286, 120 + k * 150), (286, 120 + k * 150)], "#FFB3C9", 22)
        trazo(ctx, INK, 1)


TCAES, TGOLPE = b(0, "caes"), b(0, "golpe")
TPAT = b(1, "patada")
TOJOS = b(1, "ojos")


def grietas(ctx, q, t):
    if q <= 0.01:
        return
    for k in range(14):
        a = k * TAU / 14 + .2
        r = 330 + 90 * (k % 3)
        pts = [(540 + r * cos(a), 880 + r * 1.55 * sin(a))]
        for j in range(1, 6):
            if j / 5 > q + .2:
                break
            r += 78
            a += .09 * (1 if (j + k) % 2 else -1)
            pts.append((540 + r * cos(a), 880 + r * 1.2 * sin(a)))
        if len(pts) > 1:
            linea(ctx, pts, "#0C0820", 12 + 34 * q)
            linea(ctx, pts, "#7B5CFF", 2 + 9 * q, .55 + .45 * sin(t * 9 + k))


def abismo(ctx, t, v=1.0):
    degrade(ctx, 0, 0, W, H, "#120A2E", "#2B1457", "#0A0518")
    for k in range(9):                   # anillos que se te vienen encima
        q = ((t * .9 * v + k / 9) % 1)
        r = 60 + 1500 * q * q
        with en(ctx, 540, 860, 1, t * .8 + k * .5):
            rrect(ctx, -r * .62, -r, r * 1.24, r * 2, r * .3)
            trazo(ctx, hx(("#7B5CFF", "#FF7AA2", "#4CC9F0")[k % 3]), 5 + 22 * q, .55 * q + .1)
    for (a, f, w_) in azar(46, (0, TAU), (0, 1), (3, 9), semilla=5):
        q = (t * 1.7 * v + f) % 1
        r0, r1 = 1300 * q * q, 1300 * q * q + 40 + 170 * q
        linea(ctx, [(540 + r0 * cos(a), 860 + r0 * sin(a)), (540 + r1 * cos(a), 860 + r1 * sin(a))], "#FFFFFF", w_ * q + 1, .75 * q)


def d_cama(ctx, u):
    cae = prog(u, TCAES - .28, .3, "in")
    vuelve = prog(u, TPAT - .12, .1)
    if cae > .02 and vuelve < .5:
        q = prog(u, TCAES - .28, TPAT - TCAES, "out")
        abismo(ctx, u, 1.0)
        with en(ctx, 540, 860, lerp(1.6, .62, q), (u - TCAES) * 2.4):
            f = u * 19
            persona(ctx, 0, 60, 1.35, VOS, md=(110 + 30 * sin(f), -190 + 60 * cos(f)), mi=(-110 + 30 * cos(f), -190 + 60 * sin(f)),
                    pd=(70 + 40 * sin(f * .8), 150 + 30 * cos(f)), pi_=(-70 + 40 * cos(f * .8), 150 + 30 * sin(f)), ojos="wide", boca="o", ceja="up")
        with en(ctx, 540 + 330 * sin(u * 3), 700 - 500 * q, .8, u * 3):
            caja(ctx, -120, -70, 240, 140, "#FFFFFF", 50, 9)
        kartel(ctx, "¡TE CAES!", 540, 270, 130, u, TCAES - .05, box=hx("#FF7AA2"), rot=-5)
        return
    des = vuelve
    sac = max(0, 1 - (u - TPAT) / .5) if u > TPAT - .12 else 0
    ctx.save()
    giro = (.03 * sin(u * S.per(.6))) if not des else 0
    ctx.translate(540, 900)
    ctx.rotate(giro + .03 * sac * sin(u * 60))
    ctx.scale(1.02 + .1 * sac, 1.02 + .1 * sac)
    ctx.translate(-540, -900 + 24 * sac * sin(u * 47))
    ctx.translate(-60, -60)
    ctx.scale(1.11, 1.06)
    fijo(ctx, "piso", piso)
    ctx.scale(1 / 1.11, 1 / 1.06)
    ctx.translate(60, 60)
    if not des:
        grietas(ctx, clamp((u + 1.1) / (TCAES + .8)), u)
    velador(ctx, 110, 420)
    for (x, r_) in ((880, .3), (965, .1)):   # pantuflas
        with en(ctx, x, 1230, 1, r_):
            elipse(ctx, 0, 0, 36, 74)
            rellena(ctx, hx("#4CC9F0"), 8)
            elipse(ctx, 0, -22, 28, 40)
            rellena(ctx, hx("#A0E9FF"), 6)
    with en(ctx, 540, 880, 1):
        cama(ctx)
        resp = sin(u * S.per(1.7))
        if not des:
            hundido = prog(u, TGOLPE - .15, .3, "in")
            persona(ctx, 0, 40, 1.4, VOS, md=(120, 30), mi=(-120, 30), ojos="closed", boca="o" if resp > .3 else "smile", cabeza=.05 * resp)
            manta(ctx, -40 - 8 * resp + 30 * hundido, 0, u)
        else:
            v = prog(u, TPAT - .1, .45, "out")
            kick = sin(pi * clamp((u - TPAT + .1) / .4))
            ab = prog(u, TOJOS - .1, .15)
            persona(ctx, 0, 40, 1.4, VOS, md=(130, -60 - 60 * kick), mi=(-130, -60 - 60 * kick), pd=(60 + 90 * kick, 150 - 80 * kick), pi_=(-40, 184),
                    ojos="wide" if ab > .5 else "closed", boca="o" if u < b(1, "sigues") else "wavy", ceja="up", tiembla=2 * sac,
                    mira=(sin((u - b(2)) * 7) if u > b(2) - .1 else 0, 0))
            manta(ctx, -40, v, u)
            tco = b(1, "corazon")
            if u > tco - .15:
                lat = abs(sin(u * 11)) ** 3
                k = pop(u, tco - .15) * (1 + .3 * lat)
                with en(ctx, 24, -140, k * .95):
                    corazon(ctx)
                for r in (0, 1):
                    q = (u * 3.5 / pi + r * .5) % 1
                    ctx.arc(24, -140, 90 + 230 * q, 0, TAU)
                    trazo(ctx, hx("#FF4D6D"), 10, .8 * (1 - q))
    ctx.restore()
    # "nadie te empujó": una linterna recorre el cuarto vacío
    if u > b(2) - .15 and u < b(3) + .2:
        q = (u - b(2) + .15) / (b(3) - b(2) + .2)
        lx, ly = 540 + 430 * sin(q * 9), 560 + 900 * q
        ctx.push_group()
        ctx.set_source_rgba(.03, .02, .1, .6)
        ctx.paint()
        ctx.set_operator(cairo.OPERATOR_DEST_OUT)
        ctx.arc(lx, ly, 230, 0, TAU)
        ctx.set_source_rgba(0, 0, 0, 1)
        ctx.fill()
        ctx.pop_group_to_source()
        ctx.paint()
        ctx.arc(lx, ly, 230, 0, TAU)
        trazo(ctx, hx("#FFE9A8"), 9)
        kartel(ctx, "NADIE", 540, 260, 130, u, b(2) - .05, box=hx(LUNA))
    if TPAT - .1 < u < TOJOS:
        destello(ctx, 700, 1170, 200, u, TPAT - .05, .5)


def corazon(ctx):
    ctx.move_to(0, 60)
    ctx.curve_to(-110, -10, -70, -96, 0, -44)
    ctx.curve_to(70, -96, 110, -10, 0, 60)
    ctx.close_path()
    rellena(ctx, hx("#FF4D6D"), 8)


# ------------------------------------------------------------------ 7 de cada 10
GENTE = [look(remera=c, pantalon=c, manga="larga", zapato=p, piel=p, pelo=h, peinado=k) for c, p, h, k in (
    ("#4CC9F0", "#F2BE94", "#33261F", "corto"), ("#F72585", "#8D5A3B", "#1B1B1B", "rulos"), ("#FFD166", "#F6CFAE", "#C0632B", "largo"),
    ("#06D6A0", "#D9A074", "#444", "calvo"), ("#B388EB", "#F2BE94", "#E0E0E8", "rodete"), ("#EF476F", "#A9714B", "#222", "corto"),
    ("#118AB2", "#F6CFAE", "#E9C46A", "largo"), ("#80ED99", "#6F4A32", "#151515", "corto"), ("#FF9F1C", "#F2BE94", "#5A3825", "rulos"),
    ("#A0C4FF", "#E6B08A", "#7A7A7A", "calvo"))]
NO = (2, 5, 9)


def d_siete(ctx, t):
    degrade(ctx, 0, 0, W, H, "#2A2350", "#1C1838")
    t7 = b(3, "7")
    k7 = 0
    for k, L in enumerate(GENTE):
        cx, cy = 140 + (k % 4) * 266, 500 + (k // 4) * 400
        if k >= 8:
            cx += 266
        e = pop(t, b(3) - .15 + k * .035, .3)
        salta = 0
        if k not in NO:
            t0 = t7 + k7 * .07
            k7 += 1
            salta = sum(max(0, sin(pi * clamp((t - x) / .4))) for x in (t0, t0 + 1.4, t0 + 2.6))
        with en(ctx, cx, cy, .345 * e):
            if salta > .1 and k not in NO:
                luz(ctx, 0, 0, 640, "#FF7AA2", .6 * salta)
            cama(ctx)
            persona(ctx, 0, 40 - 60 * salta, 1.4 + .2 * salta, L, md=(120 + 10 * salta, 30 - 130 * salta), mi=(-120 - 10 * salta, 30 - 130 * salta),
                    pd=(36 + 70 * salta, 184 - 70 * salta), pi_=(-36, 184), ojos="wide" if salta > .1 else "closed", boca="o" if salta > .1 else "smile")
            manta(ctx, -40, min(.9, .55 * salta), t + k)
    n = sum(1 for k in range(7) if t > t7 + k * .07)
    if n:
        with en(ctx, 540, 215, pop(t, t7)):
            texto(ctx, "%d DE CADA 10" % n, 0, 0, 120, fill=hx("#FFD23F"), sw=14)


# ------------------------------------------------------------------ la frontera
def frontera(ctx):
    degrade(ctx, 0, 0, 640, 1300, "#6EC6FF", "#FFF3C4")
    degrade(ctx, 540, 0, 640, 1300, "#1B1247", "#4B2E83")
    bola(ctx, 230, 330, 92, "#FFD23F", 9)
    for k in range(12):
        a = k * TAU / 12
        linea(ctx, [(230 + 118 * cos(a), 330 + 118 * sin(a)), (230 + 154 * cos(a), 330 + 154 * sin(a))], "#FFD23F", 14, borde=4)
    ctx.arc(850, 330, 92, 0, TAU)
    rellena(ctx, hx("#F1EDFF"), 9)
    for (x, y, r) in ((830, 300, 18), (880, 350, 24), (850, 380, 12)):
        bola(ctx, x, y, r, "#CFC7FF", 1)
    for (x, y, r) in azar(34, (580, 1060), (60, 1000), (2, 6), semilla=8):
        bola(ctx, x, y, r, "#FFFFFF", .01)
    for x, c in ((60, "#7BC950"), (300, "#5FAE3B")):
        elipse(ctx, x, 1260, 320, 150)
        rellena(ctx, hx(c), 8)
    for x, c in ((760, "#33246B"), (1010, "#2A1D5A")):
        elipse(ctx, x, 1260, 300, 150)
        rellena(ctx, hx(c), 8)
    degrade(ctx, 0, 1230, 540, 690, "#8AC926", "#3E6B14")
    degrade(ctx, 540, 1230, 540, 690, "#2D2160", "#120C2C")
    caja(ctx, -20, 1250, W + 40, 150, "#8D8AA6", 2, 9)
    for x in range(20, W, 150):
        caja(ctx, x, 1318, 80, 14, "#FFFFFF", 4, 1)
    for x in range(-20, H, 60):
        linea(ctx, [(540, x), (540, x + 32)], "#FF4D6D", 10)


def d_frontera(ctx, t):
    fijo(ctx, "frontera", frontera)
    td, tq = b(4, "despierto"), b(4, "dormido")
    cr = clamp((t - b(4)) / (b(6) - b(4)))
    # cabina y barrera
    caja(ctx, 604, 900, 190, 360, "#FFD23F", 10, 10)
    caja(ctx, 630, 940, 138, 130, "#BDE0FE", 8, 8)
    poli(ctx, [(584, 900), (814, 900), (780, 840), (618, 840)], "#FF4D6D", 9)
    alza = prog(t, b(5) - .1, .8)
    x = lerp(150, 800, cr ** 1.3)
    sue = prog(t, b(5), 1.8)
    ctx.save()
    persona(ctx, x, 1130, 1.25, VOS, **{**anda(t * lerp(7, 4, sue), 34), "md": (110, -96 + 6 * sin(t * 4)), "mi": (-60, 20)},
            ojos="open" if sue < .3 else "closed", boca="smile" if sue < .3 else "o", cabeza=.22 * sue, inclina=.08 * sue)
    ctx.restore()
    caja(ctx, 556, 1060, 40, 200, "#495057", 8, 8)
    with en(ctx, 576, 1080, 1, 1.25 * alza):
        caja(ctx, -470, -18, 480, 36, "#FFFFFF", 14, 8)
        for k in range(5):
            caja(ctx, -450 + k * 96, -18, 48, 36, "#FF4D6D", 2, 4)
    kartel(ctx, "FRONTERA", 540, 560, 96, t, b(4, "frontera") - .1, t1=td - .15, box=BLANCO)
    kartel(ctx, "DESPIERTO", 252, 560, 70, t, td - .1, box=hx("#FFD23F"))
    kartel(ctx, "DORMIDO", 830, 560, 70, t, tq - .1, box=hx(LUNA))


def d_boton(ctx, t):
    degrade(ctx, 0, 0, W, H, "#22183F", "#3C2A6B", "#1A1233")
    tb = b(5, "boton")
    ap = [tb - .25, tb + .1, tb + .42]
    pr = max([sin(pi * clamp((t - x) / .22)) for x in ap] + [0])
    luz(ctx, 270, 900, 520, "#FFE9A8", .55)
    for k in range(12):
        a = k * TAU / 12 + t * .4
        linea(ctx, [(270 + 400 * cos(a), 880 + 400 * sin(a)), (270 + 450 * cos(a), 880 + 450 * sin(a))], "#FFE9A8", 14, .7)
    persona(ctx, 270, 1080, 1.5, VOS, md=(lerp(110, 176, pr), -110 + 40 * pr), ojos="open", mira=(1, .2), cara=.5, boca="flat", ceja="worried" if t > tb + .1 else None)
    caja(ctx, 540, 720, 440, 440, "#CED4DA", 40, 14)
    texto(ctx, "APAGAR", 760, 790, 70, fill=INK, stroke=None)
    elipse(ctx, 760, 1000, 150, 110)
    rellena(ctx, hx("#6C757D"), 10)
    elipse(ctx, 760, 975 + 22 * pr, 126, 92)
    rellena(ctx, hx("#8E1B2F"), 9)
    elipse(ctx, 760, 945 + 40 * pr, 126, 92)
    rellena(ctx, hx("#FF4D6D"), 9)
    if t > tb + .3:
        cruz_roja(ctx, 760, 940, 1.5 * pop(t, tb + .3, .25))


# ------------------------------------------------------------------ tu cuerpo es un edificio
def silueta(ctx):
    """Cuerpo-edificio de frente."""
    ctx.new_sub_path()
    ctx.arc(540, 480, 170, 0, TAU)
    for r in ((470, 620, 140, 90, 10), (330, 690, 420, 400, 90), (205, 700, 120, 470, 60), (755, 700, 120, 470, 60),
              (350, 1040, 170, 390, 40), (560, 1040, 170, 390, 40)):
        rrect(ctx, *r)


PARTES = {
    "cabeza": [(470, 400), (560, 400)],
    "aire": [(370 + 96 * i, 740 + 104 * j) for i in range(4) for j in range(3)],
    "brazos": [(x, 760 + 100 * j) for x in (236, 786) for j in range(4)],
    "piernas": [(x, 1110 + 96 * j) for x in (400, 610) for j in range(3)],
}


def edificio(ctx, t, on):
    """on: dict parte -> 0..1 (cuánta luz)."""
    ctx.save()
    for w_, c in ((26, INK), (0, hx("#5B4B9A"))):
        for r in ((470, 620, 140, 90, 10), (205, 700, 120, 470, 60), (755, 700, 120, 470, 60),
                  (350, 1040, 170, 390, 40), (560, 1040, 170, 390, 40), (330, 690, 420, 400, 90)):
            rrect(ctx, *r)
            ctx.set_source_rgb(*c)
            if w_:
                ctx.fill_preserve()
                ctx.set_line_width(w_)
                ctx.stroke()
            else:
                ctx.fill()
        ctx.arc(540, 480, 170, 0, TAU)
        ctx.set_source_rgb(*c)
        ctx.fill_preserve()
        if w_:
            ctx.set_line_width(w_)
            ctx.stroke()
        else:
            ctx.new_path()
    for y in range(340, 1430, 34):        # ladrillos suaves
        for x in range(210 + (y // 34 % 2) * 30, 880, 60):
            ctx.save()
            ctx.rectangle(x, y, 22, 8)
            ctx.restore()
    ctx.save()
    p = ctx.copy_path()
    ctx.new_path()
    silueta(ctx)
    ctx.clip()
    ctx.append_path(p)
    ctx.set_source_rgba(0, 0, 0, .13)
    ctx.fill()
    ctx.restore()
    for k, vs in PARTES.items():
        v = on.get(k, 1)
        for i, (x, y) in enumerate(vs):
            w_, h_ = (58, 66) if k != "cabeza" else (62, 78)
            vi = clamp(v * len(vs) - (len(vs) - 1 - i)) if 0 < v < 1 else v
            if vi > .05:
                luz(ctx, x + w_ / 2, y + h_ / 2, 90, "#FFD166", .55 * vi)
            col = tuple(lerp(a, c, vi) for a, c in zip(hx("#1B1440"), hx("#FFE08A")))
            caja(ctx, x, y, w_, h_, col, 8, 7)
            linea(ctx, [(x + w_ / 2, y), (x + w_ / 2, y + h_)], INK, 5)
    ctx.restore()


def cielo(ctx):
    degrade(ctx, 0, 0, W, H, "#140D33", "#33226B", "#6A4C93")
    for (x, y, r) in azar(70, (0, W), (0, 1200), (1.5, 5), semilla=12):
        bola(ctx, x, y, r, "#FFFFFF", .01)
    bola(ctx, 900, 230, 80, "#F1EDFF", 8)
    for k in range(9):
        h_ = 120 + 70 * (k * 5 % 4)
        caja(ctx, k * 128 - 30, 1450 - h_, 120, h_ + 20, "#241850", 4, 7)
    degrade(ctx, 0, 1440, W, 480, "#1A1238", "#0B0719")


T7R, T7B, T7P = b(7, "respiracion"), b(7, "brazos"), b(7, "piernas")


def d_edificio(ctx, t):
    fijo(ctx, "cielo", cielo)
    tc = b(6, "casa")
    z = 1 + .04 * sin(t * .8)
    zoom(ctx, z, 540, 900)
    on = dict(aire=1 - prog(t, T7R - .1, .7), brazos=1 - prog(t, T7B - .1, .5), piernas=1 - prog(t, T7P - .1, .5))
    if t < b(7) - .1:
        # la casa de al lado: alguien va apagando luces
        q = clamp((t - tc + .2) / (b(7) - tc))
        with en(ctx, 0, 0, 1):
            edificio(ctx, t, {})
        x0 = lerp(1200, 560, prog(t, tc - .3, .4, "out")) if t < b(7) - .45 else lerp(560, 1250, prog(t, b(7) - .45, .35, "in"))
        with en(ctx, x0, 760, 1, .02):
            poli(ctx, [(-30, 20), (230, -190), (490, 20)], "#FF7AA2", 11)
            caja(ctx, 0, 0, 460, 640, "#E9E4FF", 6, 11)
            for k in range(6):
                on_ = q * 6 < k + .6
                caja(ctx, 50 + (k % 2) * 210, 50 + (k // 2) * 190, 150, 140, "#FFE08A" if on_ else "#2A1D5A", 8, 9)
                if abs(q * 6 - k - .4) < .5:
                    with en(ctx, 125 + (k % 2) * 210, 190 + (k // 2) * 190, .32):
                        rrect(ctx, -230, -430, 460, 436, 10)
                        ctx.clip()
                        persona(ctx, 0, 0, 1.2, GENTE[4], md=(120, -170), ojos="closed", boca="o")
        return
    edificio(ctx, t, on)
    with en(ctx, 540, 470, 1):
        carita(ctx, 0, 60, 90, .9, ojos="closed" if t > T7R else "open", boca="o" if sin(t * 3) > 0 else "smile", dy_boca=40)
    for (tx, t0, x, y) in (("RESPIRACIÓN", T7R, 540, 220), ("BRAZOS", T7B, 540, 220), ("PIERNAS", T7P, 540, 220)):
        fin = {T7R: T7B, T7B: T7P}.get(t0, b(8)) - .15
        kartel(ctx, tx, x, y, 92, t, t0 - .1, t1=fin, box=hx(LUNA))
        if t0 < t < t0 + .5:
            texto(ctx, "clic", x + 330, y + 110, 70, fill=hx("#FFE08A"), alpha=1 - (t - t0) / .5)


# ------------------------------------------------------------------ el altillo del guardia
def altillo(ctx):
    degrade(ctx, 0, 0, W, H, "#2B2155", "#473587", "#1D1540")
    poli(ctx, [(-40, 420), (540, 60), (1120, 420), (1120, 340), (540, -30), (-40, 340)], "#5E3C22", 10)
    for x in (120, 960):
        caja(ctx, x - 24, 330, 48, 1000, "#5E3C22", 4, 8)
    degrade(ctx, 0, 1290, W, 630, "#6B4A2B", "#2B1C10")
    for x in range(-100, W + 300, 130):
        linea(ctx, [(x, 1290), (x - 130, 1920)], "#4A321B", 6)


def monitor(ctx, x, y, w_, h_, fn, borde="#3A3F5C"):
    caja(ctx, x, y, w_, h_, borde, 26, 11)
    ctx.save()
    rrect(ctx, x + 22, y + 22, w_ - 44, h_ - 44, 12)
    ctx.clip()
    fn(ctx)
    for yy in range(int(y), int(y + h_), 12):
        linea(ctx, [(x, yy), (x + w_, yy)], "#000000", 2, .13)
    ctx.restore()


T9N, T10, TCREE = b(9, "horrible"), b(10), b(11, "cree")


def marioneta(ctx, x, y, s, t, corte):
    """Cuerpo sostenido por hilos que se cortan de a uno."""
    f = clamp(corte)
    persona(ctx, x, y + 40 * f, s, VOS, md=(lerp(104, 74, f), lerp(-70, 24, f)), mi=(lerp(-104, -74, f), lerp(-70, 24, f)), pd=(30 + 30 * f, 184 - 36 * f),
            pi_=(-30 - 30 * f, 184 - 36 * f), cabeza=.35 * f, ojos="closed", boca="o")
    for k, (dx, dy) in enumerate(((-104, -70), (104, -70), (-50, -128), (50, -128))):
        roto = corte * 4 > k + .5
        px, py = x + dx * s, y + dy * s
        if not roto:
            linea(ctx, [(px, py), (px, y - 460 * s)], "#FFFFFF", 6)
        else:
            q = clamp(corte * 4 - k - .5)
            linea(ctx, [(px, y - 460 * s), (px + 20 * sin(t * 8 + k), lerp(py, y - 330 * s, q))], "#FF7AA2", 6)


def taza(ctx, k=None):
    caja(ctx, -26, -46, 52, 54, "#FFFFFF", 10, 6)
    ctx.arc(32, -20, 15, -1.4, 1.4)
    trazo(ctx, INK, 7)


def d_guardia(ctx, t):
    fijo(ctx, "altillo", altillo)
    miedo = prog(t, T9N - .1, .2)
    panico = prog(t, TCREE - .15, .25) if t < b(12) else 1
    if t < b(14):
        alerta = panico
    else:
        alerta = 0
    if alerta > .02:
        ctx.set_source_rgba(1, .1, .2, .22 * alerta * (.5 + .5 * sin(t * 13)))
        ctx.paint()
    luz(ctx, 540, 520, 700, "#FFE9A8", .25)
    corte = clamp((t - T10 - .5) / (b(10, "sostienen", fin=True) - T10 - .4)) if t > T10 else 0

    def pantalla_(c):
        if panico > .3 and t < b(14):
            degrade(c, 0, 0, W, 900, "#3A0A2B", "#7B1E3A")
            for (x, f, w_) in azar(24, (220, 860), (0, 1), (4, 9), semilla=2):
                q = (t * 2.2 + f) % 1
                linea(c, [(x, 900 - 760 * q), (x, 900 - 760 * q - 110)], "#FFD6E0", w_, .8)
            f = t * 17
            persona(c, 540, 480, .8, VOS, rot=.25 * sin(t * 5), md=(110 + 20 * sin(f), -190), mi=(-110 + 20 * cos(f), -190), pd=(60 + 30 * sin(f), 140), pi_=(-60 + 30 * cos(f), 140),
                    ojos="wide", boca="o")
        else:
            degrade(c, 0, 0, W, 900, "#0F2B46", "#1F4E79")
            marioneta(c, 540, 515, .8, t, corte)

    monitor(ctx, 190, 200, 700, 640, pantalla_, "#8E1B2F" if panico > .3 and t < b(14) else "#3A3F5C")
    j = 14 * miedo * abs(sin(t * 11)) if t > T9N - .1 else 0
    dor = t < T9N - .1
    persona(ctx, 560, 1180 - j, 1.4, GUARDIA, md=(lerp(96, 60, miedo), lerp(-70, -196, miedo)), mi=(lerp(-96, -60, miedo), lerp(-10, -196, miedo)),
            ojos="wide" if miedo > .4 else pestanea(t), boca="o" if miedo > .4 else "flat", ceja="up" if miedo > .4 else None, mira=(0, -1 if t > b(9) - .1 else .3),
            en_mano=lambda c, k: taza(c) if k == "d" and dor else None, tiembla=3 * panico)
    if panico > .3 and t < b(14):
        for sx in (-1, 1):
            signo(ctx, "!", 540 + sx * 300, 980, 200, t, TCREE - .1, col=hx("#FF4D6D"))
    kartel(ctx, "TU CEREBRO", 540, 130, 70, t, b(8, "cerebro") - .1, t1=b(9) - .1, box=hx("#FF9EBB"))
    kartel(ctx, "¿Y LOS MÚSCULOS?", 540, 130, 74, t, b(10, "musculos") - .1, t1=b(11) - .1, box=hx(LUNA))
    kartel(ctx, "¡SE CAE!", 540, 130, 110, t, TCREE + .2, box=hx("#FF4D6D"), fg=BLANCO)


# ------------------------------------------------------------------ el árbol
def selva(ctx):
    degrade(ctx, 0, 0, W, H, "#0B2B40", "#14505C", "#0A2C2C")
    bola(ctx, 820, 300, 110, "#F1EDFF", 8)
    for (x, y, r) in azar(30, (-60, W + 60), (1200, 1900), (90, 200), semilla=7):
        bola(ctx, x, y, r, "#0F3D3E", 8)
    ctx.move_to(-40, -40)
    ctx.curve_to(160, 500, 120, 1200, -40, 1960)
    ctx.line_to(200, 1960)
    ctx.curve_to(260, 1200, 280, 700, 240, -40)
    ctx.close_path()
    rellena(ctx, hx("#5E3C22"), 13)
    ctx.move_to(200, 610)
    ctx.curve_to(480, 560, 760, 600, 1120, 520)
    ctx.line_to(1120, 590)
    ctx.curve_to(760, 680, 480, 650, 220, 720)
    ctx.close_path()
    rellena(ctx, hx("#7A5230"), 12)
    for (x, y, r) in azar(26, (200, W + 60), (-40, 200), (80, 160), semilla=3):
        bola(ctx, x, y, r, "#1F7A5C", 8)


TRES, TTEN = b(12, "resbalaras"), b(13, "tensa")
TGOL = b(13, "golpe")


def d_arbol(ctx, t):
    tem = max(0, 1 - (t - TTEN) / .4) if t > TTEN else 0
    ctx.translate(16 * tem * sin(t * 80), 12 * tem * sin(t * 71))
    fijo(ctx, "selva", selva)
    y0 = 400
    resb = prog(t, TRES - .1, max(.4, TTEN - TRES), "in")
    ag = prog(t, TTEN - .08, .12)
    dy = lerp(0, 470, resb)
    if ag > 0:
        dy = lerp(dy, 330, prog(t, TTEN - .08, .2, "out"))
    x = 660 + 26 * sin(t * 3) * ag
    if t < TRES - .1:                    # sentado en la rama
        persona(ctx, x, 560, 1.35, VOS, md=(96, -10), mi=(-96, -10), pd=(54, 128 + 10 * sin(t * 4)), pi_=(-30, 128 + 10 * cos(t * 4)), ojos=pestanea(t), boca="smile", cabeza=.06 * sin(t * 3))
    elif ag < .5:
        f = t * 22
        persona(ctx, x, 560 + dy, 1.35, VOS, md=(100 + 30 * sin(f), -200), mi=(-100 + 30 * cos(f), -200), pd=(70, 130 + 40 * sin(f)), pi_=(-70, 130 + 40 * cos(f)),
                rot=.4 * resb, ojos="wide", boca="o", ceja="up")
        for k in range(6):
            linea(ctx, [(470 + k * 76, 330 + dy), (470 + k * 76, 200 + dy)], "#FFFFFF", 9, .6)
    else:
        ry = 610
        persona(ctx, x, ry + 262 * 1.35 + 14 * sin(t * 6), 1.35, VOS, md=(96, -258), mi=(-96, -258), pd=(38 + 20 * sin(t * 6), 180), pi_=(-22 + 20 * sin(t * 6), 180),
                ojos="wide" if t < b(13, "agarres") else "happy", boca="grin", ceja="up")
        for sx in (-1, 1):
            destello(ctx, x + sx * 128, ry, 150, t, TTEN, .45)
    _ = y0
    # la palanca del guardia, abajo a la izquierda
    if t > b(13) - .35:
        e = prog(t, b(13) - .35, .3, "out")
        with en(ctx, lerp(-420, 250, e), 1180, .95):
            caja(ctx, -210, -250, 440, 470, "#3A3F5C", 40, 12)
            ang = lerp(-.9, .9, prog(t, TTEN - .1, .12, "in"))
            persona(ctx, -60, 60, 1.0, GUARDIA, md=(150 + 60 * sin(ang), -120 + 60 * sin(ang)), ojos="wide", boca="grin" if t > TTEN else "o", ceja="angry")
            with en(ctx, 160, 100, 1, ang * .8):
                linea(ctx, [(0, 0), (0, -190)], "#CED4DA", 22, borde=6)
                bola(ctx, 0, -200, 32, "#FF4D6D", 8)
            caja(ctx, 100, 80, 120, 70, "#6C757D", 12, 8)
    kartel(ctx, "¡TENSA TODO!", 600, 1010, 92, t, TTEN - .05, t1=b(13, "agarres") - .1, box=hx("#FFD23F"), rot=-4)
    kartel(ctx, "¡AGARRADO!", 660, 1330, 84, t, b(13, "agarres") - .05, box=hx("#80ED99"), rot=3)


# ------------------------------------------------------------------ guardia nervioso y falsa alarma
def d_nervioso(ctx, t):
    fijo(ctx, "altillo", altillo)
    luz(ctx, 540, 520, 700, "#FFE9A8", .3)
    tc = [b(14, "cafe"), b(14, "estres"), b(14, "cansancio")]
    n = sum(1 for x in tc if t > x - .1)
    calma = prog(t, b(15) - .1, .35)
    nerv = n * (1 - calma)
    if t > tc[0] - .1:                   # tazas que se apilan
        for k in range(int(clamp((t - tc[0] + .1) / .09, 0, 7))):
            with en(ctx, 170 + 10 * (k % 2), 1290 - k * 62, 1.25 * pop(t, tc[0] - .1 + k * .09), .05 * sin(t * 9 * nerv + k)):
                taza(ctx)
    if t > tc[1] - .1:                   # papeles y teléfonos
        for k, (x, y, f) in enumerate(azar(9, (120, 960), (300, 800), (0, 6), semilla=6)):
            with en(ctx, x + 40 * sin(t * 3 + f) + 900 * calma * (1 if x > 540 else -1), y + 40 * cos(t * 4 + f), pop(t, tc[1] - .1 + k * .03), .5 * sin(t * 5 + f)):
                caja(ctx, -44, -56, 88, 112, "#FFFFFF", 4, 6)
                for j in range(4):
                    linea(ctx, [(-28, -32 + j * 20), (28 - 14 * (j % 2), -32 + j * 20)], "#9AA6BC", 6)
    tr = nerv * 5
    persona(ctx, 540 + tr * sin(t * 71), 1110 + tr * sin(t * 57), 1.75, GUARDIA, md=(lerp(100, 34, calma), lerp(-90, -270, calma) if calma else -90),
            mi=(-100, -60 + 60 * calma), ojos=("happy" if t > b(16) else "closed") if calma > .5 else ("wide" if n else "open"), boca="smile" if calma > .5 else "wavy" if n else "flat",
            ceja=None if calma > .5 else "worried", tiembla=nerv * 1.6,
            en_mano=lambda c, k: taza(c) if k == "d" and calma < .3 else None)
    if n >= 3 and calma < .5:
        for k in range(3):
            texto(ctx, "z", 800 + 70 * k, 560 - 70 * k - 20 * sin(t * 4 + k), 90 + 20 * k)
    if n and calma < .3:                 # aguja de nervios
        with en(ctx, 540, 300, 1):
            ctx.arc(0, 60, 210, pi, 0)
            ctx.close_path()
            rellena(ctx, hx("#F1EDFF"), 12)
            for k, c in enumerate(("#80ED99", "#FFD23F", "#FF4D6D")):
                ctx.arc(0, 60, 165, pi + k * pi / 3 + .05, pi + (k + 1) * pi / 3 - .05)
                trazo(ctx, hx(c), 44)
            a = pi + pi * clamp(n / 3 - .12 + .03 * sin(t * 40))
            linea(ctx, [(0, 60), (170 * cos(a), 60 + 170 * sin(a))], INK, 14)
            bola(ctx, 0, 60, 24, INK, 1)
    for k, (tx, x) in enumerate(zip(("CAFÉ", "ESTRÉS", "CANSANCIO"), tc)):
        kartel(ctx, tx, (170, 520, 860)[k], (500, 520, 500)[k], 54, t, x - .1, t1=b(15) - .2, box=hx(("#C68642", "#FF7AA2", LUNA)[k]), rot=(-5, 0, 5)[k])
    sello(ctx, "FALSA ALARMA", 540, 330, 110, t, b(16, "falsa"), col=hx("#2A9D8F"))


# ------------------------------------------------------------------ otra vez a la cama
def d_otra(ctx, t):
    ta, tr, tp = b(17, "almohada"), b(17, "respiras"), b(17, "aflojan")
    if t > tr - .05:
        d_cama(ctx, t - TOTAL)
        a = 1 - prog(t, TOTAL - .7, .4)
        for k in range(3):
            q = (t * .5 + k / 3) % 1
            texto(ctx, "z", 700 + 100 * q, 420 - 230 * q, 70 + 50 * q, alpha=(1 - q) * a * prog(t, tr, .4))
        return
    ctx.save()
    zoom(ctx, 1.02, 540, 900)
    fijo(ctx, "piso", piso)
    velador(ctx, 110, 420)
    for (x, r_) in ((880, .3), (965, .1)):
        with en(ctx, x, 1230, 1, r_):
            elipse(ctx, 0, 0, 36, 74)
            rellena(ctx, hx("#4CC9F0"), 8)
            elipse(ctx, 0, -22, 28, 40)
            rellena(ctx, hx("#A0E9FF"), 6)
    ctx.translate(540, 880)
    cama(ctx)
    q = sin((t - b(17)) * 13) * (1 - prog(t, tr - .4, .3))
    with en(ctx, 14 * q, -360, 1 + .03 * q, .05 * q):
        caja(ctx, -200, -120, 400, 240, "#FFFFFF", 70, 10)
    baja = prog(t, tr - .5, .4)
    persona(ctx, 0, 40, 1.4, VOS, md=(lerp(100, 120, baja), lerp(-230, 30, baja) + 14 * q), mi=(lerp(-100, -120, baja), lerp(-230, 30, baja) - 14 * q),
            ojos="open" if baja < .5 else "closed", boca="smile", cabeza=.08 * q)
    manta(ctx, lerp(120, -40, baja), 0, t)
    ctx.restore()
    _ = (ta, tp)


S.ESCENAS = [
    (0.0, d_cama, "corte", 0),
    (b(3) - .12, d_siete, "sale", .4),
    (b(4) - .12, d_frontera, "izq", .35),
    (b(5, "porque") - .1, d_boton, "izq", .3),
    (b(6) - .12, d_edificio, "arriba", .4),
    (b(8) - .12, d_guardia, "entra", .5),
    (b(12) - .1, d_arbol, "abajo", .3),
    (b(14) - .1, d_nervioso, "arriba", .35),
    (b(17) - .1, d_otra, "iris", .5),
]


def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    for k in range(5):
        ev(.15 + k * TGOLPE / 5, "crunch", .14 + .04 * k, d=.2, seed=k + 1)
    ev(TCAES - .3, "crunch", .6, d=.5)
    ev(TCAES - .1, "whoosh", .8)
    ev(TCAES + .25, "whoosh", .5)
    ev(TPAT - .1, "golpe", 1.0)
    for k in range(7):
        ev(b(1, "corazon") + k * .285, "golpe", .4)
    ev(b(2) - .05, "clic", .5)
    for e in S.ESCENAS[1:]:
        ev(e[0], "whoosh", .3)
    for k in range(7):
        ev(b(3, "7") + k * .07, "boing", .25)
    ev(b(4, "despierto") - .1, "ding", .3)
    ev(b(4, "dormido") - .1, "pop", .4)
    ev(b(5) - .1, "zumbido", .15)
    for x in (-.25, .1, .42):
        ev(b(5, "boton") + x + .06, "clunk", .45)
    for k in range(6):
        ev(b(6, "casa") + k * .3, "clic", .4)
    for x in (T7R, T7B, T7P):
        ev(x, "clic", .6)
    ev(T9N - .1, "boing", .35)
    for k in range(4):
        ev(T10 + .7 + k * .5, "tick", .5, f=1500, d=.05)
    ev(TCREE - .1, "alarma", .5, d=1.6)
    ev(TRES - .1, "frenada", .2)
    ev(TTEN - .08, "golpe", 1.0)
    ev(TTEN - .05, "clunk", .7)
    ev(b(13, "agarres"), "ding", .3)
    for w_ in ("cafe", "estres", "cansancio"):
        ev(b(14, w_) - .1, "pop", .45)
    ev(b(16, "falsa"), "golpe", .6)
    for k in range(4):
        ev(b(17) + .1 + k * .24, "plop", .2)
    return E


S.eventos = eventos

if __name__ == "__main__":
    S.main()
