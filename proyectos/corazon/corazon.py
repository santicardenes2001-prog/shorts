"""Short "¿Quién hace latir tu corazón?" — referencia: los 5 más vistos (21/12/2026).

El cerebro no le ordena al corazón que lata → ¿quién? él mismo → un grupito de células que se cargan como una batería
y disparan → la chispa recorre el corazón y bombea, 70 veces por minuto → el cerebro solo apura o frena (susto), no lo
enciende → el corazón donado late solo en una caja y viaja hasta otro pecho → "Porque, aunque nunca lo pienses," + loop.
"""
import math
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "cadena"))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "comun"))
import marco  # noqa: E402
from marco import TAU  # noqa: E402
import comun as C  # noqa: E402
import pantalla as P  # noqa: E402
from pantalla import AMARILLO, BLANCO, INK, clamp, ease, hx, lerp, pop, prog, rrect, texto  # noqa: E402
from picante import carita  # noqa: E402
from tierra import ROJO, alfa, cruz_roja, destello, elipse, en, kartel, rellena, sale, sello, signo, tilde, trazo  # noqa: E402

NARRACION = [
    "Tu cerebro no le ordena a tu corazón que lata.",                                                   # b0
    "Ni un solo latido de tu vida salió de tu cabeza.",                                                 # b1
    "Entonces, ¿quién lo hace latir?",                                                                  # b2
    "Él mismo.",                                                                                        # b3
    "Arriba, en un rincón del corazón, hay un grupito de células que no necesitan a nadie.",           # b4
    "Se cargan solas de electricidad, como una batería, y cuando se llenan, disparan.",                 # b5
    "Esa chispa recorre el corazón de arriba a abajo y el músculo se aprieta, bombea.",                 # b6
    "Las células se vacían, se vuelven a cargar y disparan otra vez, unas 70 veces por minuto toda tu vida.",  # b7
    "Tu cerebro solo puede apurarlo o frenarlo.",                                                       # b8
    "Por eso se acelera cuando te asustas.",                                                            # b9
    "Pero no lo enciende.",                                                                             # b10
    "Y los médicos lo aprovechan.",                                                                     # b11
    "Cuando alguien dona su corazón, lo meten en una caja con sangre tibia y oxígeno.",                 # b12
    "Ahí, fuera de cualquier cuerpo, sin cerebro, vuelve a latir solo y viaja latiendo hasta el pecho de otra persona.",  # b13
    "Porque, aunque nunca lo pienses,",                                                                 # b14 (loop -> b0)
]
S = marco.Short(AQUI, NARRACION, cola=0.2, salida="quien_hace_latir_tu_corazon.mp4")
b = S.b
TOTAL = S.TOTAL

CORAZON = hx("#E5383B")
CORAZON2 = hx("#B3202B")
CHISPA = hx("#FFE45C")
VENA = hx("#3D63C9")
VIDRIO = hx("#BFE3FF")
VERDE = hx("#46C281")

T_ORDENA = b(0, "ordena")
T_LATA = b(0, "lata")
T_LATIDO = b(1, "latido")
T_CABEZA = b(1, "cabeza")
T_QUIEN = b(2, "quien")
T_MISMO = b(3, "mismo")
T_RINCON = b(4, "rincon")
T_CELULAS = b(4, "celulas")
T_NADIE = b(4, "nadie")
T_CARGAN = b(5, "cargan")
T_BATERIA = b(5, "bateria")
T_DISPARAN = b(5, "disparan")
T_CHISPA = b(6, "chispa")
T_APRIETA = b(6, "aprieta")
T_BOMBEA = b(6, "bombea")
T_VACIAN = b(7, "vacian")
T_70 = b(7, "70")
T_VIDA = b(7, "vida")
T_APURARLO = b(8, "apurarlo")
T_FRENARLO = b(8, "frenarlo")
T_ASUSTAS = b(9, "asustas")
T_ENCIENDE = b(10, "enciende")
T_MEDICOS = b(11, "medicos")
T_DONA = b(12, "dona")
T_CAJA = b(12, "caja")
T_TIBIA = b(12, "tibia")
T_OXIGENO = b(12, "oxigeno")
T_FUERA = b(13, "fuera")
T_SIN = b(13, "sin")
T_LATIR = b(13, "latir")
T_VIAJA = b(13, "viaja")
T_PECHO = b(13, "pecho")
T_FIN = b(14)

BPM = 1.2      # latidos por segundo en reposo (unos 70 por minuto)


def latido(t, bpm=BPM):
    f = (t * bpm) % 1
    return math.exp(-((f - 0.05) / 0.06) ** 2) + 0.5 * math.exp(-((f - 0.25) / 0.06) ** 2)


def corazon(ctx, x, y, s, t, bpm=BPM, cara=("open", "smile"), nodo=0.0, carga=0.0, chispa=None):
    """Corazón con cara; nodo > 0 muestra el grupito de células arriba a la izquierda (aurícula derecha)."""
    k = 1 - 0.07 * latido(t, bpm)
    with en(ctx, x, y, s * k):
        ctx.move_to(0, 170)
        ctx.curve_to(-200, 40, -230, -150, -110, -170)
        ctx.curve_to(-40, -180, -10, -120, 0, -90)
        ctx.curve_to(10, -120, 40, -180, 110, -170)
        ctx.curve_to(230, -150, 200, 40, 0, 170)
        ctx.close_path()
        rellena(ctx, CORAZON, 10)
        # arterias arriba
        for (dx, col) in ((-30, VENA), (40, CORAZON2)):
            rrect(ctx, dx - 22, -250, 44, 110, 20)
            rellena(ctx, col, 8)
        elipse(ctx, -70, -90, 40, 24)
        ctx.set_source_rgba(1, 1, 1, 0.35)
        ctx.fill()
        carita(ctx, 0, 20, 64, 1.0, ojos=cara[0], boca=cara[1])
        if chispa is not None and 0 <= chispa <= 1:
            y0 = lerp(-130, 160, chispa)
            ctx.move_to(-170, y0)
            for j in range(9):
                ctx.line_to(-170 + 340 * (j + 1) / 9, y0 + (14 if j % 2 else -14))
            trazo(ctx, CHISPA, 10)
        if nodo > 0.01:
            with en(ctx, -120, -120, nodo):
                for j, (cx, cy) in enumerate(((-20, -10), (16, -14), (-4, 16), (28, 14), (-30, 20))):
                    ctx.arc(cx, cy, 16, 0, TAU)
                    rellena(ctx, mezcla(hx("#FFB3C1"), CHISPA, carga), 4)


def mezcla(a, c, p):
    return tuple(lerp(x, y, p) for x, y in zip(a, c))


def ecg(ctx, x0, y0, w, t, bpm=BPM, a=1.0, col=VERDE):
    if a <= 0.01:
        return
    ctx.move_to(x0, y0)
    n = 120
    for i in range(n + 1):
        tt = t - (1 - i / n) * 2.5
        v = latido(tt, bpm)
        ctx.line_to(x0 + w * i / n, y0 - 90 * v)
    trazo(ctx, col, 7, a)


VX, VY, VK = 540, 1380, 1.35
PECHO = C.punto(VX, VY, VK, 228, 535)


# ------------------------------------------------------------------ escenas
def d_apertura(ctx, u):
    S.fondo(ctx, u)
    C.vos(ctx, "neutral", VX, VY, VK)
    corazon(ctx, PECHO[0], PECHO[1], 0.3, u)
    cx, cy = 190, 330
    P.cerebro(ctx, cx, cy, 0.42)
    carita(ctx, cx - 18, cy - 8, 28, 0.42, ojos="open", boca="smile")
    if u >= T_ORDENA - 0.3:
        a = prog(u, T_ORDENA - 0.3, 0.3)
        ctx.move_to(cx, cy + 90)
        ctx.curve_to(150, 800, 260, 1020, PECHO[0] - 70, PECHO[1])
        ctx.set_dash([18, 14])
        trazo(ctx, CHISPA, 8, a)
        ctx.set_dash([])
        cruz_roja(ctx, 190, 760, 0.45 * pop(u, T_LATA - 0.1, 0.25))
    if u >= T_LATIDO - 0.2:
        s = pop(u, T_LATIDO - 0.2)
        with en(ctx, 840, 380, s):
            rrect(ctx, -200, -90, 400, 180, 24)
            rellena(ctx, BLANCO, 8)
            texto(ctx, "DESDE TU CABEZA", 0, -36, 36, fill=INK, stroke=None)
            texto(ctx, "0", 0, 44, 90, fill=ROJO, stroke=None)
    signo(ctx, "?", 880, 700, 220, u, T_QUIEN - 0.2)


def d_nodo(ctx, t):
    S.fondo(ctx, t)
    nodo = pop(t, T_RINCON - 0.2)
    carga = (t - T_CARGAN) * 0.8 % 1 if t >= T_CARGAN else 0.0
    corazon(ctx, 540, 860, 2.2, t, nodo=nodo, carga=carga, cara=("happy", "grin") if t < T_RINCON else ("open", "smile"))
    kartel(ctx, "ÉL MISMO", 540, 250, 100, t, T_MISMO - 0.1, t1=T_CELULAS - 0.3)
    if t >= T_RINCON - 0.1:
        nx, ny = 540 - 120 * 2.2, 860 - 120 * 2.2
        ctx.arc(nx, ny, 110, 0, TAU)
        ctx.set_dash([16, 12])
        trazo(ctx, BLANCO, 7, prog(t, T_RINCON - 0.1, 0.3))
        ctx.set_dash([])
    kartel(ctx, "UN GRUPITO DE CÉLULAS", 540, 250, 62, t, T_CELULAS - 0.1, t1=T_CARGAN - 0.3)
    if t >= T_CARGAN - 0.2:
        # batería que se llena
        s = pop(t, T_CARGAN - 0.2)
        with en(ctx, 860, 1300, s):
            rrect(ctx, -110, -60, 220, 120, 20)
            rellena(ctx, hx("#1A2140"), 8)
            rrect(ctx, 110, -24, 20, 48, 6)
            rellena(ctx, BLANCO, 5)
            rrect(ctx, -96, -46, 192 * carga, 92, 12)
            ctx.set_source_rgb(*CHISPA)
            ctx.fill()
        kartel(ctx, "BATERÍA", 540, 250, 90, t, T_BATERIA - 0.1, box=CHISPA)
    if t >= T_DISPARAN - 0.1:
        destello(ctx, 540 - 120 * 2.2, 860 - 120 * 2.2, 160, t, T_DISPARAN, 0.4)


def d_chispa(ctx, t):
    S.fondo(ctx, t)
    ch = None
    if t >= T_CHISPA - 0.2:
        ch = clamp((t - T_CHISPA + 0.2) / 0.9) if t < T_VACIAN else ((t * BPM) % 1) * 1.6
    corazon(ctx, 540, 820, 2.0, t, nodo=1.0, carga=0.5, chispa=ch)
    kartel(ctx, "CHISPA", 540, 250, 96, t, T_CHISPA - 0.1, t1=T_BOMBEA - 0.3, box=CHISPA)
    kartel(ctx, "BOMBEA", 540, 250, 100, t, T_BOMBEA - 0.1, t1=T_70 - 0.3, box=CORAZON, fg=BLANCO)
    if t >= T_BOMBEA - 0.1:
        for k in range(6):
            f = ((t - T_BOMBEA) * 1.2 + k / 6) % 1
            ang = -0.4 + k * 0.16
            ctx.arc(540 + (250 + 300 * f) * math.sin(ang), 400 - 200 * f, 14, 0, TAU)
            ctx.set_source_rgba(*CORAZON, 1 - f)
            ctx.fill()
    if t >= T_70 - 0.3:
        s = pop(t, T_70 - 0.3)
        ecg(ctx, 120, 1320, 840, t, a=s)
        n = int(70 * clamp((t - T_70) / 1.2))
        kartel(ctx, "%d POR MINUTO" % n, 540, 250, 76, t, T_70 - 0.1, box=VERDE, fg=BLANCO)


def perilla(ctx, x, y, s, t, lado):
    with en(ctx, x, y, s):
        rrect(ctx, -90, -90, 180, 180, 40)
        rellena(ctx, hx("#1A2140"), 8)
        texto(ctx, "+" if lado > 0 else "−", 0, 6, 110, fill=VERDE if lado > 0 else ROJO, stroke=None)


def d_cerebro(ctx, t):
    S.fondo(ctx, t)
    bpm = BPM
    if t >= T_ASUSTAS - 0.3:
        bpm = lerp(BPM, 2.6, prog(t, T_ASUSTAS - 0.3, 0.4))
    if t < b(9) - 0.1:
        P.cerebro(ctx, 540, 520, 0.9)
        carita(ctx, 500, 500, 54, 0.8, ojos="open", boca="smile")
        if t >= T_APURARLO - 0.2:
            perilla(ctx, 330, 1000, pop(t, T_APURARLO - 0.2), t, 1)
        if t >= T_FRENARLO - 0.2:
            perilla(ctx, 750, 1000, pop(t, T_FRENARLO - 0.2), t, -1)
        corazon(ctx, 540, 1180, 0.6, t)
        kartel(ctx, "SOLO APURA O FRENA", 540, 250, 68, t, b(8))
    else:
        C.vos(ctx, "o", 540, 1380, 1.35, rot=0.02 * math.sin(t * 30))
        corazon(ctx, PECHO[0], PECHO[1], 0.3, t, bpm=bpm, cara=("wide", "o"))
        with en(ctx, 860, 420, pop(t, b(9) - 0.1)):
            texto(ctx, "¡BU!", 0, 0, 110, fill=AMARILLO, sw=12)
        ecg(ctx, 120, 1460, 840, t, bpm=bpm, a=0.9)
        if t >= T_ENCIENDE - 0.3:
            s = pop(t, T_ENCIENDE - 0.3)
            with en(ctx, 220, 420, s):
                rrect(ctx, -90, -120, 180, 240, 30)
                rellena(ctx, BLANCO, 8)
                rrect(ctx, -40, -80, 80, 160, 20)
                rellena(ctx, hx("#C9D1DE"), 6)
                texto(ctx, "ON", 0, -40, 50, fill=VERDE, stroke=None)
            cruz_roja(ctx, 220, 420, 0.6 * pop(t, T_ENCIENDE, 0.25))


def caja(ctx, x, y, s, t, bpm=BPM, tubos=0.0, oxig=0.0):
    with en(ctx, x, y, s):
        rrect(ctx, -280, -260, 560, 520, 40)
        ctx.set_source_rgba(*VIDRIO, 0.25)
        ctx.fill_preserve()
        trazo(ctx, BLANCO, 10)
        corazon(ctx, 0, 0, 0.95, t, bpm=bpm)
        if tubos > 0.01:
            with alfa(ctx, tubos):
                ctx.move_to(-30, -240)
                ctx.curve_to(-40, -330, -250, -330, -320, -260)
                trazo(ctx, INK, 30)
                ctx.move_to(-30, -240)
                ctx.curve_to(-40, -330, -250, -330, -320, -260)
                trazo(ctx, CORAZON, 18)
                for k in range(4):
                    f = ((t * 0.9) + k / 4) % 1
                    px = lerp(-320, -30, f)
                    py = -260 - 70 * math.sin(f * math.pi)
                    ctx.arc(px, py, 7, 0, TAU)
                    ctx.set_source_rgb(1, 0.7, 0.7)
                    ctx.fill()
        if oxig > 0.01:
            with alfa(ctx, oxig):
                for k in range(6):
                    f = ((t * 0.7) + k / 6) % 1
                    ctx.arc(180 + 30 * math.sin(k), 220 - 400 * f, 12, 0, TAU)
                    rellena(ctx, hx("#7FD3FF"), 4)


def d_caja(ctx, t):
    S.fondo(ctx, t)
    kartel(ctx, "LOS MÉDICOS", 540, 250, 84, t, T_MEDICOS - 0.1, t1=T_CAJA - 0.3)
    viaja = ease(clamp((t - T_VIAJA + 0.2) / 1.4), "inout")
    x = lerp(540, 300, viaja)
    sc = lerp(1.0, 0.55, viaja)
    caja(ctx, x, 860, sc * pop(t, b(11) - 0.1), t, tubos=prog(t, T_TIBIA - 0.3, 0.4), oxig=prog(t, T_OXIGENO - 0.3, 0.4))
    kartel(ctx, "SANGRE TIBIA", 540, 250, 76, t, T_TIBIA - 0.15, t1=T_OXIGENO - 0.3, box=CORAZON, fg=BLANCO)
    kartel(ctx, "OXÍGENO", 540, 250, 90, t, T_OXIGENO - 0.15, t1=T_SIN - 0.3, box=hx("#7FD3FF"))
    if t >= T_SIN - 0.15 and t < T_VIAJA - 0.2:
        P.cerebro(ctx, 860, 1320, 0.3)
        cruz_roja(ctx, 860, 1320, 0.5 * pop(t, T_SIN, 0.25))
        sello(ctx, "LATE SOLO", 540, 250, 90, t, T_LATIR - 0.1)
    if t >= T_VIAJA - 0.3:
        # el pecho de otra persona (silueta sin cara)
        a = prog(t, T_VIAJA - 0.3, 0.4)
        with alfa(ctx, a):
            ctx.arc(820, 560, 90, 0, TAU)
            rellena(ctx, hx("#2A3A6E"), 8)
            rrect(ctx, 690, 670, 260, 520, 90)
            rellena(ctx, hx("#2A3A6E"), 8)
        ctx.move_to(420, 860)
        ctx.line_to(640, 860)
        trazo(ctx, BLANCO, 10, a * (1 - prog(t, T_PECHO, 0.3)))
        if t >= T_PECHO - 0.2:
            q = ease(clamp((t - T_PECHO + 0.2) / 0.6), "inout")
            corazon(ctx, lerp(300, 820, q), lerp(860, 800, q), lerp(0.5, 0.42, q), t)
            if q >= 1:
                destello(ctx, 820, 800, 160, t, T_PECHO + 0.4, 0.5)


def d_cierre(ctx, t):
    d_apertura(ctx, t - TOTAL)


S.ESCENAS = [
    (0.0, d_apertura),
    (b(3) - 0.12, d_nodo),
    (b(6) - 0.12, d_chispa),
    (b(8) - 0.12, d_cerebro),
    (b(11) - 0.12, d_caja),
    (b(14) - 0.12, d_cierre),
]
S.SIN_PUNCH = {d_chispa}


def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    t = 0.05
    while t < TOTAL:           # latido suave de fondo
        ev(t, "golpe", 0.12)
        t += 1 / BPM
    ev(T_LATA - 0.1, "clunk", 0.4)
    ev(T_LATIDO - 0.2, "pop", 0.35)
    ev(T_QUIEN - 0.2, "boing", 0.3)
    ev(T_MISMO - 0.1, "ding", 0.4)
    ev(T_RINCON - 0.2, "pop", 0.35)
    ev(T_CARGAN - 0.2, "subida", 0.3, d=1.0)
    ev(T_DISPARAN - 0.1, "zap", 0.45, d=0.3)
    ev(T_CHISPA - 0.2, "zap", 0.35, d=0.4)
    ev(T_BOMBEA - 0.1, "pop", 0.35)
    ev(T_70 - 0.3, "pop", 0.35)
    ev(T_APURARLO - 0.2, "pop", 0.35)
    ev(T_FRENARLO - 0.2, "pop", 0.35)
    ev(b(9) - 0.1, "boing", 0.45)
    ev(T_ENCIENDE, "clunk", 0.45)
    ev(T_MEDICOS - 0.1, "pop", 0.35)
    ev(T_DONA - 0.3, "whoosh", 0.3)
    ev(T_TIBIA - 0.15, "vertido", 0.3)
    ev(T_OXIGENO - 0.15, "plop", 0.3)
    ev(T_LATIR - 0.1, "clunk", 0.4)
    ev(T_VIAJA - 0.2, "whoosh", 0.35)
    ev(T_PECHO + 0.4, "ding", 0.4)
    return E


S.eventos = eventos

if __name__ == "__main__":
    S.main()
