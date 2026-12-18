#!/usr/bin/env python3
"""Build FIMAT Service logo exports: SVG (text outlined), PNG (transparent), JPG."""
import os, subprocess, sys, tempfile
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import uharfbuzz as hb
from PIL import Image

_HERE = os.path.dirname(os.path.abspath(__file__))
_ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
OUT = _ARGS[0] if _ARGS else os.path.join(_HERE, "..", "..", "brand", "export")
# Version en cours : logo sans mention. --avec-mention ajoute « NETTOYAGE · IMPORT-EXPORT » sous le nom
# (voie 1, retenue le 10 décembre 2026 puis abandonnée le 17 ; fichiers archivés dans brand/archive/).
WITH_MENTION = "--avec-mention" in sys.argv
FDIR = os.environ.get("MONTSERRAT_DIR", os.path.join(_HERE, "fonts")) + os.sep
VAR_I = FDIR + "Montserrat-Italic[wght].ttf"
VAR_R = FDIR + "Montserrat[wght].ttf"
NAVY, ROYAL, SKY, AZUR, GOLD, WHITE = "#12306B", "#1D4FB3", "#3B8FE0", "#DCEEFB", "#D9A21B", "#FFFFFF"

_fonts = {}
def font(weight, italic=True):
    key = (weight, italic)
    if key not in _fonts:
        path = os.path.join(tempfile.gettempdir(), f"Montserrat-{'I' if italic else 'R'}-{weight}.ttf")
        if not os.path.exists(path):
            f = TTFont(VAR_I if italic else VAR_R)
            instancer.instantiateVariableFont(f, {"wght": weight}).save(path)
        tt = TTFont(path)
        face = hb.Face(hb.Blob.from_file_path(path))
        _fonts[key] = (tt, hb.Font(face), tt["head"].unitsPerEm)
    return _fonts[key]

def text_d(text, weight, size, x, y, anchor="start", length=None, italic=True, tracking=0.0):
    """Return SVG path data for outlined text. tracking in em."""
    tt, hf, upm = font(weight, italic)
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(hf, buf, {"kern": True, "liga": True})
    s = size / upm
    infos, pos = buf.glyph_infos, buf.glyph_positions
    adv = [p.x_advance * s + tracking * size for p in pos]
    total = sum(adv) - tracking * size
    extra = 0.0
    if length is not None and len(adv) > 1:
        extra = (length - total) / (len(adv) - 1)
        total = length
    cx = x if anchor == "start" else (x - total / 2 if anchor == "middle" else x - total)
    gs = tt.getGlyphSet()
    out = []
    for info, p, a in zip(infos, pos, adv):
        pen = SVGPathPen(gs, ntos=lambda v: ("%.2f" % v).rstrip("0").rstrip("."))
        tp = TransformPen(pen, (s, 0, 0, -s, cx + p.x_offset * s, y - p.y_offset * s))
        gs[tt.getGlyphName(info.codepoint)].draw(tp)
        out.append(pen.getCommands())
        cx += a + extra
    return "".join(out)


import math
def _arclen_table(cx, cy, rx, ry, a0, a1, n=3000):
    pts = []; L = 0.0; px = py = None
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        x = cx + rx * math.cos(a); y = cy + ry * math.sin(a)
        if px is not None: L += math.hypot(x - px, y - py)
        pts.append((L, x, y)); px, py = x, y
    return pts

def ellipse_start(cx, cy, rx, ry, a_end, length):
    lo, hi = a_end, a_end + 170
    for _ in range(60):
        mid = (lo + hi) / 2
        if _arclen_table(cx, cy, rx, ry, mid, a_end, 800)[-1][0] < length: lo = mid
        else: hi = mid
    return (lo + hi) / 2

def text_on_ellipse(text, weight, size, cx, cy, rx, ry, a_end, stretch=1.03):
    """Outlined text following an ellipse, ending at angle a_end (deg, screen coords). Returns (path d, start angle, path length)."""
    tt, hf, upm = font(weight, True)
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(hf, buf, {"kern": True, "liga": True})
    s = size / upm
    infos, pos = buf.glyph_infos, buf.glyph_positions
    adv = [p.x_advance * s for p in pos]
    nat = sum(adv); L = nat * stretch
    extra = (L - nat) / (len(adv) - 1)
    a0 = ellipse_start(cx, cy, rx, ry, a_end, L)
    tab = _arclen_table(cx, cy, rx, ry, a0, a_end)
    def at(d):
        d = max(0.0, min(d, tab[-1][0]))
        lo, hi = 0, len(tab) - 1
        while hi - lo > 1:
            m = (lo + hi) // 2
            if tab[m][0] < d: lo = m
            else: hi = m
        (l0, x0, y0), (l1, x1, y1) = tab[lo], tab[hi]
        t = 0 if l1 == l0 else (d - l0) / (l1 - l0)
        return x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, math.atan2(y1 - y0, x1 - x0)
    gs = tt.getGlyphSet(); out = []; cur = 0.0
    for info, p, a in zip(infos, pos, adv):
        x, y, ang = at(cur + a / 2)
        c, sn = math.cos(ang), math.sin(ang)
        # glyph local: x right, y up (font units); shift so glyph centre sits on the point
        ox = -a / 2
        m = (s * c, s * sn, s * sn, -s * c, x + ox * c, y + ox * sn)
        pen = SVGPathPen(gs, ntos=lambda v: ("%.2f" % v).rstrip("0").rstrip("."))
        gs[tt.getGlyphName(info.codepoint)].draw(TransformPen(pen, m))
        out.append(pen.getCommands()); cur += a + extra
    return "".join(out), a0, tab[-1][0]

TOP = (285, 135, 237, 149)          # ellipse hugging the outside of the gold arc
TOP_A0, TOP_A1 = -145.0, 15.0        # clockwise, from upper left over the top to the right side

def text_on_arc_cw(text, weight, cx, cy, rx, ry, a0, a1, stretch=1.02):
    """Single line following the ellipse clockwise from a0 to a1, sized to fill it. Returns (d, size)."""
    tt, hf, upm = font(weight, True)
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(hf, buf, {"kern": True, "liga": True})
    infos, pos = buf.glyph_infos, buf.glyph_positions
    tab = _arclen_table(cx, cy, rx, ry, a0, a1)
    L = tab[-1][0]
    nat_em = sum(p.x_advance for p in pos) / upm
    size = L / (nat_em * stretch)
    s = size / upm
    adv = [p.x_advance * s for p in pos]
    extra = (L - sum(adv)) / (len(adv) - 1)
    def at(d):
        d = max(0.0, min(d, L))
        lo, hi = 0, len(tab) - 1
        while hi - lo > 1:
            m = (lo + hi) // 2
            if tab[m][0] < d: lo = m
            else: hi = m
        (l0, x0, y0), (l1, x1, y1) = tab[lo], tab[hi]
        t = 0 if l1 == l0 else (d - l0) / (l1 - l0)
        return x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, math.atan2(y1 - y0, x1 - x0)
    gs = tt.getGlyphSet(); out = []; cur = 0.0
    for info, p, a in zip(infos, pos, adv):
        x, y, ang = at(cur + a / 2)
        c, sn = math.cos(ang), math.sin(ang)
        ox = -a / 2
        m = (s * c, s * sn, s * sn, -s * c, x + ox * c, y + ox * sn)
        pen = SVGPathPen(gs, ntos=lambda v: ("%.2f" % v).rstrip("0").rstrip("."))
        gs[tt.getGlyphName(info.codepoint)].draw(TransformPen(pen, m))
        out.append(pen.getCommands()); cur += a + extra
    return "".join(out), size, L

def slogan_curved(fill):
    d, _, _ = text_on_arc_cw(SLOGAN, 700, *TOP, TOP_A0, TOP_A1)
    return f'<path d="{d}" fill="{fill}"/>'

GRADS = """<defs>
<linearGradient id="gG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F3CF6B"/><stop offset=".5" stop-color="#D49A17"/><stop offset="1" stop-color="#F0C24F"/></linearGradient>
<linearGradient id="gB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A7BE0"/><stop offset="1" stop-color="#163E96"/></linearGradient>
<linearGradient id="gN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1F4AA3"/><stop offset="1" stop-color="#0B1F4D"/></linearGradient>
</defs>"""
GG, GB, GN = "url(#gG)", "url(#gB)", "url(#gN)"

JET = "M354 15C300 -22 150 -20 74 78C10 176 118 284 300 276C390 272 452 250 492 212C442 242 382 258 300 260C150 264 44 190 86 92C118 18 300 -6 354 23Z"
SWOOSH = "M210 284C320 292 430 270 496 222C430 282 320 304 210 284Z"
ARC = "M354 15C300 -22 190 -26 132 112C190 -2 300 -6 354 23Z"
STAR_L = "M170 54Q170 62 178 62Q170 62 170 70Q170 62 162 62Q170 62 170 54Z"
STARS_R = "M436 30Q436 39 445 39Q436 39 436 48Q436 39 427 39Q436 39 436 30ZM450 82Q450 87 455 87Q450 87 450 92Q450 87 445 87Q450 87 450 82Z"
BT = 'transform="translate(352 15) scale(.68) translate(-412 -80)"'
SLOGAN = "La propreté de vos espaces, notre signature d'excellence."
MENTION = "NETTOYAGE · IMPORT-EXPORT"

def mention(fill, x=280, y=322, size=15.5, tracking=.19):
    if not WITH_MENTION:
        return ""
    return f'<path d="{text_d(MENTION, 700, size, x, y, anchor="middle", italic=False, tracking=tracking)}" fill="{fill}"/>'

def city():
    return f"""<g transform="translate(78 -30)">
<rect x="112" y="78" width="26" height="70" fill="{GN}"/><rect x="142" y="54" width="30" height="94" fill="{GB}"/><rect x="176" y="66" width="24" height="82" fill="{GN}"/><rect x="204" y="90" width="22" height="58" fill="{GB}"/>
<path d="M120.5 86V124M129.5 86V124M151 62V112M163 62V112M184 74V112M192 74V112M211.5 98V124M218.5 98V124" fill="none" stroke="{AZUR}" stroke-width="4" stroke-dasharray="4 5"/>
<path d="M104 154V138L180 90L256 138V154Z" fill="{WHITE}"/>
<path d="M104 138L180 90L256 138" fill="none" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M169 116h10v10h-10zM169 129h10v10h-10zM182 129h10v10h-10z" fill="{ROYAL}"/>
<path d="M182 116h10v10h-10z" fill="{GG}"/>
</g>"""

def bottle(extra=""):
    return f"""<g {extra or BT}>
<path d="M420 240Q412 240 412 230V158Q412 136 432 128H476Q496 136 496 158V230Q496 240 488 240Z" fill="{GB}"/>
<rect x="441" y="110" width="26" height="18" fill="{NAVY}"/>
<path d="M434 110V92Q434 82 444 82H480Q490 82 490 92V110Z" fill="{GN}"/>
<rect x="414" y="80" width="22" height="12" rx="2" fill="{NAVY}"/>
<path d="M440 110Q428 118 426 126" fill="none" stroke="{NAVY}" stroke-width="6" stroke-linecap="round"/>
<path d="M454 160C464 176 470 184 470 192A16 16 0 0 1 438 192C438 184 444 176 454 160Z" fill="{WHITE}"/>
<path d="M484 150V222" fill="none" stroke="{WHITE}" stroke-width="3" stroke-linecap="round" opacity=".35"/>
</g>"""

def name(fill_f, fill_s):
    return (f'<path d="{text_d("FIMAT", 800, 84, 140, 192, length=280)}" fill="{fill_f}"/>'
            f'<path d="{text_d("Service", 700, 40, 280, 240, anchor="middle")}" fill="{fill_s}"/>')

def slogan(fill, x=270, y=320, size=14.5):
    return f'<path d="{text_d(SLOGAN, 500, size, x, y, anchor="middle")}" fill="{fill}"/>'

def logo_full(with_slogan):
    s = f"""<path d="{JET}" fill="{GG}"/>{city()}{bottle()}
<path d="{STAR_L}{STARS_R}" fill="{GG}"/>
<circle cx="330" cy="24" r="2" fill="{GG}"/><circle cx="300" cy="22" r="1.8" fill="{GG}"/><circle cx="182" cy="44" r="1.8" fill="{GG}"/><circle cx="150" cy="78" r="2" fill="{GG}"/>
{name(NAVY, GG)}"""
    return s + f'<path d="{SWOOSH}" fill="{GB}"/>' + mention(NAVY) + (slogan_curved(NAVY) if with_slogan else "")

def pic():
    return f'<path d="{ARC}" fill="{GG}"/>{city()}{bottle()}<path d="{STARS_R}" fill="{GG}"/>'

def cs(col, acc):
    return f"""<g transform="translate(78 -30)">
<path d="M112 78H138V107L112 124ZM142 54H172V86L142 105ZM176 66H200V93L180 81L176 83ZM204 90H226V110L204 96Z" fill="{col}"/>
<path d="M104 138L180 90L256 138" fill="none" stroke="{col}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M173 116h14v14h-14z" fill="{acc}"/>
</g>
<g {BT}>
<path d="M420 240Q412 240 412 230V158Q412 136 432 128H476Q496 136 496 158V230Q496 240 488 240ZM454 160C464 176 470 184 470 192A16 16 0 0 1 438 192C438 184 444 176 454 160ZM441 110H467V128H441ZM434 110V92Q434 82 444 82H480Q490 82 490 92V110ZM414 80H434V92H414Z" fill="{col}" fill-rule="evenodd"/>
<path d="M440 110Q428 118 426 126" fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round"/>
</g>"""

def logo_simple(col, acc, with_slogan=False, m=True):
    return f'<path d="{JET}" fill="{acc}"/>{cs(col, acc)}{name(col, acc)}' + (mention(col) if m else "") + (slogan_curved(col) if with_slogan else "")

def pic_simple(col, acc):
    return f'<path d="{ARC}" fill="{acc}"/>{cs(col, acc)}'

def horizontal(with_slogan=False):
    s = (f'<g transform="translate(-120 26)">{pic()}</g><path d="M350 22V150" fill="none" stroke="{GOLD}" stroke-width="2"/>'
         f'<path d="{text_d("FIMAT", 800, 72, 368, 98, length=240)}" fill="{NAVY}"/>'
         f'<path d="{text_d("Service", 700, 36, 370, 142)}" fill="{GG}"/>')
    s += mention(NAVY, x=310, y=176, size=14, tracking=.3)
    if with_slogan:
        s += f'<path d="{text_d(SLOGAN, 700, 20, 12, 222 if WITH_MENTION else 198, length=596)}" fill="{NAVY}"/>'
    return s

def icon(rx):
    return f"""<rect width="100" height="100" rx="{rx}" fill="{GN}"/>
<path d="M58 29C48 12 26 14 12 46C28 22 48 20 58 35Z" fill="{GG}"/>
<path d="M12 68L32 51L52 68" fill="none" stroke="{WHITE}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M27 62h10v10h-10z" fill="{GG}"/>
<path d="M66 84Q62 84 62 80V56Q62 50 68 48H80Q86 50 86 56V80Q86 84 82 84ZM69 40H79V48H69ZM66 40V34Q66 30 70 30H82Q86 30 86 34V40ZM58 29H66V35H58Z" fill="{WHITE}"/>"""

def favicon(rx):
    return f"""<rect width="100" height="100" rx="{rx}" fill="{NAVY}"/>
<path d="M80 30C62 8 30 12 14 48C34 26 60 24 80 40Z" fill="{GG}"/>
<path d="M22 76L50 52L78 76" fill="none" stroke="{WHITE}" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"/>"""

def banner(with_slogan=True):
    # 1500x500, navy
    s = f'<rect width="1500" height="500" fill="{NAVY}"/>'
    if not with_slogan:
        return s + f'<g transform="translate(406 {60 if WITH_MENTION else 80}) scale(1.25)">{logo_simple(WHITE, GOLD)}</g>'
    s += f'<g transform="translate(40 96) scale(1.02)">{logo_simple(WHITE, GOLD, m=False)}</g>'
    y1, y2 = (206, 278) if WITH_MENTION else (228, 300)
    s += f'<path d="{text_d("La propreté de vos espaces,", 500, 52, 1440, y1, anchor="end")}" fill="{WHITE}"/>'
    s += f'<path d="{text_d("notre signature d’excellence.", 500, 52, 1440, y2, anchor="end")}" fill="#F0C24F"/>'
    if WITH_MENTION:
        s += f'<path d="{text_d(MENTION, 700, 24, 1440, 352, anchor="end", italic=False, tracking=.24)}" fill="{WHITE}" opacity=".85"/>'
    return s

def post(with_slogan=True):
    s = f'<rect width="1080" height="1080" fill="{NAVY}"/>'
    if not with_slogan:
        return s + f'<g transform="translate(17.5 {249 if WITH_MENTION else 281.6}) scale(1.9)">{logo_simple(WHITE, GOLD)}</g>'
    s += f'<g transform="translate(90 110) scale(1.5) translate(-132 12)">{pic_simple(WHITE, GOLD)}</g>'
    y = 560
    for line, col in (("La propreté", WHITE), ("de vos espaces,", WHITE), ("notre signature", "#F0C24F"), ("d’excellence.", "#F0C24F")):
        s += f'<path d="{text_d(line, 800, 92, 90, y)}" fill="{col}"/>'
        y += 112
    s += f'<path d="{text_d("FIMAT SERVICE", 700, 30, 90, 972 if WITH_MENTION else 1000, italic=False, tracking=.2)}" fill="{WHITE}"/>'
    if WITH_MENTION:
        s += f'<path d="{text_d(MENTION, 700, 22, 90, 1014, italic=False, tracking=.2)}" fill="#F0C24F"/>'
    return s

ICONS = {
 "bureaux": '<path d="M5 21V5h9v16M14 10h5v11M3 21h18M8 9h3M8 13h3M8 17h3"/>',
 "coproprietes": '<path d="M4 21V9h7v12M13 21V4h7v17M3 21h18M7 12.5h1M7 16.5h1M16 8h1M16 12h1M16 16h1"/>',
 "particuliers": '<path d="M3.5 11.5L12 4l8.5 7.5M6 10v10h12V10M10 20v-5h4v5"/>',
 "hotels": '<path d="M3 19V7M3 15h18v4M11 15v-5h7a3 3 0 0 1 3 3v2"/><circle cx="7" cy="11.5" r="1.8"/>',
 "commerces": '<path d="M4 11v9h16v-9M3 10l2-5h14l2 5a3 3 0 0 1-6 0a3 3 0 0 1-6 0a3 3 0 0 1-6 0M10 20v-5h4v5"/>',
 "residences": '<circle cx="8" cy="15.5" r="4"/><path d="M11 12.5L19.5 4M16 7.5l2.5 2.5M13.5 10l2 2"/>',
 "nettoyage": '<path d="M9 21h7a1 1 0 0 0 1-1v-7a3 3 0 0 0-3-3h-3a3 3 0 0 0-3 3v7a1 1 0 0 0 1 1ZM11 10V7M9 7h6V4H9L5 5.5M15 7l2 3"/>',
 "qualite": '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l3 3 5-6.5"/>',
 "telephone": '<path d="M6 3h4l2 5-3 2a12 12 0 0 0 5 5l2-3 5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 4 5a2 2 0 0 1 2-2Z"/>',
 "email": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 7l8.5 7 8.5-7"/>',
 "adresse": '<path d="M12 21s-7-6.5-7-11a7 7 0 0 1 14 0c0 4.5-7 11-7 11Z"/><circle cx="12" cy="10" r="2.5"/>',
 "site-web": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18a14 14 0 0 1 0-18"/>',
}

# ---- Déclinaison import-export (décembre 2026) : même arc doré, même nom « FIMAT Service » ; le globe,
# le porte-conteneurs et l'avion remplacent la ville et le pulvérisateur. Version sobre : pas d'étoiles.
def pic_ie(dark=False):
    nav = WHITE if dark else NAVY
    hull = WHITE if dark else GN
    gfill, gline, gedge = ("#FFFFFF", "#3B8FE0", "#3B8FE0") if dark else (AZUR, "#8DB8EC", SKY)
    gop = ' fill-opacity=".08"' if dark else ""
    ctn = [ROYAL, GG, SKY if dark else NAVY, ROYAL] if not dark else [SKY, GG, WHITE, SKY]
    ctn2 = [NAVY if not dark else WHITE, ROYAL if not dark else SKY, GG]
    def box(x, y, f):
        return (f'<rect x="{x}" y="{y}" width="40" height="18" rx="1.5" fill="{f}"/>'
                f'<path d="M{x+7} {y+3.5}V{y+14.5}M{x+13.5} {y+3.5}V{y+14.5}M{x+20} {y+3.5}V{y+14.5}M{x+26.5} {y+3.5}V{y+14.5}M{x+33} {y+3.5}V{y+14.5}" '
                f'fill="none" stroke="{NAVY if dark else WHITE}" stroke-width="1.6" stroke-linecap="round" opacity=".45"/>')
    s = f'<path d="{ARC}" fill="{GG}"/>'
    s += f'<path d="M198 124A88 88 0 0 1 374 124Z" fill="{gfill}"{gop}/>'
    s += (f'<path d="M227 124A57 88 0 0 1 345 124M257 124A29 88 0 0 1 315 124M286 36V124M205 88H367M228 56H344" '
          f'fill="none" stroke="{gline}" stroke-width="2"/>')
    s += f'<path d="M198 124A88 88 0 0 1 374 124" fill="none" stroke="{gedge}" stroke-width="3"/>'
    for i, x in enumerate((186, 228, 270, 312)):
        s += box(x, 82, ctn[i])
    for i, x in enumerate((207, 249, 291)):
        s += box(x, 64, ctn2[i])
    s += f'<rect x="354" y="56" width="22" height="44" fill="{nav}"/><path d="M358 62h14v6h-14zM358 73h14v6h-14z" fill="{NAVY if dark else AZUR}"/>'
    s += f'<path d="M168 100H392V112Q392 124 380 124H190Z" fill="{hull}"/>'
    s += f'<path d="M190 110H382" fill="none" stroke="{NAVY if dark else WHITE}" stroke-width="2.5" stroke-linecap="round" opacity=".4"/>'
    s += f'<g transform="translate(374 24) rotate(32)"><path d="M18 0C18 -2.5 12 -4 6 -4L-2 -16H-7L-3 -4H-10L-14 -9H-17L-15 0L-17 9H-14L-10 4H-3L-7 16H-2L6 4C12 4 18 2.5 18 0Z" fill="{nav}"/></g>'
    return s

def horizontal_ie(dark=False):
    nav = WHITE if dark else NAVY
    return (f'<g transform="translate(-120 26)">{pic_ie(dark)}</g><path d="M350 22V150" fill="none" stroke="{GOLD}" stroke-width="2"/>'
            f'<path d="{text_d("FIMAT", 800, 72, 368, 98, length=240)}" fill="{nav}"/>'
            f'<path d="{text_d("Service", 700, 36, 370, 142)}" fill="{GG}"/>')

def svg(vb, body):
    x, y, w, h = vb
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{w}" height="{h}">\n{GRADS}\n{body}\n</svg>\n'

# name, folder, viewBox, body, jpg background, pixel width, also_jpg
VS, VN = (40, -46, 512, 384 if WITH_MENTION else 362), (40, -30, 480, 364 if WITH_MENTION else 340)   # viewBox with / without signature
HA, HN = (-10, 0, 640, 238 if WITH_MENTION else 214), (-10, 0, 640, 190 if WITH_MENTION else 170)  # horizontal
A, B = "_avec-signature", "_sans-signature"
ITEMS = [
 ("01_logo-complet" + A, "logo", VS, logo_full(True), WHITE, 2400),
 ("01_logo-complet" + B, "logo", VN, logo_full(False), WHITE, 2400),
 ("02_logo-horizontal" + A, "logo", HA, horizontal(True), WHITE, 2400),
 ("02_logo-horizontal" + B, "logo", HN, horizontal(False), WHITE, 2400),
 ("03_logo-simplifie-2-couleurs" + A, "logo", VS, logo_simple(NAVY, GOLD, True), WHITE, 2400),
 ("03_logo-simplifie-2-couleurs" + B, "logo", VN, logo_simple(NAVY, GOLD), WHITE, 2400),
 ("04_logo-fond-sombre-blanc-or" + A, "logo", VS, logo_simple(WHITE, GOLD, True), NAVY, 2400),
 ("04_logo-fond-sombre-blanc-or" + B, "logo", VN, logo_simple(WHITE, GOLD), NAVY, 2400),
 ("05_logo-monochrome-marine" + A, "logo", VS, logo_simple(NAVY, NAVY, True), WHITE, 2400),
 ("05_logo-monochrome-marine" + B, "logo", VN, logo_simple(NAVY, NAVY), WHITE, 2400),
 ("06_logo-monochrome-blanc" + A, "logo", VS, logo_simple(WHITE, WHITE, True), NAVY, 2400),
 ("06_logo-monochrome-blanc" + B, "logo", VN, logo_simple(WHITE, WHITE), NAVY, 2400),
 ("07_pictogramme", "logo", (116, -24, 352, 162), pic(), WHITE, 2000),
 ("08_pictogramme-simplifie", "logo", (116, -24, 352, 162), pic_simple(NAVY, GOLD), WHITE, 2000),
 ("icone-app-1024", "icones-app", (0, 0, 100, 100), icon(22), None, 1024),
 ("icone-app-512", "icones-app", (0, 0, 100, 100), icon(22), None, 512),
 ("icone-app-192", "icones-app", (0, 0, 100, 100), icon(22), None, 192),
 ("icone-app-64", "icones-app", (0, 0, 100, 100), icon(22), None, 64),
 ("miniature-32", "icones-app", (0, 0, 100, 100), favicon(22), None, 32),
 ("miniature-16", "icones-app", (0, 0, 100, 100), favicon(22), None, 16),
 ("profil-1080", "reseaux-sociaux", (0, 0, 100, 100), icon(0), NAVY, 1080),
 ("banniere-1500x500" + A, "reseaux-sociaux", (0, 0, 1500, 500), banner(True), NAVY, 1500),
 ("banniere-1500x500" + B, "reseaux-sociaux", (0, 0, 1500, 500), banner(False), NAVY, 1500),
 ("publication-1080" + A, "reseaux-sociaux", (0, 0, 1080, 1080), post(True), NAVY, 1080),
 ("publication-1080" + B, "reseaux-sociaux", (0, 0, 1080, 1080), post(False), NAVY, 1080),
 ("signature-mail-logo-320", "email", VN, logo_full(False), WHITE, 320),
 ("signature-mail-horizontal-400", "email", HN, horizontal(False), WHITE, 400),
]
ITEMS += [
 ("logo-horizontal-import-export", "logo-import-export", (-10, 0, 640, 170), horizontal_ie(), WHITE, 2400),
 ("logo-horizontal-import-export_fond-sombre", "logo-import-export", (-10, 0, 640, 170), horizontal_ie(True), NAVY, 2400),
 ("pictogramme-import-export", "logo-import-export", (116, -24, 352, 162), pic_ie(), WHITE, 2000),
 ("pictogramme-import-export_fond-sombre", "logo-import-export", (116, -24, 352, 162), pic_ie(True), NAVY, 2000),
]
for k, v in ICONS.items():
    body = f'<g fill="none" stroke="{NAVY}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{v}</g>'
    ITEMS.append((f"picto-{k}", "pictogrammes", (0, 0, 24, 24), body, WHITE, 512))

def main():
    for sub in ("SVG", "PNG", "JPG"):
        os.makedirs(os.path.join(OUT, sub), exist_ok=True)
    for nm, folder, vb, body, bg, px in ITEMS:
        for sub in ("SVG", "PNG", "JPG"):
            os.makedirs(os.path.join(OUT, sub, folder), exist_ok=True)
        sp = os.path.join(OUT, "SVG", folder, nm + ".svg")
        open(sp, "w", encoding="utf-8").write(svg(vb, body))
        pp = os.path.join(OUT, "PNG", folder, nm + ".png")
        subprocess.run(["rsvg-convert", "-w", str(px), sp, "-o", pp], check=True)
        im = Image.open(pp).convert("RGBA")
        # JPG: flatten on background (icons with rounded corners: on white)
        back = Image.new("RGB", im.size, bg or WHITE)
        back.paste(im, mask=im.split()[3])
        back.save(os.path.join(OUT, "JPG", folder, nm + ".jpg"), quality=93, subsampling=0)
    print("ok", len(ITEMS), "items")

if __name__ == "__main__":
    main()
