import os, sys
from playwright.sync_api import sync_playwright
OUT = "/home/claude/numerique-administratif/fiches"
C = "#1f3a93"; D = "#14266b"; O = "#f59e0b"; G = "#16a34a"; R = "#dc2626"; INK = "#0f172a"; MUTE = "#475569"

def mouse(x, y, s=1.0, hl=None, pressed=False):
    """Souris vue de dessus. hl = 'left' | 'wheel' | None."""
    left = O if hl == "left" else "#ffffff"
    wheel = O if hl == "wheel" else "#94a3b8"
    shadow = 2 if pressed else 4
    return f'''<g transform="translate({x},{y}) scale({s})">
<path d="M40 {4+shadow} C18 {4+shadow} 8 {22+shadow} 8 {46+shadow} L8 {80+shadow} C8 {104+shadow} 22 {116+shadow} 40 {116+shadow} C58 {116+shadow} 72 {104+shadow} 72 {80+shadow} L72 {46+shadow} C72 {22+shadow} 62 {4+shadow} 40 {4+shadow} Z" fill="#cbd5e1"/>
<path d="M40 4 C18 4 8 22 8 46 L8 80 C8 104 22 116 40 116 C58 116 72 104 72 80 L72 46 C72 22 62 4 40 4 Z" fill="#ffffff" stroke="#334155" stroke-width="2.5"/>
<path d="M40 4 C18 4 8 22 8 46 L8 52 L40 52 Z" fill="{left}" stroke="#334155" stroke-width="2.5" stroke-linejoin="round"/>
<path d="M40 4 L40 52 M8 52 L72 52" stroke="#334155" stroke-width="2.5"/>
<rect x="34" y="14" width="12" height="26" rx="6" fill="{wheel}" stroke="#334155" stroke-width="2"/>
<path d="M36 20 h8 M36 27 h8 M36 34 h8" stroke="#334155" stroke-width="1.2" opacity=".6"/>
<path d="M40 116 C40 126 46 132 56 134" fill="none" stroke="#334155" stroke-width="2.5"/>
</g>'''

def cursor(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 0 L0 22 L6 17 L10 26 L14 24 L10 15 L17 15 Z" fill="#fff" stroke="#000" stroke-width="1.8" stroke-linejoin="round"/></g>'

def folder(x, y, label, s=1.0, fill="#fbbf24", sel=False):
    bg = f'<rect x="-8" y="-6" width="76" height="74" rx="8" fill="#bfdbfe" stroke="#2563eb" stroke-width="2"/>' if sel else ''
    return f'''<g transform="translate({x},{y}) scale({s})">{bg}
<path d="M2 10 h20 l6 7 h30 a4 4 0 0 1 4 4 v25 a4 4 0 0 1 -4 4 h-52 a4 4 0 0 1 -4 -4 v-32 a4 4 0 0 1 4 -4 z" fill="{fill}" stroke="#92400e" stroke-width="2"/>
<path d="M0 22 h60" stroke="#92400e" stroke-width="1.5" opacity=".5"/>
<text x="30" y="64" font-size="11" font-weight="700" fill="{INK}" text-anchor="middle">{label}</text></g>'''

def doc(x, y, label, s=1.0, opacity=1):
    return f'''<g transform="translate({x},{y}) scale({s})" opacity="{opacity}">
<path d="M8 0 h28 l12 12 v40 a3 3 0 0 1 -3 3 h-37 a3 3 0 0 1 -3 -3 v-49 a3 3 0 0 1 3 -3 z" fill="#fff" stroke="#334155" stroke-width="2"/>
<path d="M36 0 v12 h12" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="11" y="20" width="26" height="12" rx="2" fill="{R}"/><text x="24" y="29.5" font-size="8" font-weight="800" fill="#fff" text-anchor="middle">PDF</text>
<path d="M12 39 h24 M12 45 h18" stroke="#94a3b8" stroke-width="2"/>
<text x="24" y="70" font-size="11" font-weight="700" fill="{INK}" text-anchor="middle">{label}</text></g>'''

def burst(x, y, txt, col=O):
    return f'''<g transform="translate({x},{y})">
<path d="M0 -26 L7 -11 L23 -16 L14 -2 L26 8 L10 10 L8 26 L-2 14 L-14 24 L-12 8 L-27 4 L-14 -5 L-21 -19 L-6 -13 Z" fill="{col}" stroke="#b45309" stroke-width="1.5"/>
<text x="0" y="6" font-size="16" font-weight="900" fill="#fff" text-anchor="middle">{txt}</text></g>'''

def svg(vb, body):
    return f'<svg viewBox="{vb}" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">{body}</svg>'

# ---------- RECTO ----------
DBL_RHYTHM = svg("0 0 250 145", f'''
{mouse(6, 6, 1.0, "left")}
<g transform="scale(1.25)">{burst(108, 36, "1")}{burst(162, 36, "2")}</g>
<path d="M112 98 h102" stroke="{INK}" stroke-width="2.5"/><path d="M112 91 v14 M214 91 v14" stroke="{INK}" stroke-width="2.5"/>
<text x="163" y="126" font-size="17" font-weight="900" fill="{INK}" text-anchor="middle">très vite !</text>''')

ONE_CLICK = svg("0 0 200 130", f'''
<rect x="2" y="2" width="196" height="126" rx="12" fill="#f1f5f9" stroke="#cbd5e1"/>
{folder(70, 26, "Photos", 1.0, sel=True)}{cursor(118, 58)}
<text x="100" y="120" font-size="15" font-weight="900" fill="#2563eb" text-anchor="middle">en bleu</text>''')

TWO_CLICK = svg("0 0 200 130", f'''
<rect x="2" y="2" width="196" height="126" rx="12" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<rect x="2" y="2" width="196" height="24" rx="12" fill="#e2e8f0"/><rect x="2" y="16" width="196" height="10" fill="#e2e8f0"/>
<text x="14" y="19" font-size="11" font-weight="800" fill="{INK}">📁 Photos</text>
<text x="186" y="19" font-size="12" font-weight="800" fill="{MUTE}" text-anchor="end">✕</text>
<g fill="#93c5fd" stroke="#2563eb" stroke-width="1.5">
<rect x="16" y="38" width="46" height="34" rx="4"/><rect x="77" y="38" width="46" height="34" rx="4"/><rect x="138" y="38" width="46" height="34" rx="4"/></g>
<g fill="#16a34a" opacity=".8"><path d="M20 68 l12 -14 l10 10 l6 -6 l10 10 z"/><path d="M81 68 l12 -14 l10 10 l6 -6 l10 10 z"/><path d="M142 68 l12 -14 l10 10 l6 -6 l10 10 z"/></g>
<text x="100" y="108" font-size="15" font-weight="900" fill="{G}" text-anchor="middle">ouvert !</text>''')

WEB_ONE = svg("0 0 200 130", f'''
<rect x="2" y="2" width="196" height="122" rx="12" fill="#fff" stroke="#94a3b8" stroke-width="1.5"/>
<rect x="2" y="2" width="196" height="22" rx="12" fill="#e2e8f0"/><rect x="2" y="14" width="196" height="10" fill="#e2e8f0"/>
<rect x="30" y="7" width="140" height="12" rx="6" fill="#fff"/>
<rect x="40" y="38" width="120" height="30" rx="8" fill="{C}"/>
<text x="100" y="58" font-size="12.5" font-weight="800" fill="#fff" text-anchor="middle">Valider</text>
{cursor(130, 54)}
<text x="100" y="108" font-size="22" font-weight="900" fill="{O}" text-anchor="middle">1 clic</text>''')

def stepframe(n, body, cap):
    return svg("0 0 200 150", f'''<rect x="2" y="2" width="196" height="146" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>
<circle cx="22" cy="22" r="14" fill="{C}"/><text x="22" y="27.5" font-size="15" font-weight="900" fill="#fff" text-anchor="middle">{n}</text>
{body}<text x="100" y="140" font-size="13.5" font-weight="900" fill="{INK}" text-anchor="middle">{cap}</text>''')

DRAG1 = stepframe(1, f'''{doc(28, 40, "lettre.pdf", 0.95)}{folder(122, 52, "Courrier", 0.95)}{cursor(52, 64)}
{mouse(156, 8, 0.3, "left", pressed=True)}''', "J'appuie et je garde…")
DRAG2 = stepframe(2, f'''{doc(28, 40, "", 0.95, opacity=.25)}{folder(122, 52, "Courrier", 0.95)}
<path d="M58 60 C80 34 100 34 112 52" fill="none" stroke="{O}" stroke-width="3" stroke-dasharray="6 4"/><path d="M106 44 l8 9 l-11 2 z" fill="{O}"/>
{doc(74, 30, "", 0.8)}{cursor(98, 50)}
{mouse(156, 8, 0.3, "left", pressed=True)}''', "…je déplace doucement…")
DRAG3 = stepframe(3, f'''{folder(122, 52, "Courrier", 0.95, fill="#86efac", sel=False)}
<rect x="112" y="44" width="78" height="70" rx="10" fill="none" stroke="{G}" stroke-width="3"/>
{doc(130, 40, "", 0.7)}{cursor(156, 66)}
<path d="M30 82 l14 14 l26 -30" fill="none" stroke="{G}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>''', "…je lâche sur le dossier")

KEYS = svg("0 0 150 52", f'''
<rect x="2" y="4" width="62" height="42" rx="8" fill="#fff" stroke="#334155" stroke-width="2.5"/><rect x="2" y="40" width="62" height="6" rx="3" fill="#cbd5e1"/>
<text x="33" y="31" font-size="16" font-weight="900" fill="{INK}" text-anchor="middle">Ctrl</text>
<text x="80" y="33" font-size="20" font-weight="900" fill="{C}" text-anchor="middle">+</text>
<rect x="96" y="4" width="48" height="42" rx="8" fill="#fff" stroke="#334155" stroke-width="2.5"/><rect x="96" y="40" width="48" height="6" rx="3" fill="#cbd5e1"/>
<text x="120" y="32" font-size="19" font-weight="900" fill="{INK}" text-anchor="middle">Z</text>''')

# ---------- VERSO ----------
def page_lines(x, y, offset):
    lines = ''.join(f'<rect x="{x+12}" y="{y+16+i*13+offset}" width="{70 - (i%3)*14}" height="6" rx="3" fill="#94a3b8"/>' for i in range(6))
    return f'''<g><rect x="{x}" y="{y}" width="104" height="96" rx="8" fill="#fff" stroke="#334155" stroke-width="2"/>
<clipPath id="c{x}{offset}"><rect x="{x+2}" y="{y+2}" width="86" height="92"/></clipPath><g clip-path="url(#c{x}{offset})">{lines}</g>
<rect x="{x+92}" y="{y+6}" width="6" height="84" rx="3" fill="#e2e8f0"/><rect x="{x+92}" y="{y+(46 if offset<0 else 8)}" width="6" height="36" rx="3" fill="{C}"/></g>'''

WHEEL_DOWN = svg("0 0 260 146", f'''
{mouse(14, 10, 0.95, "wheel")}
<path d="M110 22 C122 40 122 64 110 82" fill="none" stroke="{O}" stroke-width="4"/><path d="M102 78 l9 9 l4 -12 z" fill="{O}"/>

{page_lines(140, 12, -30)}
<path d="M192 116 v18" stroke="{C}" stroke-width="4"/><path d="M184 128 l8 10 l8 -10 z" fill="{C}"/>
<text x="192" y="149" font-size="0">.</text>''')

WHEEL_UP = svg("0 0 260 146", f'''
{mouse(14, 10, 0.95, "wheel")}
<path d="M110 82 C122 64 122 40 110 22" fill="none" stroke="{O}" stroke-width="4"/><path d="M102 26 l9 -9 l4 12 z" fill="{O}"/>

{page_lines(140, 30, 0)}
<path d="M192 26 v-18" stroke="{C}" stroke-width="4"/><path d="M184 14 l8 -10 l8 10 z" fill="{C}"/>''')

TARGET = svg("0 0 300 150", f'''
<rect x="2" y="2" width="296" height="146" rx="12" fill="#fff" stroke="#94a3b8" stroke-width="1.5"/>
<text x="16" y="26" font-size="12" font-weight="800" fill="{INK}">La page</text>
{''.join(f'<rect x="16" y="{38+i*16}" width="{110-(i%3)*20}" height="7" rx="3" fill="#cbd5e1"/>' for i in range(6))}
<rect x="160" y="16" width="124" height="118" rx="8" fill="#eff6ff" stroke="{O}" stroke-width="3"/>
<text x="172" y="36" font-size="11.5" font-weight="800" fill="{C}">Une liste</text>
{''.join(f'<rect x="172" y="{46+i*16}" width="84" height="10" rx="3" fill="#bfdbfe"/>' for i in range(5))}
<rect x="268" y="44" width="6" height="80" rx="3" fill="#dbeafe"/><rect x="268" y="60" width="6" height="30" rx="3" fill="{C}"/>
{cursor(220, 78, 1.1)}''')

def laptop(body):
    return f'''<rect x="10" y="8" width="240" height="132" rx="14" fill="#e2e8f0" stroke="#64748b" stroke-width="2"/>
<rect x="70" y="30" width="120" height="88" rx="10" fill="#f8fafc" stroke="#334155" stroke-width="2"/>{body}'''

PAD_SCROLL = svg("58 22 144 104", laptop(f'''
<ellipse cx="114" cy="74" rx="11" ry="14" fill="#fde68a" stroke="#b45309" stroke-width="2"/>
<ellipse cx="144" cy="74" rx="11" ry="14" fill="#fde68a" stroke="#b45309" stroke-width="2"/>
<path d="M129 38 v18 M129 92 v18" stroke="{O}" stroke-width="3.5"/><path d="M123 44 l6 -8 l6 8 z M123 104 l6 8 l6 -8 z" fill="{O}"/>'''))

PAD_RIGHT = svg("58 22 144 104", laptop(f'''
<path d="M70 96 h120" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4 3"/><path d="M130 96 v22" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4 3"/>
<path d="M130 96 h60 v12 a10 10 0 0 1 -10 10 h-50 z" fill="{O}" opacity=".9"/>
<text x="160" y="111" font-size="9.5" font-weight="900" fill="#fff" text-anchor="middle">clic droit</text>'''))

def mini(kind):
    if kind == "one": b = f'{mouse(6, 4, 0.34, "left")}<text x="44" y="30" font-size="16" font-weight="900" fill="{O}">×1</text>'
    elif kind == "two": b = f'{mouse(6, 4, 0.34, "left")}<text x="44" y="30" font-size="16" font-weight="900" fill="{O}">×2</text>'
    elif kind == "drag": b = f'{mouse(6, 4, 0.34, "left", True)}<path d="M40 24 h22" stroke="{O}" stroke-width="3.5"/><path d="M58 18 l8 6 l-8 6 z" fill="{O}"/>'
    else: b = f'{mouse(6, 4, 0.34, "wheel")}<path d="M50 10 v28" stroke="{O}" stroke-width="3.5"/><path d="M44 14 l6 -8 l6 8 z M44 34 l6 8 l6 -8 z" fill="{O}"/>'
    return svg("0 0 72 50", b)

RECAP = [
 ("one", "1 clic", "Sélectionner un objet. Sur Internet : ouvrir un lien, appuyer sur un bouton."),
 ("two", "Double-clic", "Ouvrir un dossier, un fichier ou un logiciel, sur l'ordinateur."),
 ("drag", "Glisser-déposer", "Déplacer, ranger un fichier dans un dossier."),
 ("wheel", "Molette", "Faire défiler la page vers le bas ou vers le haut."),
]

CSS = f"""
@page {{ size: A4; margin: 8mm 11mm; }}
* {{ box-sizing: border-box; }}
body {{ margin:0; font-family: system-ui,-apple-system,'Segoe UI',Roboto,sans-serif; color:{INK}; font-size:12.5pt; }}
.page + .page {{ break-before: page; }}
.band {{ border-radius:18px; padding:13px 22px; color:#fff; background:linear-gradient(120deg,#2b4fc4,{D}); }}
.band .kick {{ font-size:10pt; letter-spacing:.16em; text-transform:uppercase; font-weight:800; opacity:.9; }}
.band h1 {{ font-size:26pt; font-weight:900; margin:5px 0 4px; line-height:1.05; }}
.band p {{ font-size:13pt; margin:0; opacity:.95; line-height:1.35; }}
.sec {{ margin-top:10px; border:2px solid #c7d2fe; border-radius:18px; background:#f8faff; padding:10px 14px 12px; break-inside:avoid; }}
.sec h2 {{ display:flex; align-items:center; gap:10px; font-size:17pt; font-weight:900; color:{D}; margin:0 0 6px; }}
.sec h2 .n {{ background:{C}; color:#fff; border-radius:999px; font-size:11pt; padding:3px 11px; letter-spacing:.06em; }}
.lead {{ font-size:12.5pt; margin:0 0 8px; line-height:1.4; }}
.row {{ display:flex; gap:10px; align-items:stretch; }}
.cell {{ flex:1; background:#fff; border:2px solid #e2e8f0; border-radius:14px; padding:8px; }}
.cell svg {{ width:100%; height:auto; display:block; }}
.cell.hz {{ display:flex; gap:10px; align-items:center; }} .cell.hz .pic {{ flex:0 0 120px; }}
.cell.wh svg {{ max-height:92px; }}
.cell .t {{ font-size:12.5pt; font-weight:900; margin:6px 2px 2px; }}
.cell .d {{ font-size:11.5pt; margin:0 2px; line-height:1.35; color:#1e293b; }}
.tag {{ display:inline-block; border-radius:8px; padding:1px 8px; font-weight:900; font-size:11pt; color:#fff; }}
.hint {{ display:flex; align-items:center; gap:12px; margin-top:8px; background:#fff7ed; border:2px solid #fed7aa; border-radius:14px; padding:6px 12px; font-size:12pt; line-height:1.35; }}
.hint svg {{ flex:0 0 130px; width:130px; height:auto; display:block; }} .hint div svg {{ width:100%; }}
.hint b {{ color:#9a3412; }}
.recap {{ width:100%; border-collapse:separate; border-spacing:0 4px; }}
.recap td {{ background:#fff; border-top:2px solid #e2e8f0; border-bottom:2px solid #e2e8f0; padding:1px 10px; font-size:12pt; line-height:1.3; }}
.recap td:first-child {{ border-left:2px solid #e2e8f0; border-radius:12px 0 0 12px; width:86px; }}
.recap td:last-child {{ border-right:2px solid #e2e8f0; border-radius:0 12px 12px 0; }}
.recap td.g {{ font-weight:900; color:{D}; width:140px; font-size:13pt; }}
.recap svg {{ width:52px; height:auto; display:block; }}
.keep {{ margin-top:8px; border-radius:18px; padding:10px 18px; color:#fff; background:linear-gradient(120deg,{G},#065f46); }}
.keep .t {{ font-size:16pt; font-weight:900; }} .keep .d {{ font-size:12.5pt; margin-top:3px; }}
footer {{ margin-top:10px; font-size:9.5pt; color:#64748b; border-top:2px solid #e2e8f0; padding-top:6px; display:flex; justify-content:space-between; text-transform:uppercase; letter-spacing:.08em; font-weight:700; }}
"""

def foot(): return '<footer><span><b>On a le droit de se tromper</b></span><span>Médiathèque La Tour Maubourg</span></footer>'

def page1():
    return f'''<div class="page">
<div class="band"><div class="kick">Fiche mémo · Souris et clavier · Séance 2 / 3 · Recto</div>
<h1>Double-clic et glisser-déposer</h1><p>Ce n'est pas une question de force : c'est le rythme. On va doucement, et on peut toujours recommencer.</p></div>

<div class="sec"><h2><span class="n">GESTE 1</span> Le double-clic : « toc-toc ! »</h2>
<div class="row">
<div class="cell" style="flex:1.25">{DBL_RHYTHM}<div class="t">Comment faire ?</div><div class="d">J'appuie <b>deux fois très vite</b> sur le bouton <b>gauche</b> (en orange). Entre les deux clics, je ne bouge pas la souris.</div></div>
<div class="cell">{ONE_CLICK}<div class="t"><span class="tag" style="background:#2563eb">1 clic</span> je sélectionne</div><div class="d">L'objet devient bleu : il est choisi, mais pas encore ouvert.</div></div>
<div class="cell">{TWO_CLICK}<div class="t"><span class="tag" style="background:{G}">2 clics</span> j'ouvre</div><div class="d">Un dossier, un fichier, un logiciel : on voit ce qu'il y a dedans.</div></div>
</div>
<div class="hint"><div style="flex:0 0 140px">{WEB_ONE}</div><div><b>Attention, sur Internet : un seul clic !</b><br>Un double-clic peut ouvrir deux fois la page… ou valider deux fois un paiement. Je clique une fois, puis j'attends que la page change.</div></div>
</div>

<div class="sec"><h2><span class="n">GESTE 2</span> Le glisser-déposer</h2>
<p class="lead">Pour <b>déplacer</b> quelque chose, par exemple ranger une lettre dans un dossier. Le doigt reste appuyé pendant tout le trajet.</p>
<div class="row"><div class="cell">{DRAG1}</div><div class="cell">{DRAG2}</div><div class="cell">{DRAG3}</div></div>
<div class="hint">{KEYS}<div><b>Lâché au mauvais endroit ?</b> Pas de panique. J'appuie sur <b>Ctrl</b>, je le garde, puis j'appuie sur <b>Z</b> : ça annule. Ou je recommence, tout simplement.</div></div>
</div>
{foot()}</div>'''

def page2():
    rows = ''.join(f'<tr><td>{mini(k)}</td><td class="g">{g}</td><td>{d}</td></tr>' for k, g, d in RECAP)
    return f'''<div class="page">
<div class="band"><div class="kick">Fiche mémo · Souris et clavier · Séance 2 / 3 · Verso</div>
<h1>La molette, et sur un portable</h1><p>Pour lire la suite d'une page, et les gestes à garder près de soi.</p></div>

<div class="sec"><h2><span class="n">GESTE 3</span> La molette : la petite roue</h2>
<div class="row">
<div class="cell wh">{WHEEL_DOWN}<div class="t">⬇ Je la tourne vers moi</div><div class="d">La page <b>descend</b> : je lis la suite.</div></div>
<div class="cell wh">{WHEEL_UP}<div class="t">⬆ Je la tourne vers l'écran</div><div class="d">La page <b>remonte</b>.</div></div>
</div>
<div class="hint" style="background:#eff6ff;border-color:#bfdbfe"><div style="flex:0 0 200px">{TARGET}</div><div><b style="color:{D}">La flèche d'abord !</b><br>Je pose la flèche <b>sur ce que je veux faire défiler</b> : la page, une liste, un menu. C'est ce qui est sous la flèche qui bouge.</div></div></div>

<div class="sec"><h2><span class="n">PORTABLE</span> Sans souris : le pavé tactile</h2>
<div class="row">
<div class="cell hz"><div class="pic">{PAD_SCROLL}</div><div><div class="t">Faire défiler</div><div class="d"><b>Deux doigts</b> posés sur le pavé : je les glisse vers le haut ou vers le bas.</div></div></div>
<div class="cell hz"><div class="pic">{PAD_RIGHT}</div><div><div class="t">Le clic droit</div><div class="d">J'appuie <b>en bas à droite</b> du pavé.</div></div></div>
</div></div>

<div class="sec"><h2><span class="n">À GARDER</span> Quel geste pour quoi ?</h2>
<table class="recap">{rows}</table></div>

<div class="keep"><div class="t">Un clic sélectionne, un double-clic ouvre.</div><div class="d">Le double-clic, c'est sur l'ordinateur. Sur Internet, un seul clic suffit.</div></div>
{foot()}</div>'''

HTML = f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{page1()}{page2()}</body></html>'
if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(OUT, "souris-clavier-seance-2.pdf")
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        pg.set_content(HTML, wait_until="load")
        pg.pdf(path=out, format="A4", print_background=True, prefer_css_page_size=True)
        b.close()
    print("ok", out)
