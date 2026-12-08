from kit import *
from draw_cfc import *
K = Kit("franceconnect"); C = K.C

def door(x, y, label, col="#e0e7ff"):
    return f'''<rect x="{x}" y="{y}" width="76" height="44" rx="9" fill="{col}" stroke="{C}" stroke-width="2"/>
<text x="{x+38}" y="{y+27}" font-size="12" font-weight="800" fill="{INK}" text-anchor="middle">{label}</text>'''

DOORS = ["Ma mairie", "La CAF", "Ma retraite", "L'ANTS", "Ma formation"]
IDEA = svg("0 0 640 150", f'''
<rect x="2" y="2" width="226" height="146" rx="12" fill="#fef2f2" stroke="#fecaca" stroke-width="2"/>
{text(115, 26, "Avant", 15, 900, R, "middle")}
{''.join(key_icon(14 + (i % 2) * 104, 40 + (i // 2) * 34, 0.7, "#fca5a5") for i in range(5))}
{text(115, 142, "une clé par site", 12, 800, R, "middle")}
<rect x="242" y="2" width="396" height="146" rx="12" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="2"/>
{text(440, 26, "Avec FranceConnect", 15, 900, G, "middle")}
<rect x="254" y="48" width="114" height="66" rx="10" fill="#fff" stroke="{O}" stroke-width="3"/>{key_icon(272, 54, 0.9)}
{text(311, 98, "Mon compte", 12, 900, INK, "middle")}{text(311, 111, "impots, ameli…", 10.5, 700, MUTE, "middle")}
{''.join(f'<path d="M370 81 L{456} {46 + i*21}" stroke="{G}" stroke-width="2.5"/>' for i in range(5))}
{''.join(f'<rect x="458" y="{37 + i*21}" width="168" height="18" rx="6" fill="#fff" stroke="{G}" stroke-width="2"/><text x="472" y="{50 + i*21}" font-size="12" font-weight="800" fill="{INK}">{d}</text>{check(612, 46 + i*21, 7)}' for i, d in enumerate(DOORS))}''')

WHERE = svg("0 0 200 120", f'''{browser(2, 2, 196, 116, "www.votre-service.fr", lock=True)}
{text(14, 50, "Connexion", 12, 900, INK)}{fc_btn(14, 60, 172, h=36)}
<rect x="8" y="54" width="184" height="48" rx="10" fill="none" stroke="{O}" stroke-width="3" stroke-dasharray="6 4"/>{num(186, 108, 1, C)}''')
AFTER = svg("0 0 200 120", f'''{browser(2, 2, 196, 116, "", lock=False)}
<rect x="40" y="30" width="154" height="30" rx="15" fill="#fff" stroke="{O}" stroke-width="3"/>{lock(48, 36, 0.36)}
{text(66, 50, "franceconnect.gouv.fr", 11.5, 900, INK)}{magnifier(120, 88, 1.0)}{num(186, 108, 2, C)}''')
PLUS = svg("0 0 200 120", f'''<rect x="2" y="2" width="196" height="116" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>
{fc_btn(14, 18, 172, h=36)}{fc_btn(14, 66, 172, plus=True, h=36)}
<rect x="8" y="60" width="184" height="48" rx="10" fill="none" stroke="{O}" stroke-width="3" stroke-dasharray="6 4"/>{num(186, 108, 3, C)}''')

def mini(body): return svg("0 0 72 50", body)
RECAP = [
 (mini(f'<rect x="10" y="8" width="52" height="34" rx="7" fill="{C}"/>' + text(36, 31, "FC", 17, 900, "#fff", "middle")), "Le bouton", "« S'identifier avec FranceConnect », sur la page de connexion."),
 (mini(f'<rect x="2" y="12" width="68" height="26" rx="13" fill="#fff" stroke="{O}" stroke-width="2.5"/>' + text(36, 30, "gouv.fr", 14, 900, INK, "middle")), "L'adresse", "Après le clic, je vérifie : franceconnect.gouv.fr."),
 (mini(key_icon(2, 12, 0.95)), "Mon compte", "Un compte que j'ai déjà, à mon nom."),
 (mini(f'<rect x="10" y="8" width="52" height="34" rx="7" fill="{C}"/>' + text(36, 31, "FC+", 17, 900, "#fff", "middle")), "FranceConnect+", "La version renforcée, pour les démarches sensibles."),
]

recto = K.page(1, 3, "Recto", "Une seule clé pour l'État",
  "Un compte que j'ai déjà ouvre de nombreux sites publics.",
  K.sec("L'IDÉE", "FranceConnect, c'est quoi ?",
    K.cell(IDEA, "Avant : un compte et un mot de passe par site.", "Avec FranceConnect : un compte que j'ai déjà (impôts, ameli…) ouvre de nombreux sites publics.")) +
  K.sec("LE BOUTON", "Reconnaître le bouton FranceConnect",
    K.row(K.cell(WHERE, "Où ?", "Sur la page de connexion des sites publics : mairie, CAF, ANTS, retraite…"),
          K.cell(AFTER, "Après le clic", "L'adresse devient <b>franceconnect.gouv.fr</b> : je vérifie ce nom !"),
          K.cell(PLUS, "FranceConnect+", "La version renforcée, pour les démarches sensibles."))) +
  K.sec("À GARDER", "FranceConnect en 4 mots", K.recap(RECAP)))

# --- verso ---
def tile(icon, name, desc):
    return K.cellhz(svg("0 0 60 60", icon), name, desc, 48)

ACCOUNTS = [
 (f'<circle cx="30" cy="30" r="24" fill="#fde68a" stroke="#92400e" stroke-width="3"/>' + text(30, 40, "€", 28, 900, "#92400e", "middle"), "impots.gouv.fr", "le compte des impôts"),
 (f'<rect x="8" y="8" width="44" height="44" rx="10" fill="#dbeafe" stroke="{C}" stroke-width="3"/><path d="M30 18 v24 M18 30 h24" stroke="{C}" stroke-width="7" stroke-linecap="round"/>', "ameli", "l'Assurance Maladie"),
 (f'<path d="M30 54 V14" stroke="#92400e" stroke-width="3"/>' + ''.join(f'<ellipse cx="{30+dx}" cy="{18+i*9}" rx="5" ry="8" fill="#eab308" stroke="#92400e" stroke-width="1.5" transform="rotate({dx*4} {30+dx} {18+i*9})"/>' for i in range(4) for dx in (-6, 6)), "MSA", "la sécurité sociale agricole"),
 (phone(17, 2, 0.36, check(54, 70, 22)), "L'Identité Numérique La Poste", "validation sur le téléphone"),
 (id_card(2, 12, 0.62), "France Identité", "l'appli + la carte d'identité"),
 (lock(14, 4, 0.75, "#475569") + "", "TrustMe", "une autre identité numérique"),
]


FLOW = svg("0 0 640 120", f'''
<rect x="4" y="10" width="170" height="100" rx="12" fill="#fff" stroke="#cbd5e1" stroke-width="2"/>{num(24, 30, 1, C)}{fc_btn(20, 48, 140, h=36)}{cursor(144, 78)}
{arrow(180, 60, 210, 60, O)}
<rect x="216" y="10" width="230" height="100" rx="12" fill="#fff" stroke="#cbd5e1" stroke-width="2"/>{num(236, 30, 2, C)}
<rect x="228" y="48" width="206" height="34" rx="17" fill="#fff" stroke="{O}" stroke-width="3.5"/>{lock(238, 55, 0.42)}{text(260, 71, "franceconnect.gouv.fr", 14, 900, INK)}
{text(331, 102, "je lis le nom en entier", 12, 800, MUTE, "middle")}
{arrow(452, 60, 482, 60, O)}
<rect x="488" y="10" width="148" height="100" rx="12" fill="#fff" stroke="#cbd5e1" stroke-width="2"/>{num(508, 30, 3, C)}{key_icon(520, 50, 1.0)}
{text(562, 102, "je choisis mon compte", 11.5, 800, MUTE, "middle")}''')
grid = '<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px">' + ''.join(tile(i, n, d) for i, n, d in ACCOUNTS) + '</div>'
verso = K.page(1, 3, "Verso", "Quel compte choisir ?",
  "Je choisis un compte que j'ai déjà, à mon nom.",
  K.sec("LES COMPTES", "Ceux que FranceConnect propose", grid +
    '<div class="row" style="margin-top:10px">' +
    K.cellhz(svg("0 0 60 60", check(30, 30, 26)), "Celui que j'ai déjà", "Je déclare mes impôts en ligne ? <b>impots.gouv.fr</b>. J'ai un compte ameli ? <b>ameli</b>.", 56) +
    K.cellhz(svg("0 0 60 60", f'<circle cx="30" cy="30" r="26" fill="{O}"/><path d="M30 16 v28 M16 30 h28" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'), "Aucun compte ?", "J'en crée un d'abord (ameli, impots…). Il doit être <b>à mon nom</b>, avec mon état civil exact.", 56) + '</div>' +
    K.hint(svg("-30 -28 60 56", shield(0, 0, 1.0, G)), "Rien à créer, rien à payer", "FranceConnect est un service de l'État, gratuit. Il n'y a pas de « compte FranceConnect » à créer : j'utilise un compte que j'ai déjà.", w=56, tone="blue")) +
  K.sec("APRÈS LE CLIC", "Je vérifie l'adresse, puis je choisis", K.cell(FLOW)) +
  K.keep("Après le clic, je lis l'adresse : franceconnect.gouv.fr", "Je vérifie ce nom avant de choisir mon compte."))

K.render([recto, verso], "franceconnect-seance-1.pdf")
