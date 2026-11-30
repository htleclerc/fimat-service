#!/usr/bin/env python3
"""Assemble AccueilC2.dc.html (proposition C, version 2) and a plain-HTML preview with a small re-rendering runtime."""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skyline2 import skyline
from build_c import STAGES, ARROW, CHECK, marquee

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.join(HERE, "..", "project")
VARIANTS = {
 "page":  dict(out="AccueilC2.dc.html", preview="preview2.html", w=1440, h=int(sys.argv[1]) if len(sys.argv) > 1 else 6141,
               title="FIMAT Service, accueil, proposition C version 2", open="", close=""),
 "phone": dict(out="AccueilC2Mobile.dc.html", preview="preview2m.html", w=390, h=844,
               title="FIMAT Service, accueil version 2 sur téléphone",
               open='<div class="ns" ref="{{setScroll}}" style="position:relative;width:390px;height:844px;overflow-x:hidden;overflow-y:auto;background:#FFFFFF">', close="</div>"),
}

def card(s):
    lis = "".join(f'<li style="display:flex;gap:10px">{CHECK.format(c=s["icon"])}{t}</li>' for t in s["li"])
    return (f'<article class="sc" style="background:{s["bg"]};color:{s["fg"]}">'
     f'<svg class="ar" viewBox="0 0 440 470" preserveAspectRatio="none" aria-hidden="true" style="position:absolute;inset:0;width:100%;height:100%"><path d="M-20 150C140 182 320 142 470 20" style="fill:none;stroke:{s["arc"]};stroke-width:3;opacity:.5"></path></svg>'
     f'<div style="position:relative;display:flex;justify-content:space-between;align-items:flex-start"><span aria-hidden="true" style="font-size:76px;font-weight:800;font-style:italic;line-height:.8;opacity:.22">0{s["n"]}</span><svg viewBox="0 0 24 24" class="ic" aria-hidden="true" style="width:64px;height:64px;stroke-width:1.1;color:{s["icon"]}">{s["path"]}</svg></div>'
     f'<div style="position:relative;display:flex;flex-direction:column;gap:12px"><h3 style="margin:0;font-size:26px;font-weight:800;font-style:italic;line-height:1.1">{s["title"]}</h3><p style="margin:0;font-size:16px;color:{s["sub"]}">{s["desc"]}</p>'
     f'<ul style="margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:6px;font-size:15px;font-weight:500">{lis}</ul>'
     f'<a class="bg" href="#devis" onClick="{{{{q{s["n"]}}}}}" style="{s["btn"]}align-self:flex-start;margin-top:4px;min-height:48px;padding:0 22px;font-size:15px">Demander un devis{ARROW}</a></div></article>')

def build(v):
    t = open(os.path.join(HERE, "C2.template.html"), encoding="utf-8").read()
    t = (t.replace("@@SKYLINE@@", skyline()).replace("@@MARQUEE@@", marquee())
          .replace("@@CARDS@@", "\n".join(card(s) for s in STAGES)).replace("@@HEIGHT@@", str(v["h"])).replace("@@WIDTH@@", str(v["w"]))
          .replace("@@TITLE@@", v["title"]).replace("@@WRAP_OPEN@@", v["open"]).replace("@@WRAP_CLOSE@@", v["close"]))
    assert "@@" not in t
    open(os.path.join(PROJECT, v["out"]), "w", encoding="utf-8").write(t)
    return t

RUNTIME = r"""
<script>
(function(){
  var binds=[], comp=null;
  var get=function(vals,p){return p.split('.').reduce(function(o,k){return o==null?o:o[k];},vals);};
  var HOLE=/\{\{\s*([\w.$]+)\s*\}\}/g, WHOLE=/^\{\{\s*([\w.$]+)\s*\}\}$/;
  function render(){ var vals=comp.renderVals(); binds.forEach(function(b){b(vals);}); }
  window.DCLogic=function(){this.props={};this.state={};};
  DCLogic.prototype.setState=function(s){Object.assign(this.state,s);render();};
  DCLogic.prototype.forceUpdate=function(){render();};
__CODE__
  comp=new Component(); window.__comp=comp;
  var vals=comp.renderVals();
  document.querySelectorAll('sc-if').forEach(function(el){
    var m=WHOLE.exec(el.getAttribute('value')||''); var d=document.createElement('div'); d.style.display='contents';
    while(el.firstChild) d.appendChild(el.firstChild); el.parentNode.replaceChild(d,el);
    if(m) binds.push(function(v){ d.style.display=get(v,m[1])?'contents':'none'; });
  });
  var walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT), n, texts=[];
  while((n=walker.nextNode())) if(n.nodeValue.indexOf('{{')>=0 && n.parentNode.nodeName!=='SCRIPT' && n.parentNode.nodeName!=='STYLE') texts.push(n);
  texts.forEach(function(node){ var tpl=node.nodeValue; binds.push(function(v){ node.nodeValue=tpl.replace(HOLE,function(_,p){return String(get(v,p));}); }); });
  document.querySelectorAll('body *').forEach(function(el){
    Array.from(el.attributes).forEach(function(a){
      var whole=WHOLE.exec(a.value), name=a.name;
      if(whole){ var val=get(vals,whole[1]); el.removeAttribute(name);
        if(typeof val==='function'){ if(name==='ref') val(el); else el.addEventListener(name.slice(2).toLowerCase(),val); }
        else binds.push(function(v){ var x=get(v,whole[1]); if(x!==undefined&&x!==null) el.setAttribute(name,String(x)); });
      } else if(a.value.indexOf('{{')>=0){ var tpl=a.value; binds.push(function(v){ el.setAttribute(name,tpl.replace(HOLE,function(_,p){return String(get(v,p));})); }); }
    });
  });
  render();
  if(comp.componentDidMount) comp.componentDidMount();
})();
</script>
"""

def preview(t, v):
    code = re.search(r'<script type="text/x-dc"[^>]*>(.*?)</script>', t, re.S).group(1)
    code = code.replace("class Component extends DCLogic", "var Component = class extends DCLogic")
    p = t.replace('<script src="./support.js"></script>', '<meta name="viewport" content="width=device-width,initial-scale=1">')
    p = re.sub(r'<script type="text/x-dc".*?</script>', '', p, flags=re.S)
    for tag in ("<x-dc>", "</x-dc>", "<helmet>", "</helmet>"):
        p = p.replace(tag, "")
    p = p.replace("</body>", RUNTIME.replace("__CODE__", code) + "</body>")
    open(os.path.join(HERE, v["preview"]), "w", encoding="utf-8").write(p)

if __name__ == "__main__":
    for k, v in VARIANTS.items():
        t = build(v); preview(t, v)
        print("built", k, len(t), "chars")
