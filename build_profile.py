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

W, H = 980, 580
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
    # Front three-quarter lab rover: tire tread, sensor turret, exposed
    # Jetson heat sink and the cylindrical pack across the front bumper.
    sprite = (
        "             ww         ",
        "            w  w        ",
        "          mmmmmw        ",
        "         mdddddm        ",
        "         ddddddd        ",
        "          mcccm         ",
        "      tt  mmmmm     tt  ",
        "     tkt ggggggggg tkt  ",
        "     tkt gdddddddggtkt  ",
        "      tt dbmbmbmbd tt   ",
        "        gdbmbmbmbdg     ",
        "        ggdddddddgg     ",
        "   ttt gggcccccccgg ttt ",
        "  tktk mmmmmmmmmmmm ktkt",
        "  ktkt mwwwwwwwwwwm tktk",
        "  tktk mmmmmmmmmmmm ktkt",
        "   ttt gggggggggggg ttt ",
    )
    palette = {"w": TEXT, "m": MUTED, "d": BAR, "c": LABEL,
               "g": GREEN, "t": "#56637a", "k": "#262f40", "b": ACCENT}
    return "".join(rect(36+x*8, 306+y*8, 8, 8, palette[ch])
                   for y, row in enumerate(sprite) for x, ch in enumerate(row)
                   if ch in palette)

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
def t(x, y, content, fill=TEXT, size=13, weight="normal", anchor="start"):
    out.append(f'<text class="readout" style="--delay:{max(0,int(y-65))*2}ms" x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(content)}</text>')

def prompt(y, tail, tail_fill=TEXT, cursor=''):
    out.append(f'<path d="M31 {y-5}h12M38 {y-10}l6 5-6 5" stroke="{LABEL}" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    t(56, y, "~", ACCENT, weight="bold")
    out.append(f'<text x="72" y="{y}" fill="{tail_fill}" font-size="13" font-weight="bold">{escape(tail)}{cursor}</text>')

prompt(66, COMMAND)
t(LX, 94, NAME, ACCENT, 15, "bold")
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
    .readout {{ animation: reveal 3s ease-out var(--delay) infinite backwards; }}
  }}
  @keyframes plot {{ 0% {{ stroke-dashoffset: 1; }} 24%,100% {{ stroke-dashoffset: 0; }} }}
  @keyframes reveal {{ 0% {{ opacity:0; }} 6%,100% {{ opacity:1; }} }}
  @keyframes blink {{ 50% {{ fill: transparent; }} }}
  @media (prefers-reduced-motion: reduce) {{ .cur {{ animation: none; }} }}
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
def label(text, color, size):
    width = round(len(text) * size * 0.62 + 18)
    height = size + 4
    filename = text.lower().replace("~/", "").replace(" ", "-") + ".svg"
    asset_dir = output.parent / "labels"
    asset_dir.mkdir(exist_ok=True)
    (asset_dir / filename).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">'
        f'<rect width="{width}" height="{height}" rx="4" fill="{BG}"/>'
        f'<text x="2" y="{size}" font-family="monospace" font-size="{size}" fill="{color}">{escape(text)}</text></svg>',
        encoding="utf-8")

for name in ("~/Portfolio", "~/Resume", "~/LinkedIn", "~/Email", "Hardware and test captures",
             "Live demo", "Source", "Research notes", "Project overview"):
    label(name, GREEN, 14)
for name in ("JetRacer", "Sahi-GST", "FSDrive", "Gesture anticipation"):
    label(name, ACCENT, 15)

SKILLS = [('Languages', 'Python · JavaScript · TypeScript · C · Java · SQL · Bash'), ('Vision and ML', 'PyTorch · TensorFlow · OpenCV · scikit-learn · MediaPipe · Hugging Face'), ('Data', 'NumPy · pandas · Matplotlib'), ('Web', 'React · Next.js · Django · PostgreSQL'), ('Embedded', 'NVIDIA Jetson Nano · JetRacer · Arduino'), ('Development and hosting', 'Git · Linux · SSH · Google Colab · Kaggle · Vercel · Netlify')]
lines = [f'<text x="16" y="25" fill="{GREEN}">$ stack --list</text>']
for i, (area, tools) in enumerate(SKILLS):
    last = i == len(SKILLS)-1
    y = 51 + 43*i
    branch = "└─" if last else "├─"
    stem = " " if last else "│"
    lines.append(f'<text x="16" y="{y}" fill="{MUTED}">{branch} <tspan fill="{LABEL}">{escape(area)}</tspan></text>')
    lines.append(f'<text x="16" y="{y+19}" fill="{TEXT}">{stem}  {escape(tools)}</text>')
tree = f'''<svg xmlns="http://www.w3.org/2000/svg" width="720" height="300" viewBox="0 0 720 300">
<rect width="720" height="300" rx="6" fill="{BG}"/>
<g font-family="monospace" font-size="15" xml:space="preserve">{''.join(lines)}</g></svg>'''
output.with_name("stack.svg").write_text(tree, encoding="utf-8")
