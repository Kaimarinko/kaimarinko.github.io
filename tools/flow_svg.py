#!/usr/bin/env python3
"""Render a left-to-right flow of steps as a small, accessible SVG.

Usage: python3 tools/flow_svg.py OUT.svg "Title" "Step one" "Step two" ...
"""
import sys
from xml.sax.saxutils import escape

BOX_W, PAD, GAP, LINE_H, CHARS = 168, 14, 36, 18, 18


def wrap(text, width):
    lines, current = [], ""
    for word in text.split():
        candidate = f"{current} {word}".strip()
        if len(candidate) <= width or not current:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def render(steps, title):
    if not steps:
        raise ValueError("need at least one step")
    wrapped = [wrap(s, CHARS) for s in steps]
    box_h = PAD * 2 + LINE_H * max(len(w) for w in wrapped)
    width = len(steps) * BOX_W + (len(steps) - 1) * GAP + 2
    height = box_h + 2
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'role="img" aria-labelledby="t" class="flow">',
        f'<title id="t">{escape(title)}</title>',
        '<defs><marker id="head" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
        'markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="head"/></marker></defs>',
    ]
    for i, lines in enumerate(wrapped):
        x = 1 + i * (BOX_W + GAP)
        parts.append(f'<rect class="step" x="{x}" y="1" width="{BOX_W}" height="{box_h}" rx="10"/>')
        first_y = 1 + box_h / 2 - (len(lines) - 1) * LINE_H / 2 + 5
        tspans = "".join(
            f'<tspan x="{x + BOX_W / 2}" y="{first_y + j * LINE_H}">{escape(line)}</tspan>'
            for j, line in enumerate(lines)
        )
        parts.append(f'<text text-anchor="middle">{tspans}</text>')
        if i < len(steps) - 1:
            y = 1 + box_h / 2
            parts.append(
                f'<line class="arrow" x1="{x + BOX_W + 4}" y1="{y}" x2="{x + BOX_W + GAP - 4}" '
                f'y2="{y}" marker-end="url(#head)"/>'
            )
    parts.append(
        "<style>.step{fill:#f6f7f9;stroke:#c9ced6}text{font:13px -apple-system,Segoe UI,Helvetica,Arial,"
        "sans-serif;fill:#1d232b}.arrow{stroke:#8a93a0;stroke-width:1.5}.head{fill:#8a93a0}</style>"
    )
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def main(argv):
    if len(argv) < 3:
        sys.exit(__doc__)
    out, title, steps = argv[0], argv[1], argv[2:]
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(render(steps, title))


if __name__ == "__main__":
    main(sys.argv[1:])
