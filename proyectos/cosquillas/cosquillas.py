"""Short "¿Por qué no puedes hacerte cosquillas?" — referencia: los 5 más vistos (21/12/2026).

Vos se hace cosquillas y no pasa nada → otra mano y se retuerce → ¿qué cambia? quién la mueve → el cerebelo predice
lo que vas a sentir (como el final de un chiste) → avisa "esto lo hago yo" y el cerebro baja el volumen → con una mano
ajena no adivina → el robot de Londres: al instante nada, con demora, cosquillas → "Por eso..." + loop.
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
    "No puedes hacerte cosquillas a ti mismo.",                                                    # b0
    "Pruébalo ahora, no pasa nada.",                                                               # b1
    "Pero si otra persona hace exactamente lo mismo, te retuerces.",                               # b2
    "¿Qué cambia si la mano es igual?",                                                            # b3
    "Cambia quién la mueve.",                                                                      # b4
    "Cada vez que te mueves, una parte de atrás de tu cerebro calcula antes qué vas a sentir.",    # b5
    "Es como saber el final de un chiste. Ya no te sorprende.",                                    # b6
    "Cuando tu mano va a tocar tu panza, esa parte avisa. Esto lo hago yo.",                       # b7
    "Y el resto del cerebro baja el volumen de lo que sientes antes de que llegue.",               # b8
    "Con una mano ajena, no puede adivinar.",                                                      # b9
    "La sensación entra entera y te agarra desprevenido.",                                         # b10
    "En Londres lo probaron con un robot.",                                                        # b11
    "La gente movía una palanca y el robot les rozaba la palma.",                                  # b12
    "Si copiaba el movimiento al instante, casi no sentían nada.",                                 # b13
    "Pero con una demora de una fracción de segundo, el cerebro ya no podía predecirlo y empezaban las cosquillas.",  # b14
    "Tu cerebro no te deja sorprenderte a ti mismo.",                                              # b15
    "Por eso.",                                                                                    # b16 (loop -> b0)
]
S = marco.Short(AQUI, NARRACION, cola=0.2, salida="por_que_no_puedes_hacerte_cosquillas.mp4")
b = S.b
TOTAL = S.TOTAL

AZUL = hx("#4D90FE")      # remera de Vos: su propia manga
ROJA = hx("#E8524A")      # manga de otra persona
CEREBELO = hx("#FF9EC7")
VERDE = hx("#46C281")
METAL = hx("#B9C3D3")
METAL2 = hx("#7E8AA0")

T_PRUEBA = b(1, "pruebalo")
T_NADA1 = b(1, "nada")
T_OTRA = b(2, "otra")
T_RETUERCES = b(2, "retuerces")
T_IGUAL = b(3, "igual")
T_QUIEN = b(4, "quien")
T_ATRAS = b(5, "atras")
T_CALCULA = b(5, "calcula")
T_CHISTE = b(6, "chiste")
T_SORPRENDE = b(6, "sorprende")
T_AVISA = b(7, "avisa")
T_YO = b(7, "yo")
T_VOLUMEN = b(8, "volumen")
T_AJENA = b(9, "ajena")
T_ADIVINAR = b(9, "adivinar")
T_ENTERA = b(10, "entera")
T_LONDRES = b(11, "londres")
T_ROBOT = b(11, "robot")
T_PALANCA = b(12, "palanca")
T_PALMA = b(12, "palma")
T_INSTANTE = b(13, "instante")
T_NADA13 = b(13, "nada")
T_DEMORA = b(14, "demora")
T_COSQ14 = b(14, "cosquillas")
T_SORPRENDERTE = b(15, "sorprenderte")
T_FIN = b(16)

VX, VY, VK = 400, 1330, 1.35          # Vos en la apertura
PANZA = C.punto(VX, VY, VK, 260, 580)


def risa(ctx, t, x, y, a=1.0):
    for k, (dx, dy) in enumerate(((-150, -40), (140, -90), (-110, 110), (160, 60))):
        s = 0.8 + 0.2 * math.sin(t * 9 + k)
        with en(ctx, x + dx, y + dy + 10 * math.sin(t * 7 + k), s * a, 0.2 * math.sin(t * 5 + k)):
            texto(ctx, "JA", 0, 0, 70, fill=AMARILLO, sw=10)


def cosq_meter(ctx, t, nivel, x=940, y=1300):
    C.medidor(ctx, x, y, 70, 560, nivel, hx("#FF7AB6"))
    texto(ctx, "COSQUILLAS", x - 10, y + 50, 38, fill=BLANCO)


# ------------------------------------------------------------------ escenas
def d_apertura(ctx, u):
    """Vos se hace cosquillas con su propia mano: nada. Para u < 0 es el cierre del loop (igual)."""
    S.fondo(ctx, u)
    otra = u >= T_OTRA - 0.2
    if not otra:
        C.vos(ctx, "aburrido", VX, VY, VK)
        C.mano(ctx, PANZA[0] + 250, PANZA[1] + 30, 0.95, math.pi, AZUL, u, mueve=1.0)
        texto(ctx, "TU MANO", PANZA[0] + 330, PANZA[1] - 120, 48, fill=hx("#9CC2FF"))
        cosq_meter(ctx, u, 0.06 + 0.03 * math.sin(u * 9))
        kartel(ctx, "PRUÉBALO", 540, 260, 90, u, T_PRUEBA - 0.1, t1=T_OTRA - 0.3)
        if u >= T_NADA1 - 0.1:
            cruz_roja(ctx, 940, 420, 0.5 * pop(u, T_NADA1 - 0.1, 0.25), a=sale(u, T_OTRA - 0.3))
        return
    sac = 0.07 * math.sin(u * 30) * prog(u, T_RETUERCES - 0.3, 0.3)
    C.vos(ctx, "manos_arriba" if u >= T_RETUERCES - 0.3 else "o", VX, VY, VK, rot=sac)
    q = ease(clamp((u - T_OTRA + 0.2) / 0.5), "out")
    C.mano(ctx, lerp(1300, PANZA[0] + 250, q), PANZA[1] + 30, 0.95, math.pi, ROJA, u, mueve=1.0)
    texto(ctx, "OTRA PERSONA", 700, PANZA[1] - 130, 44, fill=hx("#FFB0AA"), alpha=q)
    cosq_meter(ctx, u, lerp(0.06, 0.97, prog(u, T_RETUERCES - 0.4, 0.5)))
    if u >= T_RETUERCES - 0.2:
        risa(ctx, u, VX, VY - 820, prog(u, T_RETUERCES - 0.2, 0.3))


def d_igual(ctx, t):
    S.fondo(ctx, t)
    for k, (col, lab) in enumerate(((AZUL, "TUYA"), (ROJA, "OTRA"))):
        y = 760 + k * 420
        C.mano(ctx, 640, y, 1.1, 0.0, col, t, mueve=0.6)
        if t >= T_QUIEN - 0.2:
            texto(ctx, lab, 250, y - 120, 64, fill=BLANCO, alpha=prog(t, T_QUIEN - 0.2, 0.3))
    texto(ctx, "=", 540, 975, 150, fill=AMARILLO, alpha=1 - prog(t, T_QUIEN - 0.3, 0.3))
    signo(ctx, "?", 880, 420, 220, t, T_IGUAL - 0.2, T_QUIEN - 0.3)
    kartel(ctx, "¿QUIÉN LA MUEVE?", 540, 300, 76, t, T_QUIEN - 0.1)


CER = (540, 820)      # cerebro grande en pantalla
CB = (CER[0] + 90, CER[1] + 140)   # el cerebelo (atrás y abajo, vista de costado mirando a la izquierda)


def cerebro_grande(ctx, t, brillo=0.0, cerebelo=1.0, cara_cb=("open", "smile"), s=1.5):
    P.cerebro(ctx, CER[0], CER[1], s, brillo=brillo)
    carita(ctx, CER[0] - 60, CER[1] - 30, 70, 1.0, ojos="open", boca="smile")
    if cerebelo > 0.01:
        with en(ctx, CB[0], CB[1], cerebelo):
            elipse(ctx, 0, 0, 120, 78)
            rellena(ctx, CEREBELO, 9)
            for k in range(4):
                ctx.move_to(-90, -40 + k * 26)
                ctx.curve_to(-30, -50 + k * 26, 30, -30 + k * 26, 90, -40 + k * 26)
                trazo(ctx, hx("#E06FA0"), 5)
            carita(ctx, 0, 0, 42, 0.62, ojos=cara_cb[0], boca=cara_cb[1])


def d_predice(ctx, t):
    S.fondo(ctx, t)
    z = ease(clamp((t - b(5) + 0.1) / 0.6), "out")
    if z < 1:
        # zoom continuo desde la cabeza de Vos
        C.vos(ctx, "neutral", VX + (540 - VX) * z, VY + 1500 * z, VK * (1 + 2.5 * z), alpha=1 - z)
    cerebro_grande(ctx, t, brillo=0.3 * prog(t, T_CALCULA, 0.5), cerebelo=pop(t, T_ATRAS - 0.2),
                   cara_cb=("happy", "grin") if t >= T_SORPRENDE else ("open", "smile"))
    kartel(ctx, "PREDICE", 540, 280, 90, t, T_CALCULA - 0.1, t1=T_CHISTE - 0.3)
    if t >= T_CALCULA:
        # globo con lo que va a sentir
        s = pop(t, T_CALCULA) * sale(t, T_CHISTE - 0.2)
        if s > 0.01:
            with en(ctx, 820, 1180, s):
                elipse(ctx, 0, 0, 170, 110)
                rellena(ctx, BLANCO, 8)
                C.pluma(ctx, 0, 0, 0.5, 1.2)
    if t >= T_CHISTE - 0.2:
        s = pop(t, T_CHISTE - 0.2)
        with en(ctx, 540, 1230, s):
            rrect(ctx, -330, -110, 660, 220, 30)
            rellena(ctx, BLANCO, 9)
            texto(ctx, "...Y EL FINAL ES:", 0, -40, 50, fill=INK, stroke=None)
            texto(ctx, "YA LO SABÍA", 0, 45, 64, fill=ROJO, stroke=None, alpha=prog(t, T_SORPRENDE - 0.2, 0.3))


def perilla(ctx, x, y, s, nivel, lab="VOLUMEN"):
    with en(ctx, x, y, s):
        rrect(ctx, -70, -260, 140, 520, 70)
        rellena(ctx, hx("#1A2140"), 9)
        for k in range(10):
            on = (k + 0.5) / 10 < nivel
            rrect(ctx, -46, 210 - k * 46, 92, 34, 10)
            ctx.set_source_rgb(*(AMARILLO if on else hx("#33406A")))
            ctx.fill()
        texto(ctx, lab, 0, 320, 44, fill=BLANCO)


def d_aviso(ctx, t):
    S.fondo(ctx, t)
    cerebro_grande(ctx, t, s=1.2)
    if t >= T_AVISA - 0.2:
        s = pop(t, T_AVISA - 0.2)
        with en(ctx, CB[0] + 140, CB[1] + 230, s):
            rrect(ctx, -250, -70, 500, 140, 40)
            rellena(ctx, BLANCO, 9)
            ctx.move_to(-120, -70)
            ctx.line_to(-170, -130)
            ctx.line_to(-60, -70)
            rellena(ctx, BLANCO, 0)
            texto(ctx, "ESTO LO HAGO YO", 0, 0, 52, fill=INK, stroke=None, alpha=prog(t, T_YO - 0.3, 0.3))
    vol = 1 - 0.85 * prog(t, T_VOLUMEN - 0.2, 0.8, "inout")
    perilla(ctx, 160, 820, 1.0, vol)
    kartel(ctx, "BAJA EL VOLUMEN", 540, 280, 72, t, T_VOLUMEN - 0.15)


def d_ajena(ctx, t):
    S.fondo(ctx, t)
    cerebro_grande(ctx, t, s=1.0, cara_cb=("wide", "o") if t >= T_ADIVINAR - 0.3 else ("open", "smile"),
                   brillo=0.8 * prog(t, T_ENTERA - 0.2, 0.3))
    signo(ctx, "?", CB[0] + 160, CB[1] - 120, 150, t, T_ADIVINAR - 0.2)
    q = ease(clamp((t - T_AJENA + 0.3) / 0.6), "out")
    C.mano(ctx, lerp(1400, 860, q), 1250, 0.9, math.pi, ROJA, t, mueve=1.0)
    vol = prog(t, T_ENTERA - 0.3, 0.4)
    perilla(ctx, 160, 820, 1.0, lerp(0.15, 1.0, vol))
    if t >= T_ENTERA - 0.2:
        # la sensación entra entera hacia el cerebro
        for k in range(6):
            f = ((t - T_ENTERA) * 1.5 + k / 6) % 1
            x = lerp(820, CER[0] + 80, f)
            y = lerp(1200, CER[1] + 120, f)
            ctx.arc(x, y, 20, 0, TAU)
            ctx.set_source_rgba(1, 0.48, 0.71, 1 - f * 0.5)
            ctx.fill()
    kartel(ctx, "ENTERA", 540, 280, 90, t, T_ENTERA - 0.1, box=hx("#FF7AB6"), fg=BLANCO)


def robot(ctx, x, y, s, t, ang):
    """Brazo de robot con una puntita blanda que roza una palma."""
    with en(ctx, x, y, s):
        rrect(ctx, -90, 120, 180, 60, 20)
        rellena(ctx, METAL2, 8)
        ctx.move_to(0, 130)
        ctx.line_to(0, -40)
        trazo(ctx, INK, 50)
        ctx.move_to(0, 130)
        ctx.line_to(0, -40)
        trazo(ctx, METAL, 36)
        ctx.arc(0, -40, 34, 0, TAU)
        rellena(ctx, METAL2, 8)
        bx, by = -40 + 180 * math.cos(ang), -40 + 180 * math.sin(ang) * 0.4 - 140
        ctx.move_to(0, -40)
        ctx.line_to(bx, by)
        trazo(ctx, INK, 44)
        ctx.move_to(0, -40)
        ctx.line_to(bx, by)
        trazo(ctx, METAL, 30)
        ctx.arc(bx, by, 26, 0, TAU)
        rellena(ctx, hx("#FFD0E6"), 7)
        carita(ctx, 0, 150, 30, 0.42, ojos="open", boca="smile")


def d_robot(ctx, t):
    S.fondo(ctx, t)
    kartel(ctx, "LONDRES", 540, 260, 80, t, T_LONDRES - 0.15, t1=T_PALANCA - 0.3)
    demora = t >= T_DEMORA - 0.1
    # la palanca (mano izquierda de la persona) y la palma (mano derecha) que roza el robot
    mov = math.sin(t * 5)
    retraso = 0.45 * prog(t, T_DEMORA - 0.1, 0.4)
    mov_robot = math.sin((t - retraso) * 5)
    ctx.save()
    ctx.translate(540, 880)
    ctx.scale(1.15, 1.15)
    ctx.translate(-540, -1000)
    if t >= T_PALANCA - 0.3:
        a = prog(t, T_PALANCA - 0.3, 0.4)
        with alfa(ctx, a):
            rrect(ctx, 120, 1120, 260, 70, 20)
            rellena(ctx, METAL2, 8)
            ctx.move_to(250, 1130)
            ctx.line_to(250 + 70 * mov, 960)
            trazo(ctx, INK, 26)
            ctx.arc(250 + 70 * mov, 950, 34, 0, TAU)
            rellena(ctx, ROJO, 7)
            C.mano(ctx, 250 + 70 * mov - 150, 975, 0.75, 0.0, AZUL, t)
            texto(ctx, "PALANCA", 250, 1260, 46, fill=BLANCO)
    if t >= T_ROBOT - 0.2:
        robot(ctx, 760, 1050, 1.0 * pop(t, T_ROBOT - 0.2), t, 0.6 * mov_robot)
    if t >= T_PALMA - 0.3:
        a = prog(t, T_PALMA - 0.3, 0.4)
        with alfa(ctx, a):
            C.mano(ctx, 900, 760, 0.85, math.pi, AZUL, t)
            texto(ctx, "PALMA", 900, 640, 46, fill=BLANCO)
    ctx.restore()
    # cronómetro de la demora
    if t >= T_INSTANTE - 0.2:
        s = pop(t, T_INSTANTE - 0.2)
        with en(ctx, 540, 400, s):
            rrect(ctx, -170, -60, 340, 120, 24)
            rellena(ctx, hx("#1A2140"), 8)
            texto(ctx, "DEMORA: %.1f s" % (0.2 * prog(t, T_DEMORA, 0.5)) if demora else "DEMORA: 0 s", 0, 4, 46,
                  fill=AMARILLO, stroke=None)
    nivel = 0.08 if not demora else lerp(0.08, 0.9, prog(t, T_COSQ14 - 0.6, 0.6))
    # barra horizontal de cosquillas
    rrect(ctx, 240, 1330, 600, 56, 28)
    rellena(ctx, hx("#1A2140"), 8)
    if nivel > 0.01:
        rrect(ctx, 248, 1338, 584 * nivel, 40, 20)
        ctx.set_source_rgb(*hx("#FF7AB6"))
        ctx.fill()
    texto(ctx, "COSQUILLAS", 540, 1300, 40, fill=BLANCO)
    if t >= T_NADA13 - 0.2 and not demora:
        cruz_roja(ctx, 900, 1360, 0.4 * pop(t, T_NADA13 - 0.2, 0.25))
    if t >= T_COSQ14 - 0.2:
        risa(ctx, t, 900, 700, prog(t, T_COSQ14 - 0.2, 0.3) * 0.8)


def d_cierre(ctx, t):
    if t >= T_FIN:
        d_apertura(ctx, t - TOTAL)
        return
    S.fondo(ctx, t)
    C.vos(ctx, "aburrido", VX, VY, VK)
    C.mano(ctx, PANZA[0] + 250, PANZA[1] + 30, 0.95, math.pi, AZUL, t, mueve=1.0)
    P.cerebro(ctx, VX, VY - 1120, 0.35, brillo=0.4)
    sello(ctx, "SIN SORPRESA", 760, 380, 64, t, T_SORPRENDERTE - 0.1, rot=-8)
    cosq_meter(ctx, t, 0.06 + 0.03 * math.sin(t * 9))


S.ESCENAS = [
    (0.0, d_apertura),
    (b(3) - 0.12, d_igual),
    (b(5) - 0.12, d_predice),
    (b(7) - 0.12, d_aviso),
    (b(9) - 0.12, d_ajena),
    (b(11) - 0.12, d_robot),
    (b(15) - 0.12, d_cierre),
]
S.SIN_PUNCH = {d_predice}


def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    ev(T_PRUEBA - 0.1, "pop", 0.35)
    ev(T_NADA1 - 0.1, "clunk", 0.35)
    ev(T_OTRA - 0.2, "whoosh", 0.3)
    ev(T_RETUERCES - 0.3, "boing", 0.45)
    ev(T_IGUAL - 0.2, "boing", 0.3)
    ev(T_QUIEN - 0.1, "pop", 0.4)
    ev(b(5), "whoosh", 0.3)
    ev(T_ATRAS - 0.2, "pop", 0.35)
    ev(T_CHISTE - 0.2, "pop", 0.35)
    ev(T_SORPRENDE - 0.2, "clunk", 0.35)
    ev(T_AVISA - 0.2, "pop", 0.4)
    for k in range(8):
        ev(T_VOLUMEN + k * 0.1, "tick", 0.15, f=1400 - 80 * k, d=0.03)
    ev(T_AJENA - 0.3, "whoosh", 0.3)
    ev(T_ADIVINAR - 0.2, "boing", 0.3)
    ev(T_ENTERA - 0.1, "ding", 0.4)
    ev(T_LONDRES - 0.15, "pop", 0.35)
    ev(T_ROBOT - 0.2, "clunk", 0.4)
    ev(T_INSTANTE - 0.2, "pop", 0.35)
    ev(T_NADA13 - 0.2, "clunk", 0.35)
    ev(T_DEMORA, "tick", 0.3, f=1500, d=0.04)
    ev(T_COSQ14 - 0.2, "boing", 0.45)
    ev(T_SORPRENDERTE - 0.1, "clunk", 0.45)
    return E


S.eventos = eventos

if __name__ == "__main__":
    S.main()
