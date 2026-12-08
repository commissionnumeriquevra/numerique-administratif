"""Dessins partagés par les fiches e-mail (render_email_<n>.py)."""
from kit import *

E = "#0e7490"; ED = "#164e63"

def badge(cx, cy, n, col=O, r=11):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" stroke="#fff" stroke-width="2"/><text x="{cx}" y="{cy+r*0.42}" font-size="{r*1.15:.0f}" font-weight="900" fill="#fff" text-anchor="middle">{n}</text>'

def ring(x, y, w, h, col=O, sw=3, rx=8):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="none" stroke="{col}" stroke-width="{sw}"/>'

def clip(x, y, s=1.0, col="#334155"):
    """Trombone ~14x30."""
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M10 8 v14 a5 5 0 0 1 -10 0 v-16 a7 7 0 0 1 14 0 v17 a3 3 0 0 1 -6 0 v-14" fill="none" stroke="{col}" stroke-width="2.4" stroke-linecap="round"/></g>'

def tray(x, y, s=1.0, col="#334155", fill="#e0f2fe"):
    """Bac de réception 34x24."""
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M2 12 L7 2 H27 L32 12 V22 H2 Z" fill="{fill}" stroke="{col}" stroke-width="2.2" stroke-linejoin="round"/><path d="M2 12 H11 l2 4 h8 l2 -4 H32" fill="none" stroke="{col}" stroke-width="2.2" stroke-linejoin="round"/></g>'

def plane(x, y, s=1.0, col="#334155", fill="#fff"):
    """Avion en papier (envoyé) 32x26."""
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M1 12 L31 1 L22 25 L15 16 Z" fill="{fill}" stroke="{col}" stroke-width="2.2" stroke-linejoin="round"/><path d="M15 16 L31 1" stroke="{col}" stroke-width="2"/></g>'

def pencil(x, y, s=1.0, col="#334155", fill="#fde68a"):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M4 24 L6 17 L21 2 L27 8 L12 23 Z" fill="{fill}" stroke="{col}" stroke-width="2.2" stroke-linejoin="round"/><path d="M17 6 l6 6" stroke="{col}" stroke-width="2"/></g>'

def ban(cx, cy, r=12, col=R):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{col}" stroke-width="3"/><path d="M{cx-r*.7} {cy+r*.7} L{cx+r*.7} {cy-r*.7}" stroke="{col}" stroke-width="3"/>'

def trash(x, y, s=1.0, col="#334155", fill="#e2e8f0"):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M2 6 h24 M10 6 v-3 h8 v3" fill="none" stroke="{col}" stroke-width="2.2" stroke-linecap="round"/><path d="M5 6 l2 20 h14 l2 -20 Z" fill="{fill}" stroke="{col}" stroke-width="2.2" stroke-linejoin="round"/><path d="M11 10 v12 M17 10 v12" stroke="{col}" stroke-width="1.8"/></g>'

def stamp(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="0" y="0" width="18" height="22" fill="#fecaca" stroke="{R}" stroke-width="1.6" stroke-dasharray="2 1.5"/><circle cx="9" cy="11" r="5" fill="{R}"/></g>'

def card_bank(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="0" y="0" width="44" height="28" rx="4" fill="#93c5fd" stroke="#1e3a8a" stroke-width="2"/><rect x="0" y="6" width="44" height="5" fill="#1e3a8a"/><rect x="5" y="16" width="9" height="7" rx="1" fill="#fbbf24"/></g>'

def key_icon(x, y, s=1.0, col="#334155", fill="#fde68a"):
    return f'<g transform="translate({x},{y}) scale({s})"><circle cx="9" cy="9" r="7.5" fill="{fill}" stroke="{col}" stroke-width="2.2"/><circle cx="9" cy="9" r="2.5" fill="#fff" stroke="{col}" stroke-width="1.5"/><path d="M15 13 L28 26 M22 20 l3 -3 M25 23 l3 -3" stroke="{col}" stroke-width="2.4" stroke-linecap="round"/></g>'

def clock(cx, cy, r=12, col="#334155", fill="#fff"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{col}" stroke-width="2.4"/><path d="M{cx} {cy-r*.6} V{cy} L{cx+r*.45} {cy+r*.3}" fill="none" stroke="{col}" stroke-width="2.4" stroke-linecap="round"/>'

def link_icon(x, y, s=1.0, col="#334155"):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="0" y="6" width="16" height="10" rx="5" fill="none" stroke="{col}" stroke-width="2.6"/><rect x="12" y="6" width="16" height="10" rx="5" fill="none" stroke="{col}" stroke-width="2.6"/></g>'

def win(x, y, w, h, title=""):
    """Fenêtre d'application simple (barre de titre grise)."""
    t = text(x + 12, y + 16, title, 11, 800) if title else ''
    return f'''<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="#94a3b8" stroke-width="1.5"/>
<path d="M{x} {y+10} a10 10 0 0 1 10 -10 h{w-20} a10 10 0 0 1 10 10 v12 h-{w} z" fill="#e2e8f0"/>{t}'''

def mini_icon(kind):
    """Petit pictogramme 60x44 pour les tableaux « À garder »."""
    if kind == "inbox": b = tray(12, 10, 1.1)
    elif kind == "sent": b = plane(13, 8, 1.1)
    elif kind == "draft": b = pencil(14, 8, 1.1)
    elif kind == "spam": b = envelope(6, 10, 0.7) + ban(44, 30, 10)
    elif kind == "trash": b = trash(16, 6, 1.1)
    elif kind == "clip": b = clip(22, 6, 1.1)
    else: b = ''
    return svg("0 0 60 44", b)
