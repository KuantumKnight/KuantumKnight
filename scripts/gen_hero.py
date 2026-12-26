"""Animated ASCII spade and profile handle."""

import re

from lib import (INK, SILVER, SILVER_DIM, BLOOD, SERIF, MONO,
                 esc, font_css, film_defs, film_overlay, write_svg, profile, reveal)
from gen_ascii import frames, ROWS

W, H = 860, 300
BAR = 10                      # letterbox bar height
FS, LH, CW = 10, 11, 6.0      # ascii font size / line height / glyph width
TURN = 7.5                    # seconds per full rotation


def row(x0, y, line):
    """one ascii row. whitespace isn't reliable inside an <img> svg, so each
    run of glyphs gets its own x instead of leaning on leading spaces."""
    runs = "".join(
        f'<tspan x="{x0 + m.start() * CW:g}">{esc(m.group())}</tspan>'
        for m in re.finditer(r"\S+", line))
    return f'<text y="{y}">{runs}</text>'


def spade():
    fr = frames()
    n = len(fr)
    x0 = 44
    y0 = BAR + (H - 2 * BAR - ROWS * LH) // 2 + 8
    groups = []
    for k, rows in enumerate(fr):
        a, b = k / n, (k + 1) / n
        if k == 0:
            vals, times = "visible;hidden", f"0;{b:.4f}"
        elif k == n - 1:
            vals, times = "hidden;visible", f"0;{a:.4f}"
        else:
            vals, times = "hidden;visible;hidden", f"0;{a:.4f};{b:.4f}"
        text = "".join(row(x0, y0 + j * LH, r)
                       for j, r in enumerate(rows) if r.strip())
        groups.append(
            f'<g visibility="{"visible" if k == 0 else "hidden"}">'
            f'<animate attributeName="visibility" values="{vals}" keyTimes="{times}" '
            f'calcMode="discrete" dur="{TURN}s" repeatCount="indefinite"/>{text}</g>')
    return (f'<g font-family="{MONO}" font-size="{FS}" fill="{SILVER}" '
            f'opacity="0">'
            f'<animate attributeName="opacity" from="0" to="1" dur="2.4s" begin="0.3s" fill="freeze"/>'
            + "".join(groups) + '</g>')


def build():
    me = profile()["identity"]
    X = 440
    title = reveal(.25, f'<text x="{X-3}" y="151" font-family="{SERIF}" font-size="62" '
                        f'fill="{SILVER}">{esc(me["handle"])}</text>')
    tagline = reveal(.55, f'<rect x="{X}" y="180" width="6" height="6" fill="{BLOOD}"/>'
                          f'<text id="focus" x="{X+17}" y="190" font-family="{MONO}" font-size="17" '
                          f'fill="{SILVER_DIM}">{esc(me["tagline"])}</text>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(me["handle"])} — {esc(me["tagline"])}">
  <defs>{film_defs(W, H, seed=3)}</defs>
  {font_css(serif=True)}
  <style>
    @media (max-width: 600px) {{
      #focus {{font-family:{SERIF};font-size:29px;fill:{SILVER}}}
    }}
  </style>
  <rect width="{W}" height="{H}" fill="{INK}"/>
  {spade()}
  {title}
  {tagline}
  {film_overlay(W, H, bars=BAR)}
</svg>
'''
    write_svg("assets/hero.svg", svg)


if __name__ == "__main__":
    build()
