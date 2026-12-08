"""Dessins partagés des fiches Comptes et FranceConnect (fork comptes/franceconnect)."""
from kit import *

def field(x, y, w, label, value, hl=False, dots=False, eye=None, req=False, h=22):
    st = O if hl else "#94a3b8"; sw = 3 if hl else 1.5
    star = f'<tspan fill="{R}"> *</tspan>' if req else ''
    val = (f'<text x="{x+8}" y="{y+16+h/2-3}" font-size="15" fill="{INK}" letter-spacing="2">{value}</text>' if dots
           else f'<text x="{x+8}" y="{y+16+h/2+1}" font-size="10.5" fill="#475569">{value}</text>')
    e = ''
    if eye is not None:
        ec = O if eye else "#64748b"; ex = x + w - 16; ey = y + 12 + h / 2
        e = f'<path d="M{ex-9} {ey} q9 -9 18 0 q-9 9 -18 0 z" fill="#fff" stroke="{ec}" stroke-width="2"/><circle cx="{ex}" cy="{ey}" r="3" fill="{ec}"/>'
        if eye: e = f'<circle cx="{ex}" cy="{ey}" r="13" fill="none" stroke="{O}" stroke-width="2.5"/>' + e
    return f'''<text x="{x}" y="{y+8}" font-size="11" font-weight="700" fill="{MUTE}">{label}{star}</text>
<rect x="{x}" y="{y+12}" width="{w}" height="{h}" rx="6" fill="#fff" stroke="{st}" stroke-width="{sw}"/>{val}{e}'''

def button(x, y, w, label, col="#334155", h=24, size=11.5):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{col}"/><text x="{x+w/2}" y="{y+h/2+4}" font-size="{size}" font-weight="800" fill="#fff" text-anchor="middle">{label}</text>'

def checkbox(x, y, checked, label, hl=False, size=10.5):
    st = O if hl else "#334155"
    c = f'<path d="M{x+3} {y+8} l4 4 l7 -9" fill="none" stroke="{G}" stroke-width="2.6" stroke-linecap="round"/>' if checked else ''
    return f'<rect x="{x}" y="{y}" width="15" height="15" rx="3" fill="#fff" stroke="{st}" stroke-width="2"/>{c}<text x="{x+21}" y="{y+12}" font-size="{size}" font-weight="600" fill="{INK}">{label}</text>'

def key_icon(x, y, s=1.0, col=O):
    """Clé 70x30."""
    return f'''<g transform="translate({x},{y}) scale({s})"><circle cx="15" cy="15" r="13" fill="{col}" stroke="#92400e" stroke-width="2.5"/><circle cx="12" cy="15" r="4.5" fill="#fff" stroke="#92400e" stroke-width="2"/>
<path d="M27 12 h40 v6 h-6 v7 h-6 v-7 h-6 v5 h-6 v-5 h-16 z" fill="{col}" stroke="#92400e" stroke-width="2.5" stroke-linejoin="round"/></g>'''

def house(x, y, s=1.0, col="#7c3aed"):
    """Maison 100x90."""
    return f'''<g transform="translate({x},{y}) scale({s})"><path d="M8 40 L50 6 L92 40" fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="18" y="36" width="64" height="52" fill="#ede9fe" stroke="{col}" stroke-width="3"/>
<rect x="42" y="56" width="18" height="32" rx="2" fill="{col}"/><circle cx="56" cy="73" r="2" fill="#fde68a"/>
<rect x="24" y="46" width="13" height="13" fill="#fff" stroke="{col}" stroke-width="2"/></g>'''

def mailbox(x, y, s=1.0, txt="12"):
    return f'''<g transform="translate({x},{y}) scale({s})"><rect x="0" y="0" width="44" height="28" rx="6" fill="#fde68a" stroke="#92400e" stroke-width="2.5"/>
<text x="22" y="19" font-size="12" font-weight="900" fill="#78350f" text-anchor="middle">{txt}</text><rect x="19" y="28" width="6" height="22" fill="#92400e"/></g>'''

def sms_phone(x, y, s=1.0, sender="Mon site", line="Votre code :", code="482 913", hl=True):
    b = f'''<rect x="13" y="30" width="82" height="20" rx="4" fill="#e2e8f0"/><text x="54" y="44" font-size="10" font-weight="800" fill="{INK}" text-anchor="middle">{sender}</text>
<rect x="13" y="58" width="82" height="62" rx="10" fill="#dcfce7" stroke="{G}" stroke-width="1.5"/>
<text x="54" y="78" font-size="10" fill="{INK}" text-anchor="middle">{line}</text>
<text x="54" y="102" font-size="16" font-weight="900" fill="{INK}" text-anchor="middle">{code}</text>'''
    if hl: b += f'<rect x="17" y="86" width="74" height="24" rx="6" fill="none" stroke="{O}" stroke-width="3"/>'
    return phone(x, y, s, b)

def call_phone(x, y, s=1.0, name="Appel entrant", sub="", danger=True):
    col = R if danger else G
    b = f'''<text x="54" y="44" font-size="10" fill="{MUTE}" text-anchor="middle">Appel entrant</text>
<text x="54" y="64" font-size="11" font-weight="900" fill="{INK}" text-anchor="middle">{name}</text>
<text x="54" y="78" font-size="9.5" fill="{MUTE}" text-anchor="middle">{sub}</text>
<circle cx="54" cy="110" r="15" fill="{col}"/>
<path d="M45 112 q9 -8 18 0 l-2 4 l-4 -2 l0 -3 q-3 -1 -6 0 l0 3 l-4 2 z" fill="#fff"/>'''
    return phone(x, y, s, b)

def fc_btn(x, y, w=170, plus=False, h=34, col="#1d4ed8"):
    lab = "FranceConnect+" if plus else "FranceConnect"
    return f'''<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{col}"/>
<text x="{x+w/2}" y="{y+h/2-2}" font-size="9.5" fill="#fff" text-anchor="middle">S'identifier avec</text>
<text x="{x+w/2}" y="{y+h/2+11}" font-size="12.5" font-weight="900" fill="#fff" text-anchor="middle">{lab}</text>'''

def id_card(x, y, s=1.0):
    """Carte d'identité 90x58 avec puce."""
    return f'''<g transform="translate({x},{y}) scale({s})"><rect x="0" y="0" width="90" height="58" rx="8" fill="#eff6ff" stroke="#1e3a8a" stroke-width="2.5"/>
<rect x="8" y="12" width="24" height="30" rx="3" fill="#cbd5e1"/><circle cx="20" cy="22" r="6" fill="#64748b"/><path d="M10 40 a10 8 0 0 1 20 0 z" fill="#64748b"/>
<rect x="40" y="14" width="40" height="5" rx="2.5" fill="#94a3b8"/><rect x="40" y="25" width="30" height="5" rx="2.5" fill="#94a3b8"/>
<rect x="58" y="36" width="20" height="15" rx="3" fill="#fbbf24" stroke="#92400e" stroke-width="1.5"/><path d="M68 36 v15 M58 43.5 h20" stroke="#92400e" stroke-width="1"/></g>'''

def hacker(cx, cy, s=1.0):
    return f'''<g transform="translate({cx},{cy}) scale({s})"><path d="M-22 -8 a22 24 0 0 1 44 0 v6 h-44 z" fill="#334155"/><circle cx="0" cy="-10" r="13" fill="#fcd9b6"/>
<rect x="-14" y="-15" width="28" height="8" rx="4" fill="#0f172a"/><path d="M-24 30 a24 22 0 0 1 48 0 z" fill="#334155"/></g>'''

def clock(cx, cy, s=1.0, col=R):
    return f'<g transform="translate({cx},{cy}) scale({s})"><circle r="16" fill="#fff" stroke="{col}" stroke-width="4"/><path d="M0 -9 V0 L7 5" fill="none" stroke="{col}" stroke-width="3.5" stroke-linecap="round"/></g>'

def cloud(cx, cy, s=1.0, col="#7c3aed"):
    return f'<g transform="translate({cx},{cy}) scale({s})"><path d="M-30 14 a14 14 0 0 1 2 -27 a18 18 0 0 1 34 -6 a14 14 0 0 1 24 12 a12 12 0 0 1 -2 21 z" fill="#ede9fe" stroke="{col}" stroke-width="3" stroke-linejoin="round"/></g>'

def num(cx, cy, n, col):
    return f'<circle cx="{cx}" cy="{cy}" r="13" fill="{col}"/><text x="{cx}" y="{cy+5}" font-size="14" font-weight="900" fill="#fff" text-anchor="middle">{n}</text>'

def bubble(x, y, w, h, lines, fill="#fff", stroke="#334155", size=10.5, tail="left"):
    tl = f'<path d="M{x+18} {y+h} l-4 12 l14 -12" fill="{fill}" stroke="{stroke}" stroke-width="2" stroke-linejoin="round"/>' if tail == "left" else ''
    t = ''.join(f'<text x="{x+10}" y="{y+17+i*(size+4)}" font-size="{size}" font-weight="{700 if i==0 else 500}" fill="{INK}">{l}</text>' for i, l in enumerate(lines))
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="2"/>{tl}<rect x="{x+12}" y="{y+h-2}" width="18" height="4" fill="{fill}"/>{t}'
