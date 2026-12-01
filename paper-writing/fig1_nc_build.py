"""fig1_nc_build.py -- Figure 1 from Anna's redrawn schematics (2026-10-29) + the final panels, for either draft.

    python paper-writing/fig1_nc_build.py        Nature Comms
    python paper-writing/fig1_nc_build.py jn     JN: uppercase 10 pt letters like its other figures, and latency from
                                                 the test recording (latencyAnalysis.m [LAT-JN]; Aditya 2026-11-02)

Inputs (local, git-ignored):
  paper/from_anna_2026-10-29/files (1)/panel_{D_architecture,E_control_loop}.svg   (Anna's Claude chat)
  paper/figures_final/panels/figure1/{wfpath, schematic_optoephyswf (1),
                                       svd_frame_AL_0039_2025-04-19, latency_histogram}.pdf
Outputs (paper/figures_final/nc/fig1/; JN: jn/fig1/, with the composition at jn/Figure1.pdf):
  panel_b_frame.pdf                                     frame + readout/stimulation markers, legend, 1 mm bar
  panel_d_architecture.svg, panel_e_control_loop.svg   editable, for the Illustrator assembly
  Figure1_nc_draft.pdf / .png                           180 x 120 mm composition (preview of that assembly); JN 176 mm

Layout (2026-10-29, Aditya): the mouse schematic (old b) is dropped, so the frame carries the marker
definitions it used to give. a optics, b frame, c latency, d pipeline, e control loop.

Fixes applied to Anna's SVGs (REVIEW_ANNA_2026-10-29.md, Figure 1):
  * E summing junction back to e = y - r (methods.tex eq:error; light only lowers activity). Her chat
    had flipped it to r - y.
  * All text 7 pt (labels and variables), 5.5 pt subscripts, 8 pt bold lowercase panel letters: the top
    of the Nature figure guide's 5-7 pt range, at Aditya's ask for larger text. Connectors 0.35 mm (1 pt).
  * D trigger trace drawn to scale: blue exposures every 28.6 ms (blue/violet alternate at 70 Hz),
    14 ms exposure, laser update 24 ms after exposure start (median; methods.tex L66, L101; JN: 29 ms, the test
    recording's mean), 10 ms bar.
  * E widefield placeholder replaced by the real SVD frame (panel b source).
Panels a and c are placed so their text lands at 7 pt too; c's labels/ticks still need the F1.5 replot.
"""
import base64
import re
import sys
from pathlib import Path

import fitz
from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
ANNA = ROOT / 'paper' / 'from_anna_2026-10-29' / 'files (1)'
PAN = ROOT / 'paper' / 'figures_final' / 'panels' / 'figure1'
FINAL = ROOT / 'paper' / 'figures_final'
# W = page width (mm): Nature Comms double column 180; JNeurosci 2-column maximum 176 (17.6 cm). The JN
# build was 180 until 2026-11-05, when the lab-style audit (utils/sls_audit_pdf.py) flagged the 18.0 cm page.
DRAFTS = {'nc': dict(letters='abcde', size=8, lat=24.0, lat_label='Latency, 24 ms median', out=FINAL / 'nc' / 'fig1',
                     pdf=FINAL / 'nc' / 'fig1' / 'Figure1_nc_draft.pdf', W=180),
          'jn': dict(letters='ABCDE', size=10, lat=29.0, lat_label='Latency, 29 ms mean', out=FINAL / 'jn' / 'fig1',
                     pdf=FINAL / 'jn' / 'fig1' / 'Figure1_old_layout.pdf', W=176)}
# Since 2026-12-01 JN's Figure1.pdf comes from fig1_jn_build.py (Nick's C13); 'jn' here writes the old layout aside.
# 'jnlab': JN layout with the lab-style latency panel (labstyle_remake / latencyAnalysis + sls_style_fig),
# written to paper/figures_labstyle/ for the lab-vs-jn comparison (2026-11-05); nothing in figures_final changes.
LABSTYLE = ROOT / 'paper' / 'figures_labstyle'
DRAFTS['jnlab'] = dict(DRAFTS['jn'], out=LABSTYLE / 'jn' / 'fig1', pdf=LABSTYLE / 'assembled' / 'Figure1_lab.pdf')
SVG = '{http://www.w3.org/2000/svg}'
MM = 72 / 25.4

SIZES = {'font-size:2.29px': 'font-size:2.469px',    # labels 6.5 -> 7 pt
         'font-size:2.82px': 'font-size:2.469px',    # variables 8 -> 7 pt
         'font-size:3.53px': 'font-size:2.822px',    # panel letters 10 -> 8 pt
         'font-size:1.9176px': 'font-size:1.940px'}  # subscripts 5.4 -> 5.5 pt
LINE = 0.35                                          # connector width, mm (= 1 pt); Anna's was 0.25

# Panel b markers, in the 560 x 560 native frame (row, col). The frame and the stim-site map share
# that orientation (brain-mask correlation 0.74 as is, 0.04 transposed).
READOUT_RC = (320, 380)   # d.params.pixel = [380 320] (x, y): the rig's 10 x 10 px kernel (methods.tex L103)
LASER_RC = (291, 405)     # measured laser dip, controller-analysis/data/cp_stim_site_ctrl_AL_0039_0419_e1.mat
FIELD_MM = 560 * 0.0173   # 9.69 mm field (methods.tex L66)
BLUE, RED = (0.2, 0.6, 1.0), (0.89, 0.19, 0.17)


def restyle(root, letter, size):
    sizes = dict(SIZES, **{'font-size:3.53px': f'font-size:{size * 25.4 / 72:.3f}px'})
    for st in root.iter(SVG + 'style'):
        for a, b in sizes.items():
            st.text = st.text.replace(a, b)
        st.text = st.text.replace('stroke-width:0.25', f'stroke-width:{LINE}')
    for t in root.iter(SVG + 'text'):
        s = t.get('style')
        if s:
            for a, b in sizes.items():
                s = s.replace(a, b)
            t.set('style', s)
        if t.get('class') == 'p':
            t.text = letter


def inline_css(root):
    """Move the <style> rules onto each element as presentation attributes and drop <style>.
    MuPDF's SVG reader ignores <style>, and presentation attributes open the same everywhere."""
    rules = {}
    for st in list(root.iter(SVG + 'style')):
        for sel, body in re.findall(r'([^{}]+)\{([^}]*)\}', st.text):
            props = dict(kv.split(':', 1) for kv in body.split(';') if ':' in kv)
            for s in sel.split(','):
                rules.setdefault(s.strip(), {}).update({k.strip(): v.strip() for k, v in props.items()})
        st.getparent().remove(st)
    for e in root.iter():
        if not isinstance(e.tag, str):
            continue
        tag = e.tag.replace(SVG, '')
        props = dict(rules.get(tag, {}))
        for c in (e.get('class') or '').split():
            props.update(rules.get('.' + c, {}))
        if e.get('style'):
            props.update({k.strip(): v.strip() for k, v in
                          (kv.split(':', 1) for kv in e.get('style').split(';') if ':' in kv)})
            del e.attrib['style']
        for k, v in props.items():
            if k not in e.attrib:
                e.set(k, v)
    explicit_arrows(root)


def explicit_arrows(root, length=2.0, half=0.85, colour='#1d4f6b'):
    """Replace marker-end arrowheads with drawn triangles (tip on the line end, as refX=10 does).
    MuPDF drops SVG markers, and Illustrator imports them unreliably. The line stops inside the head
    so its 1 pt butt end does not poke past the tip; short last segments get a smaller head."""
    for e in list(root.iter(SVG + 'polyline')):
        if not (e.get('marker-end') or '').startswith('url('):
            continue
        xy = [tuple(map(float, p.split(','))) for p in e.get('points').split()]
        (x1, y1), (x2, y2) = xy[-2], xy[-1]
        L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
        dx, dy = (x2 - x1) / L, (y2 - y1) / L
        k = min(1.0, 0.8 * L / length)
        length, half = length * k, half * k
        bx, by = x2 - length * dx, y2 - length * dy
        xy[-1] = (x2 - 0.6 * length * dx, y2 - 0.6 * length * dy)
        e.set('points', ' '.join(f'{x:.3f},{y:.3f}' for x, y in xy))
        d = f'M{x2:.3f},{y2:.3f} L{bx - half * dy:.3f},{by + half * dx:.3f} L{bx + half * dy:.3f},{by - half * dx:.3f} Z'
        e.addnext(etree.Element(SVG + 'path', {'d': d, 'fill': colour}))
        del e.attrib['marker-end']


def find_text(root, x, y, text):
    hits = [t for t in root.iter(SVG + 'text') if t.get('x') == x and t.get('y') == y and t.text == text]
    assert len(hits) == 1, f'expected one <text x={x} y={y}>{text}</text>, found {len(hits)}'
    return hits[0]


def el(parent, tag, text=None, **attrs):
    e = etree.SubElement(parent, SVG + tag, {k.replace('_', '-'): str(v) for k, v in attrs.items()})
    if text is not None:
        e.text = text
    return e


def fix_e(frame_png, cfg):
    tree = etree.parse(str(ANNA / 'panel_E_control_loop.svg'))
    root = tree.getroot()
    restyle(root, cfg['letters'][4], cfg['size'])
    find_text(root, '24', '26.4', '+').text = '−'     # reference enters with minus
    find_text(root, '31.6', '33.4', '−').text = '+'   # measured output enters with plus
    for x, s in (('89.478', 'Input'), ('90.178', 'u')):  # at 7 pt "Input" ran into the feedforward "+"
        find_text(root, x, '26.4', s).set('y', '31.4')
    img = [i for i in root.iter(SVG + 'image') if i.get('id') == 'widefield_image_REPLACE']
    assert len(img) == 1
    img[0].set('id', 'widefield_image')
    img[0].set('href', 'data:image/png;base64,' + base64.b64encode(frame_png).decode())
    gain_blocks(root)
    inline_css(root)
    return tree


# Gain triangles: Anna's 8-9 x 6-7 mm blocks were sized for 8 pt variables at 10 pt letters; at
# 7 pt the K and its subscript spill over the slanted edges. Redraw them 10 x 7 mm as closed paths
# (MuPDF strokes <polygon> without its closing back edge) and slide the wires to the new edges.
GAIN_W, GAIN_H = 10, 7
GAINS = {  # Anna's polygon -> (back-edge x, centre y, label K, label subscript)
    '51,6.5 60,10 51,13.5': (50.5, 10, ('54.120000000000005', '10.95'), ('55.17', '11.6')),
    '49,19.0 57,22 49,25.0': (48, 22, ('51.74', '22.95'), ('52.79', '23.6')),
    '54,31.0 62,34 54,37.0': (53, 34, ('56.74', '34.95'), ('57.79', '35.6'))}
WIRES = {'19,28 19,10 51,10': '19,28 19,10 50.5,10', '60,10 80,10 80,25.2': '60.5,10 80,10 80,25.2',
         '43,22 49,22': '43,22 48,22', '57,22 65,22': '58,22 65,22',
         '51,34 54,34': '51,34 53,34', '62,34 65,34': '63,34 65,34'}


def gain_blocks(root):
    for p in list(root.iter(SVG + 'polygon')):
        x0, yc, (kx, ky), (sx, sy) = GAINS[p.get('points')]
        h = GAIN_H / 2
        d = f'M{x0},{yc - h} L{x0 + GAIN_W},{yc} L{x0},{yc + h} Z'
        path = etree.Element(SVG + 'path', {'d': d, 'fill': 'none', 'stroke': p.get('stroke'),
                                            'stroke-width': p.get('stroke-width'), 'stroke-linejoin': 'round'})
        p.getparent().replace(p, path)
        k = [t for t in root.iter(SVG + 'text') if t.get('x') == kx and t.get('y') == ky]
        s = [t for t in root.iter(SVG + 'text') if t.get('x') == sx and t.get('y') == sy]
        assert len(k) == len(s) == 1
        k[0].set('x', f'{x0 + 2.0:.2f}')         # K in the tall back third, where the block is widest
        s[0].set('x', f'{x0 + 2.0 + 1.05:.2f}')
    moved = 0
    for e in root.iter(SVG + 'polyline'):
        if e.get('points') in WIRES:
            e.set('points', WIRES[e.get('points')])
            moved += 1
    assert moved == len(WIRES), f'moved {moved} of {len(WIRES)} wires'


def fix_d(cfg):
    tree = etree.parse(str(ANNA / 'panel_D_architecture.svg'))
    root = tree.getroot()
    restyle(root, cfg['letters'][3], cfg['size'])
    drop_lines = ('12.5,55 ', '23,52.2 ', '45.5,41.4 ', '23,56.6 ')
    for p in list(root.iter(SVG + 'polyline')):
        if p.get('points').startswith(drop_lines):
            root.remove(p)
    for t in list(root.iter(SVG + 'text')):
        if t.text in ('Exposure', 'trigger', 'Latency'):
            root.remove(t)
    # to scale: 0.7 mm per ms; blue exposure starts at x = 22 and 42 (28.6 ms apart), 14 ms long
    s, t0, period, expo, lat = 0.7, 22.0, 28.57, 14.0, cfg['lat']
    e1, e2 = t0, t0 + period * s
    pts = [(12.5, 55), (e1, 55), (e1, 52.5), (e1 + expo * s, 52.5), (e1 + expo * s, 55),
           (e2, 55), (e2, 52.5), (e2 + expo * s, 52.5), (e2 + expo * s, 55), (56.7, 55)]
    el(root, 'polyline', points=' '.join(f'{x:.2f},{y}' for x, y in pts), **{'class': 'l'})
    for i, w in enumerate(('Blue', 'exposure', 'trigger')):
        el(root, 'text', w, x=0, y=50.9 + 2.9 * i, text_anchor='start')
    xl = t0 + lat * s                                        # laser update, lat ms after exposure start
    tip = 52.2 if e2 <= xl <= e2 + expo * s else 54.7        # stop on top of an exposure, not inside it
    el(root, 'polyline', points=f'{t0},52.2 {t0},40.5', **{'class': 'ar'})
    el(root, 'polyline', points=f'46.25,41.4 46.25,47.5 {xl:.2f},47.5 {xl:.2f},{tip}', **{'class': 'ar'})
    fits = xl + 0.8 + fitz.get_text_length('Laser update', 'helv', 7) / MM <= 57    # panel width; else left of the arrow
    el(root, 'text', 'Laser update', x=f'{xl + 0.8 if fits else xl - 0.8:.2f}', y=50.6, text_anchor='start' if fits else 'end')
    el(root, 'polyline', points=f'{t0},56.4 {t0},57.6 {xl:.2f},57.6 {xl:.2f},56.4', **{'class': 'l'})
    el(root, 'text', cfg['lat_label'], x=f'{(t0 + xl) / 2:.2f}', y=60.6, text_anchor='middle')
    el(root, 'line', x1=46.7, y1=57.6, x2=46.7 + 10 * s, y2=57.6, stroke='#000', stroke_width=0.35)
    el(root, 'text', '10 ms', x=f'{46.7 + 5 * s:.2f}', y=60.6, text_anchor='middle')
    inline_css(root)
    return tree


def content_clip(page):
    bb = fitz.Rect()
    for d in page.get_drawings():
        bb |= d['rect']
    for b in page.get_text('dict')['blocks']:
        bb |= fitz.Rect(b['bbox'])
    for im in page.get_image_info():
        bb |= fitz.Rect(im['bbox'])
    return bb & page.rect


def place(page, src_pdf, x, y, w=None, h=None, clip=True, scale=None):
    """Fit into the box (x, y, w, h), or at a fixed scale with its top-left corner at (x, y). mm."""
    src = fitz.open(src_pdf) if isinstance(src_pdf, (str, Path)) else src_pdf
    c = content_clip(src[0]) if clip else src[0].rect
    if scale:
        w, h = c.width * scale / MM, c.height * scale / MM
    page.show_pdf_page(fitz.Rect(x * MM, y * MM, (x + w) * MM, (y + h) * MM), src, 0, clip=c)
    return w, h


def text(page, x, y, s, size=7, anchor='start'):
    if anchor == 'end':
        x -= fitz.get_text_length(s, 'helv', size) / MM
    page.insert_text(fitz.Point(x * MM, y * MM), s, fontname='helv', fontsize=size)


def frame_panel(w=34):
    """Panel b: the frame with the readout kernel (blue box) and stimulation spot (red dot), and a key
    to its right (the dropped mouse schematic used to define them) with a 1 mm bar. Markers not to
    scale: the kernel is 10 px = 0.17 mm, a 1.4 mm-wide square here."""
    src = fitz.open(PAN / 'svd_frame_AL_0039_2025-04-19.pdf')
    img = fitz.Rect(src[0].get_image_info()[0]['bbox'])
    hf = w * img.height / img.width
    keys = ('Output (readout kernel)', 'Stimulation', '1 mm')
    lx, col = w + 2.5, 3.6                            # key left edge, symbol column width
    tx = lx + col + 1.0
    doc = fitz.open()
    page = doc.new_page(width=(tx + max(fitz.get_text_length(k, 'helv', 7) for k in keys) / MM + 0.3) * MM,
                        height=hf * MM)
    page.show_pdf_page(fitz.Rect(0, 0, w * MM, hf * MM), src, 0, clip=img)

    def px(r, c):
        return fitz.Point((c - 0.5) / 560 * w * MM, (r - 0.5) / 560 * hf * MM)

    def square(p):
        s = 0.7 * MM
        page.draw_rect(fitz.Rect(p.x - s, p.y - s, p.x + s, p.y + s), color=BLUE, width=LINE * MM)

    def dot(p):
        page.draw_circle(p, 0.55 * MM, color=None, fill=RED)

    square(px(*READOUT_RC))
    dot(px(*LASER_RC))
    yc = [hf / 2 + 3.6 * i for i in (-1, 0, 1)]      # key rows centred on the frame; symbols on x-height
    square(fitz.Point((lx + col / 2) * MM, yc[0] * MM))
    dot(fitz.Point((lx + col / 2) * MM, yc[1] * MM))
    bar = w / FIELD_MM                                # 1 mm of cortex
    page.draw_line(fitz.Point((lx + col / 2 - bar / 2) * MM, yc[2] * MM),
                   fitz.Point((lx + col / 2 + bar / 2) * MM, yc[2] * MM), color=(0, 0, 0), width=0.5 * MM)
    for y, k in zip(yc, keys):
        text(page, tx, y + 0.9, k)
    return doc


def svg_to_pdf(path):
    d = fitz.open(str(path))
    return fitz.open('pdf', d.convert_to_pdf())


def main(draft='nc'):
    cfg = DRAFTS[draft]
    OUT = cfg['out']
    OUT.mkdir(parents=True, exist_ok=True)
    frame = fitz.open(PAN / 'svd_frame_AL_0039_2025-04-19.pdf')
    frame_png = frame[0].get_pixmap(dpi=600).tobytes('png')
    fix_e(frame_png, cfg).write(str(OUT / 'panel_e_control_loop.svg'), xml_declaration=True, encoding='utf-8')
    fix_d(cfg).write(str(OUT / 'panel_d_architecture.svg'), xml_declaration=True, encoding='utf-8')

    fb = frame_panel()
    fb.save(str(OUT / 'panel_b_frame.pdf'))

    # Top row: a, b, c at 1:1 text (7 pt), equal gaps across the page width; c is sized for this slot by
    # latencyAnalysis.m. Bottom row: d, e. Every panel is top-aligned under its letter.
    sa = 7 / 20.95                                                     # wfpath text 20.95 pt -> 7 pt
    top = [(fitz.open(PAN / 'wfpath.pdf'), True, sa), (fb, False, 1),
           (fitz.open(OUT / 'panel_c_latency.pdf'), True, 1)]
    sizes = [((content_clip(d[0]) if clip else d[0].rect) * s) for d, clip, s in top]
    sizes = [(r.width / MM, r.height / MM) for r in sizes]
    LET = 3.5                                                          # letter column
    W = cfg['W']
    gap = (W - 3 * LET - sum(w for w, _ in sizes)) / 2
    y2 = 1 + max(h for _, h in sizes) + 2.5

    doc = fitz.open()
    page = doc.new_page(width=W * MM, height=(y2 + 62.5) * MM)
    x = 0
    for letter, (src, clip, s), (w, _) in zip(cfg['letters'], top, sizes):
        page.insert_text(fitz.Point(x * MM, 3.3 * MM), letter, fontname='hebo', fontsize=cfg['size'])
        place(page, src, x + LET, 1, clip=clip, scale=s)
        x += LET + w + gap
    place(page, svg_to_pdf(OUT / 'panel_d_architecture.svg'), 0, y2, 57, 62, clip=False)
    place(page, svg_to_pdf(OUT / 'panel_e_control_loop.svg'), 62, y2, W - 62, 62, clip=False)
    doc.save(str(cfg['pdf']))
    page.get_pixmap(dpi=300).save(str(cfg['pdf'].with_suffix('.png')))
    print('wrote', *sorted(p.name for p in OUT.iterdir()))


if __name__ == '__main__':
    main(*sys.argv[1:])
