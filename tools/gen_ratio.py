#!/usr/bin/env python3
"""Generate the layout files of a new screen ratio for our XMB theme, from the 4:3 files.

Same rules as the original author's (lost) gen_wide.py, found by comparing his 4:3, 16:9 and 21:9
files; checked by regenerating his 16:9 files (see --check).
k = (4/3) / ratio : horizontal values are given in fractions of the screen width, so on a wider
screen (k < 1) a box of the same physical size takes a smaller fraction; on a narrower one (k > 1)
a bigger one.
  - box on the left (x < 0.5)        : x' = x * k
  - box on the right (x > 0.5)       : x' = 1 - (1 - x) * k
  - box centred on the screen (0.5)  : unchanged
  - width of a box that runs to the right part of the screen (x < 0.5, x + w >= 0.95):
                                       right edge kept, w' = x + w - x'
  - other widths, maxSize, logoSize  : * k
  - game list rows (gridtile)        : the icon area (padding) * k, the row = grid width - padding,
                                       icon pos/size given in row units = absolute * k / new row
Usage: gen_ratio.py THEME_DIR NAME RATIO   e.g.  gen_ratio.py . 3-2 3/2   (RATIO: 3/2, 3:2 or 1.5)
       gen_ratio.py THEME_DIR --check       (regenerates the 16-9 files into a temporary folder)
The footer texts also get an extra gap of 0.02 * (1 - k) from their icons (fix of this version).
"""
import os, re, sys, tempfile
from fractions import Fraction

def f4(v):
    s = ('%.4f' % v).rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s

class Doc:
    def __init__(self, text):
        self.t = text
    def block(self, tag, name):
        m = re.search(r'<%s name="%s"[^>]*>.*?\n[ \t]*</%s>' % (re.escape(tag), re.escape(name), re.escape(tag)), self.t, re.S)
        return m
    def get(self, tag, name, prop):
        m = self.block(tag, name)
        if not m:
            return None
        p = re.search(r'<%s>([^<]*)</%s>' % (prop, prop), m.group(0))
        return [float(x) for x in p.group(1).split()] if p else None
    def set(self, tag, name, prop, vals):
        m = self.block(tag, name)
        if not m:
            raise KeyError('%s %s' % (tag, name))
        b = m.group(0)
        new = '<%s>%s</%s>' % (prop, ' '.join(f4(v) if isinstance(v, float) else str(v) for v in vals), prop)
        if re.search(r'<%s>[^<]*</%s>' % (prop, prop), b):
            b2 = re.sub(r'<%s>[^<]*</%s>' % (prop, prop), new, b, count=1)
        else:
            b2 = b.replace('>', '>\n         ' + new, 1)
        self.t = self.t[:m.start()] + b2 + self.t[m.end():]
    def drop(self, tag, name, prop):
        m = self.block(tag, name)
        if m:
            b2 = re.sub(r'\n\s*<%s>[^<]*</%s>' % (prop, prop), '', m.group(0))
            self.t = self.t[:m.start()] + b2 + self.t[m.end():]

def xk(x, k):
    if abs(x - 0.5) < 1e-6:
        return x
    return x * k if x < 0.5 else 1 - (1 - x) * k

def box(d, tag, name, k, size_prop='size'):
    pos = d.get(tag, name, 'pos')
    if pos is None:
        return
    x2 = xk(pos[0], k)
    d.set(tag, name, 'pos', [x2, pos[1]])
    sz = d.get(tag, name, size_prop)
    if sz:
        if size_prop == 'size' and pos[0] < 0.5 and pos[0] + sz[0] >= 0.95:
            w2 = pos[0] + sz[0] - x2
        else:
            w2 = sz[0] * k
        d.set(tag, name, size_prop, [w2, sz[1]])

def carousel_h(d, k):
    # horizontal system carousel: selected icon centred on e_system_content, spacing 0.18 * k
    c = xk(d.get('image', 'e_system_content', 'pos')[0], 1)  # original centre (4:3)
    pos = d.get('carousel', 'systemcarousel', 'pos'); size = d.get('carousel', 'systemcarousel', 'size')
    n0 = int(d.get('carousel', 'systemcarousel', 'maxLogoCount')[0])
    step = size[0] / n0 * k
    c2 = c * k
    # enough icons to fill the screen on both sides of the selected one, plus 3 (author's 16:9 / 21:9 counts)
    n = int(round(2 * (1 - c2) / step)) + 3
    w = n * step
    d.set('carousel', 'systemcarousel', 'pos', [c2 - w / 2, pos[1]])
    d.set('carousel', 'systemcarousel', 'size', [w, size[1]])
    ls = d.get('carousel', 'systemcarousel', 'logoSize')
    d.set('carousel', 'systemcarousel', 'logoSize', [ls[0] * k, ls[1]])
    d.set('carousel', 'systemcarousel', 'maxLogoCount', [n])

def aspect_file(src, k, label):
    d = Doc(src)
    box(d, 'text', 'clock', k)
    carousel_h(d, k)
    box(d, 'image', 'e_system_content', k, 'maxSize')
    for n in ('e_system_name', 'systemInfo'):
        box(d, 'text', n, k)
    box(d, 'image', 'e_metadata_line', k)
    box(d, 'helpsystem', 'help', k)
    box(d, 'image', 'e_help_start_icon', k, 'maxSize')
    box(d, 'text', 'e_help_start_text', k)
    box(d, 'image', 'e_help_a_icon', k, 'maxSize')
    # Footer legend: the text keeps its size (it follows the screen height) while the positions shrink with k,
    # so on wide screens the words touched their button icon. Extra gap of 0.02 * (1 - k) (our fix, v2.5.0).
    gap = 0.02 * (1 - k)
    pos = d.get('text', 'e_help_start_text', 'pos')
    d.set('text', 'e_help_start_text', 'pos', [pos[0] + gap, pos[1]])
    # right-hand legend: box anchored by its right edge (origin 1 0)
    pos = d.get('text', 'e_help_a_text', 'pos'); sz = d.get('text', 'e_help_a_text', 'size')
    d.set('text', 'e_help_a_text', 'pos', [xk(pos[0], k) - gap, pos[1]])
    d.set('text', 'e_help_a_text', 'size', [sz[0] * k, sz[1]])
    # game list: positions come from _inc/gamelist/psp-*.xml (as in the author's wide files)
    for tag, name, props in (('imagegrid', 'gamegrid', ('pos', 'size', 'autoLayout')), ('gridtile', 'default', ('size',)),
                             ('text', 'md_name', ('pos', 'size')), ('image', 'md_line', ('pos', 'size', 'origin')),
                             ('text', 'md_description', ('pos', 'size'))):
        for p in props:
            d.drop(tag, name, p)
    return d.t.replace('<formatVersion>7</formatVersion>',
                       '<formatVersion>7</formatVersion>\n   <!-- GENERATED by outils/gen_ratio.py from the 4:3 layout (%s, k=%s). -->' % (label, f4(k)), 1)

def vertical_file(src, k, label):
    d = Doc(src)
    sz = d.get('carousel', 'systemcarousel', 'size'); ls = d.get('carousel', 'systemcarousel', 'logoSize')
    d.set('carousel', 'systemcarousel', 'size', [sz[0] * k, sz[1]])
    d.set('carousel', 'systemcarousel', 'logoSize', [ls[0] * k, ls[1]])
    box(d, 'image', 'e_system_content', k, 'maxSize')
    for n in ('e_system_name', 'systemInfo'):
        box(d, 'text', n, k)
    box(d, 'image', 'e_metadata_line', k)
    return d.t.replace('<formatVersion>7</formatVersion>',
                       '<formatVersion>7</formatVersion>\n   <!-- GENERATED by outils/gen_ratio.py from the vertical 4:3 layout (%s, k=%s). -->' % (label, f4(k)), 1)

GL_ELEMENTS = [('image', 'md_line'), ('image', 'e_gl_arrow'), ('text', 'e_gl_system'), ('image', 'e_gl_players_icon'),
               ('text', 'md_players'), ('image', 'e_gl_plays_icon'), ('text', 'md_playcount')]

def gamelist_file(base, k, label, kind, name_c):
    """base: 4:3 game list (psp.xml or psp-vertical-4-3.xml); returns an override file like the author's psp-16-9.xml"""
    d = Doc(base)
    g = d.get('imagegrid', 'gamegrid', 'pos'); gs = d.get('imagegrid', 'gamegrid', 'size')
    pad = d.get('imagegrid', 'gamegrid', 'padding')
    row = d.get('gridtile', 'default', 'size')
    ip = d.get('image', 'gridtile.image', 'pos'); im = d.get('image', 'gridtile.image', 'maxSize')
    ts = d.get('text', 'gridtile', 'size')
    gx = g[0] * k; gw = g[0] + gs[0] - gx
    pad2 = pad[0] * k; row2 = gw - pad2
    out = ['<theme>', '   <formatVersion>7</formatVersion>',
           '   <!-- GENERATED by outils/gen_ratio.py: game list for %s %s (k=%s). -->' % (label, kind, f4(k)),
           '   <view name="grid">',
           '      <imagegrid name="gamegrid">', '         <pos>%s %s</pos>' % (f4(gx), f4(g[1])),
           '         <size>%s %s</size>' % (f4(gw), f4(gs[1])), '         <autoLayout>1 5</autoLayout>',
           '         <padding>%s 0 0 0</padding>' % f4(pad2), '      </imagegrid>',
           '      <gridtile name="default">', '         <size>%s %s</size>' % (f4(row2), f4(row[1])), '      </gridtile>',
           '      <image name="gridtile.image">',
           '         <pos>%s %s</pos>' % (f4(ip[0] * row[0] * k / row2), f4(ip[1])),
           '         <maxSize>%s %s</maxSize>' % (f4(im[0] * row[0] * k / row2), f4(im[1])),
           '         <origin>0.5 0.5</origin>', '      </image>',
           '      <text name="gridtile">', '         <pos>0 0</pos>',
           # name box: grows by name_c * (1 - k) of the screen when the screen widens (author's values)
           '         <size>%s 1</size>' % f4((ts[0] * row[0] + name_c * (1 - k)) / row2),
           '         <!-- font follows the row height (4:3: 0.04 for rows of 0.14) so shorter rows don\'t clip it -->',
           '         <fontSize>0.04</fontSize>', '      </text>']
    for tag, name in GL_ELEMENTS:
        pos = d.get(tag, name, 'pos')
        if pos is None:
            continue
        x2 = pos[0] * k   # game list info: everything is left-anchored (author's files)
        lines = ['      <%s name="%s" extra="true">' % (tag, name) if name.startswith('e_') or name == 'md_line'
                 else '      <%s name="%s">' % (tag, name), '         <pos>%s %s</pos>' % (f4(x2), f4(pos[1]))]
        if name == 'md_line':
            s = d.get(tag, name, 'size')
            lines += ['         <size>%s %s</size>' % (f4(pos[0] + s[0] - x2), f4(s[1])), '         <origin>0 0.5</origin>']
        elif name == 'e_gl_system':
            s = d.get(tag, name, 'size')
            lines.append('         <size>%s %s</size>' % (f4(s[0] * k + 0.2 * (1 - k)), f4(s[1])))
        elif tag == 'image':
            s = d.get(tag, name, 'maxSize')
            lines.append('         <maxSize>%s %s</maxSize>' % (f4(s[0] * k), f4(s[1])))
            if name == 'e_gl_arrow':
                lines.append('         <origin>0.5 0.5</origin>')
        else:
            s = d.get(tag, name, 'size')
            lines.append('         <size>%s %s</size>' % (f4(s[0] * k), f4(s[1])))
        lines.append('      </%s>' % tag)
        out += lines
    out += ['   </view>', '</theme>', '']
    return '\n'.join(out)

def generate(theme, name, ratio, outdir=None):
    k = (4 / 3) / ratio
    outdir = outdir or theme
    rd = lambda p: open(os.path.join(theme, p), encoding='utf-8-sig').read()
    def wr(p, t):
        p = os.path.join(outdir, p); os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'w', encoding='utf-8', newline='\n').write(t)
    label = name.replace('-', ':')
    wr('aspect-ratio-%s.xml' % name, aspect_file(rd('aspect-ratio-4-3.xml'), k, label))
    wr('_inc/layouts/vertical-%s.xml' % name, vertical_file(rd('_inc/layouts/vertical-4-3.xml'), k, label))
    wr('_inc/gamelist/psp-%s.xml' % name, gamelist_file(rd('_inc/gamelist/psp.xml'), k, label, 'horizontal', 0.44))
    wr('_inc/gamelist/psp-vertical-%s.xml' % name, gamelist_file(rd('_inc/gamelist/psp-vertical-4-3.xml'), k, label, 'vertical', 0.517))
    return k

def parse_ratio(text):
    """3/2, 3:2 or 1.5 -> float (no eval)"""
    text = text.strip().replace(":", "/")
    value = float(Fraction(text))
    if not 0.2 <= value <= 5:
        raise ValueError("ratio out of range: %s" % text)
    return value

if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[2] == "--check":
        out = os.path.join(tempfile.gettempdir(), "gencheck")
        generate(sys.argv[1], "16-9", 16 / 9, out)
        print("16:9 files regenerated into", out, "- compare them with aspect-ratio-16-9.xml and _inc/*/...-16-9.xml")
    elif len(sys.argv) == 4 and re.fullmatch(r"[0-9]+-[0-9]+", sys.argv[2]):
        k = generate(sys.argv[1], sys.argv[2], parse_ratio(sys.argv[3]))
        print("k =", f4(k))
        print("Now add \"%s\" to the aspect-ratio lists of theme.xml, _inc/layouts/vertical.xml,\n"
              "_inc/gamelist/psp.xml and _inc/gamelist/psp-vertical.xml." % sys.argv[2])
    else:
        sys.exit(__doc__)
