"""Short "¿Por qué el helado te congela el cerebro?" — referencia: los 5 más vistos (21/12/2026).

Vos muerde un helado y le duele la frente → el cerebro no se congeló → el dolor está en el paladar → los tubitos se
cierran y se abren → el nervio grande que también lleva la cara y la frente → el cerebro se equivoca de dirección →
el mismo error del brazo en un infarto → la lengua contra el paladar → "Así que, la próxima vez..." + loop.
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
    "Cuando se te congela el cerebro con un helado, tu cerebro no se congeló.",            # b0
    "Ni siquiera le llegó el frío.",                                                       # b1
    "Entonces, ¿por qué te duele la frente?",                                              # b2
    "Porque el dolor no está donde lo sientes.",                                           # b3
    "Está en tu paladar, el techo de tu boca.",                                            # b4
    "Cuando el helado lo toca, lo enfría de golpe.",                                       # b5
    "Los tubitos de sangre que hay ahí se cierran para guardar calor.",                    # b6
    "Un instante después se abren otra vez y la sangre entra con fuerza.",                 # b7
    "Eso lo detecta uno de los nervios más grandes de tu cabeza.",                         # b8
    "Es el mismo que lleva las sensaciones de tu cara y tu frente.",                       # b9
    "Le pasa el aviso a tu cerebro, pero tu cerebro se equivoca de dirección.",            # b10
    "Cree que el dolor viene de la frente, y ahí lo sientes.",                             # b11
    "Es el mismo error que hace que, en un infarto, a muchos también les duela el brazo.",  # b12
    "Para cortarlo, aprieta la lengua contra el paladar y caliéntalo.",                    # b13
    "En unos segundos se pasa.",                                                           # b14
    "Así que, la próxima vez.",                                                            # b15 (loop -> b0)
]
S = marco.Short(AQUI, NARRACION, cola=0.2, salida="por_que_el_helado_te_congela_el_cerebro.mp4")
b = S.b
TOTAL = S.TOTAL

ROSA = hx("#FF9EC7")
CHOCO = hx("#7A4A2A")
GALLETA = hx("#E2A35B")
GALLETA2 = hx("#B97A36")
HIELO = hx("#BFEFFF")
FRIO = hx("#6FD3FF")
PIEL = hx("#F8C9A0")
PIEL2 = hx("#E8A57A")
BOCA = hx("#8E2B3A")
PALADAR = hx("#F08FA0")
LENGUA = hx("#F26F84")
NERVIO = hx("#FFD84D")
VASO = hx("#E5383B")
CALOR = hx("#FF9A3D")

T_CONGELA = b(0, "congela")
T_NOSE = b(0, "no")
T_FRIO = b(1, "frio")
T_FRENTE2 = b(2, "frente")
T_SIENTES3 = b(3, "sientes")
T_PALADAR4 = b(4, "paladar")
T_TECHO = b(4, "techo")
T_TOCA = b(5, "toca")
T_ENFRIA = b(5, "enfria")
T_CIERRAN = b(6, "cierran")
T_ABREN = b(7, "abren")
T_FUERZA = b(7, "fuerza")
T_NERVIOS = b(8, "nervios")
T_CARA = b(9, "cara")
T_FRENTE9 = b(9, "frente")
T_AVISO = b(10, "aviso")
T_EQUIVOCA = b(10, "equivoca")
T_FRENTE11 = b(11, "frente")
T_AHI = b(11, "ahi")
T_INFARTO = b(12, "infarto")
T_BRAZO = b(12, "brazo")
T_LENGUA = b(13, "lengua")
T_CALIENTALO = b(13, "calientalo")
T_SEGUNDOS = b(14, "segundos")
T_PASA = b(14, "pasa")
T_FIN = b(15)

VX, VY, VK = 470, 1350, 1.35
BOCA_V = C.punto(VX, VY, VK, 262, 395)
FRENTE_V = C.punto(VX, VY, VK, 262, 230)


def helado(ctx, x, y, s, rot=0.0, mordido=0.0):
    with en(ctx, x, y, s, rot):
        ctx.move_to(-70, -10)
        ctx.line_to(70, -10)
        ctx.line_to(0, 210)
        ctx.close_path()
        rellena(ctx, GALLETA, 8)
        for k in range(-3, 4):
            ctx.move_to(-70 + 20 * (k + 3), -10)
            ctx.line_to(k * 5, 200)
        trazo(ctx, GALLETA2, 4)
        ctx.arc(0, -60, 80, 0, TAU)
        rellena(ctx, ROSA, 8)
        if mordido > 0.01:
            ctx.arc(-60, -100, 40 * mordido, 0, TAU)
            ctx.set_source_rgb(*S.FONDO_COLOR) if hasattr(S, "FONDO_COLOR") else ctx.set_source_rgb(0.08, 0.11, 0.24)
            ctx.fill()
        for (dx, dy) in ((-30, -80), (20, -50), (10, -100)):
            ctx.arc(dx, dy, 7, 0, TAU)
            ctx.set_source_rgb(*CHOCO)
            ctx.fill()


def escarcha(ctx, x, y, a, t, r=90):
    if a <= 0.01:
        return
    with alfa(ctx, a):
        for k in range(7):
            ang = k * TAU / 7 + 0.3
            px, py = x + r * math.cos(ang) * 0.9, y + r * 0.5 * math.sin(ang)
            for j in range(3):
                aa = j * math.pi / 3
                ctx.move_to(px - 16 * math.cos(aa), py - 16 * math.sin(aa))
                ctx.line_to(px + 16 * math.cos(aa), py + 16 * math.sin(aa))
            trazo(ctx, HIELO, 5)


def termometro(ctx, x, y, s, txt):
    with en(ctx, x, y, s):
        rrect(ctx, -22, -150, 44, 220, 22)
        rellena(ctx, BLANCO, 7)
        ctx.arc(0, 90, 40, 0, TAU)
        rellena(ctx, ROJO, 7)
        rrect(ctx, -10, -40, 20, 130, 10)
        ctx.set_source_rgb(*ROJO)
        ctx.fill()
        texto(ctx, txt, 110, 0, 64, fill=BLANCO)


# ------------------------------------------------------------------ apertura: Vos muerde el helado
def d_apertura(ctx, u):
    S.fondo(ctx, u)
    q = ease(clamp((u - (T_CONGELA - 0.9)) / 0.6), "inout")
    duele = u >= T_CONGELA - 0.1
    pose = "dolor" if duele else "neutral"
    sac = 0.03 * math.sin(u * 40) * prog(u, T_CONGELA - 0.1, 0.2) * (1 - prog(u, T_CONGELA + 0.6, 0.3))
    C.vos(ctx, pose, VX, VY, VK, rot=sac)
    hx_, hy_ = lerp(VX + 330, BOCA_V[0] + 150, q), lerp(VY - 520, BOCA_V[1] + 30, q)
    helado(ctx, hx_, hy_, 0.9, -0.5 * q)
    if duele:
        escarcha(ctx, FRENTE_V[0], FRENTE_V[1], prog(u, T_CONGELA - 0.1, 0.3), u, r=110)
        with en(ctx, FRENTE_V[0], FRENTE_V[1] - 230, pop(u, T_CONGELA - 0.1) * sale(u, T_NOSE - 0.2)):
            texto(ctx, "¡AY!", 0, 0, 110, fill=AMARILLO, sw=12)
    if u >= T_NOSE - 0.2:
        s = pop(u, T_NOSE - 0.2)
        P.cerebro(ctx, 250, 330, 0.42 * s)
        carita(ctx, 230, 320, 30, 0.45 * s + 1e-4, ojos="happy", boca="grin")
        termometro(ctx, 820, 330, 0.8 * s, "37°")
    if u >= T_FRIO - 0.4:
        # flechas de frío que suben y no llegan
        f = prog(u, T_FRIO - 0.4, 0.6)
        x0, y0 = BOCA_V[0] - 120, BOCA_V[1] - 40
        for k in range(3):
            dx = (k - 1) * 40
            ctx.move_to(x0 + dx, y0)
            ctx.line_to(x0 + dx + (250 - x0) * 0.45 * f, y0 + (420 - y0) * 0.45 * f)
            trazo(ctx, FRIO, 12)
        if u >= T_FRIO:
            cruz_roja(ctx, x0 + (250 - x0) * 0.5, y0 + (420 - y0) * 0.5, 0.45 * pop(u, T_FRIO, 0.25))
    if u >= T_FRENTE2 - 0.2:
        pul = 0.5 + 0.5 * math.sin(u * 12)
        elipse(ctx, FRENTE_V[0], FRENTE_V[1], 150, 60)
        ctx.set_source_rgba(1, 0.2, 0.2, 0.35 + 0.25 * pul)
        ctx.fill()
        signo(ctx, "?", 870, 600, 200, u, T_FRENTE2 - 0.1)


# ------------------------------------------------------------------ cabeza de perfil (mira a la derecha)
HC = (520, 840)


def _contorno(ctx):
    ctx.move_to(330, 1500)
    ctx.curve_to(300, 1250, 170, 1000, 210, 760)
    ctx.curve_to(240, 520, 420, 420, 580, 440)
    ctx.curve_to(740, 460, 830, 560, 840, 700)
    ctx.curve_to(850, 760, 860, 790, 880, 820)
    ctx.curve_to(930, 880, 920, 910, 870, 915)
    ctx.curve_to(880, 940, 890, 960, 870, 975)
    ctx.curve_to(885, 995, 885, 1015, 862, 1030)
    ctx.curve_to(870, 1080, 850, 1120, 790, 1130)
    ctx.curve_to(740, 1140, 700, 1170, 690, 1240)
    ctx.line_to(700, 1500)
    ctx.close_path()


def cabeza(ctx, t, corte=1.0, nervio=0.0, lengua=0.0, calor=0.0, dolor_frente=0.0, dolor_paladar=0.0,
           cara_cer=("open", "smile"), senal=0.0, error=0.0, frio=0.0):
    _contorno(ctx)
    rellena(ctx, PIEL, 10)
    if corte > 0.01:
        with alfa(ctx, corte):
            # cerebro (volteado para mirar a la derecha)
            ctx.save()
            ctx.translate(520, 660)
            ctx.scale(-0.72, 0.72)
            P.cerebro(ctx, 0, 0, 1.0)
            ctx.restore()
            carita(ctx, 560, 650, 46, 0.7, ojos=cara_cer[0], boca=cara_cer[1])
            # nariz y boca por dentro
            ctx.move_to(640, 860)
            ctx.curve_to(720, 840, 820, 850, 860, 880)
            trazo(ctx, PIEL2, 10)
            ctx.move_to(610, 950)
            ctx.curve_to(680, 905, 800, 905, 860, 960)      # paladar
            ctx.line_to(860, 990)
            ctx.curve_to(780, 1010, 680, 1010, 610, 990)
            ctx.close_path()
            ctx.set_source_rgb(*BOCA)
            ctx.fill()
            ctx.move_to(610, 950)
            ctx.curve_to(680, 905, 800, 905, 860, 960)
            trazo(ctx, PALADAR, 18)
            if dolor_paladar > 0.01:
                elipse(ctx, 735, 925, 120, 40)
                ctx.set_source_rgba(1, 0.2, 0.2, 0.5 * dolor_paladar * (0.6 + 0.4 * math.sin(t * 12)))
                ctx.fill()
            if frio > 0.01:
                escarcha(ctx, 735, 935, frio, t, r=90)
            # lengua (sube hasta el paladar)
            ly = lerp(985, 945, lengua)
            ctx.move_to(615, 1000)
            ctx.curve_to(660, ly - 30, 800, ly - 30, 850, ly + 10)
            ctx.curve_to(820, 1015, 680, 1020, 615, 1000)
            rellena(ctx, LENGUA, 6)
            if calor > 0.01:
                elipse(ctx, 735, 930, 140, 60)
                ctx.set_source_rgba(*CALOR, 0.45 * calor)
                ctx.fill()
            if nervio > 0.01:
                ramas = [[(470, 860), (560, 880), (640, 900), (735, 925)],      # al paladar
                         [(470, 860), (600, 760), (720, 640), (800, 600)],      # a la frente
                         [(470, 860), (620, 850), (760, 860), (850, 860)],      # a la cara
                         [(470, 860), (560, 980), (700, 1080), (800, 1100)]]    # a la mandíbula
                for k, r in enumerate(ramas):
                    f = clamp(nervio * 1.3 - k * 0.1)
                    if f <= 0:
                        continue
                    n = max(2, int(len(r) * f + 0.999))
                    pts = r[:n]
                    ctx.move_to(*pts[0])
                    for p in pts[1:]:
                        ctx.line_to(*p)
                    trazo(ctx, INK, 22)
                    ctx.move_to(*pts[0])
                    for p in pts[1:]:
                        ctx.line_to(*p)
                    trazo(ctx, NERVIO, 14)
                ctx.arc(470, 860, 26, 0, TAU)
                rellena(ctx, NERVIO, 6)
                if senal > 0.01:
                    # pulso del paladar al cerebro
                    for k in range(4):
                        f = ((t * 1.4 + k / 4) % 1)
                        x = lerp(735, 470, f)
                        y = lerp(925, 860, f) if f < 1 else 860
                        if f > 0.98:
                            continue
                        ctx.arc(x, y, 14, 0, TAU)
                        ctx.set_source_rgba(1, 0.3, 0.3, senal)
                        ctx.fill()
                    ctx.move_to(470, 860)
                    ctx.line_to(520, 700)
                    trazo(ctx, hx("#FF6B6B"), 8, senal)
    if dolor_frente > 0.01:
        elipse(ctx, 800, 620, 80, 110)
        ctx.set_source_rgba(1, 0.2, 0.2, 0.45 * dolor_frente * (0.6 + 0.4 * math.sin(t * 12)))
        ctx.fill()
    if error > 0.01:
        ctx.move_to(540, 640)
        ctx.curve_to(640, 520, 760, 520, 790, 600)
        ctx.set_dash([18, 12])
        trazo(ctx, ROJO, 10, error)
        ctx.set_dash([])
    # ojo y oreja
    elipse(ctx, 760, 760, 20, 26)
    ctx.set_source_rgb(*INK)
    ctx.fill()
    elipse(ctx, 420, 840, 40, 60)
    rellena(ctx, PIEL, 7)


def d_paladar(ctx, t):
    S.fondo(ctx, t)
    corte = prog(t, T_PALADAR4 - 0.4, 0.5)
    cabeza(ctx, t, corte=corte, dolor_frente=1 - prog(t, T_PALADAR4, 0.4), dolor_paladar=prog(t, T_PALADAR4, 0.4))
    kartel(ctx, "LO SIENTES AQUÍ", 540, 270, 72, t, b(3), t1=T_PALADAR4 - 0.3)
    kartel(ctx, "PALADAR", 540, 270, 96, t, T_PALADAR4 - 0.1, box=PALADAR)
    if t >= T_TECHO - 0.1:
        s = pop(t, T_TECHO - 0.1)
        with en(ctx, 735, 1180, s):
            texto(ctx, "EL TECHO DE TU BOCA", 0, 0, 52, fill=BLANCO)
        ctx.move_to(735, 1130)
        ctx.line_to(735, 1020)
        trazo(ctx, BLANCO, 8, s)


def d_tubitos(ctx, t):
    """Primer plano del paladar: el helado toca, los vasos se cierran y se abren."""
    S.fondo(ctx, t)
    # tejido del paladar arriba
    rrect(ctx, 60, 380, 960, 560, 40)
    rellena(ctx, PALADAR, 12)
    texto(ctx, "PALADAR", 200, 430, 44, fill=INK, stroke=None)
    cierra = prog(t, T_CIERRAN - 0.2, 0.5)
    abre = prog(t, T_ABREN - 0.2, 0.3, "out")
    ancho = lerp(lerp(38, 10, cierra), 54, abre)
    for k, y in enumerate((540, 700, 860)):
        ctx.move_to(60, y)
        ctx.curve_to(360, y - 30, 700, y + 30, 1020, y)
        trazo(ctx, INK, ancho + 12)
        ctx.move_to(60, y)
        ctx.curve_to(360, y - 30, 700, y + 30, 1020, y)
        trazo(ctx, VASO, ancho)
        if abre > 0.3:
            for j in range(5):
                f = ((t - T_ABREN) * 1.8 + j / 5 + k * 0.13) % 1
                x = 60 + f * 960
                ctx.arc(x, y + 30 * (0.5 - abs(f - 0.5)) * 0, ancho * 0.35, 0, TAU)
                ctx.set_source_rgba(1, 0.75, 0.75, 0.9)
                ctx.fill()
    # el helado que sube y toca
    q = ease(clamp((t - T_TOCA + 0.4) / 0.4), "out")
    with en(ctx, 540, lerp(1500, 1180, q), 1.6):
        ctx.arc(0, 0, 160, math.pi, 0)
        rellena(ctx, ROSA, 9)
        for (dx, dy) in ((-60, -60), (40, -100), (80, -40)):
            ctx.arc(dx, dy, 12, 0, TAU)
            ctx.set_source_rgb(*CHOCO)
            ctx.fill()
    frio = prog(t, T_ENFRIA - 0.2, 0.4) * (1 - abre)
    if frio > 0.01:
        rrect(ctx, 60, 380, 960, 560, 40)
        ctx.set_source_rgba(*HIELO, 0.35 * frio)
        ctx.fill()
        escarcha(ctx, 540, 900, frio, t, r=300)
    kartel(ctx, "FRÍO DE GOLPE", 540, 260, 76, t, T_ENFRIA - 0.15, t1=T_CIERRAN - 0.3, box=FRIO)
    kartel(ctx, "SE CIERRAN", 540, 260, 84, t, T_CIERRAN - 0.1, t1=T_ABREN - 0.3, box=hx("#5A6378"), fg=BLANCO)
    kartel(ctx, "SE ABREN", 540, 260, 90, t, T_ABREN - 0.1, box=VASO, fg=BLANCO)
    if t >= T_FUERZA - 0.1:
        destello(ctx, 540, 700, 220, t, T_FUERZA, 0.5)


def d_nervio(ctx, t):
    S.fondo(ctx, t)
    nervio = prog(t, T_NERVIOS - 0.3, 1.2)
    cabeza(ctx, t, nervio=nervio, dolor_paladar=0.6)
    kartel(ctx, "NERVIO GIGANTE", 540, 270, 80, t, T_NERVIOS - 0.15, t1=T_CARA - 0.3, box=NERVIO)
    for (lab, x, y, tt) in (("CARA", 930, 860, T_CARA), ("FRENTE", 850, 520, T_FRENTE9)):
        if t >= tt - 0.15:
            texto(ctx, lab, x, y, 54, fill=NERVIO, alpha=prog(t, tt - 0.15, 0.3))


def d_error(ctx, t):
    S.fondo(ctx, t)
    senal = prog(t, T_AVISO - 0.2, 0.4)
    err = prog(t, T_EQUIVOCA - 0.1, 0.5)
    cabeza(ctx, t, nervio=1.0, senal=senal, dolor_paladar=0.6 * (1 - err), error=err,
           dolor_frente=prog(t, T_FRENTE11 - 0.1, 0.4),
           cara_cer=("wide", "o") if t >= T_EQUIVOCA - 0.1 else ("open", "smile"))
    kartel(ctx, "AVISO", 540, 270, 90, t, T_AVISO - 0.1, t1=T_EQUIVOCA - 0.3)
    sello(ctx, "ERROR", 540, 270, 100, t, T_EQUIVOCA, rot=-6)


def d_brazo(ctx, t):
    S.fondo(ctx, t)
    C.vos(ctx, "dolor", 540, 1350, 1.35)
    pecho = C.punto(540, 1350, 1.35, 230, 530)
    brazo = C.punto(540, 1350, 1.35, 372, 620)
    late = 1 + 0.12 * max(0, math.sin(t * 8)) ** 4
    with en(ctx, pecho[0], pecho[1], 0.9 * late * pop(t, b(12) - 0.1)):
        ctx.move_to(0, 50)
        ctx.curve_to(-90, -10, -60, -80, 0, -40)
        ctx.curve_to(60, -80, 90, -10, 0, 50)
        rellena(ctx, ROJO, 6)
    if t >= T_BRAZO - 0.3:
        a = prog(t, T_BRAZO - 0.3, 0.4)
        ctx.move_to(*pecho)
        ctx.curve_to(pecho[0] + 120, pecho[1] - 40, brazo[0] + 40, brazo[1] - 120, brazo[0], brazo[1] - 20)
        ctx.set_dash([18, 12])
        trazo(ctx, ROJO, 10, a)
        ctx.set_dash([])
        elipse(ctx, brazo[0], brazo[1], 50, 110)
        ctx.set_source_rgba(1, 0.2, 0.2, 0.45 * a * (0.6 + 0.4 * math.sin(t * 12)))
        ctx.fill()
    kartel(ctx, "EL MISMO ERROR", 540, 260, 80, t, b(12) - 0.05)


def d_lengua(ctx, t):
    S.fondo(ctx, t)
    sube = prog(t, T_LENGUA - 0.2, 0.4)
    calor = prog(t, T_CALIENTALO - 0.2, 0.5)
    pasa = prog(t, T_PASA - 0.2, 0.4)
    cabeza(ctx, t, lengua=sube, calor=calor, frio=1 - calor, dolor_frente=1 - pasa,
           cara_cer=("happy", "grin") if pasa > 0.5 else ("open", "flat"))
    kartel(ctx, "LENGUA ARRIBA", 540, 270, 80, t, T_LENGUA - 0.1, t1=T_SEGUNDOS - 0.3, box=hx("#F26F84"), fg=BLANCO)
    if t >= T_SEGUNDOS - 0.2:
        s = pop(t, T_SEGUNDOS - 0.2)
        with en(ctx, 540, 270, s):
            rrect(ctx, -200, -60, 400, 120, 24)
            rellena(ctx, hx("#1A2140"), 8)
            texto(ctx, "%d s" % min(10, int((t - T_SEGUNDOS) * 8)), 0, 4, 70, fill=AMARILLO, stroke=None)
    if t >= T_PASA:
        tilde(ctx, 870, 1250, 1.4 * pop(t, T_PASA))


def d_cierre(ctx, t):
    d_apertura(ctx, t - TOTAL)


S.ESCENAS = [
    (0.0, d_apertura),
    (b(3) - 0.12, d_paladar),
    (b(5) - 0.12, d_tubitos),
    (b(8) - 0.12, d_nervio),
    (b(10) - 0.12, d_error),
    (b(12) - 0.12, d_brazo),
    (b(13) - 0.12, d_lengua),
    (b(15) - 0.12, d_cierre),
]
S.SIN_PUNCH = {d_nervio, d_error}


def eventos():
    E = []

    def ev(t, k, v=1.0, **kw):
        E.append((t, k, v, kw))

    ev(T_CONGELA - 0.15, "crunch", 0.4, d=0.15)
    ev(T_CONGELA - 0.05, "zap", 0.35, d=0.3)
    ev(T_NOSE - 0.2, "pop", 0.35)
    ev(T_FRIO, "clunk", 0.35)
    ev(T_FRENTE2 - 0.1, "boing", 0.3)
    ev(b(3), "whoosh", 0.3)
    ev(T_PALADAR4 - 0.1, "pop", 0.4)
    ev(T_TOCA - 0.4, "whoosh", 0.3)
    ev(T_ENFRIA - 0.15, "zap", 0.3, d=0.3)
    ev(T_CIERRAN - 0.1, "clunk", 0.4)
    ev(T_ABREN - 0.1, "vertido", 0.35)
    ev(T_FUERZA, "golpe", 0.4)
    ev(T_NERVIOS - 0.15, "pop", 0.4)
    ev(T_CARA - 0.15, "pop", 0.3)
    ev(T_FRENTE9 - 0.15, "pop", 0.3)
    ev(T_AVISO - 0.1, "whoosh", 0.3)
    ev(T_EQUIVOCA, "clunk", 0.5)
    ev(b(12) - 0.05, "pop", 0.35)
    ev(T_BRAZO - 0.3, "zap", 0.3, d=0.3)
    ev(T_LENGUA - 0.1, "pop", 0.35)
    ev(T_CALIENTALO - 0.2, "whoosh", 0.25)
    for k in range(6):
        ev(T_SEGUNDOS + k * 0.125, "tick", 0.15, f=1400, d=0.03)
    ev(T_PASA, "ding", 0.4)
    return E


S.eventos = eventos

if __name__ == "__main__":
    S.main()
