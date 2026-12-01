"""fig1_jn_build.py -- JN Figure 1 rebuilt for Nick's comment C13 (2026-12-01): one type family and size set,
one letter grid, D and E redrawn.

    py -3 paper-writing/fig1_jn_build.py

Writes paper/figures_final/jn/Figure1.pdf (+ .png), the figure JN includes, and the panels in jn/fig1_c13/.
Aditya picked this layout on 2026-12-01 ("Replace it"); the 11-05 build from fig1_nc_build.py jn is in
jn/_before_2026-12-01/.

Nick (Overleaf C13, results.tex:20): "harmonize font sizes, panel sizes and positioning, re-draw panels D and
E for clarity". No number in the figure changes:
- A  wfpath.pdf at 7/20.95, so its 20.95 pt text prints at 7 pt (as in fig1_nc_build.py); labels start with a
     capital and 0.63x is written 0.63 times sign (Aditya 2026-12-01), see panel_a().
- B  the same frame and markers (fig1_nc_build.READOUT_RC / LASER_RC), 50 mm wide; the key sits under the
     image, the 1 mm bar (50 / 9.69 mm, FIELD_MM) on the image's dark top-right corner, and an A/P mark top left
     (anterior up, from the session's hand-confirmed display view; see draw_frame). Stimulation is "Stim" in B, D, E.
- C  the same 175 latencies and 1 ms bins (latencyAnalysis.m lines 1-120, dumped to jn/fig1/*.csv), restyled.
- D, E redrawn by fig1_jn_panels.py (brain_paper venv, matplotlib), same content as Anna's 2026-10-29 SVGs.
All text is Arial: 7 pt labels, 6 pt ticks, 10 pt bold letters with their cap tops on each row's top line.
"""
import subprocess
import sys
from pathlib import Path

import fitz

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fig1_nc_build as F  # noqa: E402

ROOT = F.ROOT
OUT = F.FINAL / 'jn' / 'fig1_c13'
PDF = F.FINAL / 'jn' / 'Figure1.pdf'
VENV_PY = ROOT / '.venv' / 'Scripts' / 'python.exe'
ARIAL, ARIAL_BD = r'C:\Windows\Fonts\arial.ttf', r'C:\Windows\Fonts\arialbd.ttf'
MM = F.MM                                  # pt per mm

W = 176.0                                  # JNeurosci two-column width, mm
LET = 3.5                                  # letter column, mm
TOP = 1.0                                  # top line of row 1, mm
CAP = 0.716 * 10 / MM                      # Arial Bold cap height at 10 pt, mm
ROW1_H = 54.5                              # row 1 height = panel C canvas, mm
GAP2 = 2.5                                 # D canvas to the E letter, mm
D_W, E_W, DE_H = 64.0, 102.5, 60.0         # fig1_jn_panels.py canvases, mm
B_W = 50.0                                 # frame width, mm
FONT = fitz.Font(fontfile=ARIAL)


def tlen(s, size=7):
    return FONT.text_length(s, fontsize=size) / MM


def text(page, x, y, s, size=7, bold=False, color=(0, 0, 0)):
    page.insert_text(fitz.Point(x * MM, y * MM), s, fontname='ArialBd' if bold else 'Arial', fontsize=size,
                     color=color)


def frame_geometry():
    src = fitz.open(F.PAN / 'svd_frame_AL_0039_2025-04-19.pdf')
    img = fitz.Rect(src[0].get_image_info()[0]['bbox'])
    return src, img, B_W * img.height / img.width


def key_items():
    return [('square', 'Output (readout kernel)'), ('dot', 'Stim')]      # "Stim" as in D and E (Aditya 2026-12-01)


def frame_width():
    """B's width: the frame, or its key row if that is wider."""
    sym, gap = 2.4, 3.0                    # symbol column and gap between key items, mm
    key = sum(sym + tlen(k) for _, k in key_items()) + gap * (len(key_items()) - 1)
    return max(B_W, key)


def draw_frame(page, x0, y0):
    """Panel B at (x0, y0): frame with the readout kernel (blue square) and stimulation spot (red dot), a 1 mm
    bar on the image, the key in one row under it. Markers not to scale (the kernel is 10 px = 0.17 mm)."""
    src, img, hf = frame_geometry()
    page.show_pdf_page(fitz.Rect(x0 * MM, y0 * MM, (x0 + B_W) * MM, (y0 + hf) * MM), src, 0, clip=img)

    def px(r, c):
        return fitz.Point((x0 + (c - 0.5) / 560 * B_W) * MM, (y0 + (r - 0.5) / 560 * hf) * MM)

    def square(p):
        s = 0.7 * MM
        page.draw_rect(fitz.Rect(p.x - s, p.y - s, p.x + s, p.y + s), color=F.BLUE, width=F.LINE * MM)

    def dot(p):
        page.draw_circle(p, 0.55 * MM, color=None, fill=F.RED)

    square(px(*F.READOUT_RC))
    dot(px(*F.LASER_RC))

    bar = B_W / F.FIELD_MM                 # 1 mm of cortex, mm on the page
    xr, yb = x0 + B_W - 2.0, y0 + 4.2
    page.draw_line(fitz.Point((xr - bar) * MM, yb * MM), fitz.Point(xr * MM, yb * MM), color=(1, 1, 1),
                   width=0.5 * MM)
    text(page, xr - bar / 2 - tlen('1 mm') / 2, yb - 1.0, '1 mm', color=(1, 1, 1))

    # Orientation, top-left corner (dark): anterior up. The session's display view, confirmed by hand when its ROI was
    # drawn (controller-analysis/data/cp_orient_ctrl_AL_0039_0419_e1.mat, 2026-09-07), is the identity transform, so
    # the native frame shown here is anterior-up. Left/right is not marked: that view only puts the stimulated
    # hemisphere on the right by convention, and the camera sees the cortex via a dichroic reflection.
    xa, ya, yp = x0 + 2.6, y0 + 3.7, y0 + 9.3            # arrow x, top and bottom ends, mm
    page.draw_line(fitz.Point(xa * MM, (ya + 0.8) * MM), fitz.Point(xa * MM, (yp - 0.8) * MM), color=(1, 1, 1),
                   width=0.25 * MM)
    for tip, d in ((ya, 1), (yp, -1)):
        page.draw_polyline([fitz.Point(xa * MM, tip * MM), fitz.Point((xa - 0.5) * MM, (tip + d * 1.3) * MM),
                            fitz.Point((xa + 0.5) * MM, (tip + d * 1.3) * MM), fitz.Point(xa * MM, tip * MM)],
                           color=None, fill=(1, 1, 1), closePath=True)
    text(page, xa - tlen('A') / 2, ya - 0.6, 'A', color=(1, 1, 1))
    text(page, xa - tlen('P') / 2, yp + 0.6 + 0.716 * 7 / MM, 'P', color=(1, 1, 1))

    base = y0 + hf + 3.4                   # key baseline; symbols centred between x-height and cap height
    yc, x = base - 0.75, x0
    for kind, label in key_items():
        p = fitz.Point((x + 0.7) * MM, yc * MM)
        square(p) if kind == 'square' else dot(p)
        text(page, x + 2.4, base, label)
        x += 2.4 + tlen(label) + 3.0
    return base + 0.212 * 7 / MM - y0     # height down to the key's descenders


A_TEXT = {  # panel A label -> replacement and how the original is anchored (Aditya 2026-12-01: first letter upper case)
    'camera': ('Camera', 'center'), 'galvos': ('Galvos', 'left'), 'alternating LEDs': ('Alternating LEDs', 'center'),
    'sample': ('Sample', 'center'), '0.63x': ('0.63×', 'right')}


def panel_a():
    """wfpath.pdf with its labels in sentence case and 0.63x as 0.63 times sign; drawings untouched. The new text is
    Arial at the original 20.95 pt, anchored as the original (left, centre or right edge)."""
    doc = fitz.open(F.PAN / 'wfpath.pdf')
    page = doc[0]
    spans = [s for b in page.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans']
             if s['text'] in A_TEXT]
    assert sorted(s['text'] for s in spans) == sorted(A_TEXT), [s['text'] for s in spans]
    for s in spans:                        # the band between x-height and baseline, clear of neighbouring lines
        x0, _, x1, _ = s['bbox']
        page.add_redact_annot(fitz.Rect(x0, s['origin'][1] - 0.5 * s['size'], x1, s['origin'][1] - 0.5), fill=False)
    page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
    page.insert_font(fontname='Arial', fontfile=ARIAL)
    for s in spans:
        new, anchor = A_TEXT[s['text']]
        x0, _, x1, _ = s['bbox']
        w = FONT.text_length(new, fontsize=s['size'])
        x = {'left': x0, 'center': (x0 + x1 - w) / 2, 'right': x1 - w}[anchor]
        page.insert_text(fitz.Point(x, s['origin'][1]), new, fontname='Arial', fontsize=s['size'])
    left = [s['text'] for b in page.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans']]
    assert not set(A_TEXT) & set(left), left
    doc.save(str(OUT / 'panel_a_wfpath.pdf'))
    return OUT / 'panel_a_wfpath.pdf'


def place(page, src_pdf, x, y, scale=1.0, clip=True):
    """Put page 0 of src_pdf with its top-left corner at (x, y) mm, at a fixed scale; returns (w, h) mm."""
    src = fitz.open(src_pdf)
    c = F.content_clip(src[0]) if clip else src[0].rect
    w, h = c.width * scale / MM, c.height * scale / MM
    page.show_pdf_page(fitz.Rect(x * MM, y * MM, (x + w) * MM, (y + h) * MM), src, 0, clip=c)
    return w, h


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    src, img, _ = frame_geometry()
    src[0].get_pixmap(dpi=600, clip=img).save(str(OUT / 'frame.png'))
    subprocess.run([str(VENV_PY), str(Path(__file__).with_name('fig1_jn_panels.py')), str(OUT)], check=True)

    a_pdf = panel_a()
    wa = fitz.open(a_pdf)
    sa = 7 / 20.95                                          # wfpath text 20.95 pt -> 7 pt
    ca = F.content_clip(wa[0])
    a_w = ca.width * sa / MM
    b_w = frame_width()
    c_w = fitz.open(OUT / 'panel_c_latency.pdf')[0].rect.width / MM
    gap = (W - 3 * LET - a_w - b_w - c_w) / 2
    assert gap > 3, gap
    y2 = TOP + ROW1_H + LET
    assert abs(LET + D_W + GAP2 + LET + E_W - W) < 1e-9

    doc = fitz.open()
    page = doc.new_page(width=W * MM, height=(y2 + DE_H + 0.5) * MM)
    page.insert_font(fontname='Arial', fontfile=ARIAL)
    page.insert_font(fontname='ArialBd', fontfile=ARIAL_BD)

    def letter(x, y, s):
        text(page, x, y + CAP, s, size=10, bold=True)

    x = 0.0
    letter(x, TOP, 'A')
    _, a_h = place(page, a_pdf, x + LET, TOP, scale=sa)
    x += LET + a_w + gap
    letter(x, TOP, 'B')
    b_h = draw_frame(page, x + LET, TOP)
    x += LET + b_w + gap
    letter(x, TOP, 'C')
    _, c_h = place(page, OUT / 'panel_c_latency.pdf', x + LET, TOP, clip=False)
    assert abs(x + LET + c_w - W) < 1e-6 and max(a_h, b_h, c_h) <= ROW1_H + 1e-6, (x + LET + c_w, a_h, b_h, c_h)

    letter(0, y2, 'D')
    place(page, OUT / 'panel_d_pipeline.pdf', LET, y2, clip=False)
    letter(LET + D_W + GAP2, y2, 'E')
    place(page, OUT / 'panel_e_loop.pdf', LET + D_W + GAP2 + LET, y2, clip=False)

    doc.subset_fonts()                     # insert_font embeds whole Arial files; keep only the glyphs used
    doc.save(str(PDF), garbage=4, deflate=True)
    page.get_pixmap(dpi=300).save(str(PDF.with_suffix('.png')))
    print(f'[fig1 jn c13] A {a_w:.2f} x {a_h:.2f}, B {b_w:.2f} x {b_h:.2f}, C {c_w:.2f} x {c_h:.2f} mm; '
          f'row-1 gap {gap:.2f} mm; page {W:.1f} x {y2 + DE_H + 0.5:.2f} mm -> {PDF.name}')


if __name__ == '__main__':
    main()
