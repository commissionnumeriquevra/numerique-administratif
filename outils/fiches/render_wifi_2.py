from kit import *
from nw_draw import *

K = Kit("wifi")
C, D = K.C, K.D

# ---------- RECTO ----------
POSTER = svg("0 0 300 130", f'''<rect x="4" y="8" width="186" height="114" rx="8" fill="#fff" stroke="{C}" stroke-width="3"/>
<rect x="4" y="8" width="186" height="30" rx="8" fill="{C}"/>{text(97, 29, "Wi-Fi gratuit", 15, 900, "#fff", "middle")}
{wifi_waves(97, 76, 0.9, C)}{text(97, 106, "Mediatheque-Valbourg", 13, 900, INK, "middle")}
<rect x="12" y="90" width="170" height="22" rx="6" fill="none" stroke="{O}" stroke-width="3"/>
{phone(206, 6, 0.75, wifi_waves(54, 86, 0.9, G))}''')
FAKE = svg("0 0 300 130", text(6, 18, "Réseaux disponibles", 15, 900)
           + f'<rect x="4" y="28" width="256" height="32" rx="8" fill="#fff" stroke="#e2e8f0" stroke-width="1.5"/>' + wifi_waves(20, 52, 0.36, INK) + text(36, 49, "Mediatheque-Valbourg", 13.5, 800)
           + f'<rect x="4" y="66" width="256" height="32" rx="8" fill="#fff" stroke="#e2e8f0" stroke-width="1.5"/>' + wifi_waves(20, 90, 0.36, R) + text(36, 87, "Mediatheque-Valbourg-Gratuit-HD", 12, 800, R)
           + check(280, 44, 14) + cross(280, 82, 14)
           + text(10, 112, "Un nom attirant ? Méfiance.", 13.5, 900, R))

def step_icon(kind):
    if kind == "plane": return plane(0, 0, 1.0, INK)
    if kind == "globe": return globe(0, 0, 14, INK, barred=True)
    return wifi_waves(0, 14, 0.75, INK) + f'<circle cx="20" cy="2" r="9" fill="{O}"/>' + text(20, 7, "!", 13, 900, "#fff", "middle")

def pair(x, kind, action):
    return f'''<rect x="{x}" y="6" width="206" height="76" rx="12" fill="#fff" stroke="#e2e8f0" stroke-width="2"/>
<g transform="translate({x+36},40)">{step_icon(kind)}</g>{arrow(x+64, 44, x+90, 44, O, 3.5)}
{text(x+98, 38, action[0], 13.5, 900)}{text(x+98, 58, action[1], 13.5, 900)}'''

LOOK = svg("0 0 660 88", pair(4, "plane", ("Je coupe le", "mode avion.")) + pair(226, "globe", ("J'ouvre le", "menu Wi-Fi.")) + pair(448, "excl", ("C'est la box :", "étape 3.")))
MENU = svg("0 0 300 112", text(10, 22, "Wi-Fi", 18, 900) + f'<rect x="232" y="4" width="46" height="26" rx="13" fill="none" stroke="{O}" stroke-width="3"/>' + toggle(238, 7, True)
           + f'<rect x="8" y="40" width="284" height="34" rx="8" fill="#f0fdf4" stroke="{O}" stroke-width="3"/>' + wifi_waves(28, 66, 0.4, INK) + text(48, 63, "MaBox-1234", 15, 900) + text(284, 63, "connecté", 13, 800, G, "end")
           + f'<rect x="8" y="80" width="284" height="28" rx="8" fill="#fff" stroke="#e2e8f0" stroke-width="1.5"/>' + wifi_waves(28, 102, 0.4, MUTE) + text(48, 99, "Voisin-Wifi", 14, 700, MUTE))

recto = K.page(2, 3, "Recto", "Dehors… et en panne",
    "Le Wi-Fi public sans risque, et la méthode quand Internet ne marche plus.",
    K.sec("WI-FI PUBLIC", "Le Wi-Fi public", K.row(
        K.cell(POSTER, "Pratique", "Médiathèque, gare, hôpital, café… Gratuit, et ça économise le forfait. Je choisis le nom indiqué sur l'affiche, puis j'accepte les conditions."),
        K.cell(FAKE, "Prudence", "N'importe qui peut créer un Wi-Fi au nom attirant. Je prends le nom exact de l'affiche."))
      + K.hint("", "Un Wi-Fi ne demande jamais de mot de passe de messagerie, ni de carte bancaire.",
               "Et pour la banque, je préfère la 4G ou la maison.", tone="red"))
    + K.sec("PAS D'INTERNET", "« Pas d'Internet » : la méthode en 3 étapes",
        K.lead(f"{K.tag('1', C)} <b>Je regarde l'icône.</b> Elle me dit quoi faire :")
        + f'<div class="cell" style="padding:6px">{LOOK}</div>'
        + '<div class="row" style="margin-top:8px">'
        + K.cellhz(MENU, f"{K.tag('2', C)} Je vérifie le menu Wi-Fi", "Le Wi-Fi est-il activé ? Suis-je connecté(e) au bon réseau, celui de MA box ?", 330)
        + '</div>'),
    foot="Prenez votre temps")

# ---------- VERSO ----------
BOXRED = svg("0 0 200 96", f'''{box_router(30, 14, 1.25)}<circle cx="57" cy="53" r="8" fill="{R}"/><circle cx="57" cy="53" r="13" fill="none" stroke="{R}" stroke-width="2" opacity=".6"/>
{text(100, 92, "voyant rouge ou qui clignote", 11.5, 800, R, "middle")}''')

def plug(unplugged):
    gap = 40 if unplugged else 0
    return f'''<rect x="30" y="30" width="44" height="34" rx="6" fill="#e2e8f0" stroke="#334155" stroke-width="2.5"/><circle cx="44" cy="47" r="3" fill="#334155"/><circle cx="60" cy="47" r="3" fill="#334155"/>
<g transform="translate({gap},0)"><rect x="78" y="36" width="26" height="22" rx="4" fill="#334155"/><path d="M78 42 h-6 M78 52 h-6" stroke="#334155" stroke-width="3"/><path d="M104 47 H{150}" stroke="#334155" stroke-width="5"/></g>'''

S1 = svg("0 0 180 96", plug(True) + arrow(118, 76, 140, 76, O, 3))
S2 = svg("0 0 180 96", f'''<circle cx="90" cy="46" r="34" fill="#fff" stroke="#334155" stroke-width="3"/><path d="M90 46 V20" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
<path d="M90 12 A34 34 0 0 1 119 63 L90 46 Z" fill="{O}" opacity=".6"/>''')
S3 = svg("0 0 180 96", plug(False) + check(150, 22, 12))
S4 = svg("0 0 180 96", f'''<path d="M66 12 h48 M66 82 h48 M70 12 c0 26 40 26 40 35 c0 9 -40 9 -40 35 M110 12 c0 26 -40 26 -40 35 c0 9 40 9 40 35" fill="#fff" stroke="#334155" stroke-width="3"/>
<path d="M76 70 l14 -10 l14 10 z" fill="{O}"/>''')

def ic(k):
    if k == "1": b = plane(36, 25, 0.8, INK)
    elif k == "2": b = wifi_waves(36, 38, 0.65, INK)
    else: b = box_router(8, 8, 0.5)
    return svg("0 0 72 50", b)

verso = K.page(2, 3, "Verso", "Redémarrer la box",
    "Étape 3 : si la box a un souci, je la redémarre. C'est simple, et on ne casse rien.",
    K.sec("ÉTAPE 3", "Je regarde les voyants de la box", K.row(
        K.cellhz(BOXRED, "Rouge ou clignotant ?", "La box a un souci. Je la redémarre, dans l'ordre :", 200))
      + '<div class="row" style="margin-top:8px">'
      + K.cell(S1, f"{K.tag('1', C)} Je débranche", "La prise de la box.")
      + K.cell(S2, f"{K.tag('2', C)} J'attends", "10 secondes.")
      + K.cell(S3, f"{K.tag('3', C)} Je rebranche", "")
      + K.cell(S4, f"{K.tag('4', C)} J'attends", "2 à 5 minutes, sans toucher.") + '</div>'
      + K.hint("", "Toujours rouge ? J'appelle le numéro de mon opérateur, écrit sur la facture.",
               "Jamais un numéro affiché dans une fenêtre surprise !", tone="red"))
    + K.sec("À GARDER", "Pas d'Internet ? Dans l'ordre :", K.recap([
        (ic("1"), "1. L'icône", "Mode avion ? Je le coupe. Globe barré ? J'ouvre le menu Wi-Fi."),
        (ic("2"), "2. Le menu Wi-Fi", "Activé, et connecté à MA box ?"),
        (ic("3"), "3. La box", "Voyant rouge : je débranche, 10 secondes, je rebranche, j'attends.")]) + '<style>.recap td.g{width:180px}</style>')
    + K.keep("Dehors, je prends le Wi-Fi au nom exact de l'affiche.", "En panne : l'icône, le menu Wi-Fi, puis la box."),
    foot="Prenez votre temps")

K.render([recto, verso], "wifi-seance-2.pdf")
