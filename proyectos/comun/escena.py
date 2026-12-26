"""Motor de los Shorts con mundo propio (26/12/2026): personaje articulado y transiciones por escena.

No trae escenarios ni guion visual: eso lo dibuja cada proyecto. Acá solo hay herramientas:
- `Corto`: marco.Short con una transición distinta por escena.
- `persona`: muñeco con brazos y piernas de dos huesos; se le dice dónde van las manos y los pies.
- `fijo`: fondos que se dibujan una vez y se reutilizan.
"""
import math
import os
import random
import sys

import cairo

_AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(_AQUI), "cadena"))
import marco  # noqa: E402
import motor  # noqa: E402
from pantalla import AMARILLO, BLANCO, INK, clamp, ease, hx, lerp, pop, prog, rrect, texto  # noqa: E402,F401
from picante import boquita, carita, cejas, ojo  # noqa: E402,F401
from tierra import ROJO, alfa, cartel, cruz_roja, destello, elipse, en, kartel, rellena, sale, sello, signo, tilde, trazo, zoom  # noqa: E402,F401,E501

W, H, TAU = 1080, 1920, 2 * math.pi
_hx = hx


def hx(h):  # noqa: F811
    """Color en hexa de 3 o 6 cifras, o una tupla que ya está lista."""
    if not isinstance(h, str):
        return h
    h = h.lstrip("#")
    return _hx("".join(c * 2 for c in h) if len(h) == 3 else h)


sin, cos, pi = math.sin, math.cos, math.pi


class Corto(marco.Short):
    """ESCENAS = [(t0, fn, transicion, duracion)]. La transición es de entrada."""

    def __init__(self, *a, sub=None, **kw):
        super().__init__(*a, **kw)
        if sub:
            self.CAPS = motor.Captions(self.WORDS, {"size": 76, "y": 1500, "max_palabras": 3, "max_letras": 18, **sub})

    def escena(self, t):
        return max(k for k, e in enumerate(self.ESCENAS) if t >= e[0])

    def componer(self, ctx, t):
        i = self.escena(t)
        t0, fn, tr, d = (tuple(self.ESCENAS[i]) + ("corte", 0.3))[:4] if len(self.ESCENAS[i]) < 4 else self.ESCENAS[i]
        if i == 0 or tr == "corte" or t - t0 >= d:
            self._capa(ctx, fn, t)
            return
        q = clamp((t - t0) / d)
        ant = self.ESCENAS[i - 1][1]
        if callable(tr):
            tr(ctx, t, q, ant, fn)
            return
        e = ease(q, "inout")
        if tr == "fundido":
            self._capa(ctx, ant, t)
            ctx.push_group()
            self._capa(ctx, fn, t)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(e)
        elif tr in ("izq", "der", "arriba", "abajo"):
            vx, vy = {"izq": (-1, 0), "der": (1, 0), "arriba": (0, -1), "abajo": (0, 1)}[tr]
            for f, k in ((ant, e), (fn, e - 1)):
                ctx.save()
                ctx.translate(vx * W * k, vy * H * k)
                ctx.rectangle(0, 0, W, H)
                ctx.clip()
                self._capa(ctx, f, t)
                ctx.restore()
        elif tr == "iris":
            self._capa(ctx, ant, t)
            ctx.save()
            ctx.arc(540, 860, 1 + 1300 * e, 0, TAU)
            ctx.clip()
            self._capa(ctx, fn, t)
            ctx.restore()
        elif tr == "entra":            # la cámara se mete en la escena anterior
            ctx.save()
            zoom(ctx, 1 + 1.6 * e * e, 540, 860)
            self._capa(ctx, ant, t)
            ctx.restore()
            ctx.push_group()
            ctx.save()
            zoom(ctx, 0.75 + 0.25 * e, 540, 860)
            self._capa(ctx, fn, t)
            ctx.restore()
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp(e * 1.8 - 0.6))
        elif tr == "sale":             # la cámara se aleja
            self._capa(ctx, fn, t)
            ctx.push_group()
            ctx.save()
            zoom(ctx, 1 - 0.75 * e, 540, 860)
            ctx.rectangle(0, 0, W, H)
            ctx.clip()
            self._capa(ctx, ant, t)
            ctx.restore()
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp(2 - 2 * e))
        else:
            raise ValueError(tr)


# ------------------------------------------------------------------ fondos
_FIJOS = {}


def fijo(ctx, nombre, fn, x=0, y=0, w=W, h=H, a=1.0):
    """Dibuja fn(ctx) una sola vez en una superficie de w x h y la pega en (x, y)."""
    if nombre not in _FIJOS:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w), int(h))
        fn(cairo.Context(s))
        _FIJOS[nombre] = s
    ctx.set_source_surface(_FIJOS[nombre], x, y)
    ctx.paint_with_alpha(a) if a < 0.999 else ctx.paint()


def degrade(ctx, x, y, w, h, *cols, a=1.0):
    g = cairo.LinearGradient(0, y, 0, y + h)
    for k, c in enumerate(cols):
        g.add_color_stop_rgba(k / max(1, len(cols) - 1), *(hx(c) if isinstance(c, str) else c), a)
    ctx.rectangle(x, y, w, h)
    ctx.set_source(g)
    ctx.fill()


def luz(ctx, x, y, r, col, a=0.6):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    c = hx(col) if isinstance(col, str) else col
    g.add_color_stop_rgba(0, *c, a)
    g.add_color_stop_rgba(1, *c, 0)
    ctx.set_source(g)
    ctx.arc(x, y, r, 0, TAU)
    ctx.fill()


def caja(ctx, x, y, w, h, col, r=16, b=8, borde=INK):
    rrect(ctx, x, y, w, h, r)
    rellena(ctx, hx(col) if isinstance(col, str) else col, b, borde)


def bola(ctx, x, y, r, col, b=7, ry=None):
    elipse(ctx, x, y, r, ry or r)
    rellena(ctx, hx(col) if isinstance(col, str) else col, b)


def poli(ctx, pts, col=None, b=8, cierra=True, a=1.0):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    if cierra:
        ctx.close_path()
    if col is None:
        trazo(ctx, INK, b, a)
    else:
        rellena(ctx, hx(col) if isinstance(col, str) else col, b, a=a)


def linea(ctx, pts, col, w, a=1.0, borde=0):
    c = hx(col) if isinstance(col, str) else col
    for cc, ww in (((INK, w + 2 * borde),) if borde else ()) + ((c, w),):
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        trazo(ctx, cc, ww, a)


def voluta(ctx, x, y, largo, t, col, w=16, a=1.0, amp=26, rot=0.0, fase=0.0):
    """Hilo de olor que sube desde (x, y), ondea y se afina."""
    if a <= 0.01 or largo <= 1:
        return
    c = hx(col) if isinstance(col, str) else col
    n = 18
    izq, der = [], []
    for k in range(n + 1):
        q = k / n
        px = amp * (0.3 + q) * sin(q * 7 - t * 3.2 + fase)
        dx = amp * (0.3 + q) * 7 * cos(q * 7 - t * 3.2 + fase) / largo
        g = w * 0.5 * (0.35 + 0.9 * sin(pi * (0.15 + 0.8 * q))) * (1 if 0 < k < n else 0.1)
        m = math.hypot(1, dx)
        izq.append((px - g / m, -largo * q - g * dx / m))
        der.append((px + g / m, -largo * q + g * dx / m))
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.move_to(*izq[0])
    for p in izq[1:] + der[::-1]:
        ctx.line_to(*p)
    ctx.close_path()
    g = cairo.LinearGradient(0, 0, 0, -largo)
    for q, v in ((0, 0.0), (0.12, 1.0), (0.6, 0.7), (1, 0.0)):
        g.add_color_stop_rgba(q, *c, a * v)
    ctx.set_source(g)
    ctx.fill()
    ctx.restore()


def azar(n, *rangos, semilla=1):
    r = random.Random(semilla)
    return [tuple(r.uniform(a, b) for a, b in rangos) for _ in range(n)]


# ------------------------------------------------------------------ personaje articulado
BASE = dict(piel="#F2BE94", pelo="#3B2A22", peinado="corto", remera="#4C8DFF", pantalon="#2E3A5C", zapato="#22222A",
            manga="corta", barba=None, lentes=False, vestido=False, gorro=None, panza=0)


def look(**kw):
    return {**BASE, **kw}


def _codo(ax, ay, bx, by, l1, l2, lado):
    dx, dy = bx - ax, by - ay
    d = math.hypot(dx, dy) or 1e-6
    m = (l1 + l2) * 0.999
    if d > m:
        bx, by = ax + dx * m / d, ay + dy * m / d
        dx, dy, d = bx - ax, by - ay, m
    d = max(d, abs(l1 - l2) + 1)
    a = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
    h = math.sqrt(max(0, l1 * l1 - a * a)) * lado
    return (ax + dx * a / d - dy * h / d, ay + dy * a / d + dx * h / d), (bx, by)


def _miembro(ctx, p, col1, col2, w1, w2, fin=None):
    a, c, d = p
    for cc, dw in ((INK, 13), (None, 0)):
        for (u, v), col, w in (((c, d), col2, w2), ((a, c), col1, w1)):
            ctx.move_to(*u)
            ctx.line_to(*v)
            trazo(ctx, cc or hx(col), w + dw)


def _cabello(ctx, L, r):
    k, col = L["peinado"], hx(L["pelo"])
    if k == "calvo":
        for sx in (-1, 1):
            elipse(ctx, sx * (r - 2), -6, 15, 28)
            rellena(ctx, col, 6)
        return
    ctx.move_to(-r - 3, 4)
    ctx.curve_to(-r - 12, -r * 1.05, -r * 0.5, -r * 1.35, 0, -r * 1.3)
    ctx.curve_to(r * 0.5, -r * 1.35, r + 12, -r * 1.05, r + 3, 4)
    if k in ("corto", "canas"):
        ctx.line_to(r * 0.78, -r * 0.42)
        for q in (0.35, 0.0, -0.4):
            ctx.line_to(r * (q + 0.2), -r * 0.62)
            ctx.line_to(r * q, -r * 0.4)
        ctx.line_to(-r * 0.78, -r * 0.5)
    else:
        ctx.curve_to(r * 0.8, -r * 0.62, r * 0.3, -r * 0.8, -r * 0.1, -r * 0.8)
        ctx.curve_to(-r * 0.5, -r * 0.78, -r * 0.8, -r * 0.5, -r - 3, 4)
    ctx.close_path()
    rellena(ctx, col, 7)


def persona(ctx, x, y, s, L, md=None, mi=None, pd=None, pi_=None, inclina=0.0, cabeza=0.0, ojos="open", boca="smile",
            ceja=None, mira=(0, 0), rot=0.0, cd=-1, ci=1, rd=-1, ri=1, atras=(), rubor=False, cara=0, gira=1,
            en_mano=None, tiembla=0.0):
    """Muñeco con la cadera en (x, y). Manos y pies en unidades propias, relativos a la cadera (y negativo = arriba).

    md/mi: mano derecha/izquierda de la pantalla. pd/pi_: pies. cd/ci, rd/ri: lado al que se doblan codos y rodillas.
    atras: manos que van detrás del cuerpo ("d", "i"). cara: -1..1, corre la cara hacia un lado. gira=-1 espeja.
    en_mano: función(ctx, "d"|"i") dibujada en el lugar de cada mano, por debajo de los dedos.
    """
    md, mi = md or (80, 14), mi or (-80, 14)
    pd, pi_ = pd or (30, 184), pi_ or (-30, 184)
    with en(ctx, x, y, s, rot):
        if gira < 0:
            ctx.scale(-1, 1)
        ci_, si_ = cos(inclina), sin(inclina)
        T = lambda px, py: (px * ci_ - py * si_, px * si_ + py * ci_)  # noqa: E731
        hombro = {"d": T(50, -128), "i": T(-50, -128)}

        def brazo(k):
            m, lado = (md, cd) if k == "d" else (mi, ci)
            if m[1] < hombro[k][1] - 30:          # mano por encima del hombro: el codo queda hacia afuera
                lado = -lado
            c, f = _codo(*hombro[k], *m, 78, 74, lado)
            largo = L["manga"] == "larga"
            _miembro(ctx, (hombro[k], c, f), L["remera"], L["remera"] if largo else L["piel"], 32, 26 if largo else 22)
            if en_mano:
                ctx.save()
                ctx.translate(*f)
                en_mano(ctx, k)
                ctx.restore()
            ctx.arc(*f, 17, 0, TAU)
            rellena(ctx, hx(L["piel"]), 6)

        for k in atras:
            brazo(k)
        for sx, p, lado in ((-1, pi_, ri), (1, pd, rd)):
            a = (sx * 24, -4)
            c, f = _codo(*a, *p, 94, 92, lado)
            _miembro(ctx, (a, c, f), L["pantalon"] if not L["vestido"] else L["piel"], L["pantalon"] if not L["vestido"] else L["piel"], 40, 34)
            ang = math.atan2(f[1] - c[1], f[0] - c[0]) - pi / 2
            with en(ctx, *f, 1, ang * 0.6):
                rrect(ctx, -20 + (8 if sx > 0 else -16), -12, 52, 28, 13)
                rellena(ctx, hx(L["zapato"]), 6)
        # torso
        ctx.save()
        ctx.rotate(inclina)
        if L["peinado"] == "largo":
            with en(ctx, 0, -232, 1, cabeza):
                rrect(ctx, -90, -70, 180, 196, 50)
                rellena(ctx, hx(L["pelo"]), 7)
        pz = L["panza"]
        ctx.move_to(-44, -152)
        ctx.curve_to(-72, -150, -66, -90, -50 - pz, -40)
        ctx.line_to(-46 - pz * 0.6 - (26 if L["vestido"] else 0), 14 + (44 if L["vestido"] else 0))
        ctx.line_to(46 + pz * 0.6 + (26 if L["vestido"] else 0), 14 + (44 if L["vestido"] else 0))
        ctx.line_to(50 + pz, -40)
        ctx.curve_to(66, -90, 72, -150, 44, -152)
        ctx.close_path()
        rellena(ctx, hx(L["remera"]), 7)
        if L.get("tiradores"):
            for sx in (-1, 1):
                linea(ctx, [(sx * 28, -148), (sx * 30, 10)], L["tiradores"], 12, borde=3)
        if L.get("guardapolvo"):
            linea(ctx, [(0, -148), (0, 10)], "#9AA6BC", 5)
            caja(ctx, 12, -98, 28, 30, "#DCE5F5", 4, 4)
        # cuello y cabeza
        rrect(ctx, -17, -176, 34, 38, 10)
        rellena(ctx, hx(L["piel"]), 6)
        r = 74
        with en(ctx, tiembla * sin(x + tiembla * 9), -232, 1, cabeza):
            if L["peinado"] == "rodete":
                ctx.arc(0, -r - 26, 34, 0, TAU)
                rellena(ctx, hx(L["pelo"]), 7)
            if L["peinado"] == "rulos":
                for k in range(11):
                    an = pi + k * pi / 10
                    ctx.arc((r + 6) * cos(an), (r + 4) * sin(an) - 6, 27, 0, TAU)
                    rellena(ctx, hx(L["pelo"]), 7)
            for sx in (-1, 1):
                ctx.arc(sx * (r + 1), 8, 16, 0, TAU)
                rellena(ctx, hx(L["piel"]), 6)
            ctx.move_to(-r, -16)
            ctx.curve_to(-r, -r * 1.25, r, -r * 1.25, r, -16)
            ctx.curve_to(r, 52, 42, 74, 0, 74)
            ctx.curve_to(-42, 74, -r, 52, -r, -16)
            rellena(ctx, hx(L["piel"]), 7)
            fx = cara * 20
            if L["barba"]:
                ctx.move_to(-r + 3, 6)
                ctx.curve_to(-r + 2, 66, -34, 84, 0, 84)
                ctx.curve_to(34, 84, r - 2, 66, r - 3, 6)
                ctx.curve_to(44, 34, 40, 20, 0 + fx, 22)
                ctx.curve_to(-40, 20, -44, 34, -r + 3, 6)
                rellena(ctx, hx(L["barba"]), 6)
            _cabello(ctx, L, r)
            if L["gorro"]:
                L["gorro"](ctx)
            carita(ctx, fx, -6, 62, 0.82, ojos=ojos, boca=boca, ceja=ceja, look=mira, rubor=rubor, dy_boca=42)
            ctx.move_to(fx - 5 + cara * 5, 12)
            ctx.curve_to(fx + 10 + cara * 6, 18, fx + 6 + cara * 5, 26, fx - 6, 25)
            trazo(ctx, INK, 4.5, 0.75)
            if L["lentes"]:
                for sx in (-1, 1):
                    ctx.arc(fx + sx * 31, -6, 29, 0, TAU)
                    trazo(ctx, INK, 6)
        ctx.restore()
        for k in "id":
            if k not in atras:
                brazo(k)


def anda(f, paso=44, alza=26):
    """Pies y manos de una caminata; f en radianes."""
    return dict(pd=(20 + paso * sin(f), 184 - alza * max(0, cos(f))), pi_=(-20 - paso * sin(f), 184 - alza * max(0, -cos(f))),
                md=(70 - 46 * sin(f), -6 - 8 * abs(sin(f))), mi=(-70 + 46 * sin(f), -6 - 8 * abs(sin(f))))


def sentado(ds=1.0):
    return dict(pd=(96 * ds, 104), pi_=(44 * ds, 104), rd=-1 if ds > 0 else 1, ri=-1 if ds > 0 else 1)


def pestanea(t, ojos="open", cada=3.3, fase=1.0):
    return "closed" if ojos in ("open", "wide") and (t + fase) % cada < 0.13 else ojos
