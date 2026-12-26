"""Linked project cards with a numbered title, a brief description and a print."""

import math

from lib import (INK, SILVER, SILVER_DIM, ASH, BLOOD, SERIF, MONO, esc,
                 font_css, film_defs, film_overlay, write_svg, collect, profile)
from poster_images import POSTERS

W, H = 860, 220
BAR = 10
TX = 190                     # text column
PX = 430                     # poster occupies the right half

# Each reflection follows one piece of the engraving. Coordinates are local
# to the 430 x 220 print, measured from the hinge or petal base to its tip.
# (start time, start x/y, end x/y, radius across the direction of travel)
REFLECTIONS = {
    "flypoker": (
        (.20, 203,  75, 155, 203, 36),
        (.32, 231,  75, 276, 203, 36),
    ),
    "bugbouncer": (
        (2.20, 207,  56, 218, 189, 48),
        (2.65, 184, 126,  78,  66, 42),
        (2.78, 244, 126, 349,  66, 42),
    ),
    "lotusmcp": (
        (4.75, 211, 133, 184,  19, 44),
        (5.03, 220, 120, 281,  33, 42),
        (5.35, 198, 135, 107, 106, 34),
        (5.53, 231, 142, 336,  93, 38),
        (5.80, 228, 145, 341, 161, 23),
    ),
}


def reflections(key):
    # Only the light moves. Resampling the one-bit artwork would make the
    # individual dots jump between pixels, especially on smaller screens.
    out = []
    for delay, x, y, end_x, end_y, width in REFLECTIONS.get(key, ()):
        dx, dy = end_x - x, end_y - y
        angle = math.degrees(math.atan2(dy, dx))
        out.append(f'''<g transform="translate({x} {y}) rotate({angle:.2f})">
        <ellipse class="reflection" rx="47" ry="{width}" opacity="0"
                 style="--distance:{math.hypot(dx, dy):.2f}px;animation-delay:{delay}s"/>
      </g>''')
    return "\n      ".join(out)


def backdrop(key):
    """Keep the silver print and use its dots as a mask for the reflections."""
    w, h, b64 = POSTERS[key]
    return f'''<defs>
    <image id="print" width="{w}" height="{h}" style="image-rendering:pixelated"
           href="data:image/png;base64,{b64}"/>
    <mask id="ink" maskUnits="userSpaceOnUse" x="0" y="0" width="{w}" height="{h}">
      <use href="#print"/>
    </mask>
    <radialGradient id="silver">
      <stop stop-color="#fffcf5"/>
      <stop offset=".38" stop-color="#fffaf2" stop-opacity=".66"/>
      <stop offset="1" stop-color="{SILVER}" stop-opacity="0"/>
    </radialGradient>
    <filter id="tint" color-interpolation-filters="sRGB">
      <feColorMatrix values="0 0 0 0 0.847  0 0 0 0 0.835  0 0 0 0 0.808  0.3 0.3 0.3 0 0"/>
    </filter>
    <linearGradient id="fadeg" x1="{PX + 100}" x2="{PX + 300}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/>
    </linearGradient>
    <mask id="fade" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">
      <rect width="{W}" height="{H}" fill="url(#fadeg)"/>
    </mask>
  </defs>
  <g mask="url(#fade)">
    <g transform="translate({PX} 0)">
      <use href="#print" filter="url(#tint)" opacity=".62"/>
      <g mask="url(#ink)" fill="url(#silver)">
        {reflections(key)}
      </g>
    </g>
  </g>'''


def _star(cx, cy, r):
    pts = []
    for k in range(10):
        rad = r if k % 2 == 0 else r * 0.42
        a = math.pi / 2 + k * math.pi / 5
        pts.append(f"{cx + rad * math.cos(a):.1f},{cy - rad * math.sin(a):.1f}")
    return "M" + " L".join(pts) + " Z"


def star_count(x, stars):
    digits = len(str(stars))
    return (f'<path d="{_star(x + 5, 84, 6)}" fill="{BLOOD}"/>'
            f'<text x="{x + 16}" y="94" font-family="{SERIF}" font-size="28" fill="{SILVER}">{stars}</text>'
            f'<text x="{x + 20 + digits * 14}" y="94" font-family="{MONO}" font-size="10" '
            f'letter-spacing="1.5" fill="{ASH}">STARS</text>')


def card(idx, p, stars=None):
    num = f"{idx + 1:02d}"
    numeral = (f'<text x="36" y="138" font-family="{SERIF}" font-size="118" '
               f'fill="#2a2926">{num}</text>')
    head = (f'<text x="{TX - 2}" y="94" font-family="{SERIF}" font-size="44" '
            f'fill="{SILVER}">{esc(p["name"])}</text>')
    if stars:
        head += star_count(TX + len(p["name"]) * 0.43 * 44 + 18, stars)
    body = (f'<text id="brief" x="{TX}" y="130" font-family="{SERIF}" font-size="22" '
            f'fill="{SILVER}">{esc(p["brief"])}</text>')
    foot = (f'<text id="tools" x="{TX}" y="165" font-family="{MONO}" font-size="13" '
            f'letter-spacing="0.5" fill="{SILVER_DIM}">{esc(" · ".join(p["chips"]))}</text>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(p["name"])} — {esc(p["brief"])}">
  <defs>{film_defs(W, H, seed=20 + idx)}</defs>
  {font_css(serif=True)}
  <style>
    @media (max-width: 600px) {{
      #brief {{font-size:28px}}
      #tools {{font-size:18px}}
    }}
    @media (prefers-reduced-motion: no-preference) {{
      .reflection {{animation: catch 10s cubic-bezier(.3,0,.4,1) infinite}}
    }}
    @keyframes catch {{
      0% {{transform:translateX(0);opacity:0}}
      7%,14% {{opacity:.48}}
      23%,100% {{transform:translateX(var(--distance));opacity:0}}
    }}
  </style>
  <rect width="{W}" height="{H}" fill="{INK}"/>
  {backdrop(p["id"])}
  {numeral}
  {head}
  {body}
  {foot}
  {film_overlay(W, H, bars=BAR, vignette=False)}
</svg>
'''
    write_svg(f"assets/card_{p['id']}.svg", svg)


def build():
    d = collect()
    for i, p in enumerate(profile()["projects"]):
        card(i, p, d["bugbouncer_stars"] if p["id"] == "bugbouncer" else None)


if __name__ == "__main__":
    build()
