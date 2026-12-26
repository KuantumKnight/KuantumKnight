"""Crumpled paper ace, name and short bio."""

import ace_image
from lib import (INK, SILVER, SILVER_DIM, SERIF, esc, font_css, film_defs,
                 film_overlay, write_svg, profile, reveal)

W, H = 860, 300
IW = 186
IH = round(IW * ace_image.H / ace_image.W)
IX, IY = 131, (H - IH) // 2
SHEEN = 7


def card():
    mid_x, mid_y = IX + IW / 2, IY + IH / 2
    return f'''
  <use href="#ace" style="mix-blend-mode:lighten"/>
  <rect x="{IX}" y="{IY}" width="{IW}" height="{IH}" fill="url(#edge)"/>
  <g mask="url(#paper)">
    <g transform="rotate(24 {mid_x} {mid_y})">
      <rect x="{IX - 170}" y="{IY - 140}" width="160" height="{IH + 280}" fill="url(#sheen)">
        <animate attributeName="x" values="{IX - 170};{IX + IW + 10};{IX + IW + 10}" keyTimes="0;0.32;1"
                 dur="{SHEEN}s" begin="2.2s" repeatCount="indefinite"/>
      </rect>
    </g>
  </g>'''


def build():
    me = profile()["identity"]
    name = reveal(.3, f'<text x="437" y="148" font-family="{SERIF}" font-size="52" '
                      f'fill="{SILVER}">{esc(me["name"])}</text>', dur=1.4)
    bio = reveal(.6, f'<text x="440" y="189" font-family="{SERIF}" font-size="29" '
                     f'font-style="italic" fill="{SILVER_DIM}">{esc(me["bio"])}</text>', dur=1.4)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(me["name"])} · {esc(me["bio"])}">
  <defs>{film_defs(W, H, seed=11)}
    <image id="ace" x="{IX}" y="{IY}" width="{IW}" height="{IH}" preserveAspectRatio="xMidYMid meet"
           href="data:image/jpeg;base64,{ace_image.ACE_JPEG_B64}"/>
    <mask id="paper" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">
      <use href="#ace"/>
    </mask>
    <linearGradient id="sheen" x1="0" x2="1">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/>
      <stop offset="0.40" stop-color="#fff" stop-opacity="0.95"/>
      <stop offset="0.55" stop-color="#e9d9d6" stop-opacity="0.35"/>
      <stop offset="0.70" stop-color="#cfdbe3" stop-opacity="0.35"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="edge" cx="0.5" cy="0.5" r="0.62">
      <stop offset="0.72" stop-color="{INK}" stop-opacity="0"/>
      <stop offset="1" stop-color="{INK}" stop-opacity="0.85"/>
    </radialGradient>
    <radialGradient id="spot" cx="{(IX + IW / 2) / W:.3f}" cy="0.5" r="0.42">
      <stop offset="0" stop-color="#fff" stop-opacity="0.05"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </radialGradient>
  </defs>
  {font_css(serif=True, italic=True, mono=())}
  <rect width="{W}" height="{H}" fill="{INK}"/>
  <rect width="{W}" height="{H}" fill="url(#spot)"/>
  <g opacity="0">
    <animate attributeName="opacity" from="0" to="1" dur="2.2s" begin="0.2s" fill="freeze"/>
    <animateTransform attributeName="transform" type="translate" from="0 14" to="0 0" dur="2.2s" begin="0.2s" fill="freeze"
                      calcMode="spline" keyTimes="0;1" keySplines="0.2 0.7 0.3 1"/>
{card()}
  </g>
  {name}
  {bio}
  {film_overlay(W, H)}
</svg>
'''
    write_svg("assets/card_ace.svg", svg)


if __name__ == "__main__":
    build()
