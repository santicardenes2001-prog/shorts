"""Piezas compartidas de los Shorts hechos con la referencia de los 5 más vistos (21/12/2026).

Vos (el personaje del kit) dibujado con cairosvg, igual que en `voz.py`, con poses nombradas.
"""
import functools
import io
import os
import sys

import cairo
import cairosvg

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, RAIZ)
import kit  # noqa: E402

POSES = {
    "neutral": dict(),
    "habla": dict(mouth_kind="mid"),
    "o": dict(eyes="wide", brows="up", mouth_kind="o"),
    "contento": dict(eyes="happy", brows="happy", mouth_kind="open_smile"),
    "pulgar": dict(eyes="happy", brows="happy", mouth_kind="open_smile", arm_kind="thumb"),
    "aburrido": dict(eyes="tired", brows="neutral", mouth_kind="flat"),
    "dolor": dict(eyes="squint", brows="sad", mouth_kind="flat"),
    "cansado": dict(eyes="tired", brows="sad", mouth_kind="flat"),
    "mira": dict(look=(1, -0.3)),
    "manos_arriba": dict(eyes="squint", brows="happy", mouth_kind="open_smile", arm_kind="up"),
    "cerrado": dict(eyes="closed"),
}


@functools.lru_cache(maxsize=None)
def _superficie(pose):
    body = kit.vos(**POSES[pose])
    png = cairosvg.svg2png(bytestring=kit.svg(520, 820, body).encode(), output_width=1040, output_height=1640)
    return cairo.ImageSurface.create_from_png(io.BytesIO(png))


def vos(ctx, pose, x, y, k=1.0, alpha=1.0, rot=0.0):
    """Vos con los pies en (x, y); k = 1 es el dibujo a 520x820."""
    if alpha <= 0.01 or k <= 0.01:
        return
    s = _superficie(pose)
    ctx.save()
    ctx.translate(x, y)
    if rot:
        ctx.rotate(rot)
    ctx.scale(k / 2, k / 2)
    ctx.translate(-520, -1612)
    ctx.set_source_surface(s, 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_GOOD)
    ctx.paint_with_alpha(alpha)
    ctx.restore()


def punto(x, y, k, sx, sy):
    """Punto del dibujo de Vos (svg 520x820) en la pantalla, con los pies en (x, y)."""
    return x + (sx - 260) * k, y + (sy - 806) * k


def parpadea(t, cada=3.1, dura=0.12, fase=0.0):
    return ((t + fase) % cada) < dura


# ------------------------------------------------------------------ piezas dibujadas con cairo
import math  # noqa: E402

TAU = 2 * math.pi
INK = (0x22 / 255, 0x22 / 255, 0x22 / 255)
PIEL = (0xF8 / 255, 0xC9 / 255, 0xA0 / 255)


def _rr(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


def _relleno(ctx, col, w=8):
    ctx.set_source_rgb(*col)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(w)
    ctx.stroke()


def mano(ctx, x, y, s, rot, manga, t=0.0, mueve=0.0, piel=PIEL):
    """Mano con manga que apunta hacia +x (rot en radianes). mueve > 0: los dedos hacen cosquillas."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    _rr(ctx, -330, -52, 260, 104, 30)
    _relleno(ctx, manga)
    for k, dy in enumerate((-36, -12, 12, 36)):
        a = mueve * 0.35 * math.sin(t * 22 + k * 1.3)
        ctx.save()
        ctx.translate(40, dy)
        ctx.rotate(a)
        _rr(ctx, 0, -11, 92 - abs(k - 1.5) * 10, 22, 11)
        _relleno(ctx, piel, 6)
        ctx.restore()
    ctx.save()
    ctx.translate(-10, -44)
    ctx.rotate(-0.9)
    _rr(ctx, 0, -12, 62, 24, 12)
    _relleno(ctx, piel, 6)
    ctx.restore()
    ctx.new_sub_path()
    ctx.save()
    ctx.scale(1.0, 0.9)
    ctx.arc(-10, 0, 62, 0, TAU)
    ctx.restore()
    _relleno(ctx, piel, 7)
    ctx.restore()


def pluma(ctx, x, y, s, rot, col=(1, 1, 1)):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    ctx.move_to(0, -120)
    ctx.curve_to(70, -60, 46, 70, 0, 120)
    ctx.curve_to(-46, 70, -70, -60, 0, -120)
    ctx.close_path()
    _relleno(ctx, col, 6)
    ctx.move_to(0, -110)
    ctx.line_to(0, 150)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.restore()


def medidor(ctx, x, y, w, h, nivel, col, etiqueta=None, texto_fn=None):
    """Barra vertical que se llena de abajo arriba (nivel 0..1)."""
    _rr(ctx, x - w / 2, y - h, w, h, w / 2)
    ctx.set_source_rgb(0.1, 0.13, 0.25)
    ctx.fill()
    nivel = max(0.0, min(1.0, nivel))
    if nivel > 0.01:
        ctx.save()
        _rr(ctx, x - w / 2, y - h, w, h, w / 2)
        ctx.clip()
        ctx.rectangle(x - w / 2, y - h * nivel, w, h * nivel)
        ctx.set_source_rgb(*col)
        ctx.fill()
        ctx.restore()
    _rr(ctx, x - w / 2, y - h, w, h, w / 2)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(8)
    ctx.stroke()
    if etiqueta and texto_fn:
        texto_fn(ctx, etiqueta, x, y + 50, 44)
