#!/usr/bin/env python3
"""Golden-hour skyline, version 2: same scene, split into depth layers (p0..p3) for pointer parallax, plus drifting clouds."""
import random

def skyline(seed=7):
    rnd = random.Random(seed)
    W, H = 1440, 860
    B = H + 40  # layers run below the frame so a parallax shift never shows a gap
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
    out.append(f'<rect x="-80" y="-40" width="{W+160}" height="{H+80}" style="fill:url(#sky)"></rect>')
    for _ in range(26):
        x, y, r = rnd.uniform(20, W - 20), rnd.uniform(20, 240), rnd.choice([1, 1.2, 1.6, 2])
        out.append(f'<circle class="tw" cx="{x:.0f}" cy="{y:.0f}" r="{r}" style="fill:#FFFFFF;opacity:.8;animation-delay:{rnd.uniform(0,3):.1f}s"></circle>')
    # sun + glow (deepest layer)
    out.append('<g class="p0"><circle cx="1040" cy="560" r="460" style="fill:url(#glow)"></circle><circle cx="1040" cy="560" r="118" style="fill:url(#sun)"></circle></g>')
    # clouds
    for cx, cy, s, d in [(260, 250, 1.0, 0), (720, 190, .8, -9), (1260, 300, 1.15, -17)]:
        out.append(f'<g class="cl" style="animation-delay:{d}s"><g transform="translate({cx} {cy}) scale({s})" style="fill:#FFFFFF;opacity:.36"><ellipse cx="0" cy="0" rx="92" ry="20"></ellipse><ellipse cx="-34" cy="-14" rx="44" ry="20"></ellipse><ellipse cx="22" cy="-20" rx="52" ry="26"></ellipse></g></g>')
    # far layer
    x = -70; far = []
    while x < W + 70:
        w = rnd.randint(46, 104); h = rnd.randint(170, 340)
        far.append(f'M{x} {B}V{H-h}H{x+w}V{B}Z')
        x += w + rnd.randint(-6, 14)
    out.append(f'<g class="p1"><path d="{"".join(far)}" style="fill:#7E9FE0;opacity:.62"></path></g>')
    # mid layer with lit windows
    x = -80; mid = []
    while x < W + 80:
        w = rnd.randint(70, 150); h = rnd.randint(200, 440)
        top = H - h
        mid.append(f'<rect x="{x}" y="{top}" width="{w}" height="{h+40}" style="fill:url(#mid)"></rect>')
        pat = rnd.choice(["wn", "wn", "wn2"])
        mid.append(f'<rect x="{x+10}" y="{top+16}" width="{w-20}" height="{h-40}" style="fill:url(#{pat});opacity:{rnd.choice([.55,.7,.85])}"></rect>')
        if rnd.random() < .35:
            mid.append(f'<rect x="{x+w//2-2}" y="{top-38}" width="4" height="38" style="fill:#173A8E"></rect>')
        x += w + rnd.randint(18, 70)
    out.append(f'<g class="p2">{"".join(mid)}</g>')
    # near layer: silhouettes, house, lit windows
    x = -90; near = []
    while x < W + 90:
        w = rnd.randint(90, 190); h = rnd.randint(90, 200)
        near.append(f'M{x} {B}V{H-h}H{x+w}V{B}Z')
        x += w + rnd.randint(0, 40)
    nl = [f'<path d="{"".join(near)}" style="fill:url(#near)"></path>']
    nl.append(f'<path d="M930 {B}V770L1030 700L1130 770V{B}Z" style="fill:#081A44"></path>')
    nl.append('<path d="M912 776L1030 694L1148 776" style="fill:none;stroke:#0B1F4D;stroke-width:14;stroke-linejoin:round;stroke-linecap:round"></path>')
    nl.append('<path d="M1008 790h20v22h-20zM1034 790h20v22h-20zM1008 818h20v22h-20zM1034 818h20v22h-20z" style="fill:#FBE08F"></path>')
    for i in range(46):
        wx, wy = rnd.uniform(10, W - 20), rnd.uniform(H - 150, H - 20)
        if 900 < wx < 1160: continue
        cls = ' class="tw"' if i % 5 == 0 else ''
        nl.append(f'<rect{cls} x="{wx:.0f}" y="{wy:.0f}" width="8" height="11" style="fill:#FBE08F;opacity:{rnd.choice([.5,.75,.95])};animation-duration:{rnd.choice([5,7,9])}s"></rect>')
    out.append(f'<g class="p3">{"".join(nl)}</g>')
    return "".join(out)

if __name__ == "__main__":
    print(len(skyline()))
