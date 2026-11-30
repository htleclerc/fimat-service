#!/usr/bin/env python3
"""Assemble AccueilC.dc.html from the template, the skyline and the service stages; also write a plain-HTML preview."""
import re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from skyline import skyline

HERE = os.path.dirname(__file__)
OUT = os.path.join(HERE, "..", "project", "AccueilC.dc.html")
PREVIEW = os.path.join(HERE, "preview.html")

ARROW = '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"></path></svg>'
CHECK = '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true" style="color:{c};margin-top:3px"><path d="M5 12.5l4.5 4.5L19 7.5"></path></svg>'

STAGES = [
 dict(n=1, bg="#12306B", fg="#FFFFFF", sub="#D5E0F5", icon="#F0C24F", arc="#F0C24F", btn="",
      title="Bureaux et locaux professionnels", desc="Un entretien régulier et discret, pour des espaces de travail qui donnent envie d'y venir.",
      li=["Postes de travail et surfaces", "Sols et circulations", "Sanitaires et espaces de pause"],
      path='<path d="M5 21V5h9v16M14 10h5v11M3 21h18M8 9h3M8 13h3M8 17h3"></path>'),
 dict(n=2, bg="#DCEEFB", fg="#12306B", sub="#33456B", icon="#1D4FB3", arc="#D9A21B", btn="background:#12306B;color:#FFFFFF;",
      title="Bâtiments et copropriétés", desc="Des parties communes nettes toute l'année, pour les résidents comme pour les visiteurs.",
      li=["Halls, escaliers et paliers", "Ascenseurs et portes vitrées", "Locaux communs"],
      path='<path d="M4 21V9h7v12M13 21V4h7v17M3 21h18M7 12.5h1M7 16.5h1M16 8h1M16 12h1M16 16h1"></path>'),
 dict(n=3, bg="#1D4FB3", fg="#FFFFFF", sub="#E6EEFB", icon="#F0C24F", arc="#F0C24F", btn="",
      title="Vitres et surfaces", desc="Des vitrages nets, sans traces, qui laissent entrer la lumière.",
      li=["Vitrages intérieurs et extérieurs accessibles", "Cloisons et portes vitrées", "Encadrements et rebords"],
      path='<rect x="4" y="3" width="16" height="18" rx="1.5"></rect><path d="M12 3v18M4 12h16"></path>'),
 dict(n=4, bg="#FBF3DC", fg="#12306B", sub="#4A5A78", icon="#96690B", arc="#D9A21B", btn="background:#12306B;color:#FFFFFF;",
      title="Maisons et appartements", desc="Votre intérieur entretenu avec le soin du détail, sans que vous ayez à y penser.",
      li=["Pièces de vie et chambres", "Cuisine et salles d'eau", "Sols, poussières et surfaces"],
      path='<path d="M3.5 11.5L12 4l8.5 7.5M6 10v10h12V10M10 20v-5h4v5"></path>'),
 dict(n=5, bg="#0B1F4D", fg="#FFFFFF", sub="#D5E0F5", icon="#F0C24F", arc="#3A7BE0", btn="",
      title="Après travaux et fin de chantier", desc="Poussières, résidus, traces : nous rendons un lieu prêt à vivre.",
      li=["Dépoussiérage complet", "Résidus et traces de chantier", "Vitres, sols et finitions"],
      path='<path d="M9 21h7a1 1 0 0 0 1-1v-7a3 3 0 0 0-3-3h-3a3 3 0 0 0-3 3v7a1 1 0 0 0 1 1ZM11 10V7M9 7h6V4H9L5 5.5M15 7l2 3"></path>'),
]

def stage(s):
    lis = "".join(f'<li style="display:flex;gap:10px">{CHECK.format(c=s["icon"])}{t}</li>' for t in s["li"])
    return (f'<sc-if value="{{{{a{s["n"]}}}}}" hint-placeholder-val="{{{{ {"true" if s["n"]==1 else "false"} }}}}">'
     f'<div class="fd" style="flex:1;box-sizing:border-box;padding:clamp(26px,3.4cqw,44px);display:flex;flex-direction:column;justify-content:space-between;gap:28px;background:{s["bg"]};color:{s["fg"]};position:relative;overflow:hidden">'
     f'<svg viewBox="0 0 600 470" preserveAspectRatio="none" aria-hidden="true" style="position:absolute;inset:0;width:100%;height:100%"><path d="M-20 430C160 500 380 430 640 120" pathLength="1" class="dw" style="fill:none;stroke:{s["arc"]};stroke-width:3;opacity:.7"></path></svg>'
     f'<div style="position:relative;display:flex;justify-content:space-between;align-items:flex-start"><span aria-hidden="true" style="font-size:clamp(70px,9cqw,120px);font-weight:800;font-style:italic;line-height:.8;opacity:.2">0{s["n"]}</span><svg viewBox="0 0 24 24" class="ic" aria-hidden="true" style="width:84px;height:84px;stroke-width:1.1;color:{s["icon"]}">{s["path"]}</svg></div>'
     f'<div style="position:relative;display:flex;flex-direction:column;gap:14px"><h3 style="margin:0;font-size:clamp(24px,2.6cqw,34px);font-weight:800;font-style:italic;line-height:1.1">{s["title"]}</h3><p style="margin:0;color:{s["sub"]}">{s["desc"]}</p>'
     f'<ul style="margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:8px;font-weight:500">{lis}</ul>'
     f'<a class="bg" href="#devis" style="{s["btn"]}align-self:flex-start;margin-top:6px">Devis pour cette prestation{ARROW}</a></div></div></sc-if>')

def marquee():
    star = '<svg viewBox="-10 -10 20 20" style="width:16px;height:16px;margin-right:34px;align-self:center;flex:none"><use href="#cst" style="fill:#F0C24F"></use></svg>'
    words = ["Bureaux", "Copropriétés", "Hôtels", "Commerces", "Résidences", "Maisons", "Appartements"]
    one = "".join(f'<span style="padding-right:34px">{w}</span>{star}' for w in words)
    return one + one

def build():
    t = open(os.path.join(HERE, "C.template.html"), encoding="utf-8").read()
    t = t.replace("@@SKYLINE@@", skyline()).replace("@@MARQUEE@@", marquee()).replace("@@STAGES@@", "\n".join(stage(s) for s in STAGES))
    assert "@@" not in t
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(t)
    return t

RUNTIME = r"""
<script>
class DCLogic{constructor(){this.props={};this.state={};}setState(s){Object.assign(this.state,s);}forceUpdate(){}}
__CODE__
(function(){
  const comp=new Component(); const vals=comp.renderVals(); window.__comp=comp;
  const get=(p)=>p.split('.').reduce((o,k)=>o==null?o:o[k],vals);
  document.querySelectorAll('sc-if').forEach(el=>{
    const m=/^\{\{\s*([\w.$]+)\s*\}\}$/.exec(el.getAttribute('value')||''); const v=m?get(m[1]):false;
    if(v){ while(el.firstChild) el.parentNode.insertBefore(el.firstChild,el); }
    el.remove();
  });
  document.querySelectorAll('*').forEach(el=>{
    for(const a of Array.from(el.attributes)){
      const whole=/^\{\{\s*([\w.$]+)\s*\}\}$/.exec(a.value);
      if(whole){ const v=get(whole[1]); el.removeAttribute(a.name);
        if(typeof v==='function'){ if(a.name==='ref') v(el); else el.addEventListener(a.name.slice(2).toLowerCase(),v); }
        else if(v!==undefined&&v!==null) el.setAttribute(a.name,String(v));
      } else if(a.value.includes('{{')){ el.setAttribute(a.name,a.value.replace(/\{\{\s*([\w.$]+)\s*\}\}/g,(_,p)=>String(get(p)))); }
    }
  });
  if(comp.componentDidMount) comp.componentDidMount();
})();
</script>
"""

def preview(t):
    code = re.search(r'<script type="text/x-dc"[^>]*>(.*?)</script>', t, re.S).group(1)
    p = t.replace('<script src="./support.js"></script>', '')
    p = re.sub(r'<script type="text/x-dc".*?</script>', '', p, flags=re.S)
    for tag in ("<x-dc>", "</x-dc>", "<helmet>", "</helmet>"):
        p = p.replace(tag, "")
    p = p.replace("</body>", RUNTIME.replace("__CODE__", code) + "</body>")
    open(PREVIEW, "w", encoding="utf-8").write(p)

if __name__ == "__main__":
    t = build(); preview(t)
    print("built", len(t), "chars")
