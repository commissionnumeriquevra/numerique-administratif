"""Dessins partagés des fiches navigateurs et wifi (en complément de kit.py)."""
from kit import *

def badge(n, x, y, col=O, r=11):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="#fff" stroke-width="2"/><text x="{x}" y="{y+r*0.42}" font-size="{r*1.2:.0f}" font-weight="900" fill="#fff" text-anchor="middle">{n}</text>'

def ico_back(x, y, col="#334155"):
    return f'<path d="M{x+12} {y} h-12 m5 -5 l-5 5 l5 5" fill="none" stroke="{col}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
def ico_fwd(x, y, col="#334155"):
    return f'<path d="M{x} {y} h12 m-5 -5 l5 5 l-5 5" fill="none" stroke="{col}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
def ico_reload(x, y, col="#334155"):
    return f'<path d="M{x+11} {y-3} A6.5 6.5 0 1 0 {x+12} {y+3}" fill="none" stroke="{col}" stroke-width="2.4" stroke-linecap="round"/><path d="M{x+12} {y-8} v5.5 h-5.5" fill="none" stroke="{col}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
def ico_home(x, y, col="#334155"):
    return f'<path d="M{x} {y} l7 -6 l7 6 v7 h-14 z" fill="none" stroke="{col}" stroke-width="2.2" stroke-linejoin="round"/>'
def star(cx, cy, r=8, fill="none", col="#334155"):
    import math
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45
        pts.append(f"{cx + rr*math.cos(a):.1f},{cy + rr*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def xmark(cx, cy, r=4, col="#475569", w=2):
    return f'<path d="M{cx-r} {cy-r} l{2*r} {2*r} M{cx+r} {cy-r} l-{2*r} {2*r}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def plus(cx, cy, r=5, col="#475569", w=2.2):
    return f'<path d="M{cx-r} {cy} h{2*r} M{cx} {cy-r} v{2*r}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def padlock(x, y, s=1.0, col=G):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="0" y="5" width="10" height="8" rx="1.6" fill="{col}"/><path d="M2.2 5 v-2 a2.8 2.8 0 0 1 5.6 0 v2" fill="none" stroke="{col}" stroke-width="1.7"/></g>'

def nav_window(x, y, w, h, tabs, addr, secure=True, favs=None, addr_parts=None):
    """Navigateur complet. tabs = liste de titres (le 1er est actif). Retourne le SVG.
    Zones : onglets y..y+30, barre d'outils y+30..y+62, favoris y+62..y+84 (si favs), contenu ensuite."""
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#fff" stroke="#64748b" stroke-width="2"/>'
    s += f'<path d="M{x} {y+12} a12 12 0 0 1 12 -12 h{w-24} a12 12 0 0 1 12 12 v18 h-{w} z" fill="#cbd5e1"/>'
    tx = x + 8
    for i, t in enumerate(tabs):
        tw = 168
        fill = "#fff" if i == 0 else "#e2e8f0"
        s += f'<path d="M{tx} {y+30} v-18 a6 6 0 0 1 6 -6 h{tw-12} a6 6 0 0 1 6 6 v18 z" fill="{fill}" stroke="#94a3b8" stroke-width="1"/>'
        s += text(tx + 10, y + 23, t, 11.5, 700, INK) + xmark(tx + tw - 13, y + 18, 3.5)
        tx += tw + 4
    s += plus(tx + 12, y + 18)
    tool_y = y + 46
    s += f'<rect x="{x+1}" y="{y+30}" width="{w-2}" height="32" fill="#fff"/>'
    s += ico_back(x + 14, tool_y) + ico_fwd(x + 38, tool_y) + ico_reload(x + 62, tool_y) + ico_home(x + 88, tool_y + 1)
    ax = x + 116; aw = w - 128
    s += f'<rect x="{ax}" y="{y+35}" width="{aw}" height="22" rx="11" fill="#f1f5f9" stroke="#cbd5e1"/>'
    if secure is True:
        s += padlock(ax + 10, y + 39, 1.0)
        tstart = ax + 26
    elif secure == "warn":
        s += f'<rect x="{ax+5}" y="{y+38}" width="96" height="16" rx="8" fill="#fee2e2"/>' + warn(ax + 15, y + 47, 0.3, R) + text(ax + 24, y + 50, "Non sécurisé", 10.5, 800, R)
        tstart = ax + 106
    else:
        tstart = ax + 12
    if addr_parts:
        s += f'<text x="{tstart}" y="{y+50}" font-size="12" font-weight="600">' + ''.join(f'<tspan fill="{c}" font-weight="{wt}">{t}</tspan>' for t, c, wt in addr_parts) + '</text>'
    else:
        s += text(tstart, y + 50, addr, 12, 600, "#1e293b")
    s += star(ax + aw - 14, y + 46, 7)
    if favs:
        s += f'<rect x="{x+1}" y="{y+62}" width="{w-2}" height="22" fill="#f8fafc"/><path d="M{x+1} {y+62} h{w-2} M{x+1} {y+84} h{w-2}" stroke="#e2e8f0"/>'
        fx = x + 14
        for f in favs:
            s += star(fx + 5, y + 73, 5, "#fde68a", "#b45309") + text(fx + 14, y + 77.5, f, 11, 700, "#334155")
            fx += 18 + len(f) * 7
    return s

def door(cx, cy, s=1.0):
    return f'''<g transform="translate({cx},{cy}) scale({s})"><rect x="-26" y="-44" width="52" height="88" rx="4" fill="#92400e"/>
<rect x="-20" y="-38" width="40" height="80" rx="2" fill="#f59e0b"/><path d="M-20 -38 L8 -30 V50 L-20 42 Z" fill="#b45309" opacity=".35"/>
<circle cx="12" cy="4" r="3.5" fill="#78350f"/></g>'''

def book(cx, cy, s=1.0, col="#dc2626", title=""):
    return f'''<g transform="translate({cx},{cy}) scale({s})"><rect x="-22" y="-30" width="44" height="60" rx="4" fill="{col}"/><rect x="-22" y="-30" width="8" height="60" rx="3" fill="#000" opacity=".2"/>
<rect x="-10" y="-18" width="26" height="10" rx="2" fill="#fff" opacity=".85"/><rect x="18" y="-26" width="4" height="52" fill="#fff" opacity=".6"/></g>'''

def bubble(x, y, w, h, body, tail="left", fill="#fff", stroke="#334155"):
    tx = x + 18 if tail == "left" else x + w - 30
    return f'''<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="2"/>
<path d="M{tx} {y+h-1} l2 12 l12 -12" fill="{fill}" stroke="{stroke}" stroke-width="2" stroke-linejoin="round"/><path d="M{tx+1} {y+h-1} h12" stroke="{fill}" stroke-width="3"/>{body}'''

def globe(cx, cy, r=12, col="#334155", barred=False):
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{col}" stroke-width="2.4"/><ellipse cx="{cx}" cy="{cy}" rx="{r*0.45}" ry="{r}" fill="none" stroke="{col}" stroke-width="1.8"/><path d="M{cx-r} {cy} h{2*r} M{cx-r*0.85} {cy-r*0.5} h{r*1.7} M{cx-r*0.85} {cy+r*0.5} h{r*1.7}" stroke="{col}" stroke-width="1.6"/>'
    if barred:
        s += f'<path d="M{cx-r-3} {cy+r+3} L{cx+r+3} {cy-r-3}" stroke="#fff" stroke-width="6"/><path d="M{cx-r-3} {cy+r+3} L{cx+r+3} {cy-r-3}" stroke="{R}" stroke-width="3" stroke-linecap="round"/>'
    return s

def plane(cx, cy, s=1.0, col="#334155"):
    return f'<g transform="translate({cx},{cy}) scale({s}) rotate(-45)"><path d="M0 -16 C2 -16 3 -13 3 -10 V-3 L16 5 V9 L3 4 V12 L7 15 V18 L0 16 L-7 18 V15 L-3 12 V4 L-16 9 V5 L-3 -3 V-10 C-3 -13 -2 -16 0 -16 Z" fill="{col}"/></g>'

def bars(x, y, n=4, on=4, col="#334155", s=1.0, label=None):
    """Barres de réseau mobile (largeur 34)."""
    g = ''.join(f'<rect x="{i*9}" y="{24-(i+1)*6}" width="6" height="{(i+1)*6}" rx="1.5" fill="{col if i < on else "#cbd5e1"}"/>' for i in range(n))
    lab = text(40, 22, label, 15, 900, col) if label else ''
    return f'<g transform="translate({x},{y}) scale({s})">{g}{lab}</g>'

def antenna(cx, by, s=1.0, col="#475569"):
    """Antenne-relais, pied en (cx, by)."""
    return f'''<g transform="translate({cx},{by}) scale({s})"><path d="M-16 0 L0 -70 L16 0 M-11 -20 h22 M-6 -42 h12" fill="none" stroke="{col}" stroke-width="3" stroke-linejoin="round"/>
<circle cx="0" cy="-72" r="4" fill="{col}"/><path d="M-12 -82 a16 16 0 0 0 0 20 M12 -82 a16 16 0 0 1 0 20 M-20 -88 a26 26 0 0 0 0 32 M20 -88 a26 26 0 0 1 0 32" fill="none" stroke="{col}" stroke-width="2.4" stroke-linecap="round"/></g>'''

def house(x, y, w, h, col="#0369a1"):
    return f'<path d="M{x} {y+40} L{x+w/2} {y} L{x+w} {y+40}" fill="none" stroke="{col}" stroke-width="3.5" stroke-linejoin="round"/><rect x="{x+10}" y="{y+36}" width="{w-20}" height="{h-36}" rx="6" fill="#f0f9ff" stroke="{col}" stroke-width="2.5"/>'

def laptop_side(x, y, s=1.0, body=""):
    """Ordinateur portable vu de face, 120x80."""
    return f'''<g transform="translate({x},{y}) scale({s})"><rect x="12" y="0" width="96" height="64" rx="6" fill="#1e293b"/><rect x="17" y="5" width="86" height="54" rx="2" fill="#f8fafc"/>{body}
<path d="M0 66 h120 l-8 10 h-104 z" fill="#94a3b8" stroke="#475569" stroke-width="1.5"/></g>'''

def toggle(x, y, on=True, col=G):
    return f'<rect x="{x}" y="{y}" width="34" height="20" rx="10" fill="{col if on else "#cbd5e1"}"/><circle cx="{x+24 if on else x+10}" cy="{y+10}" r="8" fill="#fff"/>'

def field(x, y, w, label, value, h=24, pw=False):
    s = text(x, y - 5, label, 11, 700, MUTE) if label else ''
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#fff" stroke="#94a3b8" stroke-width="1.5"/>'
    s += text(x + 8, y + h / 2 + 4.5, value, 12.5, 700, INK)
    return s

def eye(cx, cy, col="#334155"):
    return f'<path d="M{cx-10} {cy} q10 -9 20 0 q-10 9 -20 0 z" fill="#fff" stroke="{col}" stroke-width="1.8"/><circle cx="{cx}" cy="{cy}" r="3" fill="{col}"/>'

def wifi_list(x, y, w, nets, hl=0):
    """Liste de réseaux Wi-Fi : nets = [(nom, couleur_texte), ...]. hl = index surligné en orange (ou None)."""
    s = ''
    for i, (n, c) in enumerate(nets):
        yy = y + i * 30
        stroke = O if i == hl else "#e2e8f0"; sw = 3 if i == hl else 1.5
        s += f'<rect x="{x}" y="{yy}" width="{w}" height="26" rx="7" fill="#fff" stroke="{stroke}" stroke-width="{sw}"/>'
        s += wifi_waves(x + 15, yy + 19, 0.32, "#334155") + text(x + 32, yy + 17.5, n, 11.5, 700, c)
    return s
