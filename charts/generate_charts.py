#!/usr/bin/env python3
"""Generate burndown, release-burndown, and velocity charts as dependency-free SVGs.

No matplotlib required — emits clean, GitHub-renderable static SVG.
Run from the project root:  python3 charts/generate_charts.py
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")

# Palette (matches the resume's accent colors)
CYAN = "hsl(187, 74%, 32%)"
PURPLE = "hsl(270, 70%, 45%)"
GRID = "#e2e2e2"
INK = "#1a1a2e"
MUTE = "#777"

W, H = 720, 420
ML, MR, MT, MB = 70, 30, 50, 60  # margins
PW, PH = W - ML - MR, H - MT - MB  # plot area


def _svg_header(title):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif">',
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W/2}" y="28" text-anchor="middle" font-size="18" '
        f'font-weight="700" fill="{INK}">{title}</text>',
    ]


def _x(i, n):
    return ML + (PW * i / max(n - 1, 1))


def _y(v, vmax):
    return MT + PH - (PH * v / vmax)


def line_chart(title, xs, series, vmax, xlabel, ylabel, outfile):
    """series: list of (label, color, values, dashed)"""
    s = _svg_header(title)
    n = len(xs)
    # y gridlines + labels
    steps = 5
    for k in range(steps + 1):
        v = vmax * k / steps
        y = _y(v, vmax)
        s.append(f'<line x1="{ML}" y1="{y:.1f}" x2="{ML+PW}" y2="{y:.1f}" '
                 f'stroke="{GRID}" stroke-width="1"/>')
        s.append(f'<text x="{ML-10}" y="{y+4:.1f}" text-anchor="end" '
                 f'font-size="11" fill="{MUTE}">{v:.0f}</text>')
    # x labels
    for i, xl in enumerate(xs):
        x = _x(i, n)
        s.append(f'<text x="{x:.1f}" y="{MT+PH+20}" text-anchor="middle" '
                 f'font-size="11" fill="{MUTE}">{xl}</text>')
    # axis titles
    s.append(f'<text x="{ML+PW/2}" y="{H-12}" text-anchor="middle" '
             f'font-size="12" fill="{INK}">{xlabel}</text>')
    s.append(f'<text x="16" y="{MT+PH/2}" text-anchor="middle" font-size="12" '
             f'fill="{INK}" transform="rotate(-90 16 {MT+PH/2})">{ylabel}</text>')
    # series
    for label, color, vals, dashed in series:
        pts = " ".join(f"{_x(i,n):.1f},{_y(v,vmax):.1f}" for i, v in enumerate(vals))
        dash = ' stroke-dasharray="6 5"' if dashed else ""
        s.append(f'<polyline points="{pts}" fill="none" stroke="{color}" '
                 f'stroke-width="2.5"{dash} stroke-linejoin="round"/>')
        if not dashed:
            for i, v in enumerate(vals):
                s.append(f'<circle cx="{_x(i,n):.1f}" cy="{_y(v,vmax):.1f}" '
                         f'r="3.5" fill="{color}"/>')
    # legend
    ly = MT + 6
    for j, (label, color, _v, dashed) in enumerate(series):
        lx = ML + PW - 180
        yy = ly + j * 18
        dash = ' stroke-dasharray="6 5"' if dashed else ""
        s.append(f'<line x1="{lx}" y1="{yy}" x2="{lx+24}" y2="{yy}" '
                 f'stroke="{color}" stroke-width="2.5"{dash}/>')
        s.append(f'<text x="{lx+30}" y="{yy+4}" font-size="11" '
                 f'fill="{INK}">{label}</text>')
    s.append("</svg>")
    with open(outfile, "w") as f:
        f.write("\n".join(s))
    print("wrote", os.path.relpath(outfile, ROOT))


def bar_chart(title, labels, committed, completed, vmax, xlabel, ylabel, outfile):
    s = _svg_header(title)
    n = len(labels)
    steps = 5
    for k in range(steps + 1):
        v = vmax * k / steps
        y = _y(v, vmax)
        s.append(f'<line x1="{ML}" y1="{y:.1f}" x2="{ML+PW}" y2="{y:.1f}" '
                 f'stroke="{GRID}" stroke-width="1"/>')
        s.append(f'<text x="{ML-10}" y="{y+4:.1f}" text-anchor="end" '
                 f'font-size="11" fill="{MUTE}">{v:.0f}</text>')
    group_w = PW / n
    bar_w = group_w * 0.30
    for i, lab in enumerate(labels):
        cx = ML + group_w * (i + 0.5)
        # committed (purple, left), completed (cyan, right)
        for off, val, color in ((-bar_w*0.55, committed[i], PURPLE),
                                 (bar_w*0.55, completed[i], CYAN)):
            bx = cx + off - bar_w/2
            by = _y(val, vmax)
            bh = MT + PH - by
            s.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bar_w:.1f}" '
                     f'height="{bh:.1f}" fill="{color}" rx="2"/>')
            s.append(f'<text x="{bx+bar_w/2:.1f}" y="{by-5:.1f}" '
                     f'text-anchor="middle" font-size="10" fill="{INK}">{val}</text>')
        s.append(f'<text x="{cx:.1f}" y="{MT+PH+20}" text-anchor="middle" '
                 f'font-size="11" fill="{MUTE}">{lab}</text>')
    s.append(f'<text x="{ML+PW/2}" y="{H-12}" text-anchor="middle" '
             f'font-size="12" fill="{INK}">{xlabel}</text>')
    s.append(f'<text x="16" y="{MT+PH/2}" text-anchor="middle" font-size="12" '
             f'fill="{INK}" transform="rotate(-90 16 {MT+PH/2})">{ylabel}</text>')
    # legend
    for j, (label, color) in enumerate([("Committed", PURPLE), ("Completed", CYAN)]):
        lx = ML + PW - 180
        yy = MT + 6 + j * 18
        s.append(f'<rect x="{lx}" y="{yy-9}" width="18" height="12" fill="{color}" rx="2"/>')
        s.append(f'<text x="{lx+26}" y="{yy+1}" font-size="11" fill="{INK}">{label}</text>')
    s.append("</svg>")
    with open(outfile, "w") as f:
        f.write("\n".join(s))
    print("wrote", os.path.relpath(outfile, ROOT))


def main():
    # --- Sprint 2 burndown ---
    days, ideal, actual = [], [], []
    with open(os.path.join(DATA, "sprint2-burndown.csv")) as f:
        for r in csv.DictReader(f):
            days.append(int(r["day"]))
            ideal.append(float(r["ideal_remaining"]))
            actual.append(float(r["actual_remaining"]))
    line_chart(
        "Sprint 2 Burndown — Story Points Remaining",
        [str(d) for d in days],
        [("Ideal", MUTE, ideal, True), ("Actual", CYAN, actual, False)],
        max(max(ideal), max(actual)),
        "Day of sprint", "Points remaining",
        os.path.join(HERE, "sprint2-burndown.svg"),
    )

    # --- Release burndown + Velocity ---
    sprints, remaining, completed = [], [], []
    with open(os.path.join(DATA, "release-burndown.csv")) as f:
        for r in csv.DictReader(f):
            sprints.append(r["sprint"])
            remaining.append(float(r["total_remaining_at_start"]))
            completed.append(int(r["completed_this_sprint"]))
    # release burndown line: remaining at start of each sprint, then 0 at end
    rb_labels = sprints + ["Release"]
    rb_vals = remaining + [0]
    ideal_rb = [remaining[0] * (1 - i/(len(rb_labels)-1)) for i in range(len(rb_labels))]
    line_chart(
        "Release Burndown — Total Points Remaining",
        rb_labels,
        [("Ideal", MUTE, ideal_rb, True), ("Actual", PURPLE, rb_vals, False)],
        remaining[0],
        "Sprint", "Points remaining",
        os.path.join(HERE, "release-burndown.svg"),
    )

    committed = [21, 23, 22, 18]
    bar_chart(
        "Team Velocity — Committed vs Completed",
        sprints, committed, completed,
        max(max(committed), max(completed)) + 4,
        "Sprint", "Story points",
        os.path.join(HERE, "velocity.svg"),
    )


if __name__ == "__main__":
    main()
