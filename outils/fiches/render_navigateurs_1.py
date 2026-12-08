from kit import *
from nw_draw import *

K = Kit("navigateurs")
C, D = K.C, K.D

# ---------- RECTO ----------
DOOR = svg("0 0 80 96", f'''{door(40, 48, 1.0)}''')
LIB = svg("0 0 96 96", f'''{person(34, 70, 1.4, C)}
{bubble(46, 6, 46, 36, text(69, 32, "?", 22, 900, C, "middle"))}''')
BOOKS = svg("0 0 110 96", f'''{book(28, 50, 0.9, "#dc2626")}{book(55, 50, 0.9, "#2563eb")}{book(82, 50, 0.9, G)}''')
NEQ = svg("0 0 150 74", f'''{door(30, 38, 0.7)}<text x="75" y="48" font-size="30" font-weight="900" fill="{R}" text-anchor="middle">≠</text>{person(120, 44, 1.0, C)}''')

W = nav_window(4, 4, 652, 242, ["Médiathèque", "Mairie"],
               "https://www.mediatheque-valbourg.fr", True, ["Mairie", "Météo"])
ZONES = f'''<rect x="9" y="6" width="374" height="29" rx="8" fill="none" stroke="{O}" stroke-width="3"/>{badge(1, 396, 20)}
<rect x="11" y="37" width="50" height="26" rx="7" fill="none" stroke="{O}" stroke-width="3"/>
<rect x="63" y="37" width="22" height="26" rx="7" fill="none" stroke="{O}" stroke-width="3"/>
<rect x="118" y="37" width="498" height="26" rx="13" fill="none" stroke="{O}" stroke-width="3"/>
<rect x="618" y="37" width="26" height="26" rx="8" fill="none" stroke="{O}" stroke-width="3"/>
<rect x="8" y="65" width="150" height="24" rx="7" fill="none" stroke="{O}" stroke-width="3"/>
{badge(2, 24, 36, r=9)}{badge(3, 87, 36, r=9)}{badge(4, 380, 37, r=9)}{badge(5, 650, 36, r=9)}{badge(6, 170, 77, r=9)}'''
CALL = [(1, "Les onglets", "Plusieurs sites ouverts.", "＋ en ouvre un, ✕ en ferme un."),
        (2, "← et →", "Page précédente,", "page suivante."),
        (3, "Actualiser", "Je recharge la page", "quand elle bloque."),
        (4, "La barre d'adresse", "Elle dit où je suis. C'est là", "que je tape une adresse."),
        (5, "L'étoile", "Je garde ce site", "dans mes favoris."),
        (6, "La barre de favoris", "Mes sites préférés,", "en un clic.")]
CONTENT = '<rect x="5" y="90" width="650" height="155" fill="#f8fafc"/>'
for k, (n, t, l1, l2) in enumerate(CALL):
    cx = 16 + (k % 3) * 216; cy = 96 + (k // 3) * 72
    CONTENT += f'<rect x="{cx}" y="{cy}" width="204" height="66" rx="10" fill="#fff" stroke="#e2e8f0" stroke-width="1.5"/>'
    CONTENT += badge(n, cx + 18, cy + 20) + text(cx + 36, cy + 24, t, 14.5, 900, D) + text(cx + 12, cy + 45, l1, 13, 600) + text(cx + 12, cy + 61, l2, 13, 600)
BROWSER = svg("0 0 660 250", W + CONTENT + ZONES)

TABS = svg("0 0 220 92", f'''<rect x="2" y="6" width="216" height="80" rx="10" fill="#e2e8f0"/>
<path d="M10 52 v-32 a7 7 0 0 1 7 -7 h76 a7 7 0 0 1 7 7 v32 z" fill="#fff" stroke="#94a3b8"/>{text(18, 40, "Mairie", 17, 900)}{xmark(87, 32, 5, R, 3)}
<path d="M106 52 v-32 a7 7 0 0 1 7 -7 h56 a7 7 0 0 1 7 7 v32 z" fill="#f1f5f9" stroke="#94a3b8"/>{text(114, 40, "Météo", 15, 700, MUTE)}
<circle cx="198" cy="32" r="15" fill="#fff" stroke="{O}" stroke-width="3.5"/>{plus(198, 32, 7, INK, 3)}
<rect x="2" y="52" width="216" height="34" fill="#fff"/>{mini_lines(14, 62, 2, 160, 12)}''')
FAV = svg("0 0 220 92", f'''<rect x="2" y="6" width="216" height="38" rx="19" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.5"/>
{text(16, 31, "mairie.fr", 16, 800)}<circle cx="194" cy="25" r="16" fill="#fff" stroke="{O}" stroke-width="3.5"/>{star(194, 25, 10, "#fde68a", "#b45309")}
<rect x="2" y="54" width="216" height="34" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>{star(22, 71, 8, "#fde68a", "#b45309")}{text(36, 77, "Mairie", 16, 900)}
{arrow(186, 44, 110, 66, O, 3, True)}''')
ONGLETS = K.sec("ONGLETS", "Onglets et favoris", K.row(
        K.cellhz(TABS, "Les onglets", "Comme des intercalaires. ＋ ou Ctrl + T : j'en ouvre un. ✕ : je le ferme.", 160),
        K.cellhz(FAV, "Les favoris", "Un marque-page : ☆ au bout de la barre d'adresse.", 160))
      + K.hint("", "Avant de cliquer sur une croix ✕, je lis le nom de l'onglet.", "La croix tout en haut à droite de l'écran ferme tout le navigateur.", tone="red"))

def leg(n, t, d):
    return K.cell("", f'{K.tag(str(n), O)} {t}', d)

recto = K.page(1, 3, "Recto", "Le navigateur, ma porte d'entrée",
    "J'ouvre la porte, je demande au bibliothécaire, il m'indique le bon livre.",
    K.sec("L'IMAGE", "Internet, c'est une immense bibliothèque", K.row(
        K.cellhz(DOOR, "Le navigateur", "C'est la porte. Chrome, Edge, Firefox, Safari.", 52),
        K.cellhz(LIB, "Le moteur de recherche", "C'est le bibliothécaire. Google, Bing, Qwant…", 60),
        K.cellhz(BOOKS, "Les sites", "Ce sont les livres que je viens lire.", 66))
      + K.hint(NEQ, "Google n'est pas Internet, et Chrome n'est pas Google !",
               "Chrome est la porte, Google le bibliothécaire : on peut changer l'un sans l'autre.", 100))
    + K.sec("LES BOUTONS", "Les boutons du navigateur",
        f'<div class="cell" style="padding:6px">{BROWSER}</div>')
    + ONGLETS,
    foot="Prenez votre temps")

# ---------- VERSO ----------
segs = [("www.", "#64748b", "souvent au début"), ("mairie-valbourg", C, "le nom du site"), (".fr", B, "l'extension"), ("/horaires", "#7c3aed", "la page")]
x = 40; body = '<rect x="20" y="8" width="620" height="44" rx="22" fill="#fff" stroke="#334155" stroke-width="2.5"/>'
tsp = ''; brackets = ''
for t, col, lab in segs:
    w = len(t) * 14.45
    tsp += f'<tspan fill="{col}">{t}</tspan>'
    brackets += f'<path d="M{x+3} 60 v8 h{w-6} v-8" fill="none" stroke="{col}" stroke-width="2.5"/>' + text(x + w / 2, 86, lab, 12.5, 800, col, "middle")
    x += w
ADDR = svg("0 0 660 94", body + f'<text x="40" y="38" font-size="24" font-weight="700" font-family="DejaVu Sans Mono,monospace">{tsp}</text>' + brackets)

def mini_bar(inner, hl=True):
    st = f'stroke="{O}" stroke-width="3"' if hl else 'stroke="#cbd5e1" stroke-width="1.5"'
    return f'''<rect x="6" y="10" width="188" height="60" rx="10" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1.5"/>
<rect x="16" y="26" width="168" height="28" rx="14" fill="#fff" {st}/>{inner}'''

STEP1 = svg("0 0 200 90", mini_bar(cursor(60, 36, 1.1)) + text(100, 86, "tout en haut", 14, 900, O, "middle"))
STEP2 = svg("0 0 200 90", mini_bar(text(28, 45, "mairie-valbourg.fr", 13.5, 800, INK) + '<rect x="160" y="32" width="2.5" height="17" fill="#000"/>', False) + text(100, 86, "lettre par lettre", 14, 900, O, "middle"))
STEP3 = svg("0 0 200 90", f'''<rect x="40" y="8" width="120" height="70" rx="12" fill="#fde68a" stroke="#b45309" stroke-width="3"/>
<rect x="40" y="70" width="120" height="8" rx="4" fill="#f59e0b"/>{text(100, 42, "Entrée", 20, 900, INK, "middle")}
<path d="M128 50 v8 h-50 m8 -7 l-8 7 l8 7" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>''')
KEY6 = svg("0 0 140 70", f'''<rect x="6" y="6" width="56" height="56" rx="9" fill="#fff" stroke="#334155" stroke-width="2.5"/>{text(34, 30, "-", 20, 900, O, "middle")}{text(34, 52, "6", 18, 900, INK, "middle")}
<rect x="78" y="6" width="56" height="56" rx="9" fill="#fff" stroke="#334155" stroke-width="2.5"/>{text(106, 30, ".", 26, 900, O, "middle")}{text(106, 52, ";", 18, 900, INK, "middle")}''')

def res_icon(kind):
    if kind == "site":
        return svg("0 0 72 50", globe(24, 25, 14, G) + arrow(42, 25, 66, 25, G, 3))
    return svg("0 0 72 50", magnifier(28, 22, 1.2, B))

mono = lambda t: f'<span style="font-family:DejaVu Sans Mono,monospace;font-size:11.5pt">{t}</span>'
recap_rows = [
    (res_icon("site"), mono("www.ameli.fr"), "<b>Va directement sur le site.</b>"),
    (res_icon("rech"), mono("horaires piscine valbourg"), "Lance une <b>recherche</b>."),
    (res_icon("rech"), mono("ameli"), "Lance une <b>recherche</b> : pas de point, donc pas une adresse."),
    (res_icon("rech"), mono("www.ameli fr"), "Une <b>recherche</b>… à cause de l'espace."),
]

verso = K.page(1, 3, "Verso", "Taper une adresse",
    "L'adresse d'un site, c'est comme l'adresse d'une maison : chaque lettre compte.",
    K.sec("ADRESSE", "Taper une adresse", f'<div class="cell" style="padding:6px">{ADDR}</div>'
        + '<div class="row" style="margin-top:8px">'
        + K.cell(STEP1, f"{K.tag('1', C)} Je clique dans la barre", "")
        + K.cell(STEP2, f"{K.tag('2', C)} Je tape l'adresse", "")
        + K.cell(STEP3, f"{K.tag('3', C)} J'appuie sur Entrée", "") + '</div>'
        + K.hint(KEY6, "Les règles : jamais d'espace, jamais d'accent, en minuscules.",
                 "Le tiret : touche 6. Le point : Maj + ; . Une lettre fausse, et le site est introuvable : pas de panique, je vérifie lettre par lettre.", 130))
    + K.sec("À GARDER", "Adresse… ou recherche ?", K.lead("La barre d'adresse sait faire les deux. Ce que je tape :") + K.recap(recap_rows) + '<style>.recap td.g{width:255px}</style>')
    + K.keep("Une adresse = des mots collés avec des points.", "Des mots séparés par des espaces = une recherche."),
    foot="Prenez votre temps")

K.render([recto, verso], "navigateurs-seance-1.pdf")
