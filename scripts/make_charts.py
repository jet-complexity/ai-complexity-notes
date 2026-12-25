"""Charts for HOW_WE_WORK.md. Usage: python3 scripts/make_charts.py assets"""
import subprocess, sys
from pathlib import Path

OUT = Path(sys.argv[1])
W, L, R = 880, 40, 40
INK, MUTED, GRID, AXIS = "#191919", "#666666", "#ececec", "#c2c2c2"
BLUE, GRAY, ORANGE, YELLOW, SKY = "#257de0", "#cdd3db", "#f47230", "#f2a600", "#93c0f2"


def text(x, y, s, size=15, fill=INK, weight=400, anchor="start"):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}">{s}</text>'


def box(x, y, w, h, fill, r=(0, 0, 0, 0)):
    """Rectangle with corner radii (top-left, top-right, bottom-right, bottom-left)."""
    a, b, c, d = (min(q, w / 2, h) for q in r)
    return (f'<path fill="{fill}" d="M{x+a:.1f},{y:.1f}H{x+w-b:.1f}a{b},{b} 0 0 1 {b},{b}V{y+h-c:.1f}a{c},{c} 0 0 1 {-c},{c}'
            f'H{x+d:.1f}a{d},{d} 0 0 1 {-d},{-d}V{y+a:.1f}a{a},{a} 0 0 1 {a},{-a}Z"/>')


def head(title, sub):
    return [text(L, 44, title, 23, weight=600), text(L, 71, sub, 15, MUTED)]


def legend(y, items):
    out = []
    for x, color, label in items:
        out += [box(x, y - 11, 12, 12, color, (3,) * 4), text(x + 20, y, label)]
    return out


def save(name, h, parts):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" font-family="Inter, sans-serif">'
           f'<rect width="{W}" height="{h}" fill="#ffffff"/>{"".join(parts)}</svg>')
    subprocess.run(["rsvg-convert", "-z", "2", "-o", str(OUT / f"{name}.png")], input=svg.encode(), check=True)


def weekly(name, title, kinds, weeks, top, ticks):
    """Stacked columns per week; kinds are (legend x, color, label), weeks are (label, counts...)."""
    p = [text(L, 44, title, 23, weight=600)] + legend(78, kinds)
    x0, base, k, bw = L + 46, 344, 230 / top, 30
    for t in ticks:
        y = base - t * k
        p += [f'<path d="M{x0},{y:.1f}H{W-R}" stroke="{GRID if t else AXIS}"/>', text(x0 - 12, y + 5, f"{t:,}", 14, MUTED, anchor="end")]
    step = (W - R - x0) / len(weeks)
    for i, (label, *counts) in enumerate(weeks):
        c, y = x0 + (i + .5) * step, base
        segs = [(n, q[1]) for n, q in zip(counts, kinds) if n]
        for j, (n, color) in enumerate(segs):
            h = max(n * k, 3)  # keep the smallest counts visible
            r = 4 * (j == len(segs) - 1)
            p.append(box(c - bw / 2, y - h, bw, h, color, (r, r, 0, 0)))
            y -= h + 1.5
        if i % 2 == 0:
            p.append(text(c, base + 24, label, 14, MUTED, anchor="middle"))
    save(name, 394, p)


def weekly_work():
    # week, comments in research and result issues, comments in audit issues (notification bot excluded)
    weeks = [("Oct 12", 434, 215), ("Oct 19", 447, 191), ("Oct 26", 48, 25), ("Nov 2", 59, 77), ("Nov 9", 0, 0), ("Nov 16", 148, 52),
             ("Nov 23", 1562, 998), ("Nov 30", 757, 687), ("Dec 7", 699, 393), ("Dec 14", 1377, 1044), ("Dec 21", 1513, 1256)]
    assert [sum(w[i] for w in weeks) for i in (1, 2)] == [6985 + 59, 4938]
    weekly("weekly_work", "Work per week, measured in comments", [(L, BLUE, "Research"), (L + 116, GRAY, "Audits")], weeks, 2800, (0, 1000, 2000))


def weekly_issues():
    # week, research, audits, new results
    weeks = [("Oct 12", 86, 87, 4), ("Oct 19", 91, 74, 10), ("Oct 26", 6, 10, 1), ("Nov 2", 2, 26, 0), ("Nov 9", 0, 0, 0), ("Nov 16", 21, 40, 5),
             ("Nov 23", 314, 370, 10), ("Nov 30", 140, 239, 7), ("Dec 7", 110, 209, 4), ("Dec 14", 145, 493, 8), ("Dec 21", 87, 393, 36)]
    assert [sum(w[i] for w in weeks) for i in (1, 2, 3)] == [1002, 1941, 85]
    weekly("weekly_issues", "Issues opened per week", [(L, BLUE, "Research"), (L + 116, GRAY, "Audits"), (L + 210, YELLOW, "New results")], weeks, 700, (0, 200, 400, 600))


def audit_results():
    parts = [("75.8%", "passed unchanged", 1348, GRAY), ("21.4%", "corrected", 381, BLUE), ("2.6%", "critical", 46, ORANGE)]
    p = head("One in four audits finds something, but rarely a critical error", "Outcomes of 1,779 completed audits")
    x, full, total = L, W - L - R - 4, sum(q[2] for q in parts)
    for i, (pct, name, n, color) in enumerate(parts):
        w, last = full * n / total, i == 2
        p.append(box(x, 168, w, 36, color, (5 * (i == 0), 5 * last, 5 * last, 5 * (i == 0))))
        tx, anchor = (W - R, "end") if last else (x, "start")
        p += [text(tx, 130, pct, 23, weight=600, anchor=anchor), text(tx, 153, name, 15, MUTED, anchor=anchor)]
        x += w + 2
    save("audit_results", 236, p)


def rows(p, y, data, x0, k):
    """Horizontal bars: (label, note, [(value, color), ...], value label)."""
    for label, note, segs, value in data:
        p += [text(L, y + 12, label, 16, weight=500), text(L, y + 32, note, 14, MUTED)]
        x, segs = x0, [s for s in segs if s[0]]
        for i, (v, color) in enumerate(segs):
            r = 4 * (i == len(segs) - 1)
            p.append(box(x, y, v * k, 28, color, (0, r, r, 0)))
            x += v * k + 2
        p.append(text(x + 10, y + 20, value, 17, weight=600))
        y += 62


def cross_model():
    p = [text(L, 44, "Claude flagged Codex proofs more often than Codex did", 23, weight=600)]
    rows(p, 76, [("Checked by Codex", "1,085 audits", [(6.5, GRAY)], "6.5%"),
                  ("Checked by Claude", "57 audits", [(29.8, BLUE)], "29.8%")], 230, 530 / 29.8)
    save("cross_model_audits", 210, p)


def context_size():
    # thousands of tokens (tiktoken, o200k_base) in the files a session must read first, for the project with the largest total on that date:
    # shared rules, project instructions and READMEs; STATE.md, goal and hand-written map; generated card index
    p = [text(L, 44, "What a fresh agent loads at the start", 23, weight=600)]
    p += legend(78, [(L, SKY, "Rules and READMEs"), (L + 194, BLUE, "Project notes and goal"), (L + 402, GRAY, "Auto-generated card index")])
    rows(p, 110, [("Before the cut", "Nov 25", [(10.7, SKY), (77.6, BLUE)], "88K tokens"),
                  ("After the cut", "Nov 25", [(11.6, SKY), (9.9, BLUE), (4.5, GRAY)], "26K tokens"),
                  ("One month later", "Dec 25", [(22.2, SKY), (5.4, BLUE), (23.0, GRAY)], "51K tokens")], 200, 500 / 88.3)
    save("context_size", 306, p)


def relay():
    # lane, consecutive results, date of the last one, lower bound it gives (exponents rounded down)
    sup = lambda a, b: f'{a}<tspan dy="-6" font-size="10">{b}</tspan>'
    turns = [(0, 1, "Nov 21", "n log* n"), (1, 2, "Nov 25", ("n log n", "log log n")), (0, 1, "Dec 6", "n log n"),
             (1, 2, "Dec 12", sup("n·2", "Ω(∛log n)")), (0, 1, "Dec 12", sup("n", "1+ε")), (1, 2, "Dec 20", sup("n", "1.025")),
             (0, 1, "Dec 21", sup("n", "1.046")), (2, 5, "Dec 21", sup("n", "1.050")), (1, 1, "Dec 23", sup("n", "1.051"))]
    assert sum(t[1] for t in turns) == 16
    p = [text(L, 44, "One lower bound, improved 15 times by agents of three researchers", 23, weight=600)]
    lane, x0, step = (94, 150, 206), L + 136, 43
    for y, name in zip(lane, "ABC"):
        p += [text(L, y + 5, f"Researcher {name}", 16), f'<path d="M{x0-20},{y}H{W-R}" stroke="{GRID}"/>']
    p += [text(L, 270, "Lower bound", 16), text(L, 300, "Date", 14, MUTED)]
    dots = [(x0 + i * step, lane[k]) for i, k in enumerate(k for k, n, *_ in turns for _ in range(n))]
    p.append(f'<polyline points="{" ".join(f"{x},{y}" for x, y in dots)}" fill="none" stroke="#8a919b" stroke-width="2" stroke-linejoin="round"/>')
    p += [f'<circle cx="{x}" cy="{y}" r="9" fill="{BLUE}" stroke="#ffffff" stroke-width="2"/>' for x, y in dots]
    done = 0
    for k, n, date, bound in turns:
        x = x0 + (done + (n - 1) / 2) * step
        done += n
        p.append(text(x, 300, date, 14, MUTED, anchor="middle"))
        if isinstance(bound, tuple):
            p += [text(x, 260, bound[0], 14, anchor="middle"), f'<path d="M{x-29},265H{x+29}" stroke="{INK}"/>', text(x, 279, bound[1], 14, anchor="middle")]
        else:
            p.append(text(x, 270, bound, 14, anchor="middle"))
    save("relay", 324, p)


relay(); weekly_work(); weekly_issues(); audit_results(); cross_model(); context_size()
