"""
contrib.svg — the year, scanned.

A continuous silver sweep crosses the calendar. A luminance mask limits
the trailing light to active days. Today stays red above the scan.
"""

from datetime import datetime, timedelta
from lib import (INK, SILVER, ASH, BLOOD, RAMP, MONO, font_css, film_defs,
                 film_overlay, write_svg, collect, panel_head)

CELL, GAP = 11, 3
STRIDE = CELL + GAP
W = 860
GX, GY = 76, 92          # grid origin (room for header, weekday + month labels)
COLS = 53
P = 8.0                  # full scan cycle (s)
H = 236


def _grid(cal):
    """-> (cells[(col,row,level)], month_marks[(col,label)])"""
    dates, real = [], True
    for c in cal:
        try:
            dates.append(datetime.strptime(c["date"], "%Y-%m-%d"))
        except (ValueError, KeyError):
            real = False
            break
    cells, months = [], []
    if real and dates:
        mn = min(dates)
        first_sun = mn - timedelta(days=(mn.weekday() + 1) % 7)
        maxcol = (max(dates) - first_sun).days // 7
        cutoff = max(0, maxcol - (COLS - 1))
        for c, dt in zip(cal, dates):
            col = (dt - first_sun).days // 7 - cutoff
            if col < 0:
                continue
            row = (dt.weekday() + 1) % 7
            cells.append((col, row, c.get("level", 0)))
        # month marks from chronologically-sorted dates, one per (year, month)
        seen = set()
        for dt in sorted(dates):
            col = (dt - first_sun).days // 7 - cutoff
            if col < 0 or col >= COLS - 1:
                continue
            key = (dt.year, dt.month)
            if key not in seen:
                seen.add(key)
                months.append((col, dt.strftime("%b").lower()))
    else:
        for i, c in enumerate(cal):
            cells.append((i // 7, i % 7, c.get("level", 0)))
    return cells, months


def build():
    d = collect()
    cells, months = _grid(d["calendar"])
    last = max((col for col, _, _ in cells), default=COLS - 1)
    today = max(cells, key=lambda c: (c[0], c[1])) if cells else None
    grid_w, grid_h = last * STRIDE + CELL, 7 * STRIDE - GAP

    empty, active, marker = [], [], ""
    for cell in cells:
        col, row, lvl = cell
        x, y = GX + col * STRIDE, GY + row * STRIDE
        rect = f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="1.5"'
        if cell == today:
            marker = f'{rect} fill="{BLOOD}"/>'
        elif lvl:
            active.append(f'{rect} fill="{RAMP[min(lvl, 4)]}"/>')
        else:
            empty.append(f'{rect} fill="{RAMP[0]}"/>')

    # Tile a single beam on either side of the grid. At the loop boundary
    # the adjacent copies line up exactly, including the fading tail.
    def track(layer):
        return "".join(f'<use href="#{layer}" x="{x}"/>' for x in (-grid_w, 0, grid_w))

    motion = f"""<style>
      .sweep {{ display:none }}
      @media (prefers-reduced-motion: no-preference) {{
        #rest {{ opacity:.78 }}
        .sweep {{ display:inline; animation:scan {P}s linear infinite }}
      }}
      @keyframes scan {{ to {{ transform:translateX({grid_w}px) }} }}
    </style>"""

    # a partial first month leaves two labels nearly on top of each other
    spaced = []
    for col, t in months:
        if spaced and col - spaced[-1][0] < 3:
            spaced.pop()
        spaced.append((col, t))
    months = spaced

    label = f'font-size="9.5" fill="{ASH}" font-family="{MONO}"'
    wlabels = "".join(
        f'<text x="{GX - 10}" y="{GY + r * STRIDE + CELL - 1}" text-anchor="end" {label}>{t}</text>'
        for r, t in ((1, "mon"), (3, "wed"), (5, "fri")))
    mlabels = "".join(
        f'<text x="{GX + col * STRIDE}" y="{GY - 10}" {label}>{t}</text>'
        for col, t in months)

    lx = W - 190
    legend = (f'<text x="{lx}" y="{H - 20}" {label}>less</text>'
              + "".join(f'<rect x="{lx + 32 + i * 15}" y="{H - 29}" width="11" height="11" '
                        f'rx="1.5" fill="{RAMP[i + 1]}"/>' for i in range(4))
              + f'<text x="{lx + 32 + 4 * 15 + 4}" y="{H - 20}" {label}>more</text>'
              + f'<rect x="24" y="{H - 29}" width="11" height="11" rx="1.5" fill="{BLOOD}"/>'
              + f'<text x="42" y="{H - 20}" {label}>today</text>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="contribution calendar: {d['contrib_total']} active days in the past year">
  <defs>{film_defs(W, H, seed=41)}
    <linearGradient id="trail">
      <stop stop-color="{SILVER}" stop-opacity="0"/>
      <stop offset=".27" stop-color="{SILVER}" stop-opacity=".13"/>
      <stop offset=".6" stop-color="{SILVER}" stop-opacity=".53"/>
      <stop offset=".88" stop-color="white"/>
      <stop offset=".93" stop-color="{SILVER}" stop-opacity=".72"/>
      <stop offset="1" stop-color="{SILVER}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="glow">
      <stop stop-color="{SILVER}" stop-opacity="0"/>
      <stop offset=".54" stop-color="{SILVER}" stop-opacity=".07"/>
      <stop offset=".73" stop-color="{SILVER}" stop-opacity=".22"/>
      <stop offset=".8" stop-color="{SILVER}" stop-opacity=".36"/>
      <stop offset=".88" stop-color="{SILVER}" stop-opacity=".08"/>
      <stop offset="1" stop-color="{SILVER}" stop-opacity="0"/>
    </linearGradient>
    <g id="beam" transform="translate({GX} {GY})">
      <rect x="-176" width="200" height="{grid_h}" fill="url(#trail)"/>
    </g>
    <g id="head" transform="translate({GX} {GY})">
      <rect x="-48" width="60" height="{grid_h}" fill="url(#glow)"/>
      <rect x="-1" y="-3" width="2" height="{grid_h + 6}" rx="1" fill="{SILVER}" opacity=".92"/>
    </g>
    <g id="days">{"".join(active)}</g>
    <mask id="intensity" maskUnits="userSpaceOnUse" x="{GX}" y="{GY}" width="{grid_w}" height="{grid_h}">
      <use href="#days" style="filter:brightness(2)"/>
    </mask>
    <clipPath id="grid"><rect x="{GX}" y="{GY - 3}" width="{grid_w}" height="{grid_h + 6}"/></clipPath>
  </defs>
  {font_css()}
  {motion}
  <rect width="{W}" height="{H}" fill="{INK}"/>
  {panel_head(W, "the year", f"{d['contrib_total']} active days")}
  {mlabels}
  {wlabels}
  <g>{"".join(empty)}</g>
  <g id="rest"><use href="#days"/></g>
  <g mask="url(#intensity)"><g class="sweep">{track("beam")}</g></g>
  <g clip-path="url(#grid)"><g class="sweep">{track("head")}</g></g>
  {marker}
  {legend}
  {film_overlay(W, H, vignette=False)}
</svg>
'''
    write_svg("assets/contrib.svg", svg)


if __name__ == "__main__":
    build()
