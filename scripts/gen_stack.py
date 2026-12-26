"""Single line of engraved silver logos with a moving reflection."""

from lib import (BLOOD, INK, SERIF, SILVER, SILVER_DIM, esc, film_defs,
                 film_overlay, font_css, profile, write_svg)
from logos import LOGOS

W, H = 860, 110
MARGIN = 16
GAP = 36
# Thin outlines need a little more area than solid marks at this size.
SIZES = {
    "python": 37, "pytorch": 38, "ollama": 41, "fastapi": 35, "sqlite": 38,
    "typescript": 33, "react": 41, "nextdotjs": 35, "threedotjs": 37,
    "rust": 41, "kalilinux": 46,
}


def divider(x):
    """A red spade between two tapered silver rules."""
    return f'''<g transform="translate({x:g} {H // 2})">
    <path id="rule" fill="{SILVER_DIM}" d="M0 -45L.8 -20L0 -12L-.8 -20Z"/>
    <use href="#rule" transform="rotate(180)"/>
    <path fill="{BLOOD}" d="M0 -8C2 -5 7 -2 7 2C7 6 3 7 1 4L2.5 8H-2.5L-1 4C-3 7 -7 6 -7 2C-7 -2 -2 -5 0 -8Z"/>
  </g>'''


def build():
    stack = profile()["stack"]
    split = len(stack) // 2
    step = (W - 2 * MARGIN - GAP) / len(stack)
    marks, labels = [], []
    for i, item in enumerate(stack):
        x = MARGIN + step * (i + .5) + (GAP if i >= split else 0)
        slug = item["logo"]
        size = SIZES.get(slug, 37)
        marks.append(f'<path transform="translate({x - size / 2:g} {41 - size / 2:g}) scale({size / 24:.5f})" '
                     f'd="{LOGOS[slug]}"/>')
        labels.append(f'<text x="{x:g}" y="85">{esc(item["name"])}</text>')
    names = ", ".join(esc(item["name"]) for item in stack)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Tech stack — {names}">
  <defs>
    {film_defs(W, H, seed=43)}
    <clipPath id="marks">{''.join(marks)}</clipPath>
    <linearGradient id="metal" x1="0" x2="0" y1="21" y2="62" gradientUnits="userSpaceOnUse">
      <stop stop-color="#f7f4ec"/>
      <stop offset=".48" stop-color="{SILVER}"/>
      <stop offset="1" stop-color="#a9a59c"/>
    </linearGradient>
    <pattern id="hatch" width="3" height="3" patternUnits="userSpaceOnUse" patternTransform="rotate(34)">
      <path d="M0 0V3" stroke="{INK}" stroke-width="2"/>
    </pattern>
    <linearGradient id="reflection">
      <stop stop-color="{SILVER}" stop-opacity="0"/>
      <stop offset=".36" stop-color="{SILVER_DIM}" stop-opacity=".22"/>
      <stop offset=".58" stop-color="#fffef8" stop-opacity=".9"/>
      <stop offset="1" stop-color="#fffef8" stop-opacity="0"/>
    </linearGradient>
  </defs>
  {font_css(serif=True, mono=())}
  <style>
    @media (max-width: 600px) {{
      #labels {{font-size:18px;fill:{SILVER}}}
    }}
    @media (prefers-reduced-motion: no-preference) {{
      #light {{animation: pass 10s infinite}}
    }}
    @keyframes pass {{
      0%,72% {{transform:translateX(-210px) skewX(-24deg);animation-timing-function:cubic-bezier(.28,.1,.72,.9)}}
      100% {{transform:translateX(900px) skewX(-24deg)}}
    }}
  </style>
  <rect width="{W}" height="{H}" fill="{INK}"/>
  <g clip-path="url(#marks)">
    <rect width="{W}" height="{H}" fill="url(#metal)"/>
    <rect width="{W}" height="{H}" fill="url(#hatch)" opacity=".15"/>
    <rect id="light" width="206" height="{H}" fill="url(#reflection)" transform="translate(-210 0)"/>
  </g>
  {divider(MARGIN + step * split + GAP / 2)}
  <g id="labels" text-anchor="middle" font-family="{SERIF}" font-size="17" fill="#b8b4ab">{''.join(labels)}</g>
  {film_overlay(W, H, vignette=False)}
</svg>
'''
    write_svg("assets/stack.svg", svg)


if __name__ == "__main__":
    build()
