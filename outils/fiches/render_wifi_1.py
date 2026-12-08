from kit import *
from nw_draw import *

K = Kit("wifi")
C, D = K.C, K.D

# ---------- RECTO ----------
PATH = svg("0 0 660 210", f'''
{house(150, 14, 300, 190, C)}
<path d="M8 176 H178" stroke="#475569" stroke-width="6" stroke-linecap="round"/>{text(12, 166, "la ligne", 13, 900, "#475569")}{text(12, 198, "(fibre, ADSL)", 12, 700, MUTE)}
{box_router(176, 140, 0.95)}
{wifi_waves(228, 128, 1.15, O)}
{text(300, 104, "le Wi-Fi", 15, 900, O, "middle")}
{laptop_side(340, 120, 0.85)}
{phone(290, 142, 0.33)}
{text(300, 74, "À la maison", 15, 900, C, "middle")}
<path d="M470 196 H652" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 5"/>
{antenna(530, 196, 1.15, "#475569")}
{text(530, 40, "l'antenne 4G / 5G", 13, 900, "#475569", "middle")}
{phone(598, 116, 0.42)}{text(620, 108, "Dehors", 14, 900, C, "middle")}''')

def leg(kind):
    if kind == "box": b = box_router(4, 10, 0.55)
    elif kind == "wifi": b = wifi_waves(34, 42, 0.8, O)
    else: b = antenna(34, 60, 0.6, "#475569")
    return svg("0 0 70 64", b)

def icon(kind):
    if kind == "ok": b = wifi_waves(50, 50, 1.1, INK)
    elif kind == "excl": b = wifi_waves(50, 50, 1.1, INK) + f'<circle cx="80" cy="44" r="12" fill="{O}"/>' + text(80, 50, "!", 17, 900, "#fff", "middle")
    elif kind == "none": b = globe(50, 32, 18, INK, barred=True)
    elif kind == "plane": b = plane(50, 32, 1.4, INK)
    elif kind == "4g": b = bars(22, 18, 4, 4, INK, 1.0, "4G")
    else: b = wifi_waves(50, 50, 1.1, INK, bars=1)
    return svg("0 0 100 62", b)

ICONS = [("ok", "Wi-Fi : tout va bien", "Plus il y a de traits, meilleur est le signal."),
         ("excl", "Wi-Fi sans Internet", "Relié à la box… mais la box ne marche pas."),
         ("none", "Pas connecté", "Relié à rien : j'ouvre le menu Wi-Fi."),
         ("plane", "Mode avion", "Tout est coupé : Wi-Fi, 4G, appels."),
         ("4g", "Données mobiles", "Le téléphone utilise le forfait."),
         ("weak", "Signal faible", "Je me rapproche de la box.")]
icells = [K.cellhz(icon(k), t, d, 62) for k, t, d in ICONS]
WHERE = svg("0 0 170 74", laptop_side(4, 4, 0.75, f'<rect x="17" y="51" width="86" height="8" fill="#cbd5e1"/>' + f'<rect x="80" y="51" width="22" height="8" rx="2" fill="none" stroke="{O}" stroke-width="2.5"/>')
            + phone(112, 4, 0.42, f'<rect x="8" y="14" width="92" height="14" fill="#cbd5e1"/><rect x="10" y="14" width="88" height="14" rx="3" fill="none" stroke="{O}" stroke-width="5"/>'))

recto = K.page(1, 3, "Recto", "Internet arrive chez moi",
    "La box, le Wi-Fi, la 4G… et les petites icônes à lire.",
    K.sec("LE CHEMIN", "Comment Internet arrive jusqu'à moi ?", f'<div class="cell" style="padding:6px">{PATH}</div>'
        + '<div class="row" style="margin-top:8px">'
        + K.cellhz(leg("box"), "La box", "Elle reçoit Internet par la ligne (fibre ou ADSL).", 54)
        + K.cellhz(leg("wifi"), "Le Wi-Fi", "Les ondes autour de la box. Gratuit, illimité.", 54)
        + K.cellhz(leg("4g"), "La 4G / 5G", "L'antenne du quartier, dehors : le forfait.", 54) + '</div>')
    + K.sec("LES ICÔNES", "Lire les icônes", K.row(*icells[:3]) + K.row(*icells[3:])
        + K.hint(WHERE, "Où sont ces icônes ?", "Sur l'ordinateur : en bas à droite, près de l'heure. Sur le téléphone : tout en haut.", 150, "blue")),
    foot="Prenez votre temps")

# ---------- VERSO ----------
LABEL = svg("0 0 210 120", f'''{box_router(50, 0, 1.0)}
<rect x="14" y="52" width="182" height="64" rx="6" fill="#fff" stroke="{O}" stroke-width="3"/>
{text(24, 72, "Réseau : MaBox-1234", 13, 800)}{text(24, 92, "Clé : Kp7r-T93x", 13, 800)}{text(24, 110, "(exemple)", 11, 700, MUTE)}''')
LIST = svg("0 0 210 120", text(8, 16, "Wi-Fi", 14, 900) + toggle(166, 2, True) + wifi_list(6, 26, 198, [("Voisin-Wifi", MUTE), ("MaBox-1234", INK), ("Box-5678", MUTE)], hl=1))
KEY = svg("0 0 210 120", f'''{field(8, 22, 194, "Clé de sécurité", "Kp7r-T93x")}{eye(186, 34)}
<rect x="10" y="66" width="18" height="18" rx="4" fill="{G}"/><path d="M14 75 l4 4 l7 -8" fill="none" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/>
{text(34, 80, "Se connecter", 12.5, 800)}{text(34, 96, "automatiquement", 12.5, 800)}''')

HOME = svg("0 0 300 120", f'''{house(10, 6, 150, 110, C)}{box_router(40, 64, 0.8)}{wifi_waves(85, 56, 0.6, O)}
{phone(196, 14, 0.62, check(46, 76, 18))}''')
OUT = svg("0 0 300 120", f'''{antenna(70, 116, 1.0, "#475569")}{phone(196, 14, 0.62, bars(30, 60, 4, 4, INK, 1.0, "4G"))}''')

def conso(kind):
    if kind == "sms": b = envelope(8, 6, 0.9) + bubble(48, 4, 20, 16, "")
    elif kind == "page": b = globe(36, 25, 16, INK)
    else: b = f'<rect x="10" y="6" width="52" height="38" rx="6" fill="#1e293b"/><path d="M30 16 l14 9 l-14 9 z" fill="#fff"/>'
    return svg("0 0 72 50", b)

verso = K.page(1, 3, "Verso", "Se connecter à la box",
    "Trois étapes pour relier un appareil au Wi-Fi de la maison.",
    K.sec("CONNECTER", "Connecter un appareil à la box", K.row(
        K.cell(LABEL, f"{K.tag('1', C)} Je lis l'étiquette", "Sur la box : le nom du réseau et la clé (le mot de passe du Wi-Fi)."),
        K.cell(LIST, f"{K.tag('2', C)} Je choisis MA box", "Menu Wi-Fi › le nom EXACT de la box. Les autres sont ceux des voisins."),
        K.cell(KEY, f"{K.tag('3', C)} Je tape la clé", "Majuscules comprises. L'œil montre ce que je tape. Chez moi : je coche la case.")))
    + K.sec("WI-FI OU 4G ?", "Wi-Fi ou 4G ? Mon forfait", K.row(
        K.cell(HOME, "À la maison : le Wi-Fi", "Le téléphone se connecte tout seul à la box. Le forfait n'est pas utilisé : vidéos, visio… sans compter."),
        K.cell(OUT, "Dehors : la 4G / 5G", "Le téléphone passe tout seul sur l'antenne. Il consomme les Go du forfait (ex. : 5 Go par mois).")))
    + K.sec("À GARDER", "Ce que consomme mon forfait", K.recap([
        (conso("sms"), "Un SMS, un e-mail", "Presque rien."),
        (conso("page"), "Une page Internet", "Un tout petit peu."),
        (conso("video"), "Une heure de vidéo", "1 à 3 Go : beaucoup ! Les vidéos, plutôt en Wi-Fi.")]) + '<style>.recap td.g{width:190px}</style>')
    + K.keep("À la maison, le Wi-Fi ne compte pas.", "Dehors, la 4G utilise mon forfait."),
    foot="Prenez votre temps")

K.render([recto, verso], "wifi-seance-1.pdf")
