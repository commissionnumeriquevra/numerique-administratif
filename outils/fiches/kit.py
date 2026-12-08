"""Boîte à outils commune des fiches illustrées (style « Souris et clavier séance 2 »).

Usage dans un script render_<chap>_<n>.py :
    from kit import *
    K = Kit("email")                      # couleurs du chapitre
    p1 = K.page("E-mail · Séance 1 / 5 · Recto", "Titre", "Phrase d'accroche", body_html)
    p2 = K.page(... "Verso" ...)
    K.render([p1, p2], "email-seance-1.pdf")   # écrit dans OUT_DIR, vérifie 2 pages

Blocs HTML : K.sec(tag, titre, contenu), K.row(*cells), K.cell(svg, titre, texte, flex=1, cls=""),
K.cellhz(svg, titre, texte, pic=120), K.hint(svg, gras, texte, w=140, blue=False),
K.recap([(svg, geste, texte), ...]), K.keep(titre, texte), K.lead(html), K.tag(txt, couleur).
Dessins (renvoient des fragments SVG à poser dans svg(viewBox, ...)) :
mouse, cursor, folder, doc, burst, keycap, browser, phone, laptop_pad, envelope, lock, check, cross,
warn, pin, box_router, wifi_waves, usb_key, printer, screen, person, shield, magnifier, arrow.
"""
import os, re
from playwright.sync_api import sync_playwright

OUT_DIR = os.environ.get("FICHES_OUT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "fiches"))
INK = "#0f172a"; MUTE = "#475569"; O = "#f59e0b"; G = "#16a34a"; R = "#dc2626"; B = "#2563eb"

CHAP = {  # (nom affiché, couleur claire du dégradé, couleur foncée, couleur principale, bord de section, fond de section)
    "souris-clavier": ("Souris et clavier", "#2b4fc4", "#14266b", "#1f3a93", "#c7d2fe", "#f8faff"),
    "email":          ("E-mail",            "#0891b2", "#164e63", "#0e7490", "#a5f3fc", "#f5fdff"),
    "navigateurs":    ("Navigateurs",       "#22a052", "#14532d", "#15803d", "#bbf7d0", "#f6fef9"),
    "comptes":        ("Comptes et mots de passe", "#8b5cf6", "#4c1d95", "#7c3aed", "#ddd6fe", "#faf8ff"),
    "fichiers":       ("Fichiers et dossiers", "#d97706", "#78350f", "#b45309", "#fde68a", "#fffcf3"),
    "wifi":           ("Wi-Fi et réseaux",  "#0284c7", "#0c4a6e", "#0369a1", "#bae6fd", "#f5fbff"),
    "peripheriques":  ("Périphériques",     "#64748b", "#1e293b", "#475569", "#cbd5e1", "#f8fafc"),
    "franceconnect":  ("FranceConnect",     "#2563eb", "#1e3a8a", "#1d4ed8", "#bfdbfe", "#f8fbff"),
    "clavinator":     ("Clavinator",        "#db2777", "#831843", "#be185d", "#fbcfe8", "#fff7fb"),
}

def svg(vb, body):
    return f'<svg viewBox="{vb}" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">{body}</svg>'

def text(x, y, t, size=12, weight=800, fill=INK, anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{t}</text>'

# ---------- dessins ----------
def mouse(x, y, s=1.0, hl=None, pressed=False):
    """Souris vue de dessus (80x135). hl = 'left' | 'right' | 'wheel' | None."""
    left = O if hl == "left" else "#ffffff"; right = O if hl == "right" else "#ffffff"
    wheel = O if hl == "wheel" else "#94a3b8"; sh = 2 if pressed else 4
    return f'''<g transform="translate({x},{y}) scale({s})">
<path d="M40 {4+sh} C18 {4+sh} 8 {22+sh} 8 {46+sh} L8 {80+sh} C8 {104+sh} 22 {116+sh} 40 {116+sh} C58 {116+sh} 72 {104+sh} 72 {80+sh} L72 {46+sh} C72 {22+sh} 62 {4+sh} 40 {4+sh} Z" fill="#cbd5e1"/>
<path d="M40 4 C18 4 8 22 8 46 L8 80 C8 104 22 116 40 116 C58 116 72 104 72 80 L72 46 C72 22 62 4 40 4 Z" fill="#fff" stroke="#334155" stroke-width="2.5"/>
<path d="M40 4 C18 4 8 22 8 46 L8 52 L40 52 Z" fill="{left}" stroke="#334155" stroke-width="2.5" stroke-linejoin="round"/>
<path d="M40 4 C62 4 72 22 72 46 L72 52 L40 52 Z" fill="{right}" stroke="#334155" stroke-width="2.5" stroke-linejoin="round"/>
<rect x="34" y="14" width="12" height="26" rx="6" fill="{wheel}" stroke="#334155" stroke-width="2"/>
<path d="M40 116 C40 126 46 132 56 134" fill="none" stroke="#334155" stroke-width="2.5"/></g>'''

def cursor(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 0 L0 22 L6 17 L10 26 L14 24 L10 15 L17 15 Z" fill="#fff" stroke="#000" stroke-width="1.8" stroke-linejoin="round"/></g>'

def hand(x, y, s=1.0):
    """Main « lien » (pointeur au-dessus d'un lien), ~22x28."""
    return f'''<g transform="translate({x},{y}) scale({s})"><path d="M7 1 a3 3 0 0 1 3 3 v9 l1 -1 a3 3 0 0 1 3 0 l1 1 a3 3 0 0 1 3 0 l1 1 a3 3 0 0 1 3 1 v8 c0 4 -3 7 -7 7 h-5 c-3 0 -5 -1 -7 -4 l-5 -7 a2.5 2.5 0 0 1 4 -3 l2 2 v-15 a3 3 0 0 1 3 -3 z" fill="#fff" stroke="#000" stroke-width="1.6" stroke-linejoin="round"/></g>'''

def folder(x, y, label="", s=1.0, fill="#fbbf24", sel=False):
    bg = '<rect x="-8" y="-6" width="76" height="74" rx="8" fill="#bfdbfe" stroke="#2563eb" stroke-width="2"/>' if sel else ''
    lab = f'<text x="30" y="64" font-size="11" font-weight="700" fill="{INK}" text-anchor="middle">{label}</text>' if label else ''
    return f'''<g transform="translate({x},{y}) scale({s})">{bg}
<path d="M2 10 h20 l6 7 h30 a4 4 0 0 1 4 4 v25 a4 4 0 0 1 -4 4 h-52 a4 4 0 0 1 -4 -4 v-32 a4 4 0 0 1 4 -4 z" fill="{fill}" stroke="#92400e" stroke-width="2"/>
<path d="M0 22 h60" stroke="#92400e" stroke-width="1.5" opacity=".5"/>{lab}</g>'''

def doc(x, y, label="", s=1.0, kind="PDF", color=R, opacity=1):
    """Fichier (48x55). kind = texte du bandeau (PDF, JPG, DOCX…)."""
    lab = f'<text x="24" y="70" font-size="11" font-weight="700" fill="{INK}" text-anchor="middle">{label}</text>' if label else ''
    return f'''<g transform="translate({x},{y}) scale({s})" opacity="{opacity}">
<path d="M8 0 h28 l12 12 v40 a3 3 0 0 1 -3 3 h-37 a3 3 0 0 1 -3 -3 v-49 a3 3 0 0 1 3 -3 z" fill="#fff" stroke="#334155" stroke-width="2"/>
<path d="M36 0 v12 h12" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="9" y="20" width="30" height="12" rx="2" fill="{color}"/><text x="24" y="29.5" font-size="8" font-weight="800" fill="#fff" text-anchor="middle">{kind}</text>
<path d="M12 39 h24 M12 45 h18" stroke="#94a3b8" stroke-width="2"/>{lab}</g>'''

def burst(x, y, txt, col=O, s=1.0):
    return f'''<g transform="translate({x},{y}) scale({s})">
<path d="M0 -26 L7 -11 L23 -16 L14 -2 L26 8 L10 10 L8 26 L-2 14 L-14 24 L-12 8 L-27 4 L-14 -5 L-21 -19 L-6 -13 Z" fill="{col}" stroke="#b45309" stroke-width="1.5"/>
<text x="0" y="6" font-size="16" font-weight="900" fill="#fff" text-anchor="middle">{txt}</text></g>'''

def keycap(x, y, label, w=48, h=42, hl=False, size=None):
    """Touche de clavier dessinée, coin haut-gauche en (x,y)."""
    fill = "#fde68a" if hl else "#fff"; stroke = "#b45309" if hl else "#334155"
    size = size or (19 if len(label) <= 2 else 14)
    return f'''<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>
<rect x="{x}" y="{y+h-6}" width="{w}" height="6" rx="3" fill="#cbd5e1"/>
<text x="{x+w/2}" y="{y+h/2+size*0.35}" font-size="{size}" font-weight="900" fill="{INK}" text-anchor="middle">{label}</text></g>'''

def browser(x, y, w, h, addr="", lock=True):
    """Fenêtre de navigateur ; contenu à poser ensuite à partir de y+34."""
    lk = f'<g transform="translate({x+68},{y+12})"><rect x="0" y="5" width="9" height="7" rx="1.5" fill="{G}"/><path d="M2 5 v-2 a2.5 2.5 0 0 1 5 0 v2" fill="none" stroke="{G}" stroke-width="1.6"/></g>' if lock else ''
    tx = x + (82 if lock else 68)
    return f'''<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#fff" stroke="#94a3b8" stroke-width="1.5"/>
<path d="M{x} {y+12} a12 12 0 0 1 12 -12 h{w-24} a12 12 0 0 1 12 12 v16 h-{w} z" fill="#e2e8f0"/>
<circle cx="{x+14}" cy="{y+14}" r="4" fill="#f87171"/><circle cx="{x+26}" cy="{y+14}" r="4" fill="#fbbf24"/><circle cx="{x+38}" cy="{y+14}" r="4" fill="#4ade80"/>
<rect x="{x+56}" y="{y+6}" width="{w-66}" height="16" rx="8" fill="#fff" stroke="#cbd5e1"/>{lk}
<text x="{tx}" y="{y+18}" font-size="10" fill="#334155" font-weight="600">{addr}</text>'''

def phone(x, y, s=1.0, screen_body=""):
    """Téléphone 108x154 ; écran utile de (8,14) à (100,140)."""
    return f'''<g transform="translate({x},{y}) scale({s})"><rect x="0" y="0" width="108" height="154" rx="18" fill="#1e293b"/>
<rect x="8" y="14" width="92" height="126" rx="6" fill="#f8fafc"/><rect x="42" y="5" width="24" height="4" rx="2" fill="#475569"/>{screen_body}</g>'''

def envelope(x, y, s=1.0, fill="#fff", stroke="#334155"):
    """Enveloppe 60x40."""
    return f'''<g transform="translate({x},{y}) scale({s})"><rect x="0" y="0" width="60" height="40" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>
<path d="M2 3 L30 23 L58 3" fill="none" stroke="{stroke}" stroke-width="2.5" stroke-linejoin="round"/></g>'''

def lock(x, y, s=1.0, col=G):
    """Cadenas 40x48."""
    return f'''<g transform="translate({x},{y}) scale({s})"><path d="M9 22 v-8 a11 11 0 0 1 22 0 v8" fill="none" stroke="{col}" stroke-width="5"/>
<rect x="2" y="20" width="36" height="28" rx="6" fill="{col}"/><circle cx="20" cy="32" r="4" fill="#fff"/><rect x="18" y="33" width="4" height="8" rx="2" fill="#fff"/></g>'''

def check(cx, cy, r=16, col=G):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/><path d="M{cx-r*.45} {cy} l{r*.32} {r*.32} l{r*.6} -{r*.62}" fill="none" stroke="#fff" stroke-width="{max(2.5,r*.22)}" stroke-linecap="round" stroke-linejoin="round"/>'

def cross(cx, cy, r=16, col=R):
    a = r * .42
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/><path d="M{cx-a} {cy-a} l{2*a} {2*a} M{cx+a} {cy-a} l-{2*a} {2*a}" stroke="#fff" stroke-width="{max(2.5,r*.22)}" stroke-linecap="round"/>'

def warn(cx, cy, s=1.0, col=O):
    """Panneau attention triangulaire (centré)."""
    return f'''<g transform="translate({cx},{cy}) scale({s})"><path d="M0 -22 L24 18 H-24 Z" fill="{col}" stroke="#92400e" stroke-width="2.5" stroke-linejoin="round"/>
<rect x="-2.5" y="-9" width="5" height="15" rx="2.5" fill="#fff"/><circle cx="0" cy="11" r="3" fill="#fff"/></g>'''

def person(cx, cy, s=1.0, col="#64748b"):
    return f'<g transform="translate({cx},{cy}) scale({s})"><circle cx="0" cy="-14" r="10" fill="{col}"/><path d="M-18 18 a18 16 0 0 1 36 0 z" fill="{col}"/></g>'

def shield(cx, cy, s=1.0, col=G):
    return f'''<g transform="translate({cx},{cy}) scale({s})"><path d="M0 -24 L20 -16 V0 C20 13 11 21 0 26 C-11 21 -20 13 -20 0 V-16 Z" fill="{col}" stroke="#14532d" stroke-width="2"/>
<path d="M-8 0 l6 6 l11 -12" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>'''

def magnifier(cx, cy, s=1.0, col="#334155"):
    return f'<g transform="translate({cx},{cy}) scale({s})"><circle cx="0" cy="0" r="12" fill="#e0f2fe" stroke="{col}" stroke-width="4"/><path d="M9 9 l11 11" stroke="{col}" stroke-width="6" stroke-linecap="round"/></g>'

def arrow(x1, y1, x2, y2, col=O, w=3.5, dash=False):
    import math
    a = math.atan2(y2 - y1, x2 - x1); L = 10
    p1 = (x2 - L * math.cos(a - .5), y2 - L * math.sin(a - .5)); p2 = (x2 - L * math.cos(a + .5), y2 - L * math.sin(a + .5))
    d = ' stroke-dasharray="6 4"' if dash else ''
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"{d}/><path d="M{x2} {y2} L{p1[0]:.1f} {p1[1]:.1f} L{p2[0]:.1f} {p2[1]:.1f} Z" fill="{col}"/>'

def wifi_waves(cx, cy, s=1.0, col="#0369a1", bars=3):
    arcs = ''.join(f'<path d="M{-r} {-r*0.2} A{r*1.25} {r*1.25} 0 0 1 {r} {-r*0.2}" fill="none" stroke="{col if i < bars else "#cbd5e1"}" stroke-width="5" stroke-linecap="round" transform="translate(0,{-r*0.55})"/>' for i, r in enumerate([10, 20, 30]))
    return f'<g transform="translate({cx},{cy}) scale({s})"><circle cx="0" cy="0" r="4.5" fill="{col}"/>{arcs}</g>'

def box_router(x, y, s=1.0, col="#334155"):
    """Box Internet 110x48 avec antennes et voyants."""
    return f'''<g transform="translate({x},{y}) scale({s})"><path d="M20 14 l-8 -14 M90 14 l8 -14" stroke="{col}" stroke-width="4" stroke-linecap="round"/>
<rect x="0" y="14" width="110" height="34" rx="9" fill="#f1f5f9" stroke="{col}" stroke-width="2.5"/>
<circle cx="22" cy="31" r="4" fill="{G}"/><circle cx="38" cy="31" r="4" fill="{G}"/><circle cx="54" cy="31" r="4" fill="{O}"/><rect x="70" y="27" width="28" height="8" rx="4" fill="#cbd5e1"/></g>'''

def usb_key(x, y, s=1.0, col="#1d4ed8"):
    """Clé USB horizontale 90x30."""
    return f'''<g transform="translate({x},{y}) scale({s})"><rect x="0" y="0" width="62" height="30" rx="7" fill="{col}"/><rect x="62" y="6" width="26" height="18" rx="2" fill="#cbd5e1" stroke="#64748b" stroke-width="1.5"/>
<rect x="70" y="10" width="5" height="4" fill="#64748b"/><rect x="78" y="10" width="5" height="4" fill="#64748b"/><circle cx="12" cy="15" r="4" fill="#fff" opacity=".6"/></g>'''

def printer(x, y, s=1.0):
    """Imprimante 100x80."""
    return f'''<g transform="translate({x},{y}) scale({s})"><rect x="22" y="0" width="56" height="26" fill="#fff" stroke="#334155" stroke-width="2.5"/>
<rect x="0" y="22" width="100" height="40" rx="9" fill="#e2e8f0" stroke="#334155" stroke-width="2.5"/><circle cx="84" cy="36" r="4" fill="{G}"/>
<rect x="20" y="50" width="60" height="30" fill="#fff" stroke="#334155" stroke-width="2.5"/><path d="M28 62 h44 M28 70 h30" stroke="#94a3b8" stroke-width="2.5"/></g>'''

def screen(x, y, w=120, h=80, body=""):
    """Écran d'ordinateur avec pied ; contenu libre dans (x+6..x+w-6, y+6..y+h-6)."""
    return f'''<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#1e293b"/><rect x="{x+6}" y="{y+6}" width="{w-12}" height="{h-12}" rx="3" fill="#f8fafc"/>
<path d="M{x+w/2-10} {y+h} v12 M{x+w/2-26} {y+h+14} h52" stroke="#1e293b" stroke-width="5" stroke-linecap="round"/>{body}'''

def laptop_pad(body=""):
    """Bas d'ordinateur portable vu de dessus ; pavé tactile en (70,30)-(190,118). viewBox conseillé « 58 22 144 104 »."""
    return f'''<rect x="10" y="8" width="240" height="132" rx="14" fill="#e2e8f0" stroke="#64748b" stroke-width="2"/>
<rect x="70" y="30" width="120" height="88" rx="10" fill="#f8fafc" stroke="#334155" stroke-width="2"/>{body}'''

def mini_lines(x, y, n=4, w=80, gap=12, col="#cbd5e1"):
    return ''.join(f'<rect x="{x}" y="{y+i*gap}" width="{w-(i%3)*16}" height="6" rx="3" fill="{col}"/>' for i in range(n))

# ---------- mise en page ----------
class Kit:
    def __init__(self, chap):
        self.chap = chap
        self.name, self.c1, self.D, self.C, self.secb, self.secbg = CHAP[chap]

    def css(self):
        C, D = self.C, self.D
        return f"""
@page {{ size: A4; margin: 8mm 11mm; }}
* {{ box-sizing: border-box; }}
body {{ margin:0; font-family: system-ui,-apple-system,'Segoe UI',Roboto,sans-serif; color:{INK}; font-size:12.5pt; }}
.page + .page {{ break-before: page; }}
.band {{ border-radius:18px; padding:13px 22px; color:#fff; background:linear-gradient(120deg,{self.c1},{D}); }}
.band .kick {{ font-size:10pt; letter-spacing:.16em; text-transform:uppercase; font-weight:800; opacity:.9; }}
.band h1 {{ font-size:26pt; font-weight:900; margin:5px 0 4px; line-height:1.05; }}
.band p {{ font-size:13pt; margin:0; opacity:.95; line-height:1.35; }}
.sec {{ margin-top:10px; border:2px solid {self.secb}; border-radius:18px; background:{self.secbg}; padding:10px 14px 12px; break-inside:avoid; }}
.sec h2 {{ display:flex; align-items:center; gap:10px; font-size:17pt; font-weight:900; color:{D}; margin:0 0 6px; }}
.sec h2 .n {{ background:{C}; color:#fff; border-radius:999px; font-size:11pt; padding:3px 11px; letter-spacing:.06em; white-space:nowrap; }}
.lead {{ font-size:12.5pt; margin:0 0 8px; line-height:1.4; }}
.row {{ display:flex; gap:10px; align-items:stretch; }} .row + .row {{ margin-top:10px; }}
.cell {{ flex:1; background:#fff; border:2px solid #e2e8f0; border-radius:14px; padding:8px; min-width:0; }}
.cell svg {{ width:100%; height:auto; display:block; }}
.cell.hz {{ display:flex; gap:10px; align-items:center; }} .cell.hz .pic {{ flex:0 0 var(--pic,120px); }}
.cell .t {{ font-size:12.5pt; font-weight:900; margin:6px 2px 2px; }}
.cell.hz .t {{ margin-top:0; }}
.cell .d {{ font-size:11.5pt; margin:0 2px; line-height:1.35; color:#1e293b; }}
.tag {{ display:inline-block; border-radius:8px; padding:1px 8px; font-weight:900; font-size:11pt; color:#fff; }}
.hint {{ display:flex; align-items:center; gap:12px; margin-top:8px; background:#fff7ed; border:2px solid #fed7aa; border-radius:14px; padding:6px 12px; font-size:12pt; line-height:1.35; break-inside:avoid; }}
.hint .pic {{ flex:0 0 var(--pic,140px); }} .hint .pic svg {{ width:100%; height:auto; display:block; }}
.hint b {{ color:#9a3412; }}
.hint.blue {{ background:#eff6ff; border-color:#bfdbfe; }} .hint.blue b {{ color:{D}; }}
.hint.red {{ background:#fef2f2; border-color:#fecaca; }} .hint.red b {{ color:#991b1b; }}
.recap {{ width:100%; border-collapse:separate; border-spacing:0 4px; }}
.recap td {{ background:#fff; border-top:2px solid #e2e8f0; border-bottom:2px solid #e2e8f0; padding:1px 10px; font-size:12pt; line-height:1.3; }}
.recap td:first-child {{ border-left:2px solid #e2e8f0; border-radius:12px 0 0 12px; width:76px; }}
.recap td:last-child {{ border-right:2px solid #e2e8f0; border-radius:0 12px 12px 0; }}
.recap td.g {{ font-weight:900; color:{D}; width:150px; font-size:13pt; }}
.recap svg {{ width:52px; height:auto; display:block; }}
.keep {{ margin-top:8px; border-radius:18px; padding:10px 18px; color:#fff; background:linear-gradient(120deg,{G},#065f46); break-inside:avoid; }}
.keep .t {{ font-size:16pt; font-weight:900; }} .keep .d {{ font-size:12.5pt; margin-top:3px; }}
footer {{ margin-top:10px; font-size:9.5pt; color:#64748b; border-top:2px solid #e2e8f0; padding-top:6px; display:flex; justify-content:space-between; text-transform:uppercase; letter-spacing:.08em; font-weight:700; }}
"""

    def page(self, n, total, side, title, lead, body, foot="On a le droit de se tromper"):
        kick = f"Fiche mémo · {self.name} · Séance {n} / {total} · {side}"
        return f'''<div class="page"><div class="band"><div class="kick">{kick}</div><h1>{title}</h1><p>{lead}</p></div>
{body}<footer><span><b>{foot}</b></span><span>Médiathèque La Tour Maubourg</span></footer></div>'''

    def sec(self, tag, title, content):
        return f'<div class="sec"><h2><span class="n">{tag}</span> {title}</h2>{content}</div>'

    @staticmethod
    def row(*cells): return f'<div class="row">{"".join(cells)}</div>'
    @staticmethod
    def lead(html): return f'<p class="lead">{html}</p>'
    @staticmethod
    def tag(txt, col=B): return f'<span class="tag" style="background:{col}">{txt}</span>'

    @staticmethod
    def cell(pic, t="", d="", flex=1, cls=""):
        tt = f'<div class="t">{t}</div>' if t else ''; dd = f'<div class="d">{d}</div>' if d else ''
        return f'<div class="cell {cls}" style="flex:{flex}">{pic}{tt}{dd}</div>'

    @staticmethod
    def cellhz(pic, t="", d="", pic_w=120, flex=1):
        tt = f'<div class="t">{t}</div>' if t else ''; dd = f'<div class="d">{d}</div>' if d else ''
        return f'<div class="cell hz" style="flex:{flex};--pic:{pic_w}px"><div class="pic">{pic}</div><div>{tt}{dd}</div></div>'

    @staticmethod
    def hint(pic, bold, txt, w=140, tone=""):
        p = f'<div class="pic">{pic}</div>' if pic else ''
        return f'<div class="hint {tone}" style="--pic:{w}px">{p}<div><b>{bold}</b><br>{txt}</div></div>'

    @staticmethod
    def recap(rows):
        return '<table class="recap">' + ''.join(f'<tr><td>{p}</td><td class="g">{g}</td><td>{d}</td></tr>' for p, g, d in rows) + '</table>'

    @staticmethod
    def keep(t, d=""):
        return f'<div class="keep"><div class="t">{t}</div><div class="d">{d}</div></div>'

    def html(self, pages):
        return f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>{self.css()}</style></head><body>{"".join(pages)}</body></html>'

    def render(self, pages, filename, expect=None):
        """Écrit le PDF ; affiche la hauteur de chaque page (limite ≈ 1062 px) et le nombre de pages."""
        os.makedirs(OUT_DIR, exist_ok=True)
        out = os.path.join(OUT_DIR, filename)
        with sync_playwright() as p:
            b = p.chromium.launch(); pg = b.new_page(viewport={"width": 711, "height": 1000})
            pg.set_content(self.html(pages), wait_until="load"); pg.emulate_media(media="print")
            heights = pg.evaluate("[...document.querySelectorAll('.page')].map(e=>e.offsetHeight)")
            pg.pdf(path=out, format="A4", print_background=True, prefer_css_page_size=True)
            b.close()
        n = len(re.findall(rb"/Type\s*/Page[^s]", open(out, "rb").read()))
        expect = expect or len(pages)
        status = "OK" if n == expect else "TROP DE PAGES"
        print(f"{filename}: {n} page(s), attendu {expect} [{status}] hauteurs={heights} (max 1062)")
        return out
