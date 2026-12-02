"""
Builds assets/profile.svg for a GitHub profile README.
Edit the CONTENT section, run:  python build_profile.py
"""
import math
from pathlib import Path

# ---------------- COLORS ----------------
BG, BAR = "#0d1117", "#161b22"
TEXT, MUTED = "#e6edf3", "#8b949e"
ACCENT, LABEL, LINK, GREEN = "#F2B705", "#7dd3fc", "#7dd3fc", "#34d399"

W, H = 420, 370
FONT = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'DejaVu Sans Mono', monospace"


# ---------------- PIXEL ART: car + 6 waypoints ----------------
CELL, OX, OY = 12, 38, 118
COLS, ROWS = 29, 25
WAYPOINTS = [(11,18),(14,14),(13,10),(15,6),(20,3),(27,1)]
grid = {}

def seg_dist(px, py, ax, ay, bx, by):
    dx, dy = bx-ax, by-ay
    t = max(0, min(1, ((px-ax)*dx + (py-ay)*dy) / (dx*dx + dy*dy)))
    return math.hypot(px-(ax+t*dx), py-(ay+t*dy))

line = [(6,22)] + WAYPOINTS
for r in range(ROWS):
    for c in range(COLS):
        d = min(seg_dist(c, r, *line[i], *line[i+1]) for i in range(len(line)-1))
        if d <= 1.7:   grid[(c, r)] = "#262f40"
        elif d <= 2.5: grid[(c, r)] = "#1a212d"
# lane dashes
for i in range(len(line)-1):
    (ax, ay), (bx, by) = line[i], line[i+1]
    for s in (0.25, 0.75):
        grid[(round(ax+(bx-ax)*s), round(ay+(by-ay)*s))] = "#56637a"
# waypoints, brighter near the car
wp = []
for i, (c, r) in enumerate(WAYPOINTS):
    wp.append((c, r, 1.0 - i*0.045))
# Hardware illustration: angled chassis, knobby tires, Nano heat sink,
# ribbon cable and raised cylindrical sensor, based on the lab photograph.
def hardware():
    parts = ['<g transform="translate(32 284)">']
    def shape(d, fill, edge="#56637a"):
        parts.append(f'<path d="{d}" fill="{fill}" stroke="{edge}" stroke-width="2" stroke-linejoin="round"/>')
    def tire(x, y):
        parts.append(f'<g transform="translate({x} {y}) rotate(12)"><rect width="26" height="48" rx="8" fill="{BAR}" stroke="{MUTED}"/>')
        for offset in range(7, 45, 8):
            shape(f"M3 {offset}l7 -3 4 4 8 -4", "none")
        parts.append("</g>")
    tire(58,28)
    tire(166,44)
    shape("M32 96l34-64 107 21-35 71z", GREEN)
    shape("M32 96l106 28v9L32 106z", "#262f40")
    shape("M48 80l23-40 84 15-21 45z", BAR)
    for x in range(84,123,6):
        shape(f"M{x} 53l-9 19", "none", MUTED)
    shape("M62 83l68 16-4 7-69-16z", LABEL)
    shape("M71 44v-9l61 12v9z", "#262f40")
    shape("M93 25q-5-30 7-31l10 2q-11 5-6 29z", TEXT)
    shape("M76 15v15c2 13 52 19 55 5V19z", BAR)
    parts.append(f'<ellipse cx="104" cy="16" rx="28" ry="11" transform="rotate(8 104 16)" fill="#262f40" stroke="{MUTED}"/>')
    tire(20,83)
    tire(140,105)
    parts.append("</g>")
    return "".join(parts)

def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {extra}/>'

art = []
for (c, r), col in grid.items():
    art.append(rect(OX+c*CELL, OY+r*CELL, CELL-1, CELL-1, col))
route = "M" + " L".join(f"{OX+c*CELL+5} {OY+r*CELL+5}" for c, r in line)
art.append(f'<path class="trace" d="{route}" pathLength="1" fill="none" stroke="{GREEN}" stroke-width="2"/>')
for c, r, a in wp:
    art.append(rect(OX+c*CELL, OY+r*CELL, CELL-1, CELL-1, ACCENT, f'opacity="{a:.2f}"'))
art.append(hardware())

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="JetRacer tracing its predicted path">
<style>
  text {{ font-family: {FONT}; white-space: pre; }}
  @media (prefers-reduced-motion: no-preference) {{
    .trace {{ stroke-dasharray: 1; animation: plot 1050ms ease-out both; }}
  }}
  @keyframes plot {{ from {{ stroke-dashoffset: 1; }} to {{ stroke-dashoffset: 0; }} }}
</style>
<rect width="{W}" height="{H}" rx="12" fill="{BG}" stroke="#30363d"/>
<path d="M0 12a12 12 0 0 1 12-12h{W-24}a12 12 0 0 1 12 12v32H0z" fill="{BAR}"/>
<circle cx="24" cy="22" r="6.5" fill="#ff5f56"/><circle cx="44" cy="22" r="6.5" fill="#ffbd2e"/><circle cx="64" cy="22" r="6.5" fill="#27c93f"/>
<g transform="translate(0 -67)">{chr(10).join(art)}</g>

</svg>'''
output = Path(__file__).resolve().parent / "assets" / "profile.svg"
output.write_text(svg, encoding="utf-8")
print(output)
# Narrow terminal dividers keep the README sections legible on phones.
for section, title in (("projects", "projects"), ("skills", "skills"),
                       ("learning", "currently-learning"), ("awards", "achievements")):
    strip = f'''<svg xmlns="http://www.w3.org/2000/svg" width="500" height="42"
 viewBox="0 0 500 42" role="img" aria-label="{title}">
 <rect width="500" height="42" rx="6" fill="{BG}"/>
 <path d="M14 16l6 5-6 5" fill="none" stroke="{GREEN}" stroke-width="2"/>
 <text x="32" y="27" font-family="monospace" font-size="18" fill="{LABEL}">~/<tspan fill="{TEXT}">{title}</tspan></text>
 <path d="M278 21h159" stroke="#30363d"/>
 <g fill="{ACCENT}">{''.join(rect(447+i*7, 19, 4, 4, ACCENT) for i in range(6))}</g>
</svg>'''
    output.with_name(f"{section}.svg").write_text(strip, encoding="utf-8")
