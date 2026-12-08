import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '/tmp/claude-0/-home-claude/5c7e3275-da02-5035-9d98-3a8709b534a1/scratchpad/gen')
from playwright.sync_api import sync_playwright
OUT = "/home/claude/numerique-administratif/fiches"
C = "#1d4ed8"; D = "#1e3a8a"; G = "#15803d"; R = "#b91c1c"

FRAME = '''<rect x="3" y="3" width="294" height="160" rx="12" fill="#ffffff" stroke="#94a3b8" stroke-width="1.5"/>
<rect x="3" y="3" width="294" height="28" rx="12" fill="#e2e8f0"/><rect x="3" y="19" width="294" height="12" fill="#e2e8f0"/>
<circle cx="17" cy="17" r="4" fill="#f87171"/><circle cx="29" cy="17" r="4" fill="#fbbf24"/><circle cx="41" cy="17" r="4" fill="#4ade80"/>
<rect x="58" y="9" width="232" height="16" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="68" y="21" font-size="9.5" fill="#475569" font-family="system-ui,sans-serif">%s</text>'''

def svg(addr, body):
    return f'<svg viewBox="0 0 300 166" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">{FRAME % addr}{body}</svg>'

SVG1 = svg("www.votre-service.fr", f'''
<text x="20" y="54" font-size="13" font-weight="700" fill="#0f172a">Bienvenue</text>
<rect x="20" y="66" width="262" height="34" rx="8" fill="{C}"/>
<text x="151" y="88" font-size="12.5" font-weight="700" fill="#ffffff" text-anchor="middle">S'identifier avec FranceConnect</text>
<rect x="14" y="60" width="274" height="46" rx="12" fill="none" stroke="#f59e0b" stroke-width="2.5" stroke-dasharray="6 4"/>
<text x="20" y="130" font-size="11" fill="#475569">Touchez ou cliquez sur ce bouton. Rien n'est envoyé.</text>''')

SVG2 = svg("www.votre-service.fr", f'''
<text x="20" y="52" font-size="12" font-weight="700" fill="#0f172a">Choisissez votre service</text>
<rect x="20" y="62" width="262" height="30" rx="8" fill="#eff6ff" stroke="{C}" stroke-width="2"/>
<text x="32" y="82" font-size="11.5" font-weight="700" fill="{D}">L'Assurance Maladie (Ameli)</text>
<circle cx="268" cy="77" r="8" fill="{G}"/><path d="M264 77l3 3 5-6" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/>
<rect x="20" y="100" width="262" height="30" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="32" y="120" font-size="11.5" fill="#334155">impots.gouv.fr</text>
<text x="20" y="150" font-size="11" fill="#475569">Un compte déjà ouvert ? Choisissez-le.</text>''')

SVG3 = svg("ameli.fr (exemple de service)", f'''
<text x="20" y="50" font-size="12" font-weight="700" fill="#0f172a">Connectez-vous</text>
<text x="20" y="64" font-size="10" fill="#475569">Numéro de sécurité sociale</text>
<rect x="20" y="68" width="262" height="22" rx="6" fill="#ffffff" stroke="#94a3b8"/>
<text x="28" y="83" font-size="10.5" fill="#64748b">votre numéro</text>
<text x="20" y="104" font-size="10" fill="#475569">Code confidentiel</text>
<rect x="20" y="108" width="262" height="22" rx="6" fill="#ffffff" stroke="#94a3b8"/>
<text x="28" y="123" font-size="13" fill="#0f172a" letter-spacing="3">••••••</text>
<rect x="20" y="138" width="262" height="20" rx="6" fill="{C}"/>
<text x="151" y="152" font-size="10.5" font-weight="700" fill="#fff" text-anchor="middle">Me connecter</text>''')

SVG4 = svg("www.votre-service.fr", f'''
<text x="20" y="50" font-size="12" font-weight="700" fill="#0f172a">Vos informations sont prêtes</text>
<rect x="20" y="62" width="262" height="30" rx="8" fill="#f0fdf4" stroke="{G}"/>
<text x="32" y="81" font-size="10.5" fill="#14532d">Nom, prénom, date de naissance</text>
<rect x="20" y="104" width="262" height="30" rx="8" fill="{G}"/>
<text x="151" y="124" font-size="11.5" font-weight="700" fill="#fff" text-anchor="middle">Continuer sur votre espace</text>
<path d="M151 140 l-6 -7 h12 z" fill="{G}"/>''')

SVG5 = svg("www.votre-service.fr", f'''
<circle cx="150" cy="78" r="34" fill="{G}"/>
<path d="M134 78 l11 11 l21 -22" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
<text x="150" y="134" font-size="14" font-weight="800" fill="#14532d" text-anchor="middle">C'est fini !</text>
<text x="150" y="153" font-size="11.5" fill="#334155" text-anchor="middle">Vous êtes connecté(e).</text>''')

SVG_ADDR = f'''<svg viewBox="0 0 300 170" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">
<text x="4" y="22" font-size="12" font-weight="800" fill="{G}">✔ Le bon site</text>
<rect x="4" y="30" width="292" height="50" rx="10" fill="#f0fdf4" stroke="{G}" stroke-width="2"/>
<rect x="16" y="46" width="268" height="22" rx="11" fill="#fff" stroke="#86efac"/>
<text x="26" y="61" font-size="13" font-weight="700" fill="#14532d">🔒 franceconnect.gouv.fr</text>
<text x="4" y="104" font-size="12" font-weight="800" fill="{R}">✖ Un faux site</text>
<rect x="4" y="112" width="292" height="50" rx="10" fill="#fef2f2" stroke="{R}" stroke-width="2"/>
<rect x="16" y="128" width="268" height="22" rx="11" fill="#fff" stroke="#fca5a5"/>
<text x="26" y="143" font-size="13" font-weight="700" fill="#7f1d1d">franceconnect-gouv-verif.com</text>
</svg>'''

SVG_LOGOUT = f'''<svg viewBox="0 0 300 170" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">
<rect x="4" y="4" width="292" height="162" rx="12" fill="#ffffff" stroke="#94a3b8" stroke-width="1.5"/>
<text x="20" y="30" font-size="12" font-weight="700" fill="#0f172a">Mon compte</text>
<rect x="20" y="40" width="262" height="26" rx="6" fill="#f8fafc" stroke="#e2e8f0"/><text x="30" y="57" font-size="11" fill="#334155">Mes informations</text>
<rect x="20" y="70" width="262" height="26" rx="6" fill="#f8fafc" stroke="#e2e8f0"/><text x="30" y="87" font-size="11" fill="#334155">Mes documents</text>
<rect x="20" y="100" width="262" height="30" rx="6" fill="#fef2f2" stroke="{R}" stroke-width="2"/>
<text x="30" y="120" font-size="11.5" font-weight="700" fill="{R}">⏻ Se déconnecter</text>
<circle cx="268" cy="115" r="16" fill="none" stroke="#f59e0b" stroke-width="3"/>
</svg>'''

SVG_PHONE = f'''<svg viewBox="0 0 300 170" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">
<rect x="96" y="8" width="108" height="154" rx="18" fill="#1e293b"/>
<rect x="104" y="22" width="92" height="126" rx="6" fill="#f8fafc"/>
<text x="150" y="48" font-size="9" font-weight="700" fill="#0f172a" text-anchor="middle">Appel reçu</text>
<text x="150" y="66" font-size="8.5" fill="#475569" text-anchor="middle">« FranceConnect »</text>
<circle cx="150" cy="96" r="16" fill="{R}"/><path d="M142 88 l16 16 M158 88 l-16 16" stroke="#fff" stroke-width="3" stroke-linecap="round"/>
<text x="150" y="128" font-size="8.5" font-weight="700" fill="{R}" text-anchor="middle">Raccrochez</text>
<text x="150" y="142" font-size="7" fill="#475569" text-anchor="middle">puis rappelez</text>
</svg>'''

STEPS = [
 ("1", "Repérez le bouton sur le site public", "Il porte ce nom : « S'identifier avec FranceConnect ». Cliquez dessus. À ce moment, vous ne donnez encore rien.", SVG1),
 ("2", "Choisissez votre service", "Une liste de services apparaît. Choisissez celui où vous avez déjà un compte, par exemple l'Assurance Maladie (Ameli) ou impots.gouv.fr.", SVG2),
 ("3", "Connectez-vous comme d'habitude", "Vous tapez votre numéro et votre code confidentiel sur le site de ce service. Puis « Me connecter ».", SVG3),
 ("4", "Continuez sur votre espace", "Le service vous montre les informations qu'il va récupérer. Cliquez sur « Continuer ».", SVG4),
 ("5", "C'est fini : vous êtes connecté(e)", "Le message « C'est fini ! Vous êtes connecté. » s'affiche. Vous pouvez maintenant faire votre démarche.", SVG5),
]

CSS = f"""
@page {{ size: A4; margin: 8mm 11mm; }}
* {{ box-sizing: border-box; }}
body {{ margin:0; font-family: system-ui,-apple-system,'Segoe UI',Roboto,sans-serif; color:#1e293b; font-size:13pt; }}
.page {{ break-inside: avoid; }} .page + .page {{ break-before: page; }}
.band {{ border-radius:18px; padding:14px 22px; color:#fff; background:linear-gradient(120deg,{C},{D}); position:relative; overflow:hidden; }}
.band .kick {{ font-size:10.5pt; letter-spacing:.16em; text-transform:uppercase; font-weight:800; opacity:.9; }}
.band h1 {{ font-size:28pt; font-weight:900; margin:6px 0 6px; line-height:1.05; }}
.band p {{ font-size:14pt; margin:0; opacity:.95; line-height:1.35; }}
.step {{ display:flex; gap:14px; align-items:center; border:2px solid #bfdbfe; background:#f8fbff; border-radius:18px; padding:8px 14px; margin:7px 0; break-inside:avoid; }}
.num {{ flex:0 0 46px; height:46px; border-radius:50%; background:{C}; color:#fff; font-weight:900; font-size:20pt; display:flex; align-items:center; justify-content:center; box-shadow:0 3px 0 rgba(0,0,0,.12); }}
.txt {{ flex:1; }}
.txt h2 {{ font-size:15pt; font-weight:900; color:{D}; margin:0 0 4px; line-height:1.2; }}
.txt p {{ font-size:12.5pt; margin:0; line-height:1.35; color:#0f172a; }}
.pic {{ flex:0 0 250px; }} .pic svg {{ width:250px; height:auto; display:block; }}
.label {{ display:inline-block; font-size:10.5pt; letter-spacing:.12em; text-transform:uppercase; font-weight:900; color:#fff; background:{C}; border-radius:999px; padding:4px 12px; margin:14px 0 6px; }}
.grid {{ display:grid; grid-template-columns:1fr 1fr; gap:12px; }}
.card {{ border-radius:16px; padding:14px; border:2px solid #e2e8f0; background:#fff; break-inside:avoid; }}
.card h2 {{ font-size:15pt; font-weight:900; margin:0 0 4px; color:#0f172a; }}
.card p {{ font-size:12.5pt; margin:4px 0 0; line-height:1.4; }}
.card svg {{ width:100%; height:auto; display:block; margin-bottom:6px; }}
.keep {{ margin-top:14px; border-radius:18px; padding:16px 18px; color:#fff; background:linear-gradient(120deg,{G},#065f46); }}
.keep .t {{ font-size:17pt; font-weight:900; }} .keep .d {{ font-size:13pt; margin-top:4px; }}
footer {{ margin-top:12px; font-size:9.5pt; color:#64748b; border-top:2px solid #e2e8f0; padding-top:6px; display:flex; justify-content:space-between; text-transform:uppercase; letter-spacing:.08em; font-weight:700; }}
"""

def page1():
    steps = ''.join(f'<div class="step"><div class="num">{n}</div><div class="txt"><h2>{t}</h2><p>{d}</p></div><div class="pic">{s}</div></div>' for n, t, d, s in STEPS)
    return f'''<div class="page">
<div class="band"><div class="kick">Fiche mémo · FranceConnect · Séance 2 / 3 · Recto</div><h1>Se connecter, pas à pas</h1>
<p>Cinq étapes. Vous ne faites que suivre les écrans, et vous pouvez vous arrêter à tout moment en fermant l'onglet.</p></div>
<div class="label">Le parcours</div>{steps}
<footer><span><b>Prenez votre temps</b></span><span>Médiathèque La Tour Maubourg</span></footer></div>'''

def page2():
    cards = [
     ("Reconnaître le bon site", "L'adresse finit par gouv.fr. Lisez-la en entier, de gauche à droite.", SVG_ADDR),
     ("Se déconnecter (exemple)", "Cherchez le bouton « Se déconnecter » : il est souvent dans le menu de votre compte. Sur un ordinateur qui n'est pas le vôtre, fermez ensuite le navigateur (la croix ✕ en haut à droite).", SVG_LOGOUT),
     ("Un appel « FranceConnect » ?", "Personne de FranceConnect ne vous appelle pour demander votre code. Raccrochez, puis rappelez vous-même.", SVG_PHONE),
     ("Le bouton n'apparaît pas ?", "Ce n'est pas forcément une erreur : tous les sites ne proposent pas FranceConnect. Passez par la démarche habituelle.", None),
    ]
    html_cards = ''
    for t, d, s in cards:
        pic = f'<div>{s}</div>' if s else ''
        html_cards += f'<div class="card">{pic}<h2>{t}</h2><p>{d}</p></div>'
    return f'''<div class="page">
<div class="band"><div class="kick">Fiche mémo · FranceConnect · Séance 2 / 3 · Verso</div><h1>Sécurité et sortie</h1>
<p>Trois réflexes à garder, et comment quitter le site proprement.</p></div>
<div class="label">Les réflexes</div><div class="grid">{html_cards}</div>
<div class="keep"><div class="t">Je ne valide jamais une demande que je n'ai pas faite.</div><div class="d">En cas de doute, je ferme tout et je rappelle moi-même le service par son numéro habituel.</div></div>
<footer><span><b>Prenez votre temps</b></span><span>Médiathèque La Tour Maubourg</span></footer></div>'''

HTML = f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{page1()}{page2()}</body></html>'
# Remplace le ✔/✖ et les icônes emoji par des caractères de police standard si besoin.
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.set_content(HTML, wait_until="load")
    pg.pdf(path=os.path.join(OUT, "franceconnect-seance-2.pdf"), format="A4", print_background=True, prefer_css_page_size=True)
    b.close()
print("ok")
