"""
Builds assets/profile.svg for a GitHub profile README.
Edit the CONTENT section, run:  python build_profile.py
"""
import math
from pathlib import Path
from xml.sax.saxutils import escape

# ---------------- CONTENT (edit these) ----------------
NAME = "Salman Imran Syed"
TITLE = "salman \u2014 zsh \u2014 90\u00d726"
COMMAND = "neofetch --profile"
EDU = "KITSW, Warangal \u00b7 B.Tech IT '28"

STACK = [
    ("Lang",     "Python \u00b7 C \u00b7 Java \u00b7 JavaScript \u00b7 TypeScript \u00b7 SQL \u00b7 Bash"),
    ("AI / ML",  "PyTorch \u00b7 TensorFlow \u00b7 scikit-learn \u00b7 HF \u00b7 OpenCV"),
    ("Vision",   "YOLO \u00b7 MediaPipe \u00b7 VLMs \u00b7 LoRA \u00b7 vLLM"),
    ("Data",     "NumPy \u00b7 Pandas \u00b7 Matplotlib"),
    ("Embedded", "Jetson Nano \u00b7 JetRacer \u00b7 Arduino"),
    ("Web",      "React \u00b7 Next.js \u00b7 Django \u00b7 PostgreSQL"),
    ("Tools",    "Git \u00b7 Linux \u00b7 Kaggle \u00b7 Colab \u00b7 Vercel"),
]
HIGHLIGHTS = [
    ("Oct '26",  "\u2605 1st Place \u00b7 India's First Tricity Hackathon"),
    ("NITW '26", "Research Intern \u00b7 vision-language driving"),
    ("KITSW",    "Organizer \u00b7 LLM workshop, 140+ students"),
]
REACH = [
    ("LinkedIn", "linkedin.com/in/salman-imran-syed"),
    ("GitHub",   "github.com/Salman-a-gamer"),
    ("Web",      "salmanimransyed.com"),
    ("Mail",     "salmanimransyed@gmail.com"),
]
FOOTER = "open to AI / ML research & software internships"

# ---------------- COLORS ----------------
BG, BAR = "#0d1117", "#161b22"
TEXT, MUTED = "#e6edf3", "#8b949e"
ACCENT, LABEL, LINK, GREEN = "#F2B705", "#7dd3fc", "#7dd3fc", "#34d399"

W, H = 1040, 580
FONT = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'DejaVu Sans Mono', monospace"
LX, VX = 420, 516  # label x, value x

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

# ---------------- TEXT ----------------
out = []
def t(x, y, content, fill=TEXT, size=14, weight="normal", anchor="start"):
    out.append(f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(content)}</text>')

def prompt(y, tail, tail_fill=TEXT, cursor=''):
    out.append(f'<path d="M31 {y-5}h12M38 {y-10}l6 5-6 5" stroke="{LABEL}" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    t(56, y, "~", ACCENT, weight="bold")
    out.append(f'<text x="72" y="{y}" fill="{tail_fill}" font-size="14" font-weight="bold">{escape(tail)}{cursor}</text>')

prompt(66, COMMAND)
t(LX, 94, NAME, ACCENT, 22, "bold")
out.append(f'<line x1="{LX}" y1="104" x2="{W-30}" y2="104" stroke="#30363d"/>')
t(38, 463, "JETRACER / ONBOARD INFERENCE", LABEL, 13, "bold")
t(LX, 120, "Education", LABEL, weight="bold"); t(VX, 120, EDU)

y = 148
t(LX, y, "~/stack", MUTED, 12, "bold")
for k, v in STACK:
    y += 17.5; t(LX, y, k, LABEL, weight="bold"); t(VX, y, v)
y += 30
t(LX, y, "~/highlights", MUTED, 12, "bold")
for k, v in HIGHLIGHTS:
    y += 17.5; t(LX, y, k, LABEL, weight="bold"); t(VX, y, v, TEXT)
y += 30
t(LX, y, "~/reach", MUTED, 12, "bold")
for k, v in REACH:
    y += 17.5
    t(LX, y, k, LABEL, weight="bold")
    t(VX, y, v, LINK)

fy = H - 28
prompt(fy, FOOTER, cursor=f'<tspan class="cur" fill="{GREEN}"> \u2588</tspan>')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Terminal-style profile of {escape(NAME)}">
<style>
  text {{ font-family: {FONT}; white-space: pre; }}
  @media (prefers-reduced-motion: no-preference) {{
    .trace {{ stroke-dasharray: 1; animation: plot 3s linear infinite; }}
  }}
  @keyframes plot {{ 0% {{ stroke-dashoffset: 1; }} 24%,100% {{ stroke-dashoffset: 0; }} }}
</style>
<rect width="{W}" height="{H}" rx="12" fill="{BG}" stroke="#30363d"/>
<path d="M0 12a12 12 0 0 1 12-12h{W-24}a12 12 0 0 1 12 12v32H0z" fill="{BAR}"/>
<circle cx="24" cy="22" r="6.5" fill="#ff5f56"/><circle cx="44" cy="22" r="6.5" fill="#ffbd2e"/><circle cx="64" cy="22" r="6.5" fill="#27c93f"/>
<text x="{W/2}" y="26" fill="{MUTED}" font-size="12" text-anchor="middle">{escape(TITLE)}</text>
{chr(10).join(art)}
{chr(10).join(out)}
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

# Local SVG labels retain terminal colors under both GitHub themes.
def label(text, color, size, description=""):
    # Align an inline image's bottom edge with the adjacent text baseline.
    linked = not description
    full_text = text if linked else f"{text} · {description}"
    width = round(len(full_text) * size * 0.61 + 4)
    height = size + 1
    filename = text.lower().replace("~/", "").replace(" ", "-") + ".svg"
    asset_dir = output.parent / "labels"
    asset_dir.mkdir(exist_ok=True)
    detail = f'<tspan fill="{TEXT}"> · {escape(description)}</tspan>' if description else ""
    decoration = ' text-decoration="underline"' if linked else ""
    (asset_dir / filename).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">'
        f'<rect width="100%" height="100%" rx="2" fill="{BG}"/>'
        f'<text x="1" y="{size-2}" font-family="monospace" font-size="{size}" fill="{color}"{decoration}>{escape(text)}{detail}</text></svg>',
        encoding="utf-8")

for name in ("~/Portfolio", "~/Resume", "~/LinkedIn", "~/Email", "Hardware and test captures",
             "Live demo", "Source", "Research notes", "Project overview"):
    label(name, GREEN, 14)
for name, detail in (("JetRacer", "Edge inference"), ("Sahi-GST", "Invoice review"),
                     ("FSDrive", "Trajectory planning"), ("Gesture anticipation", "Sequence data")):
    label(name, ACCENT, 15, detail)

# All artwork on the nameplate is typeset from ASCII characters.
wordmark = r"""  _________      .__
 /   _____/____  |  |   _____ _____    ____
 \_____  \\__  \ |  |  /     \\__  \  /    \
 /        \/ __ \|  |_|  Y Y  \/ __ \|   |  \
/_______  (____  /____/__|_|  (____  /___|  /
        \/     \/           \/     \/     \/"""
def ascii_lines(source, x, y, size, step, color):
    return "".join(f'<text x="{x}" y="{y+i*step}" font-size="{size}" fill="{color}">{escape(line)}</text>'
                   for i,line in enumerate(source.splitlines()))
card = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="166" viewBox="0 0 1040 166">
<rect width="1040" height="166" rx="8" fill="{BAR}"/>
<g font-family="monospace" xml:space="preserve">{ascii_lines(wordmark, (1040 - max(map(len, wordmark.splitlines())) * 22 * .602) / 2, 30, 22, 22, TEXT)}</g></svg>'''
output.with_name("name-card.svg").write_text(card, encoding="utf-8")
