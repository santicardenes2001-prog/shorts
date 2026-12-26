"""Short "A quién eligen los mosquitos" (26/12/2026).

Mundo: transmisión deportiva nocturna. Cuarto azul, un estadio lleno de mosquitos, tablero de resultados, podio, y el
mundo visto con ojos de mosquito (negro con neón).
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "comun"))
from escena import *  # noqa: E402,F401,F403

NARRACION = [
    "Dos personas duermen en el mismo cuarto.",                                                       # 0
    "Una amanece llena de picaduras y la otra, con ninguna.",                                         # 1
    "A la primera siempre le dicen lo mismo: que tiene la sangre dulce.",                             # 2
    "Unos científicos quisieron comprobar si de verdad hay elegidos.",                                # 3
    "Les pidieron a 64 personas que llevaran una media de nylon en el brazo durante 6 horas.",        # 4
    "Después pusieron las medias frente a los mosquitos, de a dos, como en un torneo.",               # 5
    "Hubo una campeona absoluta, la número 33.",                                                      # 6
    "Su media atraía 100 veces más que la última.",                                                   # 7
    "Repitieron la prueba durante años y los favoritos seguían siendo los mismos.",                   # 8
    "Ahí no había sangre, solo olor.",                                                                # 9
    "La piel de los elegidos fabrica mucha más cantidad de ciertas grasas, y las bacterias que viven en ella las convierten en su olor personal.",
    "Tú no lo sientes.",                                                                              # 11
    "Para un mosquito, es un cartel de luz en medio de la noche.",                                    # 12
    "Y no se va con jabón, porque tu piel lo vuelve a fabricar.",                                     # 13
    "Así que esta noche, cuando apagues la luz, no va a haber sorteo.",                               # 14
]
S = Corto(AQUI, NARRACION, cola=0.35, salida="a_quien_eligen_los_mosquitos.mp4", sub={"color_activa": "#5CFF9D"})
b, TOTAL = S.b, S.TOTAL

NEON, MAG, AZ = "#5CFF9D", "#FF3D8B", "#35C8FF"
ELE = look(remera="#FF8A3D", pantalon="#FF8A3D", manga="corta", pelo="#4A2C1D", zapato="#F2BE94")
OTRO = look(remera="#5B8DEF", pantalon="#5B8DEF", pelo="#22222A", peinado="rulos", piel="#A9714B", zapato="#A9714B")


def mosquito(ctx, x, y, s, t, gira=1, rot=0.0, cara=("open", "smile"), extra=None, col="#5A6178"):
    """De perfil, mira a la derecha."""
    with en(ctx, x, y, s, rot * gira):
        ctx.scale(gira, 1)
        for k in range(3):               # patas largas
            dx = -20 + k * 26
            ctx.move_to(dx, 26)
            ctx.line_to(dx - 34 + 8 * sin(t * 14 + k), 74)
            ctx.line_to(dx - 18 + 10 * sin(t * 14 + k), 132)
        trazo(ctx, INK, 9)
        ab = sin(t * 60)                 # alas
        for k, a0 in enumerate((-2.0, -1.45)):
            with en(ctx, -4 + 22 * k, -26, 1, a0 + .38 * ab * (1 if k else -1)):
                elipse(ctx, 92, 0, 98, 32)
                ctx.set_source_rgba(.85, .97, 1, .55)
                ctx.fill_preserve()
                trazo(ctx, INK, 6)
        with en(ctx, -66, 26, 1, .35):   # panza rayada
            elipse(ctx, -40, 0, 92, 34)
            rellena(ctx, hx(col), 9)
            for k in range(4):
                linea(ctx, [(-100 + k * 34, -22), (-104 + k * 34, 22)], "#FFFFFF", 8, .85)
        bola(ctx, 8, 2, 48, col, 9)
        ctx.move_to(100, 10)
        ctx.curve_to(140, 20, 160, 40, 178, 74)
        trazo(ctx, INK, 10)
        for sy in (0, 1):
            ctx.move_to(84, -36)
            ctx.curve_to(110, -70 - 12 * sy, 130, -70 - 26 * sy, 146, -58 - 36 * sy)
        trazo(ctx, INK, 6)
        bola(ctx, 66, -8, 46, col, 9)
        carita(ctx, 74, -14, 40, .72, ojos=cara[0], boca=cara[1], look=(.6, .2), dy_boca=26)
        if extra:
            extra(ctx)


# ------------------------------------------------------------------ el cuarto
def cuarto(ctx):
    degrade(ctx, 0, 0, W, 1250, "#0E1638", "#1C2A63", "#2C3D85")
    for x in range(0, W, 90):
        linea(ctx, [(x, 0), (x, 1250)], "#172352", 6)
    caja(ctx, 390, 200, 300, 380, "#3B4A93", 10, 13)
    degrade(ctx, 412, 222, 256, 336, "#0A0F2C", "#26357A")
    for (x, y, r) in azar(16, (424, 656), (232, 540), (2, 5), semilla=2):
        bola(ctx, x, y, r, "#FFFFFF", .01)
    bola(ctx, 600, 300, 40, "#F4F1DE", 5)
    linea(ctx, [(540, 200), (540, 580)], "#3B4A93", 13)
    linea(ctx, [(390, 390), (690, 390)], "#3B4A93", 13)
    degrade(ctx, 0, 1250, W, 670, "#243067", "#0D132F")
    caja(ctx, 462, 1010, 156, 260, "#4A3B7A", 12, 11)
    bola(ctx, 540, 1130, 11, "#FFD23F", 4)


def cama_f(ctx, x, L, t, despierto=0.0, manta="#FF3D8B", ojos_=None, boca="o", brazos=None, ronchas=0):
    """Cama vista de frente: cabecera arriba, persona acostada mirando al techo."""
    caja(ctx, x - 215, 640, 430, 330, "#6B4F9E", 40, 12)
    caja(ctx, x - 195, 800, 390, 200, "#FFFFFF", 60, 10)
    y = 1190 - 120 * despierto
    persona(ctx, x, y, 1.18, L, md=brazos[0] if brazos else (88, 20), mi=brazos[1] if brazos else (-88, 20), ojos=ojos_ or "closed", boca=boca, cabeza=0 if brazos else .08 * sin(t * 1.4 + x))
    if ronchas:
        for k, (dx, dy) in enumerate(((-46, -300), (40, -318), (56, -232), (-60, -226), (4, -340), (-24, -204), (30, -196))):
            if k < ronchas:
                bola(ctx, x + dx * 1.18, y + dy * 1.18, 17, "#FF4D4D", 4)
                bola(ctx, x + dx * 1.18, y + dy * 1.18, 6, "#FFD0D0", .01)
    top = 1060
    ctx.move_to(x - 225, top)
    for k in range(1, 9):
        ctx.line_to(x - 225 + k * 56.25, top + 9 * sin(k * 2 + t * 1.6))
    ctx.line_to(x + 225, 1400)
    ctx.curve_to(x + 80, 1420, x - 80, 1420, x - 225, 1400)
    ctx.close_path()
    rellena(ctx, hx(manta), 12)
    for k in range(3):
        linea(ctx, [(x - 210, top + 80 + k * 90), (x + 210, top + 80 + k * 90)], BLANCO, 12, .35)
    for sx in (-1, 1):
        caja(ctx, x + sx * 205 - 18, 1330, 36, 120, "#6B4F9E", 10, 9)


XA, XB = 262, 818


def enjambre(ctx, u, n=15, a=1.0):
    for k in range(n):
        w_ = S.per(1.5 + .5 * (k % 4))
        r = 110 + 24 * (k % 6)
        ang = u * w_ * (1 if k % 2 else -1) + k * 1.7
        x, y = XA + r * 1.35 * cos(ang), 830 + r * .85 * sin(ang) + 14 * sin(u * S.per(6) + k)
        g = 1 if x < XA else -1
        mosquito(ctx, x, y, .30 + .03 * (k % 4), u + k * .3, g, .25, ("open", "grin"))


def d_noche(ctx, u):
    tm = b(0, "mismo")
    fijo(ctx, "cuarto", cuarto)
    cama_f(ctx, XA, ELE, u, manta="#FF8A3D", ojos_="closed", boca="o" if sin(u * S.per(1.6)) > 0 else "smile")
    cama_f(ctx, XB, OTRO, u + 1, manta="#5B8DEF", boca="o" if sin(u * S.per(1.6) + 2) > 0 else "smile")
    for j, x in enumerate((XA, XB)):
        for k in range(2):
            q = (u * S.per(.5) / TAU * 3 + k / 2 + j * .25) % 1
            texto(ctx, "z", x + 100 + 70 * q, 760 - 190 * q, 54 + 40 * q, alpha=(1 - q) * .8)
    # olor que solo sale de uno
    for k in range(3):
        voluta(ctx, XA - 60 + k * 60, 760, 330, u * 1.0, NEON, 34, .55, amp=36, fase=k * 2)
    enjambre(ctx, u)
    # uno enorme cruza pegado a la cámara
    q = (u + .35) / 1.9
    if -.0 < q < 1:
        mosquito(ctx, lerp(1000, -420, ease(q, "inout")), 1080 + 120 * sin(q * 7), 2.5, u, -1, -.12, ("open", "grin"))
    kartel(ctx, "MISMO CUARTO", 540, 140, 80, u, tm - .1, box=hx(AZ))


# ------------------------------------------------------------------ a la mañana
def maniana(ctx):
    degrade(ctx, 0, 0, W, 1250, "#FFE9B8", "#FFF7E3")
    for x in range(0, W, 90):
        linea(ctx, [(x, 0), (x, 1250)], "#FBDDA0", 6)
    caja(ctx, 390, 200, 300, 380, "#FFFFFF", 10, 13)
    degrade(ctx, 412, 222, 256, 336, "#7FD3FF", "#DFF6FF")
    bola(ctx, 600, 300, 44, "#FFD23F", 5)
    linea(ctx, [(540, 200), (540, 580)], "#FFFFFF", 13, borde=3)
    linea(ctx, [(390, 390), (690, 390)], "#FFFFFF", 13, borde=3)
    ctx.move_to(420, 580)
    ctx.line_to(680, 580)
    ctx.line_to(1000, 1500)
    ctx.line_to(240, 1500)
    ctx.close_path()
    ctx.set_source_rgba(1, .95, .6, .35)
    ctx.fill()
    degrade(ctx, 0, 1250, W, 670, "#D9A066", "#8A5A2E")
    caja(ctx, 462, 1010, 156, 260, "#C98B5B", 12, 11)


def d_maniana(ctx, t):
    fijo(ctx, "maniana", maniana)
    tp, tn = b(1, "picaduras"), b(1, "ninguna")
    f = t * 17
    n = int(clamp((t - b(1, "llena") + .1) / .09, 0, 7))
    cama_f(ctx, XA, ELE, t, 1, "#FF8A3D", "wide" if t < tp else "closed", "wavy", ((60 + 10 * sin(f), -214 + 14 * cos(f)), (-62 + 10 * cos(f), -120 + 12 * sin(f))), n)
    e = prog(t, tn - .4, .3)
    cama_f(ctx, XB, OTRO, t, 1, "#5B8DEF", "happy" if e > .3 else "open", "grin" if e > .3 else "smile", ((lerp(88, 116, e), lerp(0, -230, e)), (lerp(-88, -116, e), lerp(0, -230, e))))
    kartel(ctx, "7 PICADURAS", XA, 420, 62, t, tp - .1, box=hx("#FF4D4D"), fg=BLANCO, rot=-3)
    kartel(ctx, "0", XB, 420, 130, t, tn - .1, box=hx(NEON), rot=3)
    if n and t < tp + .8:
        for k in range(4):
            a = t * 20 + k
            linea(ctx, [(XA + 150 + 20 * sin(a), 800 + k * 30), (XA + 190 + 20 * sin(a), 790 + k * 30)], "#FF4D4D", 8)


# ------------------------------------------------------------------ "tiene la sangre dulce"
def d_dulce(ctx, t):
    td, ts = b(2, "dicen"), b(2, "sangre")
    degrade(ctx, 0, 0, W, 1300, "#FF9CC2", "#FFD6E5")
    for k in range(12):
        a = k * TAU / 12 + t * .2
        ctx.move_to(540, 800)
        ctx.arc(540, 800, 1600, a, a + pi / 12)
        ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, .28)
    ctx.fill()
    degrade(ctx, 0, 1290, W, 630, "#C2477F", "#6E1F47")
    f = t * 15
    persona(ctx, 540, 1130, 1.4, ELE, md=(56 + 10 * sin(f), -120 + 12 * cos(f)), mi=(-60 + 8 * cos(f), -210), ojos="open", mira=(sin(t * 3), 0), ceja="worried", boca="flat")
    for k, (dx, dy) in enumerate(((-46, -300), (40, -318), (56, -232), (-60, -226), (4, -340))):
        bola(ctx, 540 + dx * 1.4, 1130 + dy * 1.4, 18, "#FF4D4D", 4)
    G = (look(peinado="rodete", pelo="#E3E3EA", remera="#7B5EA7", vestido=True, lentes=True), look(remera="#2A9D8F", pelo="#555", peinado="calvo", barba="#555", panza=14),
         look(peinado="largo", pelo="#C0632B", remera="#F4A261", vestido=True))
    for k, (L, x, s_) in enumerate(zip(G, (170, 915, 930), (1.05, 1.1, .8))):
        if k == 2:
            continue
        t0 = td - .15 + k * .25
        ha = sin(t * 23 + k * 2) > 0
        persona(ctx, x, 1180, s_, L, md=(96, -90 + 10 * sin(t * 8 + k)) if k == 0 else (84, 0), mi=(-96, -90 + 10 * sin(t * 8 + k)) if k == 1 else (-84, 0), cara=.6 if k == 0 else -.6, ojos="open", boca="o" if ha else "smile", mira=(1 - 2 * k, 0))
        if t > t0:
            with en(ctx, (250, 830)[k], (590, 420)[k], pop(t, t0), (-.05, .05)[k]):
                caja(ctx, -230, -70, 460, 140, "#FFFFFF", 60, 10)
                texto(ctx, "¡SANGRE DULCE!", 0, 0, 56, fill=INK, stroke=None)
    if t > ts - .1:                      # la gota con caramelos
        with en(ctx, 540, 250, 1.1 * pop(t, ts - .1), .06 * sin(t * 5)):
            ctx.move_to(0, -130)
            ctx.curve_to(60, -40, 100, 10, 96, 50)
            ctx.arc(0, 44, 96, 0, pi)
            ctx.curve_to(-100, 10, -60, -40, 0, -130)
            ctx.close_path()
            rellena(ctx, hx("#E63946"), 10)
            for (dx, dy, c) in ((-40, 40, "#FFD23F"), (30, 70, "#7CF5D6"), (34, 6, "#FFFFFF"), (-20, 92, "#FF9EC7")):
                bola(ctx, dx, dy, 18, c, 5)
                poli(ctx, [(dx - 18, dy), (dx - 34, dy - 12), (dx - 34, dy + 12)], c, 4)
                poli(ctx, [(dx + 18, dy), (dx + 34, dy - 12), (dx + 34, dy + 12)], c, 4)
        if t > b(2, "dulce") + .1:
            signo(ctx, "?", 760, 200, 210, t, b(2, "dulce") + .1, col=hx("#FFFFFF"))


# ------------------------------------------------------------------ la transmisión
def zocalo(ctx, t, t0, izq, der, y=1330, col=MAG):
    """Zócalo de transmisión deportiva."""
    e = prog(t, t0, .3, "out")
    if e <= 0:
        return
    ctx.save()
    ctx.rectangle(0, y - 80, W, 160)
    ctx.clip()
    x = lerp(-1100, 0, e)
    poli(ctx, [(x + 40, y - 50), (x + 330, y - 50), (x + 300, y + 50), (x + 10, y + 50)], col, 8)
    poli(ctx, [(x + 330, y - 50), (x + 1050, y - 50), (x + 1020, y + 50), (x + 300, y + 50)], "#10183F", 8)
    texto(ctx, izq, x + 172, y, 56, stroke=None)
    texto(ctx, der, x + 672, y, 54, fill=hx(NEON), stroke=None)
    ctx.restore()


CIENT = look(peinado="largo", pelo="#6B3E26", remera="#FFFFFF", manga="larga", guardapolvo=True, lentes=True)


def estudio(ctx):
    degrade(ctx, 0, 0, W, 1290, "#0B1033", "#24327A")
    for k in range(9):
        ctx.move_to(k * 160 - 200, 0)
        ctx.line_to(k * 160 - 120, 0)
        ctx.line_to(k * 160 + 260, 1290)
        ctx.line_to(k * 160 + 180, 1290)
        ctx.close_path()
    ctx.set_source_rgba(.35, .5, 1, .12)
    ctx.fill()
    degrade(ctx, 0, 1290, W, 630, "#1A245C", "#070A1F")


def d_ciencia(ctx, t):
    fijo(ctx, "estudio", estudio)
    te = b(3, "elegidos")
    for k in range(5):                   # candidatos con reflector
        L = (ELE, OTRO, look(peinado="largo", remera="#5CFF9D", pelo="#E9C46A"), look(peinado="calvo", remera="#B388EB", pelo="#AAA"), look(peinado="rodete", remera="#FFD23F", pelo="#22222A"))[k]
        x = 150 + k * 195
        el = 1 if (k == 0 and t > te - .1) else 0
        luzn = (int(t * 7) % 5 == k) if t < te - .1 else el
        if luzn:
            ctx.move_to(x - 40, -10)
            ctx.line_to(x + 40, -10)
            ctx.line_to(x + 150, 1000)
            ctx.line_to(x - 150, 1000)
            ctx.close_path()
            ctx.set_source_rgba(1, 1, .7, .4)
            ctx.fill()
        persona(ctx, x, 830 - (14 * abs(sin(t * 9)) if el else 0), .78, L, ojos="wide" if luzn else pestanea(t, fase=k), boca="o" if el else "flat", mira=(0, -.5))
    persona(ctx, 540, 1230, 1.35, CIENT, md=(110, -110 + 14 * sin(t * 5)), mi=(-60, -60), ojos=pestanea(t), boca="o" if sin(t * 21) > 0 else "smile",
            en_mano=lambda c, k: (caja(c, -46, -70, 92, 118, "#FFFFFF", 8, 7), linea(c, [(-24, -36), (24, -36)], "#8D99AE", 7), linea(c, [(-24, -10), (24, -10)], "#8D99AE", 7)) if k == "i" else None)
    kartel(ctx, "¿HAY ELEGIDOS?", 540, 230, 96, t, te - .15, box=hx("#FFD23F"), rot=-2)


def media(ctx, x, y, s, t=0.0, num=None, col="#D9A98A", cara=None, rot=0.0):
    """Media de nylon colgada, con número."""
    with en(ctx, x, y, s, rot):
        ctx.move_to(-46, -170)
        ctx.line_to(46, -170)
        ctx.curve_to(52, -60, 48, 20, 70, 60)
        ctx.curve_to(110, 80, 150, 90, 146, 130)
        ctx.curve_to(140, 170, 30, 170, -16, 146)
        ctx.curve_to(-60, 110, -50, 0, -46, -170)
        ctx.close_path()
        rellena(ctx, hx(col), 10)
        caja(ctx, -54, -190, 108, 40, tuple(v * .8 for v in hx(col)), 8, 8)
        if num:
            bola(ctx, 0, -70, 42, "#FFFFFF", 6)
            texto(ctx, str(num), 0, -68, 50, fill=INK, stroke=None)
        if cara:
            carita(ctx, 6, 20, 46, .7, ojos=cara[0], boca=cara[1], dy_boca=28)


def d_64(ctx, t):
    t64, tme, t6 = b(4, "64"), b(4, "media"), b(4, "6")
    fijo(ctx, "estudio", estudio)
    pieles = ("#F2BE94", "#8D5A3B", "#F6CFAE", "#A9714B", "#6F4A32")
    for j in range(8):
        for i in range(8):
            k = j * 8 + i
            x, y = 90 + i * 129, 330 + j * 118
            e = pop(t, b(4) - .05 + (i + j) * (t64 - b(4)) / 15, .22)
            if e <= 0:
                continue
            with en(ctx, x, y, e):
                caja(ctx, -59, -54, 118, 108, ("#2F4BB5", "#3A2F8F", "#1F6F8F")[(i + 2 * j) % 3], 12, 5)
            with en(ctx, x, y, e):       # cada uno saluda con el brazo de la media
                rrect(ctx, -56, -51, 112, 102, 10)
                ctx.clip()
                L = look(piel=pieles[k * 7 % 5], pelo=("#33261F", "#C0632B", "#E9C46A", "#1B1B1B", "#DDDDDD")[k * 3 % 5], peinado=("corto", "largo", "rulos", "rodete", "calvo")[k * 7 % 5],
                         remera=("#FF8A3D", "#5CFF9D", "#FFD23F", "#FF3D8B", "#35C8FF")[k * 2 % 5])
                m = prog(t, tme - .15 + (i + j) * .03, .3, "out")
                persona(ctx, -12, 96, .40, L, md=(112, -196 + 16 * sin(t * 6 + k)), ojos=pestanea(t, fase=k * .4), boca="grin" if k % 3 else "smile",
                        en_mano=lambda c, q, m=m: caja(c, -26, 4, 50, 78, "#F0D2B8", 10, 7) if q == "d" and m > .5 else None)
    kartel(ctx, "64 PERSONAS", 540, 210, 96, t, t64 - .15, t1=t6 - .3, box=hx(NEON))
    if t > t6 - .3:
        h = 6 * prog(t, t6 - .25, .6)
        with en(ctx, 540, 740, 1.15 * pop(t, t6 - .3)):
            bola(ctx, 0, 0, 230, "#FFFFFF", 18)
            for k in range(12):
                a = k * TAU / 12
                linea(ctx, [(176 * cos(a), 176 * sin(a)), (202 * cos(a), 202 * sin(a))], INK, 11)
            ctx.move_to(0, 0)
            ctx.arc(0, 0, 164, -pi / 2, -pi / 2 + h * TAU / 12)
            ctx.close_path()
            ctx.set_source_rgba(*hx(MAG), .55)
            ctx.fill()
            a = h * TAU
            linea(ctx, [(0, 0), (150 * sin(a), -150 * cos(a))], INK, 13)
            a = h * TAU / 12
            linea(ctx, [(0, 0), (100 * sin(a), -100 * cos(a))], INK, 20)
            bola(ctx, 0, 0, 18, MAG, 5)
        kartel(ctx, "%d HORAS" % max(1, round(h)) if h > 1.4 else "1 HORA", 540, 1090, 100, t, t6 - .2, box=hx(MAG), fg=BLANCO)


def estadio(ctx):
    degrade(ctx, 0, 0, W, H, "#050817", "#141C4A", "#0A3D2A")
    for x in (90, 380, 700, 990):
        caja(ctx, x - 66, 60, 132, 70, "#E9F1FF", 8, 8)
        ctx.move_to(x - 50, 130)
        ctx.line_to(x + 50, 130)
        ctx.line_to(x + 330 * (1 if x < 540 else -1) + 260, 1300)
        ctx.line_to(x + 330 * (1 if x < 540 else -1) - 260, 1300)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, .85, .10)
        ctx.fill()
    for j in range(5):
        for i in range(16):
            x, y = 34 + i * 68 + (34 if j % 2 else 0), 420 + j * 58
            elipse(ctx, x, y, 25, 25)
            rellena(ctx, hx(("#5A6178", "#6D7590", "#4A5068")[(i + j) % 3]), 5)
            for sx in (-1, 1):
                bola(ctx, x + sx * 9, y - 4, 8, "#FFFFFF", 2)
                bola(ctx, x + sx * 9, y - 3, 3, INK, .01)
                linea(ctx, [(x + sx * 8, y - 24), (x + sx * 16, y - 42)], INK, 4)
    caja(ctx, -20, 710, W + 40, 60, "#FF3D8B", 2, 9)
    texto(ctx, "COPA MOSQUITO    COPA MOSQUITO    COPA MOSQUITO", 540, 740, 44, stroke=None)
    degrade(ctx, 0, 770, W, 1150, "#1FA35B", "#0C4F2B")
    linea(ctx, [(540, 770), (540, 1920)], "#FFFFFF", 9, .7)
    ctx.arc(540, 1130, 190, 0, TAU)
    trazo(ctx, BLANCO, 9, .7)


def d_torneo(ctx, t):
    fijo(ctx, "estadio", estadio)
    tt = b(5, "torneo")
    dur = b(6) - b(5)
    r = int(clamp((t - b(5)) / dur * 3, 0, 2))          # tres rondas
    tr = b(5) + r * dur / 3
    pares = ((12, 47), (33, 8), (33, 51))[r]
    q = t - tr
    gana = 1 if r == 0 else 0
    for k in range(2):
        x = 270 + k * 540
        e = prog(q, 0, .22, "out")
        media(ctx, lerp(-200 if k == 0 else 1280, x, e), 1130, 1.35, t, pares[k], ("#E8B08A", "#C98F6A")[k], ("open", "smile") if q < dur / 3 - .5 else (("happy", "grin") if k == gana else ("closed", "wavy")), .08 * sin(t * 6 + k))
    v = prog(q, .25, dur / 3 - .35)
    for k in range(18):                  # la tribuna se tira a uno
        f = (k * .618) % 1
        tx = 270 + gana * 540
        if k in (4, 11, 16):
            tx = 270 + (1 - gana) * 540
        x0, y0 = 540 + (f - .5) * 900, 560
        x = lerp(x0, tx + 120 * cos(k * 2.1 + t * 3), v)
        y = lerp(y0, 1080 + 150 * sin(k * 1.3 + t * 4), v)
        mosquito(ctx, x, y, .30, t + k, 1 if tx > x else -1, .3 * (1 - v), ("open", "grin"))
    texto(ctx, "VS", 540, 1130, 130, fill=hx("#FFD23F"), sw=14)
    # tablero
    caja(ctx, 200, 170, 680, 190, "#050817", 20, 12)
    texto(ctx, "%d" % pares[0], 330, 268, 120, fill=hx(NEON), stroke=None)
    texto(ctx, "%d" % pares[1], 750, 268, 120, fill=hx(AZ), stroke=None)
    texto(ctx, ("RONDA 1", "SEMIFINAL", "FINAL")[r], 540, 268, 46, stroke=None)
    if t > tt - .1:
        zocalo(ctx, t, tt - .1, "EN VIVO", "TORNEO DE MEDIAS", 1395)


def d_podio(ctx, t):
    fijo(ctx, "estadio", estadio)
    t33 = b(6, "33")
    for k in range(14):
        a = k * TAU / 14 + t * .4
        ctx.move_to(540, 760)
        ctx.arc(540, 760, 1500, a, a + pi / 14)
        ctx.close_path()
    ctx.set_source_rgba(1, .85, .2, .25)
    ctx.fill()
    for x, h_, n, c in ((230, 170, 2, "#CED4DA"), (850, 120, 3, "#C98F5A"), (540, 280, 1, "#FFD23F")):
        caja(ctx, x - 160, 1390 - h_, 320, h_ + 20, c, 10, 12)
        texto(ctx, str(n), x, 1390 - h_ / 2, 100, sw=10)
    media(ctx, 215, 1080, .85, t, 12, "#C98F6A", ("closed", "flat"))
    media(ctx, 835, 1130, .85, t, 51, "#C98F6A", ("closed", "flat"))
    e = prog(t, b(6) + .05, .35, "out")
    y = lerp(100, 860, e) - 24 * abs(sin(t * 7))
    luz(ctx, 540, y, 380, "#FFE98A", .8)
    media(ctx, 520, y, 1.45, t, 33 if t > t33 - .15 else "?", "#F2B48C", ("happy", "grin"), .06 * sin(t * 5))
    with en(ctx, 520, y - 330, 1):       # corona
        poli(ctx, [(-90, 40), (-100, -50), (-46, -8), (0, -78), (46, -8), (100, -50), (90, 40)], "#FFD23F", 10)
        for dx in (-46, 0, 46):
            bola(ctx, dx, 14, 10, MAG, 4)
    for (x, f, v, c) in azar(46, (0, W), (0, 1), (.35, .8), (0, 4), semilla=4):
        yy = 1500 * ((t * v + f) % 1)
        with en(ctx, x, yy, 1, t * 6 + f * 9):
            caja(ctx, -13, -8, 26, 16, (NEON, MAG, AZ, "#FFD23F")[int(c) % 4], 3, 4)
    if t > t33 - .15:
        with en(ctx, 540, 260, pop(t, t33 - .15, .2), -.04):
            texto(ctx, "N.º 33", 0, 0, 200, fill=hx("#FFD23F"), sw=18)


def d_cien(ctx, t):
    t100, tu = b(7, "100"), b(7, "ultima")
    fijo(ctx, "estudio", estudio)
    linea(ctx, [(540, 380), (540, 1290)], "#FFFFFF", 8, .5)
    media(ctx, 260, 1080, 1.3, t, 33, "#F2B48C", ("happy", "grin"))
    n = int(100 * prog(t, t100 - .5, .9)) + 1
    for k in range(min(n, 100)):
        a = k * 2.399
        r = 60 + 17 * math.sqrt(k) * 1.15
        x, y = 262 + r * cos(a + t * .9), 900 + r * 1.55 * sin(a + t * .9)
        if x < 520:
            mosquito(ctx, x, y, .15, t + k * .2, 1 if cos(a + t * .9) < 0 else -1)
    e = prog(t, tu - .35, .3, "out")
    media(ctx, lerp(1350, 800, e), 1080, 1.3, t, 19, "#A98A7A", ("closed", "wavy"))
    if e > .5:
        mosquito(ctx, 800 + 130 * cos(t * 3), 820 + 40 * sin(t * 5), .26, t, 1 if sin(t * 3) < 0 else -1, 0, ("closed", "flat"))
    kartel(ctx, "×%d" % min(n, 100), 262, 250, 170, t, t100 - .5, box=hx(NEON))
    kartel(ctx, "×1", 810, 250, 130, t, tu - .2, box=hx("#8D99AE"))


def d_anios(ctx, t):
    fijo(ctx, "estadio", estadio)
    ctx.set_source_rgba(.02, .03, .1, .45)
    ctx.paint()
    ta, tm = b(8, "anos"), b(8, "mismos")
    n = 1 + int(clamp((t - b(8) - .2) / (ta + .5 - b(8)) * 3, 0, 2))
    ph = ((t - b(8) - .2) / (ta + .5 - b(8)) * 3) % 1 if t < ta + .5 else 1
    with en(ctx, 540, 460, 1.25):        # almanaque
        caja(ctx, -210, -190, 420, 400, "#FFFFFF", 24, 12)
        caja(ctx, -210, -190, 420, 110, MAG, 24, 12)
        for dx in (-120, 120):
            linea(ctx, [(dx, -220), (dx, -160)], "#CED4DA", 22, borde=6)
        texto(ctx, "AÑO", 0, -134, 80, stroke=None)
        texto(ctx, str(n), 0, 66, 220, fill=INK, stroke=None)
        if ph < .35 and n > 1:
            with alfa(ctx, 1 - ph / .35):
                with en(ctx, 60 * ph, -60 - 500 * ph, 1, .8 * ph):
                    caja(ctx, -200, -70, 400, 270, "#F1F3F8", 14, 9)
                    texto(ctx, str(n - 1), 0, 66, 200, fill=INK, stroke=None)
    for k, (x, num, h_) in enumerate(((230, 12, 90), (540, 33, 160), (850, 51, 60))):
        caja(ctx, x - 150, 1400 - h_, 300, h_ + 20, ("#CED4DA", "#FFD23F", "#C98F5A")[k], 8, 11)
        sal = 50 * max(0, sin(pi * clamp(ph / .4))) if n > 1 or ph > 0 else 0
        media(ctx, x, 1400 - h_ - 175 - sal, .92, t, num, "#F2B48C" if k == 1 else "#C98F6A", ("happy", "grin"))
    kartel(ctx, "LOS MISMOS", 540, 850, 100, t, tm - .15, box=hx(NEON), rot=-3)


# ------------------------------------------------------------------ solo olor; la piel por dentro
def d_olor(ctx, t):
    ts, to = b(9, "sangre"), b(9, "olor")
    degrade(ctx, 0, 0, W, H, "#0B1033", "#1B1147")
    media(ctx, 520, 1060, 1.9, t, 33, "#F2B48C", ("open", "smile"))
    if t > ts - .15:
        k = sale(t, to - .2, .2)
        with en(ctx, 540, 430, 1.5 * pop(t, ts - .15) * k + 1e-3):
            ctx.move_to(0, -120)
            ctx.curve_to(56, -36, 90, 10, 86, 46)
            ctx.arc(0, 40, 86, 0, pi)
            ctx.curve_to(-90, 10, -56, -36, 0, -120)
            ctx.close_path()
            rellena(ctx, hx("#E63946"), 9)
        if t < to:
            cruz_roja(ctx, 540, 440, 1.3 * pop(t, ts + .08, .2) * k if t > ts + .08 else 0)
    a = prog(t, to - .25, .3)
    for k in range(7):
        q = (t * .45 + k / 7) % 1
        voluta(ctx, 330 + k * 66, 820 - 120 * q, 640, t + k, (NEON, MAG)[k % 2], 54, a * sin(pi * q), amp=60, fase=k)
    kartel(ctx, "SOLO OLOR", 540, 250, 120, t, to - .15, box=hx(NEON))


TGR, TBA, TPE = b(10, "grasas"), b(10, "bacterias"), b(10, "personal")


def corte_piel(ctx):
    degrade(ctx, 0, 0, W, 760, "#141B4A", "#2D2A75")
    degrade(ctx, 0, 760, W, 1160, "#F2B48C", "#E08A6A", "#B8505A")
    for x in (180, 540, 900):            # poros
        ctx.move_to(x - 74, 756)
        ctx.curve_to(x - 40, 900, x - 60, 1080, x - 110, 1190)
        ctx.curve_to(x - 60, 1310, x + 60, 1310, x + 110, 1190)
        ctx.curve_to(x + 60, 1080, x + 40, 900, x + 74, 756)
        ctx.close_path()
        rellena(ctx, hx("#FFD9B8"), 11)
    ctx.move_to(0, 760)
    for k in range(3):
        x = 180 + k * 360
        ctx.line_to(x - 74, 760)
        ctx.move_to(x + 74, 760)
    ctx.line_to(W, 760)
    trazo(ctx, INK, 13)


def grasa(ctx, x, y, r, t):
    bola(ctx, x, y, r, "#FFE08A", 6, r * (1 + .06 * sin(t * 6 + x)))
    bola(ctx, x - r * .35, y - r * .35, r * .22, "#FFFFFF", .01)


def d_piel(ctx, t):
    fijo(ctx, "piel", corte_piel)
    pr = prog(t, TGR - 1.2, 1.4)
    for k, x in enumerate((180, 540, 900)):
        for j in range(5):               # la grasa sube por el poro y desborda
            q = (t * .42 + j / 5 + k * .13) % 1
            y = lerp(1230, 700, q)
            grasa(ctx, x + 22 * sin(j * 2 + t * 2) * (1 - q), y, lerp(46, 34, q) * (.55 + .45 * pr), t)
        if pr > .2:
            for j in range(4):
                grasa(ctx, x + (j - 1.5) * 66, 742 - 10 * abs(sin(t * 3 + j)), 34 * pr, t + j)
    if t < TBA - .3:
        grasa(ctx, 540, 470, 150 * pop(t, b(10, "ciertas") - .1), t)
        if t > b(10, "ciertas") + .1:
            carita(ctx, 540, 460, 100, 1.4, ojos="happy", boca="grin")
        kartel(ctx, "MÁS GRASAS", 540, 210, 104, t, TGR - .15, box=hx("#FFE08A"))
        return
    for k in range(6):                   # bacterias que comen grasa y soplan olor
        e = pop(t, TBA - .2 + k * .08)
        x = 110 + k * 172
        y = 650 - 26 * abs(sin(t * 4 + k))
        mast = sin(t * 14 + k) > 0
        with en(ctx, x, y, 1.0 * e, .1 * sin(t * 3 + k)):
            for j in range(6):
                a = pi * .1 + j * pi * .16
                linea(ctx, [(60 * cos(a), 34 * sin(a)), (92 * cos(a + .1 * sin(t * 9 + j)), 66 * sin(a))], ("#4DB6E8", "#9B7BEA")[k % 2], 11, borde=4)
            rrect(ctx, -82, -48, 164, 96, 48)
            rellena(ctx, hx(("#6FD0FF", "#B79CFF")[k % 2]), 9)
            carita(ctx, 0, -10, 56, .85, ojos="happy" if mast else "open", boca="o" if mast else "grin")
        a = prog(t, b(10, "convierten") - .15, .4)
        q = (t * .5 + k * .17) % 1
        voluta(ctx, x, 590 - 60 * q, 420, t + k, (NEON, MAG)[k % 2], 40, a * sin(pi * q), amp=40, fase=k)
    if t > TPE - .5:                     # frasco de perfume propio
        with en(ctx, 540, 330, 1.15 * pop(t, TPE - .5), .04 * sin(t * 4)):
            luz(ctx, 0, 40, 320, NEON, .6)
            caja(ctx, -110, -50, 220, 210, NEON, 26, 12)
            caja(ctx, -36, -96, 72, 52, "#FFFFFF", 6, 9)
            caja(ctx, -56, -142, 112, 52, "#FFD23F", 12, 9)
            texto(ctx, "TU", 0, 22, 74, fill=INK, stroke=None)
            texto(ctx, "OLOR", 0, 98, 74, fill=INK, stroke=None)
    else:
        kartel(ctx, "BACTERIAS", 540, 260, 104, t, TBA - .15, t1=TPE - .6, box=hx("#6FD0FF"))


def d_nosientes(ctx, t):
    degrade(ctx, 0, 0, W, 1300, "#3557C9", "#7FB2FF")
    degrade(ctx, 0, 1300, W, 620, "#1E2F7A", "#0D1539")
    f = sin(t * 9)
    persona(ctx, 540, 1110, 1.7, ELE, md=(70, -262), mi=(-88, 0), cabeza=.24 + .04 * f, cara=.7, ojos="closed", boca="flat" if f > 0 else "smile", ceja="worried")
    for k in range(4):
        voluta(ctx, 640 + 30 * k, 900, 420, t + k, NEON, 30, .28, amp=40, fase=k * 2)
    kartel(ctx, "¿OLOR? NADA", 540, 250, 104, t, b(11, "sientes") - .15, box=BLANCO)


# ------------------------------------------------------------------ con ojos de mosquito
def negro(ctx):
    degrade(ctx, 0, 0, W, H, "#020309", "#070C24", "#03050F")
    for (x, y, r) in azar(50, (0, W), (0, 900), (1.5, 4), semilla=8):
        bola(ctx, x, y, r, "#6F7FC0", .01)
    for k in range(7):
        h_ = 160 + 90 * (k * 3 % 4)
        caja(ctx, k * 170 - 40, 1420 - h_, 150, h_ + 500, "#0A1030", 4, 5)


def cartel_neon(ctx, x, y, t, on=1.0, s=1.0):
    par = on * (1 if (t * 9) % 11 > .5 else .35)
    with en(ctx, x, y, s):
        luz(ctx, 0, 0, 640, MAG, .55 * par)
        caja(ctx, -340, -170, 680, 340, "#0A0720", 40, 14)
        for (d_, c) in ((22, MAG), (44, AZ)):
            rrect(ctx, -340 + d_, -170 + d_, 680 - 2 * d_, 340 - 2 * d_, 28)
            trazo(ctx, tuple(lerp(.18, v, par) for v in hx(c)), 10)
        texto(ctx, "RICO AQUÍ", 0, 0, 116, fill=tuple(lerp(.25, v, par) for v in hx(NEON)), stroke=None)
        for k in range(3):               # flecha que corre hacia abajo
            p = 1 if (int(t * 6) - k) % 3 == 0 else .3
            yy = 215 + k * 64
            poli(ctx, [(-70, yy), (0, yy + 50), (70, yy), (70, yy + 26), (0, yy + 78), (-70, yy + 26)], tuple(lerp(.12, v, p * on) for v in hx("#FFD23F")), 6)


def d_neon(ctx, t):
    tc = b(12, "cartel")
    fijo(ctx, "negro", negro)
    e = prog(t, tc - .2, .2)
    ap = e * (1 if t > tc + .25 or sin(t * 50) > 0 else .2)
    cama_ = 1290
    caja(ctx, 200, cama_, 680, 120, "#1A2350", 24, 11)
    persona(ctx, 610, cama_ - 40, 1.0, ELE, rot=-pi / 2, md=(60, 0), mi=(-60, 0), ojos="closed", boca="o" if sin(t * 3) > 0 else "smile")
    caja(ctx, 480, cama_ - 90, 400, 150, "#FF8A3D", 40, 11)
    cartel_neon(ctx, 540, 520, t, ap, 1.05)
    for k in range(16):                  # vienen de toda la ciudad
        a = k * TAU / 16
        q = clamp((t - tc + .1 - (k % 5) * .12) / 1.6)
        r = lerp(1100, 330 + 50 * (k % 3), ease(q, "out"))
        x, y = 540 + r * cos(a + t * .5), 700 + r * .9 * sin(a + t * .5)
        mosquito(ctx, x, y, .42, t + k, 1 if x < 540 else -1, .2, ("wide", "grin"))
    if t < tc - .15:                     # primer plano del mosquito que busca
        mosquito(ctx, 500 + 40 * sin(t * 3), 800 + 30 * sin(t * 5), 2.6, t, 1, -.05, ("open" if (t % 1.3) > .15 else "closed", "smile"))


def d_jabon(ctx, t):
    tj, tv = b(13, "jabon"), b(13, "vuelve")
    ctx.set_source_rgb(*hx("#BFEBFF"))
    ctx.paint()
    for x in range(0, W, 135):
        for y in range(0, 1350, 135):
            rrect(ctx, x + 6, y + 6, 123, 123, 8)
            ctx.set_source_rgb(*hx(("#A3DFF8", "#B3E6FB")[(x // 135 + y // 135) % 2]))
            ctx.fill()
    degrade(ctx, 0, 1350, W, 570, "#3E8FB0", "#1F4E63")
    on = 1 - .9 * prog(t, b(13) + .1, .5) + .9 * prog(t, tv - .1, .5)
    cartel_neon(ctx, 540, 330, t, on, .85)
    f = t * 13
    lava = t < tv - .1
    pel = {**ELE, "remera": "#F2BE94", "pantalon": "#3D7DFF"}
    persona(ctx, 540, 1130, 1.45, pel, md=(20 + 60 * sin(f), -120) if lava else (100, -40), mi=(-20 - 60 * sin(f), -80) if lava else (-100, -40), ojos="closed" if lava else "wide", boca="smile" if lava else "o",
            ceja=None if lava else "up", mira=(0, -1))
    esp = 1 - prog(t, tv - .1, .5)
    for (dx, dy, r, p) in azar(28, (-130, 130), (-250, 10), (20, 52), (0, 6), semilla=3):
        if esp > .02:
            ctx.arc(540 + dx + 6 * sin(t * 5 + p), 1130 + dy + 500 * (1 - esp) ** 2, r * esp, 0, TAU)
            ctx.set_source_rgba(1, 1, 1, .92)
            ctx.fill_preserve()
            trazo(ctx, hx("#7FB9D6"), 4)
    if t > tj - .2 and lava:
        with en(ctx, 830, 900, pop(t, tj - .2), .2 * sin(t * 6)):
            caja(ctx, -90, -55, 180, 110, "#FF9EC7", 40, 11)
            texto(ctx, "JABÓN", 0, 0, 46, stroke=None)
    if not lava:
        for k in range(5):
            q = (t * .7 + k / 5) % 1
            voluta(ctx, 380 + k * 80, 1000 - 90 * q, 380, t + k, NEON, 40, sin(pi * q) * prog(t, tv, .5), amp=40, fase=k)
        kartel(ctx, "Y VUELVE", 540, 1330, 96, t, tv - .05, box=hx(NEON))


# ------------------------------------------------------------------ esta noche
def d_sorteo(ctx, t):
    ta, ts = b(14, "apagues"), b(14, "sorteo")
    osc = prog(t, ta + .1, .12)
    if osc < .5:
        fijo(ctx, "cuartoluz", lambda c: (cuarto(c), c.set_source_rgba(1, .9, .6, .55), c.paint()))
        luz(ctx, 540, 120, 900, "#FFF3C4", .6)
    else:
        fijo(ctx, "cuarto", cuarto)
    cama_f(ctx, XA, ELE, t, .0, "#FF8A3D", "open" if osc < .5 else "closed", "smile")
    cama_f(ctx, XB, OTRO, t, .0, "#5B8DEF", "open" if osc < .5 else "closed", "smile")
    linea(ctx, [(540, 0), (540, 90)], "#8D99AE", 10)
    poli(ctx, [(450, 170), (630, 170), (590, 84), (490, 84)], "#FFD23F" if osc < .5 else "#4A4A6A", 10)
    # la perilla
    if t < ta + .6:
        with en(ctx, 900, 480, 1):
            caja(ctx, -70, -100, 140, 200, "#FFFFFF", 18, 11)
            caja(ctx, -30, -56 + 56 * osc, 60, 60, "#6BCB77" if osc < .5 else "#ADB5BD", 8, 8)
            e = prog(t, ta - .4, .35, "out") * (1 - prog(t, ta + .25, .25))
            with en(ctx, lerp(500, 90, e), 40, 1):
                caja(ctx, 0, -34, 500, 90, "#F2BE94", 40, 11)
                caja(ctx, -76, -30, 130, 44, "#F2BE94", 22, 9)
    if t > ts - .75:                     # bolillero con un solo nombre
        k = pop(t, ts - .75) * sale(t, TOTAL - .55, .15)
        with en(ctx, 540, 640, 1.0 * k + 1e-3):
            ctx.arc(0, 0, 200, 0, TAU)
            ctx.set_source_rgba(.8, .9, 1, .35)
            ctx.fill_preserve()
            trazo(ctx, INK, 13)
            for j in range(8):
                a = t * 4 + j * TAU / 8
                bola(ctx, 110 * cos(a), 100 * sin(a * 1.3), 48, "#FF8A3D", 7)
                carita(ctx, 110 * cos(a), 100 * sin(a * 1.3) - 6, 26, .42, ojos="wide", boca="o")
            caja(ctx, -120, 196, 240, 50, MAG, 10, 10)
        if t > ts:
            cruz_roja(ctx, 540, 640, 1.7 * pop(t, ts, .18) * sale(t, TOTAL - .55, .15))
    if osc > .5:
        a = prog(t, ta + .5, .8)
        for k in range(3):
            voluta(ctx, XA - 60 + k * 60, 760, 330, t - TOTAL, NEON, 34, .55 * a, amp=36, fase=k * 2)


def d_fin(ctx, t):
    d_noche(ctx, t - TOTAL)


S.ESCENAS = [
    (0.0, d_noche, "corte", 0),
    (b(1) - .1, d_maniana, "arriba", .4),
    (b(2) - .1, d_dulce, "iris", .4),
    (b(3) - .1, d_ciencia, "izq", .35),
    (b(4) - .1, d_64, "entra", .4),
    (b(5) - .1, d_torneo, "abajo", .35),
    (b(6) - .1, d_podio, "arriba", .35),
    (b(7) - .1, d_cien, "izq", .35),
    (b(8) - .1, d_anios, "abajo", .35),
    (b(9) - .1, d_olor, "iris", .35),
    (b(10) - .1, d_piel, "entra", .45),
    (b(11) - .1, d_nosientes, "sale", .35),
    (b(12) - .1, d_neon, "corte", 0),
    (b(13) - .1, d_jabon, "der", .35),
    (b(14) - .1, d_sorteo, "izq", .35),
    (TOTAL - .45, d_fin, "fundido", .22),
]


def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    def zum(t0, t1, v=.3):               # zumbido agudo de mosquito
        k = t0
        while k < t1:
            ev(k, "aleteo", v, d=.6)
            k += .5

    zum(0, b(1) - .3, .45)
    for e in S.ESCENAS[1:-1]:
        ev(e[0], "whoosh", .28)
    for k in range(7):
        ev(b(1, "llena") - .1 + k * .09, "pop", .35)
    ev(b(1, "ninguna") - .1, "ding", .4)
    ev(b(2, "dicen") - .15, "pop", .4)
    ev(b(2, "dicen") + .1, "pop", .4)
    ev(b(2, "sangre") - .1, "plop", .5)
    for k in range(8):
        ev(b(3) + k * (b(3, "elegidos") - b(3)) / 8, "tick", .3, f=1100, d=.04)
    ev(b(3, "elegidos") - .15, "golpe", .5)
    for k in range(12):
        ev(b(4) + k * (b(4, "64") - b(4)) / 12, "pop", .2)
    ev(b(4, "media") - .1, "whoosh_suave", .4)
    for k in range(6):
        ev(b(4, "6") - .15 + k * .14, "tick", .35, f=800, d=.04)
    dur = b(6) - b(5)
    for r in range(3):
        ev(b(5) + r * dur / 3, "clunk", .5)
        ev(b(5) + r * dur / 3 + .3, "aleteo", .4, d=.7)
    ev(b(6) + .3, "golpe", .7)
    ev(b(6, "33") - .15, "ding", .6)
    ev(b(7, "100") - .5, "subida", .4)
    ev(b(7, "100") - .3, "aleteo", .5, d=1.2)
    ev(b(8, "anos") - .3, "clic", .5)
    ev(b(8, "anos") + .2, "clic", .5)
    ev(b(8, "mismos") - .15, "golpe", .5)
    ev(b(9, "sangre") + .08, "clunk", .5)
    ev(b(9, "olor") - .2, "whoosh", .5)
    ev(TGR - .15, "plop", .5)
    for k in range(6):
        ev(TBA - .2 + k * .08, "pop", .3)
    ev(TPE - .5, "ding", .4)
    ev(b(12, "cartel") - .2, "chispa", .5)
    ev(b(12, "cartel") - .1, "zumbido", .4)
    zum(b(12, "cartel") + .2, b(13) - .3, .35)
    ev(b(13) + .1, "vertido", .4, d=1.2)
    ev(b(13, "vuelve") - .1, "chispa", .5)
    ev(b(14, "apagues") + .1, "clic", .9)
    ev(b(14, "sorteo"), "clunk", .6)
    zum(TOTAL - .6, TOTAL - .1, .45)
    return E


S.eventos = eventos

if __name__ == "__main__":
    S.main()
