"""Matte silver logos with a slow, continuous shift in light."""

from lib import (INK, SERIF, SILVER, esc, film_defs,
                 film_overlay, font_css, profile, write_svg)
from logos import LOGOS

W, H = 860, 110
MARGIN = 16

# Thin outlines need a little more area than solid marks at this size.
SIZES = {
    "python": 37, "pytorch": 38, "ollama": 41, "fastapi": 35, "sqlite": 38,
    "typescript": 33, "react": 41, "nextdotjs": 35, "threedotjs": 37,
    "rust": 41, "kalilinux": 46,
}


def build():
    stack = profile()["stack"]
    step = (W - 2 * MARGIN) / len(stack)
    marks, labels = [], []
    for i, item in enumerate(stack):
        x = MARGIN + step * (i + .5)
        slug = item["logo"]
        size = SIZES.get(slug, 37)
        marks.append(f'<path transform="translate({x - size / 2:g} {41 - size / 2:g}) scale({size / 24:.5f})" '
                     f'd="{LOGOS[slug]}"/>')
        labels.append(f'<text x="{x:g}" y="85">{esc(item["name"])}</text>')
    names = ", ".join(esc(item["name"]) for item in stack)

    # Translate the light by exactly one gradient period per loop. The grain,
    # outlines and captions stay fixed, including at the loop boundary.
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Tech stack — {names}">
  <defs>
    {film_defs(W, H, seed=43)}
    <clipPath id="marks">{''.join(marks)}</clipPath>
    <linearGradient id="metal" x1="0" x2="0" y1="21" y2="62" gradientUnits="userSpaceOnUse">
      <stop stop-color="#f1efe9"/>
      <stop offset=".48" stop-color="#e1ded7"/>
      <stop offset="1" stop-color="#c4c0b8"/>
    </linearGradient>
    <filter id="matte" x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency=".64" numOctaves="2" seed="17"/>
      <feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  .23 0 0 0 -.06"/>
    </filter>
    <linearGradient id="reflection" gradientUnits="userSpaceOnUse" x2="{W}" spreadMethod="repeat">
      <stop stop-color="{INK}" stop-opacity=".06"/>
      <stop offset=".12" stop-color="{INK}" stop-opacity="0"/>
      <stop offset=".19" stop-color="#fffef8" stop-opacity=".18"/>
      <stop offset=".245" stop-color="#fffef8" stop-opacity=".62"/>
      <stop offset=".31" stop-color="#fffef8" stop-opacity=".24"/>
      <stop offset=".43" stop-color="#fffef8" stop-opacity="0"/>
      <stop offset=".54" stop-color="{INK}" stop-opacity=".08"/>
      <stop offset=".66" stop-color="{INK}" stop-opacity="0"/>
      <stop offset=".79" stop-color="#fffef8" stop-opacity=".42"/>
      <stop offset=".94" stop-color="#fffef8" stop-opacity="0"/>
      <stop offset="1" stop-color="{INK}" stop-opacity=".06"/>
    </linearGradient>
  </defs>
  {font_css(serif=True, mono=())}
  <style>
    @media (max-width: 600px) {{
      #labels {{font-size:18px;fill:{SILVER}}}
    }}
    @media (prefers-reduced-motion: no-preference) {{
      #light {{animation: drift 10s linear infinite}}
    }}
    @keyframes drift {{
      from {{transform:translateX(0)}}
      to {{transform:translateX({W}px)}}
    }}
  </style>
  <rect width="{W}" height="{H}" fill="{INK}"/>
  <g clip-path="url(#marks)">
    <rect width="{W}" height="{H}" fill="url(#metal)"/>
    <rect width="{W}" height="66" filter="url(#matte)"/>
    <g transform="skewX(-28)">
      <rect id="light" x="{-W}" width="{3 * W}" height="66" fill="url(#reflection)"/>
    </g>
  </g>
  <g id="labels" text-anchor="middle" font-family="{SERIF}" font-size="17" fill="#b8b4ab">{''.join(labels)}</g>
  {film_overlay(W, H, vignette=False)}
</svg>
'''
    write_svg("assets/stack.svg", svg)


if __name__ == "__main__":
    build()
