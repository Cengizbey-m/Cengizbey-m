"""Draws assets/terminal.svg, the typing terminal at the top of my profile.

Edit LINES below and run:  python assets/terminal.py
No dependencies. The animation is plain SVG <animate>, so it works as an <img> on GitHub.
"""
from pathlib import Path
from xml.sax.saxutils import escape

CYCLE = 16.0          # seconds for one full loop
CHAR = 10.0           # px per character used for the typing reveal
X, Y0, STEP = 34, 80, 30

# (kind, text, start second). "cmd" lines get typed, "out" lines just appear.
LINES = [
    ("cmd", "whoami", 0.6),
    ("out", "Muhammed Cengiz. Full-stack developer in Toronto, Canada.", 1.8),
    ("cmd", "cat now.txt", 2.8),
    ("out", "Running booking + payments for thetripman.com. Open to dev roles.", 4.4),
    ("cmd", "./fun-fact.sh", 5.4),
    ("out", "I trust a Postgres unique index more than I trust myself.", 7.1),
]
PROMPT_AT = 8.0       # last empty prompt with the blinking cursor
HIDE_AT = 0.95        # fraction of the cycle where everything fades out


def k(seconds: float) -> str:
    return f"{seconds / CYCLE:.4f}"


def fade(start: float) -> str:
    return (f'<animate attributeName="opacity" dur="{CYCLE}s" repeatCount="indefinite" '
            f'values="0;0;1;1;0;0" keyTimes="0;{k(start)};{k(start + 0.25)};{HIDE_AT};{HIDE_AT + 0.02:.4f};1"/>')


parts, clips = [], []
for i, (kind, text, start) in enumerate(LINES):
    y = Y0 + i * STEP
    if kind == "out":
        parts.append(f'<text x="{X}" y="{y}" class="out" opacity="0">{escape(text)}{fade(start)}</text>')
        continue
    n = len(text)
    per = 0.11                                   # seconds per typed character
    times = ["0"] + [k(start + j * per) for j in range(n + 1)] + [f"{HIDE_AT + 0.02:.4f}"]
    widths = ["0"] + [f"{j * CHAR:.0f}" for j in range(n + 1)] + ["0"]
    widths[-2] = f"{(n + 1) * CHAR:.0f}"           # a little extra so the last letter is never cut
    clips.append(
        f'<clipPath id="c{i}"><rect x="{X + 20}" y="{y - 20}" height="28" width="0">'
        f'<animate attributeName="width" dur="{CYCLE}s" repeatCount="indefinite" calcMode="discrete" '
        f'values="{";".join(widths)}" keyTimes="{";".join(times)}"/></rect></clipPath>')
    parts.append(f'<g opacity="0">{fade(start)}<text x="{X}" y="{y}" class="ps">$</text></g>'
                 f'<text x="{X + 20}" y="{y}" class="cmd" clip-path="url(#c{i})">{escape(text)}</text>')

y = Y0 + len(LINES) * STEP
parts.append(
    f'<g opacity="0">{fade(PROMPT_AT)}<text x="{X}" y="{y}" class="ps">$</text>'
    f'<rect x="{X + 20}" y="{y - 16}" width="10" height="20" fill="#e6edf3">'
    f'<animate attributeName="opacity" values="1;0;1" keyTimes="0;0.5;1" dur="1s" calcMode="discrete" '
    f'repeatCount="indefinite"/></rect></g>')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="860" height="300" viewBox="0 0 860 300" role="img">
<title>whoami: Muhammed Cengiz, full-stack developer in Toronto</title>
<style>
text {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; font-size: 16px; }}
.ps {{ fill: #7ee787; font-weight: 700; }}
.cmd {{ fill: #e6edf3; }}
.out {{ fill: #a5d6ff; }}
.bar {{ fill: #8b949e; font-size: 13px; }}
</style>
<defs>{"".join(clips)}</defs>
<rect x="10" y="10" width="840" height="280" rx="14" fill="#0d1117" stroke="#30363d"/>
<path d="M10 24a14 14 0 0 1 14-14h812a14 14 0 0 1 14 14v22H10z" fill="#161b22"/>
<line x1="10" y1="46" x2="850" y2="46" stroke="#30363d"/>
<circle cx="34" cy="28" r="6" fill="#ff5f57"/><circle cx="56" cy="28" r="6" fill="#febc2e"/><circle cx="78" cy="28" r="6" fill="#28c840"/>
<text x="430" y="32" text-anchor="middle" class="bar">cengiz@toronto: ~</text>
{"".join(parts)}
</svg>
'''
Path(__file__).with_name("terminal.svg").write_text(svg, encoding="utf-8")
print("wrote terminal.svg,", len(svg), "bytes")
