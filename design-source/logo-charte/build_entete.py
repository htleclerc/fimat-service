#!/usr/bin/env python3
"""Papier à en-tête FIMAT Service, déclinaison import-export (A4, 794 × 1123 px).

Écrit project/EnteteImportExport.dc.html (artboard du canevas « Logo & charte ») et,
si un chemin est donné, une page HTML autonome pour l'aperçu et l'export PDF.
Usage : python3 build_entete.py [apercu.html]
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(HERE, "..", "..", "brand", "export", "SVG", "logo", "02_logo-horizontal_sans-signature.svg")

def inline_logo(style):
    s = open(LOGO, encoding="utf-8").read().strip()
    s = re.sub(r'<svg [^>]*>', f'<svg viewBox="-10 0 640 170" role="img" aria-label="FIMAT Service" style="{style}">', s, count=1)
    s = re.sub(r'id="g([GBN])"', r'id="eg\1"', s).replace("url(#g", "url(#eg")   # ids propres à la page
    s = re.sub(r'<(\w+)([^<>]*?)\s*/>', r'<\1\2></\1>', s)                      # balises fermées explicitement
    return s.replace("\n", "")

# Globe en filigrane (méridiens et parallèles), centre (0,0), rayon 1 → mis à l'échelle par transform
def globe():
    p = ['<circle cx="0" cy="0" r="100"></circle>']
    for rx in (100, 76, 46, 16):
        p.append(f'<ellipse cx="0" cy="0" rx="{rx}" ry="100"></ellipse>')
    for y in (-70, -36, 0, 36, 70):
        w = (100 ** 2 - y ** 2) ** .5
        p.append(f'<path d="M{-w:.1f} {y}H{w:.1f}"></path>')
    return "".join(p)

PLANE = "M18 0C18 -2.5 12 -4 6 -4L-2 -16H-7L-3 -4H-10L-14 -9H-17L-15 0L-17 9H-14L-10 4H-3L-7 16H-2L6 4C12 4 18 2.5 18 0Z"

def container(x, y, fill):
    return (f'<g transform="translate({x} {y})"><rect width="40" height="18" rx="1.5" style="fill:{fill}"></rect>'
            '<path d="M7 3.5V14.5M13.5 3.5V14.5M20 3.5V14.5M26.5 3.5V14.5M33 3.5V14.5" '
            'style="fill:none;stroke:#FFFFFF;stroke-width:1.6;stroke-linecap:round;opacity:.5"></path></g>')

def page():
    ship = (container(0, 18, "#12306B") + container(42, 18, "#D9A21B") + container(84, 18, "#1D4FB3")
            + container(21, 0, "#1D4FB3") + container(63, 0, "#12306B")
            + '<path d="M-16 38H140V46Q140 56 130 56H4Z" style="fill:#0B1F4D"></path>'
            + '<rect x="128" y="8" width="12" height="30" style="fill:#12306B"></rect>')
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>FIMAT, papier à en-tête import-export</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,400;0,500;0,600;0,700;1,700;1,800&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#FFFFFF}}
a{{color:#1D4FB3}}a:hover{{color:#12306B}}
</style>
</helmet>
<div style="width:794px;height:1123px;box-sizing:border-box;position:relative;overflow:hidden;background:#FFFFFF;color:#12306B;font-family:Montserrat,'Trebuchet MS',Arial,sans-serif;font-size:14px;line-height:1.5">

<svg viewBox="0 0 794 1123" aria-hidden="true" style="position:absolute;left:0;top:0;width:794px;height:1123px">
<defs><linearGradient id="eGold" x1="0" y1="0" x2="1" y2="0"><stop offset="0" style="stop-color:#F3CF6B"></stop><stop offset=".55" style="stop-color:#D49A17"></stop><stop offset="1" style="stop-color:#F0C24F"></stop></linearGradient></defs>
<g transform="translate(662 828) scale(1.85)" style="fill:none;stroke:#DCEEFB;stroke-width:1">{globe()}</g>
<path d="M-20 168C180 124 470 118 700 150" style="fill:none;stroke:url(#eGold) #D9A21B;stroke-width:3;stroke-linecap:round"></path>
<path d="M-20 176C200 136 470 132 690 160" style="fill:none;stroke:#1D4FB3;stroke-width:1.5;stroke-linecap:round;opacity:.55"></path>
<g transform="translate(722 154) rotate(8) scale(.95)"><path d="{PLANE}" style="fill:#12306B"></path></g>
<g transform="translate(560 975) scale(.92)">{ship}</g>
<path d="M56 1036H738" style="fill:none;stroke:#D9A21B;stroke-width:1.5"></path>
<path d="M56 1018C200 990 380 990 540 1012" style="fill:none;stroke:#3B8FE0;stroke-width:1.5;stroke-dasharray:2 7;stroke-linecap:round"></path>
<circle cx="56" cy="1018" r="4" style="fill:#12306B"></circle>
<circle cx="300" cy="996" r="3" style="fill:#D9A21B"></circle>
</svg>

<header style="position:absolute;left:56px;right:56px;top:40px;display:flex;align-items:flex-start;justify-content:space-between;gap:24px">
{inline_logo("width:236px;height:auto;display:block")}
<div style="display:flex;flex-direction:column;align-items:flex-end;gap:4px;padding-top:6px;text-align:right">
<span style="font-size:11px;font-weight:700;letter-spacing:.26em;text-transform:uppercase;color:#1D4FB3">Commerce international</span>
<span style="font-size:24px;font-weight:800;font-style:italic;line-height:1.1;color:#12306B">Import <span style="color:#B07D12">·</span> Export</span>
<span style="font-size:12px;color:#4A5A78">Achat · Expédition · Dédouanement</span>
</div>
</header>

<section style="position:absolute;left:72px;right:72px;top:228px;display:flex;justify-content:space-between;gap:32px;font-size:13px">
<div style="display:flex;flex-direction:column;gap:3px;color:#4A5A78">
<span style="font-size:10.5px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:#1D4FB3">Références</span>
<span>Réf. : [référence]</span>
<span>Dossier : [n° de dossier]</span>
<span>Objet : [objet du courrier]</span>
</div>
<div style="width:260px;display:flex;flex-direction:column;gap:3px">
<span style="font-size:10.5px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:#1D4FB3">Destinataire</span>
<span style="font-weight:700">[Société]</span>
<span>[Nom du contact]</span>
<span>[Adresse]</span>
<span>[Code postal, ville, pays]</span>
</div>
</section>

<p style="position:absolute;right:72px;top:356px;margin:0;font-size:13px;color:#4A5A78">[Ville], le [date]</p>

<footer style="position:absolute;left:56px;right:56px;bottom:40px;display:flex;flex-direction:column;gap:5px;font-size:11px;line-height:1.45;color:#4A5A78">
<div style="display:flex;flex-wrap:wrap;gap:2px 16px;color:#12306B;font-weight:600">
<span><span style="font-style:italic;font-weight:800">FIMAT</span> <span style="font-style:italic;font-weight:700;color:#96690B">Service</span></span>
<span>[Adresse, code postal, ville]</span>
<span>[Téléphone]</span>
<span>[E-mail]</span>
<span>[Site web]</span>
</div>
<div style="display:flex;flex-wrap:wrap;gap:2px 16px">
<span>SIRET [numéro]</span><span>TVA intracommunautaire [numéro]</span><span>N° EORI [numéro]</span><span>RCS [ville et numéro]</span>
</div>
</footer>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":794,"height":1123}}}}'>
class Component extends DCLogic {{
  renderVals() {{
    return {{}};
  }}
}}
</script>
</body>
</html>
'''

if __name__ == "__main__":
    t = page()
    open(os.path.join(HERE, "project", "EnteteImportExport.dc.html"), "w", encoding="utf-8").write(t)
    if len(sys.argv) > 1:
        p = t.replace('<script src="./support.js"></script>', '<style>@page{size:A4;margin:0}</style>')
        p = re.sub(r'<script type="text/x-dc".*?</script>', '', p, flags=re.S)
        for tag in ("<x-dc>", "</x-dc>", "<helmet>", "</helmet>"):
            p = p.replace(tag, "")
        open(sys.argv[1], "w", encoding="utf-8").write(p)
    print("ok", len(t))
