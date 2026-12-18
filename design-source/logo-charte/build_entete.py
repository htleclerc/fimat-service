#!/usr/bin/env python3
"""Papier à en-tête FIMAT Import-Export, version sobre, clair et sombre (A4, 794 × 1123 px).

Écrit project/EnteteImportExport.dc.html (artboard du canevas « Logo & charte ») et,
si un chemin est donné, une page HTML autonome pour l'aperçu et l'export PDF.
Usage : python3 build_entete.py [apercu.html]
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
LOGO_DIR = os.path.join(HERE, "..", "..", "brand", "export", "SVG", "logo-import-export")

def inline_logo(dark, style):
    name = "logo-horizontal-import-export" + ("_fond-sombre" if dark else "")
    s = open(os.path.join(LOGO_DIR, name + ".svg"), encoding="utf-8").read().strip()
    s = re.sub(r'<svg [^>]*>', f'<svg viewBox="-10 0 640 170" role="img" aria-label="FIMAT Import-Export" style="{style}">', s, count=1)
    s = re.sub(r'id="g([GBN])"', r'id="eg\1"', s).replace("url(#g", "url(#eg")
    s = re.sub(r'<(\w+)([^<>]*?)\s*/>', r'<\1\2></\1>', s)
    return s.replace("\n", "")

THEMES = {
    "clair": dict(bg="#FFFFFF", ink="#12306B", soft="#4A5A78", label="#1D4FB3", gold="#96690B", rule="#D9A21B", hair="#C9D6EA", title="Papier à en-tête import-export, clair"),
    "sombre": dict(bg="#FFFFFF", ink="#12306B", soft="#4A5A78", label="#1D4FB3", gold="#96690B", rule="#D9A21B", hair="#C9D6EA", title="Papier à en-tête import-export, en-tête sombre"),
}

def page(mode):
    c = THEMES[mode]; dark = mode == "sombre"
    band = '<div style="position:absolute;left:0;top:0;width:794px;height:172px;background:radial-gradient(circle at 88% 30%,rgba(59,143,224,.32),rgba(59,143,224,0) 46%),linear-gradient(110deg,#0B1F4D 0%,#12306B 52%,#1D4FB3 100%)"></div>' if dark else ""
    hsoft = "#C9D6EA" if dark else c["soft"]
    st, dt = ("228px", "362px") if dark else ("196px", "330px")
    rl, rt, rh = ("0", "172px", "3px") if dark else ("56px", "136px", "1.5px")
    lab = f"font-size:10.5px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:{c['label']}"
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>FIMAT, {c['title']}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,400;0,500;0,600;0,700;1,700;1,800&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:{c['bg']}}}
a{{color:{c['label']}}}a:hover{{color:{c['ink']}}}
</style>
</helmet>
<div style="width:794px;height:1123px;box-sizing:border-box;position:relative;overflow:hidden;background:{c['bg']};color:{c['ink']};font-family:Montserrat,'Trebuchet MS',Arial,sans-serif;font-size:13px;line-height:1.5">

{band}
<header style="position:absolute;left:56px;right:56px;top:44px;display:flex;align-items:center;justify-content:space-between;gap:24px">
{inline_logo(dark, "width:226px;height:auto;display:block")}
<div style="display:flex;flex-direction:column;align-items:flex-end;gap:1px;text-align:right;font-size:11.5px;color:{hsoft}">
<span>60 rue François 1er</span>
<span>75008 Paris, France</span>
<span>+33 9 87 48 07 84</span>
<span>contact@fimatservice.fr</span>
</div>
</header>
<div style="position:absolute;left:{rl};right:{rl};top:{rt};height:{rh};background:{c['rule']}"></div>

<section style="position:absolute;left:72px;right:72px;top:{st};display:flex;justify-content:space-between;gap:32px">
<div style="display:flex;flex-direction:column;gap:3px;color:{c['soft']}">
<span style="{lab}">Références</span>
<span>Réf. : [référence]</span>
<span>Dossier : [n° de dossier]</span>
<span>Objet : [objet du courrier]</span>
</div>
<div style="width:260px;display:flex;flex-direction:column;gap:3px">
<span style="{lab}">Destinataire</span>
<span style="font-weight:700">[Société]</span>
<span>[Nom du contact]</span>
<span>[Adresse]</span>
<span>[Code postal, ville, pays]</span>
</div>
</section>
<p style="position:absolute;right:72px;top:{dt};margin:0;color:{c['soft']}">Paris, le [date]</p>

<footer style="position:absolute;left:56px;right:56px;bottom:40px;display:flex;flex-direction:column;gap:10px;font-size:10.5px;line-height:1.45;color:{c['soft']}">
<div style="height:1px;background:{c['hair']}"></div>
<div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:2px 16px">
<span style="font-weight:700;color:{c['ink']}">FIMAT SERVICE</span>
<span>SIRET [numéro]</span><span>TVA intracom. [numéro]</span><span>EORI [numéro]</span><span>RCS [ville et numéro]</span>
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
    out = sys.argv[1] if len(sys.argv) > 1 else None
    for mode, fn in (("clair", "EnteteImportExport.dc.html"), ("sombre", "EnteteImportExportSombre.dc.html")):
        t = page(mode)
        open(os.path.join(HERE, "project", fn), "w", encoding="utf-8").write(t)
        if out:
            p = t.replace('<script src="./support.js"></script>', '<style>@page{size:A4;margin:0}</style>')
            p = re.sub(r'<script type="text/x-dc".*?</script>', '', p, flags=re.S)
            for tag in ("<x-dc>", "</x-dc>", "<helmet>", "</helmet>"):
                p = p.replace(tag, "")
            open(os.path.join(out, f"entete-{mode}.html"), "w", encoding="utf-8").write(p)
        print("ok", mode, len(t))
