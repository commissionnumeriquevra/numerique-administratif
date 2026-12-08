from kit import *
from nw_draw import *

K = Kit("navigateurs")
C, D = K.C, K.D
LINK = "#1a0dab"

# ---------- RECTO ----------
KEYWORDS = svg("0 0 660 132", f'''
{bubble(8, 8, 300, 82, text(22, 34, "« Bonjour, je voudrais savoir à quelle", 13, 600) + text(22, 53, "heure ouvre la piscine de Valbourg le", 13, 600) + text(22, 72, "dimanche s'il vous plaît »", 13, 600), fill="#fef2f2", stroke=R)}
{text(18, 124, "Trop long : les mots inutiles brouillent.", 13.5, 800, R)}
{arrow(318, 50, 352, 50, O, 4)}
<rect x="362" y="26" width="290" height="46" rx="23" fill="#fff" stroke="{O}" stroke-width="3"/>{magnifier(386, 47, 0.75, B)}
{text(406, 55, "horaires piscine Valbourg dimanche", 13.5, 800)}
{check(640, 26, 13)}
{text(368, 100, "Des mots-clés : c'est mieux !", 13.5, 800, G)}
{text(368, 124, "Accents, fautes : pas grave ici.", 13, 700, MUTE)}''')

def qicon(kind):
    if kind == "quoi":
        return svg("0 0 60 60", f'<circle cx="30" cy="30" r="24" fill="#dbeafe"/>' + text(30, 41, "?", 32, 900, B, "middle"))
    if kind == "ou":
        return svg("0 0 60 60", f'<path d="M30 54 C14 36 12 30 12 24 a18 18 0 0 1 36 0 c0 6 -2 12 -18 30 z" fill="{R}"/><circle cx="30" cy="24" r="7" fill="#fff"/>')
    return svg("0 0 60 60", f'''<rect x="8" y="12" width="44" height="40" rx="6" fill="#fff" stroke="#334155" stroke-width="2.5"/><rect x="8" y="12" width="44" height="12" rx="6" fill="{R}"/>
<path d="M18 8 v8 M42 8 v8" stroke="#334155" stroke-width="3" stroke-linecap="round"/>{text(30, 46, "dim", 13, 900, INK, "middle")}''')

# page de résultats
RW = nav_window(4, 4, 652, 286, ["Cherchetout"], "https://www.cherchetout.fr/recherche?q=pharmacie garde valbourg")
RES = f'''<rect x="5" y="64" width="650" height="224" fill="#fff"/>
{text(18, 91, "Cherchetout", 15, 900, B)}
<rect x="134" y="72" width="266" height="28" rx="14" fill="#fff" stroke="#94a3b8" stroke-width="1.5"/>{text(150, 91, "pharmacie garde valbourg", 13, 700)}
<rect x="14" y="110" width="400" height="80" rx="8" fill="#fffbeb"/>
{text(22, 128, "Sponsorisé", 12.5, 900, INK)}
{text(22, 146, "pharma-promo-valbourg.com", 12, 600, MUTE)}
{text(22, 166, "Pharmacie en ligne -30 % | Livraison 24 h", 14.5, 700, LINK)}
{text(22, 183, "Tous vos produits de pharmacie à prix réduits.", 12, 500, MUTE)}
{text(22, 216, "mairie-valbourg.fr", 13, 800, INK)}
{text(22, 233, "https://www.mairie-valbourg.fr › pharmacies-de-garde", 11.5, 500, MUTE)}
{text(22, 255, "Pharmacies de garde à Valbourg - Mairie", 14.5, 700, LINK)}
<path d="M22 258 h282" stroke="{LINK}" stroke-width="1"/>
{text(22, 276, "Le planning des pharmacies de garde le dimanche…", 12, 500, MUTE)}
<rect x="130" y="69" width="274" height="34" rx="17" fill="none" stroke="{O}" stroke-width="3"/>{badge(1, 412, 86)}
<rect x="16" y="114" width="84" height="20" rx="6" fill="none" stroke="{O}" stroke-width="3"/>{badge(2, 110, 124)}
<rect x="16" y="200" width="138" height="22" rx="6" fill="none" stroke="{O}" stroke-width="3"/>{badge(3, 164, 211)}
<rect x="16" y="238" width="300" height="24" rx="6" fill="none" stroke="{O}" stroke-width="3"/>{badge(4, 326, 250)}
{hand(250, 248, 0.9)}'''
CALL = [(1, "Ma recherche", "Je peux la corriger", "ici et relancer."),
        (2, "« Sponsorisé »", "= une publicité. Pas", "forcément la bonne réponse."),
        (3, "Le nom du site", "Je le lis en premier,", "AVANT le titre."),
        (4, "Le titre bleu", "Je clique dessus. La phrase", "dessous résume la page.")]
for k, (n, t, l1, l2) in enumerate(CALL):
    y = 72 + k * 57
    RES += f'<rect x="440" y="{y}" width="206" height="51" rx="9" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5"/>'
    RES += badge(n, 456, y + 15, r=10) + text(472, y + 20, t, 13.5, 900, D) + text(448, y + 36, l1, 11.5, 600) + text(448, y + 48, l2, 11.5, 600)
RESULTS = svg("0 0 660 294", RW + RES)

def tip(kind):
    if kind == "mots":
        b = f'<rect x="6" y="18" width="60" height="22" rx="11" fill="#fff" stroke="{O}" stroke-width="2.5"/>' + f'<path d="M50 6 l10 10 l-22 22 l-12 2 l2 -12 z" fill="{O}" stroke="#92400e" stroke-width="1.5" transform="translate(4,6)"/>'
    elif kind == "ville":
        b = f'<path d="M36 54 C20 36 18 30 18 24 a18 18 0 0 1 36 0 c0 6 -2 12 -18 30 z" fill="{R}"/><circle cx="36" cy="24" r="7" fill="#fff"/>'
    elif kind == "page":
        b = f'<rect x="16" y="8" width="40" height="46" rx="4" fill="#fff" stroke="#334155" stroke-width="2.5"/>' + text(36, 40, "2", 20, 900, B, "middle")
    else:
        b = person(36, 36, 1.2, C) + f'<path d="M50 14 l6 -8" stroke="{O}" stroke-width="3" stroke-linecap="round"/>'
    return svg("0 0 72 60", b).replace("<svg ", '<svg style="height:44px;width:auto;margin:0 auto" ', 1)

recto = K.page(2, 3, "Recto", "Bien chercher sur Internet",
    "Des mots-clés pour chercher, et je lis les résultats avant de cliquer.",
    K.sec("MOTS-CLÉS", "Parler au moteur : des mots-clés", f'<div class="cell" style="padding:6px">{KEYWORDS}</div>'
        + '<div class="row" style="margin-top:8px">'
        + K.cellhz(qicon("quoi"), "QUOI ?", "horaires, recette, pharmacie…", 44)
        + K.cellhz(qicon("ou"), "OÙ ?", "la ville, le quartier", 44)
        + K.cellhz(qicon("quand"), "QUAND ?", "dimanche, 2026… (si utile)", 44) + '</div>'
        )
    + K.sec("RÉSULTATS", "Lire une page de résultats", f'<div class="cell" style="padding:6px">{RESULTS}</div>')
    + K.sec("JE NE TROUVE PAS", "Je ne trouve pas ?", K.row(
        K.cell(tip("mots"), "Je change mes mots", "Plus simples : « carte grise »."),
        K.cell(tip("ville"), "J'ajoute la ville", "Sinon : toute la France."),
        K.cell(tip("page"), "Je reformule", "Les bons résultats sont en page 1."),
        K.cell(tip("aide"), "Je demande", "Médiathèque, France Services…"))),
    foot="Prenez votre temps")

# ---------- VERSO ----------
def card(site, title, lines, good):
    col = G if good else R; bg = "#f0fdf4" if good else "#fef2f2"
    head = "" if good else f'<rect x="14" y="14" width="86" height="20" rx="6" fill="#fde68a"/>' + text(22, 29, "Sponsorisé", 12, 900)
    sy = 52 if not good else 34
    body = text(18, sy, site, 13, 800, INK) + text(18, sy + 22, title, 14, 700, LINK)
    for i, (t, c, w) in enumerate(lines):
        body += text(18, sy + 46 + i * 20, t, 14, w, c)
    mark = check(274, 28, 16) if good else cross(274, 28, 16)
    return svg("0 0 300 130", f'<rect x="4" y="4" width="292" height="122" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.5"/>{head}{body}{mark}')

AD = card("passeport-express-valbourg.com", "« Votre passeport en 5 minutes »", [("49 € de « frais de service »", R, 900)], False)
OFF = card("ants.gouv.fr", "La même pré-demande", [("Gratuite", G, 900), ("Le site de l'État, en .gouv.fr", INK, 600)], True)

def site_icon(label, col):
    return svg("0 0 72 50", f'<rect x="8" y="5" width="56" height="40" rx="10" fill="{col}"/>' + text(36, 31, label, 14, 900, "#fff", "middle"))

SITES = [
    (site_icon("SP", "#1d4ed8"), "service-public.fr", "Toutes les démarches expliquées, et les bons liens."),
    (site_icon("ANTS", "#475569"), "ants.gouv.fr", "Carte d'identité, passeport, permis, carte grise."),
    (site_icon("IMP", "#0f766e"), "impots.gouv.fr", "Les impôts."),
    (site_icon("AM", "#0284c7"), "ameli.fr", "L'Assurance Maladie."),
    (site_icon("CAF", "#7c3aed"), "caf.fr", "Les allocations familiales, les aides au logement."),
    (site_icon("RET", "#b45309"), "info-retraite.fr", "Toutes les retraites."),
]

verso = K.page(2, 3, "Verso", "Trouver le site officiel",
    "Pour une démarche, je cherche le site officiel : c'est gratuit, et c'est le bon.",
    K.sec("ANNONCES", "« Sponsorisé » : attention aux intermédiaires payants", K.row(
        K.cell(AD, "L'annonce, en haut", "Ils remplissent le même formulaire que moi… et me le font payer."),
        K.cell(OFF, "Le site officiel, plus bas", "La même démarche, gratuite."))
      + K.hint("", "Pour une démarche : je cherche le site officiel.", "Dans le doute, je passe par service-public.fr, qui donne toujours le bon lien.", tone="blue"))
    + K.sec("À GARDER", "Les sites officiels à connaître", K.recap(SITES) + '<style>.recap td.g{width:175px}</style>'
        + K.lead('<span style="display:block;margin-top:6px">La fin <b>.gouv.fr</b> est réservée à l\'État. Mais tous les sites officiels ne la portent pas (ameli.fr, caf.fr…) : d\'où l\'intérêt de cette liste.</span>'))
    + K.keep("Des mots-clés, pas une phrase entière.", "Et pour une démarche, le site officiel."),
    foot="Prenez votre temps")

K.render([recto, verso], "navigateurs-seance-2.pdf")
