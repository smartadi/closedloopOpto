"""fig1_jn_panels.py -- JN Figure 1 panels C, D and E redrawn at print size (Nick's C13, 2026-12-01).

Run by fig1_jn_build.py with the brain_paper venv (matplotlib):
    .venv/Scripts/python.exe paper-writing/fig1_jn_panels.py <outdir>
Inputs:  <outdir>/../fig1/latency_ms_test_2026-04-23_1.csv  latency per loop cycle, ms (latencyAnalysis.m lines 1-120,
                                                             test 2026-04-23/1: n = 175, mean 29.03, range 14-47)
         <outdir>/frame.png                                  panel B's frame as displayed, for E's thumbnail
Outputs: <outdir>/panel_{c_latency,d_pipeline,e_loop}.pdf (+ .png previews)

Type (paper/FIGURE_RULEBOOK.md §3): Arial; schematic labels 7 pt regular, axis labels 7 pt bold, ticks and
subscripts 6 pt. Lines (§4): connectors, boxes and traces 0.75 pt, axes 0.5 pt. Each canvas is drawn in mm
(one data unit = 1 mm), so every position below is a printed distance.
D keeps Anna's content (2026-10-29) and its to-scale trigger trace: blue exposures every 28.57 ms (blue and
violet alternate at 70 Hz), 14 ms long, stim update at the median latency after the first exposure starts; its
label gives the median and range of C's latencies. Stimulation is called "Stim" in B, D and E (Aditya 2026-12-01).
E keeps her loop and the sign convention e = y - r (methods.tex eq:error; light only lowers activity).
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, FancyBboxPatch, Polygon

MM = 1 / 25.4                      # inches per mm
INK = '#1d4f6b'                    # Anna's blue for the schematics
BAND = '#e8eff3'                   # group (layer, controller) background
LW = 0.75                          # pt
HEAD_L, HEAD_W = 1.5, 0.6          # arrowhead length and half-width, mm

plt.rcParams.update({
    'font.family': 'Arial', 'font.size': 7, 'pdf.fonttype': 42,
    'mathtext.fontset': 'custom', 'mathtext.rm': 'Arial', 'mathtext.it': 'Arial:italic',
    'axes.linewidth': 0.5, 'xtick.major.width': 0.5, 'ytick.major.width': 0.5,
    'xtick.direction': 'out', 'ytick.direction': 'out', 'xtick.major.size': 2, 'ytick.major.size': 2,
    'xtick.labelsize': 6, 'ytick.labelsize': 6, 'axes.labelsize': 7, 'axes.labelweight': 'bold',
})


def canvas(w, h):
    fig = plt.figure(figsize=(w * MM, h * MM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis('off')
    return fig, ax


def line(ax, pts, color=INK, lw=LW):
    xs, ys = zip(*pts)
    ax.add_line(Line2D(xs, ys, lw=lw, color=color, solid_joinstyle='miter', solid_capstyle='butt'))


def head(ax, tip, frm, color=INK):
    """Filled arrowhead with its tip at `tip`, pointing away from `frm`. Returns where the shaft should stop."""
    (x2, y2), (x1, y1) = tip, frm
    L = np.hypot(x2 - x1, y2 - y1)
    dx, dy = (x2 - x1) / L, (y2 - y1) / L
    hl = min(HEAD_L, 0.8 * L)
    hw = HEAD_W * hl / HEAD_L
    bx, by = x2 - hl * dx, y2 - hl * dy
    ax.add_patch(Polygon([(x2, y2), (bx - hw * dy, by + hw * dx), (bx + hw * dy, by - hw * dx)],
                         closed=True, fc=color, ec='none', lw=0))
    return (x2 - 0.7 * hl * dx, y2 - 0.7 * hl * dy)


def arrow(ax, pts, color=INK, both=False):
    pts = [tuple(map(float, p)) for p in pts]
    pts[-1] = head(ax, pts[-1], pts[-2], color)
    if both:
        pts[0] = head(ax, pts[0], pts[1], color)
    line(ax, pts, color)


def box(ax, cx, cy, w, h, label, **kw):
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h, boxstyle='round,pad=0,rounding_size=0.8',
                                fc='white', ec=INK, lw=LW))
    ax.text(cx, cy, label, ha='center', va='center', linespacing=1.1, **kw)


def band(ax, x0, y0, x1, y1, label, lx=None):
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle='round,pad=0,rounding_size=1.5',
                                fc=BAND, ec='none', lw=0))
    ax.text(x0 + 1.2 if lx is None else lx, y1 - 1.0, label, ha='left', va='top')


def gain(ax, x0, yc, sub, w=10, h=7):
    """Gain block: triangle with K (7 pt italic) and its subscript (6 pt italic) in the tall back third."""
    ax.add_patch(Polygon([(x0, yc - h / 2), (x0 + w, yc), (x0, yc + h / 2)], closed=True,
                         fc='white', ec=INK, lw=LW, joinstyle='miter'))
    base = yc - 0.88                                    # Arial cap height at 7 pt is 1.77 mm
    ax.text(x0 + 1.5, base, 'K', style='italic', ha='left', va='baseline')
    ax.text(x0 + 1.5 + 1.75, base - 0.7, sub, style='italic', fontsize=6, ha='left', va='baseline')


def junction(ax, cx, cy, r=2.2):
    ax.add_patch(Circle((cx, cy), r, fc='white', ec=INK, lw=LW))


def dot(ax, x, y):
    ax.add_patch(Circle((x, y), 0.45, fc=INK, ec='none'))


def save(fig, out, name):
    fig.savefig(out / f'{name}.pdf', dpi=600)            # raster parts (E's thumbnail) at 600 dpi
    fig.savefig(out / f'{name}.png', dpi=300, facecolor='white')
    plt.close(fig)


def panel_c(out, csv):
    lat = np.loadtxt(csv)
    edges = np.arange(10, 51, 1)                       # 1 ms bins, as in latencyAnalysis.m [LAT-JN]
    counts, _ = np.histogram(lat, edges)
    assert lat.min() >= 10 and lat.max() <= 50 and counts.max() <= 10, (lat.min(), lat.max(), counts.max())
    W, H = 60.0, 54.5
    fig = plt.figure(figsize=(W * MM, H * MM))
    ax = fig.add_axes([9.5 / W, 8.5 / H, (W - 9.5 - 2.0) / W, (H - 8.5 - 2.0) / H])
    ax.hist(lat, bins=edges, color=(0.32, 0.32, 0.32), ec='white', lw=0.3)  # MATLAB's 0.2 gray at alpha 0.85, opaque
    ax.set_xlim(10, 50)
    ax.set_xticks(range(10, 51, 10))
    ax.set_ylim(0, 10)
    ax.set_yticks(range(0, 11, 2))
    ax.set_xlabel('Loop latency (ms)')
    ax.set_ylabel('Loop cycles')
    for s in ('top', 'right'):
        ax.spines[s].set_visible(False)
    print(f'[C] n = {lat.size}, mean {lat.mean():.2f} ms, median {np.median(lat):.2f} ms, '
          f'range {lat.min():.1f}-{lat.max():.1f} ms, max count {counts.max()}')
    save(fig, out, 'panel_c_latency')


def panel_d(out, csv):
    v = np.loadtxt(csv)
    lat = float(np.median(v))
    lat_label = f'Latency, median {lat:.0f} ms'             # above the arrow
    spread = f'(range {v.min():.0f}–{v.max():.0f} ms)'      # below it: one line would cross the vertical arrows
    print(f'[D] {lat_label} {spread} (n = {v.size})')
    W, H = 64.0, 60.0
    fig, ax = canvas(W, H)
    L, R = 10.0, 46.0                  # left and right columns of boxes
    s = (R - L) / lat                  # mm per ms, so the laser update lands straight under the right column
    period, expo = 1000 / 35, 14.0     # ms
    lo, hi = 4.5, 8.0
    e1, e2 = L, L + period * s
    xs = [0.5, e1, e1, e1 + expo * s, e1 + expo * s, e2, e2, e2 + expo * s, e2 + expo * s]
    ys = [lo, lo, hi, hi, lo, lo, hi, hi, lo]
    line(ax, list(zip(xs, ys)), color='k')
    ax.text(e1, 0.9, 'Blue exposure trigger', ha='left', va='baseline')
    bar = 10 * s                                        # 10 ms
    line(ax, [(W - 0.3 - bar, 2.2), (W - 0.3, 2.2)], color='k', lw=1.0)
    ax.text(W - 1.3 - bar, 1.4, '10 ms', ha='right', va='baseline')
    # latency: from the first exposure's start to the laser update, between the two vertical arrows
    arrow(ax, [(L, 11.8), (R, 11.8)], color='k', both=True)
    ax.text((L + R) / 2, 12.6, lat_label, ha='center', va='bottom')
    ax.text((L + R) / 2, 9.1, spread, ha='center', va='baseline')
    ax.text(R + 1.0, 9.1, 'Stim update', ha='left', va='baseline')

    # layer labels sit right of the left column's arrows, which cross the hardware band
    band(ax, 0.5, 15.5, W - 0.5, 32.0, 'Hardware layer', lx=L + 1.5)
    box(ax, L, 22.5, 16.5, 8.0, 'Widefield\nimaging')
    box(ax, R, 27.5, 19.0, 4.6, 'Microcontroller')
    box(ax, R, 19.5, 19.0, 4.6, 'Stim')
    band(ax, 0.5, 35.0, W - 0.5, 59.5, 'Software layer', lx=L + 1.5)
    box(ax, L, 40.5, 16.5, 4.6, 'Image API')
    box(ax, 28.0, 50.5, 17.0, 8.0, 'Signal\nprocessing')
    box(ax, R, 40.5, 19.0, 4.6, 'PI controller')

    arrow(ax, [(L, hi), (L, 18.5)])                     # exposure starts the frame
    arrow(ax, [(L, 26.5), (L, 38.2)])                   # frame to the PC
    arrow(ax, [(L, 42.8), (L, 50.5), (19.5, 50.5)])
    arrow(ax, [(36.5, 50.5), (R, 50.5), (R, 42.8)])
    arrow(ax, [(R, 38.2), (R, 29.8)])                   # command to the microcontroller
    arrow(ax, [(R, 25.2), (R, 21.8)])
    arrow(ax, [(R, 17.2), (R, hi)])                     # stim update, on top of the next exposure
    assert e2 < R < e2 + expo * s
    save(fig, out, 'panel_d_pipeline')


def panel_e(out, frame_png):
    W, H = 102.5, 60.0
    fig, ax = canvas(W, H)
    y0 = 36.0                                           # main line
    # reference and feedforward
    ax.text(0.5, y0 + 1.0, r'Reference $r$', ha='left', va='baseline')
    line(ax, [(0.5, y0), (16.5, y0)])
    dot(ax, 16.5, y0)
    arrow(ax, [(16.5, y0), (19.8, y0)])
    arrow(ax, [(16.5, y0), (16.5, 53.0), (40.0, 53.0)])
    gain(ax, 40.0, 53.0, 'r')
    ax.text(45.0, 57.5, 'Feedforward gain', ha='center', va='baseline')
    arrow(ax, [(50.0, 53.0), (66.0, 53.0), (66.0, y0 + 2.2)])
    # error junction: e = y - r
    junction(ax, 22.0, y0)
    ax.text(18.9, y0 + 2.4, '−', ha='center', va='center')
    ax.text(23.9, y0 - 4.4, '+', ha='center', va='center')
    arrow(ax, [(24.2, y0), (34.0, y0)])
    ax.text(29.1, y0 + 1.0, r'Error $e$', ha='center', va='baseline')
    # PI controller
    band(ax, 34.0, 24.0, 60.0, 48.5, 'PI controller')
    line(ax, [(34.0, y0), (36.0, y0)])
    dot(ax, 36.0, y0)
    arrow(ax, [(36.0, y0), (36.0, 41.0), (40.0, 41.0)])
    gain(ax, 40.0, 41.0, 'p')
    arrow(ax, [(36.0, y0), (36.0, 30.5), (38.5, 30.5)])
    box(ax, 41.0, 30.5, 5.0, 5.0, '∫', style='italic')
    arrow(ax, [(43.5, 30.5), (45.5, 30.5)])
    gain(ax, 45.5, 30.5, 'i')
    line(ax, [(50.0, 41.0), (58.0, 41.0), (58.0, 30.5), (55.5, 30.5)])
    dot(ax, 58.0, y0)
    arrow(ax, [(58.0, y0), (63.8, y0)])
    # input junction: u = PI output + feedforward
    junction(ax, 66.0, y0)
    ax.text(62.3, y0 + 2.4, '+', ha='center', va='center')
    ax.text(68.3, y0 + 3.7, '+', ha='center', va='center')
    arrow(ax, [(68.2, y0), (79.0, y0)])
    ax.text(73.6, y0 - 4.0, r'Stim $u$', ha='center', va='baseline')
    # system and its other inputs
    box(ax, 89.0, y0, 20.0, 13.0, 'System\n(mouse cortex)')
    arrow(ax, [(82.5, 51.0), (82.5, y0 + 6.5)])
    arrow(ax, [(94.5, 51.0), (94.5, y0 + 6.5)])
    ax.text(82.5, 51.8, 'Exogenous\ninputs', ha='center', va='bottom', linespacing=1.1)
    ax.text(94.5, 51.8, 'Parameters', ha='center', va='bottom')
    # measurement and feedback
    arrow(ax, [(99.0, y0), (101.5, y0), (101.5, 16.0), (97.5, 16.0)])
    ax.imshow(plt.imread(frame_png), extent=(85.5, 97.5, 10.0, 22.0), cmap='gray', interpolation='bilinear',
              zorder=1)
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.text(91.5, 9.0, 'Widefield\nimaging', ha='center', va='top', linespacing=1.1)   # as in D
    arrow(ax, [(85.5, 16.0), (74.0, 16.0)])
    box(ax, 68.0, 16.0, 12.0, 6.0, 'ΔF/F')
    ax.text(68.0, 12.0, 'Signal processing', ha='center', va='top')
    arrow(ax, [(62.0, 16.0), (22.0, 16.0), (22.0, y0 - 2.2)])
    ax.text(42.0, 17.0, r'Output $y$', ha='center', va='baseline')
    save(fig, out, 'panel_e_loop')


if __name__ == '__main__':
    out = Path(sys.argv[1])
    panel_c(out, out.parent / 'fig1' / 'latency_ms_test_2026-04-23_1.csv')
    panel_d(out, out.parent / 'fig1' / 'latency_ms_test_2026-04-23_1.csv')
    panel_e(out, out / 'frame.png')
