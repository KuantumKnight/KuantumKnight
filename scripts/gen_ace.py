"""A stationary paper ace with reflected light on its folds."""

import ace_image
from lib import (INK, SILVER, SILVER_DIM, SERIF, esc, font_css, film_defs,
                 film_overlay, write_svg, profile)

W, H = 860, 300
IW = 186
IH = round(IW * ace_image.H / ace_image.W)
IX, IY = 131, (H - IH) // 2

# Trace the lit side of each crease in the original 450 x 674 photograph.
# The mask combines a narrow ridge with a softer reflection on the paper.
CREASES = (
    "M221 14Q264 17 277 25L291 43L314 59L326 64L376 106L391 126L425 136",
    "M150 122L186 108L229 92L251 94L278 99L314 113L348 111L377 116",
    "M151 125L135 155Q106 213 78 268",
    "M23 263L56 266L84 278L111 286L140 292L160 290Q207 301 233 300L276 278",
    "M282 281L314 293L351 315L382 328L416 325L430 321",
    "M21 350L91 324L145 308L191 305",
    "M38 443L69 411L101 404L130 391L178 350L212 325",
    "M172 455Q187 431 218 413L261 428Q285 425 317 398L386 333L421 327",
    "M292 505L321 447L350 405L399 362L424 336",
    "M168 455L183 482L212 490L256 499L278 514L285 530",
    "M65 504L94 518L116 508L144 500L168 476",
    "M109 514L128 518L147 544L163 582",
)


def folds():
    return f'''<path id="ridges" d="{' '.join(CREASES)}" fill="none" stroke="white" stroke-linecap="round"/>
    <filter id="soft" x="-25%" y="-25%" width="150%" height="150%">
      <feGaussianBlur stdDeviation="8"/>
    </filter>
    <mask id="folds" maskUnits="userSpaceOnUse" x="0" y="0" width="{ace_image.W}" height="{ace_image.H}">
      <use href="#ridges" stroke-width="30" opacity=".56" filter="url(#soft)"/>
      <use href="#ridges" stroke-width="7" opacity=".4"/>
      <use href="#ridges" stroke-width="2.8"/>
    </mask>
    <radialGradient id="glint">
      <stop stop-color="#fffef9"/>
      <stop offset=".36" stop-color="#fffef9" stop-opacity=".78"/>
      <stop offset="1" stop-color="#fffef9" stop-opacity="0"/>
    </radialGradient>'''


def card():
    # Match the JPEG's aspect-preserving fit, including the subpixel inset.
    scale = IW / ace_image.W
    top = IY + (IH - ace_image.H * scale) / 2
    return f'''<use href="#ace" style="mix-blend-mode:lighten"/>
  <rect x="{IX}" y="{IY}" width="{IW}" height="{IH}" fill="url(#edge)"/>
  <g mask="url(#paper)">
    <g transform="translate({IX} {top:.4f}) scale({scale:.8f})">
      <g mask="url(#folds)" fill="url(#glint)">
        <ellipse id="upper" rx="144" ry="123" opacity="0"/>
        <ellipse id="middle" rx="166" ry="119" opacity="0"/>
        <ellipse id="lower" rx="152" ry="124" opacity="0"/>
      </g>
    </g>
  </g>'''


def motion():
    return """<style>
    @media (prefers-reduced-motion: no-preference) {
      #upper {animation: upper 10s ease-in-out infinite}
      #middle {animation: middle 10s ease-in-out infinite}
      #lower {animation: lower 10s ease-in-out infinite}
    }
    @keyframes upper {
      0%,4% {transform:translate(445px,130px);opacity:0}
      13% {opacity:1}
      25%,100% {transform:translate(100px,113px);opacity:0}
    }
    @keyframes middle {
      0%,13% {transform:translate(5px,217px);opacity:0}
      24%,34% {opacity:1}
      43%,100% {transform:translate(473px,357px);opacity:0}
    }
    @keyframes lower {
      0%,31% {transform:translate(435px,318px);opacity:0}
      42%,49% {opacity:1}
      63%,100% {transform:translate(49px,558px);opacity:0}
    }
  </style>"""


def build():
    me = profile()["identity"]
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(me["name"])} · {esc(me["bio"])}">
  <defs>{film_defs(W, H, seed=11)}
    <image id="ace" x="{IX}" y="{IY}" width="{IW}" height="{IH}" preserveAspectRatio="xMidYMid meet"
           href="data:image/jpeg;base64,{ace_image.ACE_JPEG_B64}"/>
    <mask id="paper" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">
      <use href="#ace"/>
    </mask>
    {folds()}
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
  {motion()}
  <rect width="{W}" height="{H}" fill="{INK}"/>
  <rect width="{W}" height="{H}" fill="url(#spot)"/>
  {card()}
  <g font-family="{SERIF}">
    <text x="437" y="148" font-size="52" fill="{SILVER}">{esc(me["name"])}</text>
    <text x="440" y="189" font-size="29" font-style="italic" fill="{SILVER_DIM}">{esc(me["bio"])}</text>
  </g>
  {film_overlay(W, H)}
</svg>
'''
    write_svg("assets/card_ace.svg", svg)


if __name__ == "__main__":
    build()
