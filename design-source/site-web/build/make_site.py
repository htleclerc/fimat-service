#!/usr/bin/env python3
"""Écrit le prototype autonome du site (site/index.html) à partir du gabarit de la maquette.

Usage : python3 make_site.py [chemin/de/sortie/index.html]
Le fichier produit est un HTML unique, sans dépendance au canevas Design : le petit moteur de gabarit
(RUNTIME dans build_c2.py) remplace les {{trous}} et relance le rendu à chaque setState.
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
out = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.abspath(os.path.join(HERE, "..", "..", "..", "site", "index.html"))
sys.argv = sys.argv[:1]
import build_c2 as b

v = dict(b.VARIANTS["page"]); v["title"] = "FIMAT Service — Nettoyage professionnel"
t = open(os.path.join(HERE, "C2.template.html"), encoding="utf-8").read()
t = (t.replace("@@SKYLINE@@", b.skyline()).replace("@@MARQUEE@@", b.marquee())
      .replace("@@CARDS@@", "\n".join(b.card(s) for s in b.STAGES)).replace("@@HEIGHT@@", str(v["h"])).replace("@@WIDTH@@", str(v["w"]))
      .replace("@@TITLE@@", v["title"]).replace("@@WRAP_OPEN@@", "").replace("@@WRAP_CLOSE@@", ""))
code = re.search(r'<script type="text/x-dc"[^>]*>(.*?)</script>', t, re.S).group(1)
code = code.replace("class Component extends DCLogic", "var Component = class extends DCLogic")
head = ('<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        '<meta name="description" content="FIMAT Service : nettoyage de bureaux, copropriétés, vitres, maisons et appartements, fins de chantier. Devis gratuit.">\n'
        '<meta name="theme-color" content="#12306B">\n'
        '<meta name="robots" content="noindex">\n'
        '<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">')
p = t.replace('<script src="./support.js"></script>', head)
p = re.sub(r'<script type="text/x-dc".*?</script>', '', p, flags=re.S)
for tag in ("<x-dc>", "</x-dc>", "<helmet>", "</helmet>"):
    p = p.replace(tag, "")
p = p.replace("</body>", b.RUNTIME.replace("__CODE__", code) + "</body>")
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, "w", encoding="utf-8").write(p)
print("écrit", out, len(p), "caractères")
