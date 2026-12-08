"""Dessins supplémentaires pour les fiches souris/clavier, périphériques, Clavinator."""
from kit import *

def key2(x, y, top, bot, w=34, h=38, hl=False):
    """Touche à deux signes (haut = avec Maj, bas = sans Maj)."""
    fill = "#fde68a" if hl else "#fff"; st = "#b45309" if hl else "#334155"
    return f'''<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{st}" stroke-width="2"/>
<rect x="{x}" y="{y+h-5}" width="{w}" height="5" rx="2.5" fill="#cbd5e1"/>
<text x="{x+w/2}" y="{y+14}" font-size="11" font-weight="800" fill="{MUTE}" text-anchor="middle">{top}</text>
<text x="{x+w/2}" y="{y+29}" font-size="14" font-weight="900" fill="{INK}" text-anchor="middle">{bot}</text></g>'''

NUMROW = [("1", "&"), ("2", "é"), ("3", '"'), ("4", "'"), ("5", "("), ("6", "-"), ("7", "è"), ("8", "_"), ("9", "ç"), ("0", "à")]

def numrow(x, y, hl=(), w=28, gap=3):
    return ''.join(key2(x + i * (w + gap), y, t, b, w=w, h=36, hl=(b in hl)) for i, (t, b) in enumerate(NUMROW))

def ctxmenu(x, y, items, hl=None, w=120, ih=22):
    rows = ''
    for i, it in enumerate(items):
        yy = y + 6 + i * ih
        if i == hl:
            rows += f'<rect x="{x+4}" y="{yy}" width="{w-8}" height="{ih-2}" rx="4" fill="#fde68a" stroke="{O}" stroke-width="2"/>'
        rows += f'<text x="{x+12}" y="{yy+15}" font-size="12" font-weight="{900 if i == hl else 600}" fill="{INK}">{it}</text>'
    h = len(items) * ih + 12
    return f'<rect x="{x+3}" y="{y+4}" width="{w}" height="{h}" rx="8" fill="#cbd5e1"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#fff" stroke="#334155" stroke-width="2"/>{rows}'

def field(x, y, w, txt, cur=None, size=15, h=30, label=None, border="#94a3b8"):
    """Zone de saisie avec texte et curseur clignotant placé après cur caractères (approximation)."""
    lab = f'<text x="{x}" y="{y-5}" font-size="11" font-weight="800" fill="{MUTE}">{label}</text>' if label else ''
    c = ''
    if cur is not None:
        cx = x + 10 + cur * size * 0.56
        c = f'<rect x="{cx:.1f}" y="{y+5}" width="2.5" height="{h-10}" fill="{O}"/>'
    return f'{lab}<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#fff" stroke="{border}" stroke-width="2"/><text x="{x+10}" y="{y+h/2+size*0.35}" font-size="{size}" font-weight="700" fill="{INK}" font-family="ui-monospace,Menlo,Consolas,monospace">{txt}</text>{c}'

def lifebuoy(cx, cy, r=26):
    return f'''<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{R}" stroke-width="{r*0.5}"/>
<g stroke="#fff" stroke-width="{r*0.5}" stroke-dasharray="{r*0.55} {r*1.02}" fill="none"><circle cx="{cx}" cy="{cy}" r="{r}" transform="rotate(20 {cx} {cy})"/></g>
<circle cx="{cx}" cy="{cy}" r="{r*1.25}" fill="none" stroke="#334155" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="{r*0.75}" fill="none" stroke="#334155" stroke-width="2"/>'''

def target(cx, cy, r=26):
    return f'''<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{R}" stroke-width="5"/><circle cx="{cx}" cy="{cy}" r="{r*0.62}" fill="#fff" stroke="{R}" stroke-width="5"/>
<circle cx="{cx}" cy="{cy}" r="{r*0.25}" fill="{R}"/>'''

def raised_hand(cx, cy, s=1.0, col="#64748b"):
    return f'''<g transform="translate({cx},{cy}) scale({s})"><circle cx="0" cy="-6" r="11" fill="{col}"/><path d="M-20 30 a20 18 0 0 1 40 0 z" fill="{col}"/>
<path d="M14 18 L26 -18" stroke="{col}" stroke-width="7" stroke-linecap="round"/><circle cx="27" cy="-24" r="7" fill="{O}" stroke="#b45309" stroke-width="1.5"/></g>'''

def headphones(cx, cy, s=1.0):
    return f'''<g transform="translate({cx},{cy}) scale({s})"><path d="M-20 6 v-6 a20 20 0 0 1 40 0 v6" fill="none" stroke="#334155" stroke-width="5"/>
<rect x="-26" y="2" width="12" height="20" rx="5" fill="#334155"/><rect x="14" y="2" width="12" height="20" rx="5" fill="#334155"/></g>'''

def mic(cx, cy, s=1.0):
    return f'''<g transform="translate({cx},{cy}) scale({s})"><rect x="-8" y="-20" width="16" height="26" rx="8" fill="#334155"/>
<path d="M-13 0 a13 13 0 0 0 26 0 M0 13 v8 M-8 21 h16" fill="none" stroke="#334155" stroke-width="3"/></g>'''

def webcam(cx, cy, s=1.0):
    return f'''<g transform="translate({cx},{cy}) scale({s})"><circle cx="0" cy="-4" r="15" fill="#e2e8f0" stroke="#334155" stroke-width="3"/><circle cx="0" cy="-4" r="7" fill="#334155"/>
<circle cx="2" cy="-6" r="2" fill="#fff"/><path d="M-10 12 h20 l4 8 h-28 z" fill="#334155"/></g>'''

def scanner(cx, cy, s=1.0):
    return f'''<g transform="translate({cx},{cy}) scale({s})"><path d="M-24 -10 h48 l-4 -6 h-40 z" fill="#94a3b8" stroke="#334155" stroke-width="2"/>
<rect x="-28" y="-10" width="56" height="20" rx="4" fill="#e2e8f0" stroke="#334155" stroke-width="2.5"/><rect x="-20" y="-3" width="40" height="4" rx="2" fill="#38bdf8"/></g>'''

def kb_mini(x, y, w=80, h=34, hl_keys=0):
    keys = ''
    cols = 9; kw = (w - 8) / cols
    for r in range(3):
        for c in range(cols):
            keys += f'<rect x="{x+4+c*kw:.1f}" y="{y+4+r*9}" width="{kw-2:.1f}" height="7" rx="1.5" fill="#fff" stroke="#94a3b8"/>'
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="#e2e8f0" stroke="#334155" stroke-width="2"/>{keys}'

def plus(x, y, col=None, size=20):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="900" fill="{col or "#334155"}" text-anchor="middle">+</text>'

def paper(x, y, w, h, body=""):
    return f'<rect x="{x+3}" y="{y+3}" width="{w}" height="{h}" rx="8" fill="#cbd5e1"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#fff" stroke="#334155" stroke-width="2"/>{body}'
