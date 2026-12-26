"""An upright paper ace parts along a diagonal to expose a moving engraving."""

import ace_image
from lib import (BLOOD, INK, SERIF, SILVER, SILVER_DIM, esc, film_defs,
                 film_overlay, font_css, profile, write_svg)

W, H = 860, 300

# The origin is the centre of the printed spade in the 186 x 279 print.
SPADE = ("M1 -25C-2 -16 -16 -3 -16 5C-16 16 -6 17 -1 7"
         "Q-2 18 -7 24Q-1 22 4 24Q0 15 0 7C4 18 15 16 15 5"
         "C15 -2 4 -17 1 -25Z")

# Follow the irregular edge of the 450 x 674 original, excluding its black mat.
PAPER = ("M28 34Q30 13 55 14L214 13Q256 13 288 26Q351 12 399 12"
         "Q438 12 437 43L435 124L431 221L432 311"
         "Q439 328 422 363L410 398L404 474L396 506L399 554"
         "C408 602 437 630 410 637Q351 654 283 662"
         "Q192 662 112 651Q80 646 41 655Q17 653 18 615L21 528"
         "L13 426L12 351L21 265L26 145Z")


def engraving():
    """Offset copies of one continuous wave make the lines cross like a print."""
    # The wave repeats every 136 px. Drift two whole periods per loop and
    # stagger the strokes around mid-cycle so the ribbon is already in motion.
    lines = []
    for i in range(-12, 13):
        lines.append(
            f'<use class="wave" href="#thread" y="{i * 1.5:g}" '
            f'style="animation-delay:{-3.75 - i * .092:.3f}s"/>')
    return "\n      ".join(lines)


def motion():
    # Clear the centre mark before moving the paper sideways. On the return,
    # line up both halves first, then close the gap over the printed mark.
    return """<style>
    @media (prefers-reduced-motion: no-preference) {
      .half, .cut, .rim, .wave, #lines, #pip, #blade, #light {
        animation: 7.5s ease-in-out infinite both;
      }
      .half {animation-name:slide}
      .cut {animation-name:open}
      .rim {animation-name:edge}
      .wave {animation-name:drift;animation-timing-function:linear}
      #lines {animation-name:unfold}
      #pip {animation-name:ink}
      #blade {animation-name:slice}
      #light {animation-name:skim}
    }
    @keyframes slide {
      0%,19% {transform:translate(0,0) scale(1);animation-timing-function:cubic-bezier(.24,.05,.12,1)}
      34% {transform:translate(-49px,-5px) scale(.92)}
      47% {transform:translate(-55px,-6px) scale(.91);animation-timing-function:cubic-bezier(.74,0,.28,1)}
      59%,100% {transform:translate(0,0) scale(1)}
    }
    @keyframes open {
      0%,15% {transform:translateY(0);animation-timing-function:cubic-bezier(.3,0,.2,1)}
      22%,56% {transform:translateY(-29px);animation-timing-function:cubic-bezier(.8,0,.7,1)}
      63%,100% {transform:translateY(0)}
    }
    @keyframes edge {
      0%,15%,64%,100% {opacity:0}
      17%,62% {opacity:.95}
      34%,47% {opacity:.5}
    }
    @keyframes drift {to {transform:translateX(272px)}}
    @keyframes unfold {
      0%,17%,61%,100% {transform:scale(.22,0);opacity:0}
      31% {transform:scale(.94,.9);opacity:.88}
      47% {transform:scale(1,1);opacity:.92;animation-timing-function:cubic-bezier(.72,0,.26,1)}
    }
    @keyframes ink {
      0%,12%,66%,100% {transform:scale(1);opacity:0}
      15%,63% {transform:scale(1);opacity:1}
      33%,47% {transform:scale(1.25);opacity:1}
    }
    @keyframes slice {
      0%,9% {stroke-dashoffset:200;opacity:0}
      10% {stroke-dashoffset:200;opacity:.9}
      15% {stroke-dashoffset:0;opacity:1}
      16%,100% {stroke-dashoffset:0;opacity:0}
    }
    @keyframes skim {
      0%,63% {transform:translateX(-225px) skewX(-24deg);opacity:0}
      67%,80% {opacity:.58}
      86%,100% {transform:translateX(225px) skewX(-24deg);opacity:0}
    }
  </style>"""


def paper(side):
    # Rotating the coordinate system lets both halves use exactly the same
    # cut and timing. Turn the print back so its folds align when closed.
    return f"""<g transform="rotate({side})">
      <g class="half">
        <g clip-path="url(#trim)">
          <g transform="rotate({side})" clip-path="url(#stock)">
            <use href="#ace"/>
            <rect x="-92" y="-143" width="186" height="279" fill="url(#edge)"/>
          </g>
        </g>
        <g class="cut"><use class="rim" href="#seam" stroke="{SILVER}" opacity="0"/></g>
      </g>
    </g>"""


def build():
    me = profile()["identity"]
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(me["name"])} · {esc(me["bio"])}">
  <defs>
    {film_defs(W, H, seed=11)}
    <image id="ace" x="-92" y="-143" width="186" height="279"
           href="data:image/jpeg;base64,{ace_image.ACE_JPEG_B64}"/>
    <clipPath id="stock"><path transform="translate(-92 -143) scale(.41333)" d="{PAPER}"/></clipPath>
    <clipPath id="trim"><path class="cut" d="M-100 -150H100V-49.3L-100 50.7Z"/></clipPath>
    <path id="seam" d="M-84 42L84 -42"/>
    <path id="thread" d="M-476 0q34 -54 68 0{"t68 0" * 10}"/>
    <linearGradient id="falloff">
      <stop stop-color="white" stop-opacity="0"/>
      <stop offset=".25" stop-color="white"/><stop offset=".75" stop-color="white"/>
      <stop offset="1" stop-color="white" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="hollow">
      <stop offset=".52"/><stop offset="1" stop-opacity="0"/>
    </radialGradient>
    <mask id="ribbon" maskUnits="userSpaceOnUse" x="-198" y="-52" width="396" height="104">
      <rect x="-198" y="-52" width="396" height="104" fill="url(#falloff)"/>
      <ellipse rx="53" ry="68" fill="url(#hollow)"/>
    </mask>
    <mask id="paper" maskUnits="userSpaceOnUse" x="-92" y="-143" width="186" height="279">
      <use href="#ace"/>
    </mask>
    <linearGradient id="sheen">
      <stop stop-color="white" stop-opacity="0"/>
      <stop offset=".4" stop-color="white"/><stop offset=".6" stop-color="{SILVER}" stop-opacity=".42"/>
      <stop offset="1" stop-color="white" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="edge" r=".62">
      <stop offset=".72" stop-color="{INK}" stop-opacity="0"/>
      <stop offset="1" stop-color="{INK}" stop-opacity=".85"/>
    </radialGradient>
    <radialGradient id="spot" cx=".26" r=".42">
      <stop stop-color="white" stop-opacity=".05"/>
      <stop offset="1" stop-color="white" stop-opacity="0"/>
    </radialGradient>
  </defs>
  {font_css(serif=True, italic=True, mono=())}
  {motion()}
  <rect width="{W}" height="{H}" fill="{INK}"/>
  <rect width="{W}" height="{H}" fill="url(#spot)"/>
  <g transform="translate(223 153)">
    <g transform="rotate(-22)">
      <g id="lines" mask="url(#ribbon)" fill="none" stroke="{SILVER}" stroke-width=".72" opacity="0">
      {engraving()}
      </g>
    </g>
    {paper(0)}
    {paper(180)}
    <use id="blade" href="#seam" stroke="white" stroke-dasharray="200" opacity="0"/>
    <path id="pip" fill="{BLOOD}" d="{SPADE}" opacity="0"/>
    <g mask="url(#paper)">
      <rect id="light" x="-75" y="-145" width="150" height="290" fill="url(#sheen)" opacity="0"/>
    </g>
  </g>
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
