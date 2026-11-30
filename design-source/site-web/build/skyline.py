#!/usr/bin/env python3
"""Generate the golden-hour skyline SVG (inner markup) for the hero window."""
import random

def skyline(seed=7):
    rnd = random.Random(seed)
    W, H = 1440, 860
    out = []
    out.append('<defs>'
        '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:#0A2260"></stop><stop offset=".3" style="stop-color:#2459C0"></stop><stop offset=".54" style="stop-color:#8DB6EE"></stop><stop offset=".72" style="stop-color:#F8DC97"></stop><stop offset="1" style="stop-color:#FDEFCB"></stop></linearGradient>'
        '<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" style="stop-color:#FFE9A8;stop-opacity:.95"></stop><stop offset=".45" style="stop-color:#F6D58A;stop-opacity:.45"></stop><stop offset="1" style="stop-color:#F6D58A;stop-opacity:0"></stop></radialGradient>'
        '<radialGradient id="sun" cx=".5" cy=".4" r=".6"><stop offset="0" style="stop-color:#FFF6D6"></stop><stop offset=".6" style="stop-color:#F8D878"></stop><stop offset="1" style="stop-color:#E9B33A"></stop></radialGradient>'
        '<linearGradient id="mid" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:#2E63C8"></stop><stop offset="1" style="stop-color:#173A8E"></stop></linearGradient>'
        '<linearGradient id="near" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:#12306B"></stop><stop offset="1" style="stop-color:#081A44"></stop></linearGradient>'
        '<pattern id="wn" width="18" height="24" patternUnits="userSpaceOnUse"><rect x="5" y="6" width="7" height="11" style="fill:#FBE08F"></rect></pattern>'
        '<pattern id="wn2" width="22" height="30" patternUnits="userSpaceOnUse"><rect x="6" y="8" width="9" height="13" style="fill:#CFE2FB"></rect></pattern>'
        '</defs>')
    out.append(f'<rect width="{W}" height="{H}" style="fill:url(#sky)"></rect>')
    # stars
    for _ in range(26):
        x, y, r = rnd.uniform(20, W - 20), rnd.uniform(20, 240), rnd.choice([1, 1.2, 1.6, 2])
        out.append(f'<circle class="tw" cx="{x:.0f}" cy="{y:.0f}" r="{r}" style="fill:#FFFFFF;opacity:.8;animation-delay:{rnd.uniform(0,3):.1f}s"></circle>')
    # sun + glow
    out.append('<circle cx="1040" cy="560" r="460" style="fill:url(#glow)"></circle>')
    out.append('<circle cx="1040" cy="560" r="118" style="fill:url(#sun)"></circle>')
    # far layer
    x = -20
    far = []
    while x < W + 20:
        w = rnd.randint(46, 104); h = rnd.randint(170, 340)
        far.append(f'M{x} {H}V{H-h}H{x+w}V{H}Z')
        x += w + rnd.randint(-6, 14)
    out.append(f'<path d="{"".join(far)}" style="fill:#7E9FE0;opacity:.62"></path>')
    # mid layer with lit windows
    x = -30
    while x < W + 30:
        w = rnd.randint(70, 150); h = rnd.randint(200, 440)
        top = H - h
        out.append(f'<rect x="{x}" y="{top}" width="{w}" height="{h}" style="fill:url(#mid)"></rect>')
        pat = rnd.choice(["wn", "wn", "wn2"])
        out.append(f'<rect x="{x+10}" y="{top+16}" width="{w-20}" height="{h-40}" style="fill:url(#{pat});opacity:{rnd.choice([.55,.7,.85])}"></rect>')
        if rnd.random() < .35:
            out.append(f'<rect x="{x+w//2-2}" y="{top-38}" width="4" height="38" style="fill:#173A8E"></rect>')
        x += w + rnd.randint(18, 70)
    # near layer silhouettes
    x = -40
    near = []
    while x < W + 40:
        w = rnd.randint(90, 190); h = rnd.randint(90, 200)
        near.append(f'M{x} {H}V{H-h}H{x+w}V{H}Z')
        x += w + rnd.randint(0, 40)
    out.append(f'<path d="{"".join(near)}" style="fill:url(#near)"></path>')
    # a house in the foreground with a lit window
    out.append('<path d="M930 860V770L1030 700L1130 770V860Z" style="fill:#081A44"></path>')
    out.append('<path d="M912 776L1030 694L1148 776" style="fill:none;stroke:#0B1F4D;stroke-width:14;stroke-linejoin:round;stroke-linecap:round"></path>')
    out.append('<path d="M1008 790h20v22h-20zM1034 790h20v22h-20zM1008 818h20v22h-20zM1034 818h20v22h-20z" style="fill:#FBE08F"></path>')
    # a few lit windows on near layer
    for _ in range(46):
        wx, wy = rnd.uniform(10, W - 20), rnd.uniform(H - 150, H - 20)
        if 900 < wx < 1160: continue
        out.append(f'<rect x="{wx:.0f}" y="{wy:.0f}" width="8" height="11" style="fill:#FBE08F;opacity:{rnd.choice([.5,.75,.95])}"></rect>')
    return "".join(out)

if __name__ == "__main__":
    s = skyline()
    print(len(s))
