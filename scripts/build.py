"""Rebuild the two data-driven illustrations with python scripts/build.py."""

from xml.etree import ElementTree

from gen_contrib import _grid
from lib import collect, esc, profile, write_svg
from logos import LOGOS


def chips(stack):
    colors = ("#1555dd", "#e52d35", "#0a786b", "#191926", "#df346f")
    pieces = []
    for i, item in enumerate(stack):
        x = (i + .5) * 880 / len(stack)
        pieces.append(f"""
  <g transform="translate({x:g} 42)" fill="{colors[i % len(colors)]}">
    <title>{esc(item["name"])}</title>
    <circle r="36" cy="3" fill="#131426"/>
    <circle r="36"/>
    <g class="rim" style="animation-delay:{i * .14}s">
      <circle r="31" fill="none" stroke="#fffcf2" stroke-width="9"
              stroke-dasharray="10 14.35"/>
    </g>
    <circle r="24" fill="#fffcf2"/>
    <path d="{LOGOS[item["logo"]]}" transform="translate(-16 -16) scale(1.3333)"/>
  </g>""")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="88" viewBox="0 0 880 88">
  <style>
    @media (prefers-reduced-motion: no-preference) {{
      .rim {{ animation: spin 6s ease-in-out infinite }}
    }}
    @keyframes spin {{ 24%, 100% {{ transform: rotate(135deg) }} }}
  </style>{''.join(pieces)}
</svg>
"""


def table(data, small=False):
    cells, months = _grid(data["calendar"])
    active = sum(level > 0 for _, _, level in cells)
    colors = ("#266ce4", "#76dff7", "#66f7ce", "#ff99d4", "#ffdc28")
    dots = "".join(
        f'<circle cx="{24 + 16*x}" cy="{111 + 16*y}" r="{6 if level else 4}" fill="{colors[level]}"/>'
        for x, y, level in cells
    )
    labels = "".join(
        f'<text x="{18 + 16*x}" y="92">{name.upper()}</text>'
        for i, (x, name) in enumerate(months)
        if i == len(months) - 1 or months[i + 1][0] - x >= 3
    )
    counts = [(active, "active days"), (data["repos"], "repos"),
              (data["stars"], "stars"), (data["followers"], "followers")]
    languages = [f"{name} {pct}%" for name, pct in data["langs"]]
    recent = [e for e in data["events"] if "writeup" not in e["name"].lower()]
    pushes = [f'{e["date"][5:]} {e["name"]}' for e in recent]
    rows = [("languages", languages), ("recent pushes", pushes[:5 if small else 3])]
    if small:
        width, height = 440, 332
        scores = "".join(
            f'<text x="{x}" y="38" font-size="30" fill="#ffdc28">{n}</text>'
            f'<text x="{x}" y="60">{label}</text>'
            for x, (n, label) in zip((12, 140, 229, 330), counts)
        )
        calendar = f'<g transform="translate(0 22) scale(.5)">{dots}</g>'
        notes = "".join(
            f'<text x="{x}" y="166" fill="#ffdc28">{title}</text>'
            + "".join(f'<text x="{x}" y="{196 + 28*i}" font-weight="normal">{esc(s[:25])}</text>'
                      for i, s in enumerate(items))
            for x, (title, items) in zip((14, 206), rows)
        )
    else:
        width, height = 880, 310
        scores = "".join(
            f'<text x="{x}" y="53" font-size="42" fill="#ffdc28">{n}</text>'
            f'<text x="{x + len(str(n))*24 + 8}" y="52" font-size="22">{label}</text>'
            for x, (n, label) in zip((20, 295, 478, 650), counts)
        )
        calendar = labels + dots
        notes = '<path d="M18 229H862" stroke="#5184ed"/>'
        for y, (title, items) in zip((258, 289), rows):
            line = " · ".join(items)
            if len(line) > 72:
                line = line[:71] + "…"
            notes += (f'<text x="19" y="{y}">{title}</text>'
                      f'<text x="148" y="{y}" font-family="monospace" font-weight="normal">{esc(line)}</text>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}"
  role="img" aria-label="{active} active days through {esc(data['generated_date'])}">
  <rect width="{width}" height="{height}" fill="#064fd4"/>
  <g fill="white" font-family="Arial, sans-serif" font-weight="bold" font-size="16">
    <g font-style="italic">{scores}</g>
    {calendar}
    {notes}
  </g>
</svg>
"""


def main():
    strip = chips(profile()["stack"])
    ElementTree.fromstring(strip)
    write_svg("assets/chips.svg", strip)
    data = collect()
    if not data["complete"]:
        print("[warn] incomplete GitHub data, keeping the last activity snapshot")
        return
    for name, small in [("table", False), ("table-small", True)]:
        board = table(data, small)
        ElementTree.fromstring(board)
        write_svg(f"assets/{name}.svg", board)


if __name__ == "__main__":
    main()
