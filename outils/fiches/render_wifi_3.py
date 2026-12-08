from kit import *
from nw_draw import *

K = Kit("wifi")
C, D = K.C, K.D

# ---------- RECTO ----------
SMS = svg("0 0 300 170", phone(4, 4, 1.05, f'''<rect x="8" y="14" width="92" height="18" fill="#e2e8f0"/>{text(54, 27, "SERVICE-BOX", 9.5, 900, INK, "middle")}<rect x="14" y="40" width="72" height="44" rx="8" fill="#e2e8f0"/>{mini_lines(20, 50, 3, 58, 10, "#94a3b8")}''')
    + bubble(126, 8, 170, 128, text(138, 30, "Votre box sera suspendue", 12, 700)
             + f'<rect x="134" y="38" width="66" height="20" rx="5" fill="#fde68a" stroke="{O}" stroke-width="2"/>' + text(138, 53, "sous 24 h", 12.5, 900, R)
             + text(206, 53, "suite à", 12, 700) + text(138, 76, "un impayé. Régularisez :", 12, 700)
             + f'<rect x="134" y="86" width="156" height="22" rx="5" fill="#fde68a" stroke="{O}" stroke-width="2"/>' + text(140, 102, "box-regularisation.com", 12, 900, "#1d4ed8")
             + text(138, 126, "(exemple d'arnaque)", 10.5, 700, MUTE), tail="left")
    + f'<path d="M126 60 l-10 6 l10 4" fill="#fff"/>')
CALL = svg("0 0 300 170", phone(4, 4, 1.05, f'''{person(54, 62, 0.9, "#94a3b8")}{text(54, 98, "Appel :", 10, 800, INK, "middle")}{text(54, 112, "« technicien »", 10, 900, INK, "middle")}
<circle cx="54" cy="138" r="0" fill="none"/>''')
    + bubble(126, 8, 170, 100, text(138, 32, "« Votre box est piratée !", 12, 700) + text(138, 52, "Installez l'application", 12, 700)
             + text(138, 72, "que je vous dicte, je", 12, 700) + text(138, 92, "prends la main. »", 12, 700), tail="left")
    + f'<circle cx="160" cy="140" r="22" fill="{R}"/><path d="M146 142 c8 -8 20 -8 28 0 l-3 5 l-7 -2 v-4 c-3 -1 -6 -1 -8 0 v4 l-7 2 z" fill="#fff"/>'
    + text(190, 146, "Je raccroche", 14, 900, R))

KEYLAB = svg("0 0 200 110", f'''{box_router(45, 0, 1.0)}<rect x="20" y="54" width="160" height="50" rx="6" fill="#fff" stroke="{O}" stroke-width="3"/>
{text(30, 74, "Réseau : MaBox-1234", 12.5, 800)}{text(30, 94, "Clé : Kp7r-T93x", 12.5, 800)}''')
CONSO = svg("0 0 200 110", phone(60, 2, 0.68, f'''{text(54, 32, "Réglages", 12, 900, INK, "middle")}
<rect x="18" y="80" width="14" height="40" rx="2" fill="{C}"/><rect x="38" y="64" width="14" height="56" rx="2" fill="{C}"/><rect x="58" y="94" width="14" height="26" rx="2" fill="{C}"/><rect x="78" y="50" width="14" height="70" rx="2" fill="{O}"/>'''))
PLANE = svg("0 0 200 110", phone(60, 2, 0.68, f'''<rect x="14" y="50" width="80" height="40" rx="12" fill="#fff" stroke="{O}" stroke-width="4"/>{plane(36, 70, 0.75, INK)}{toggle(54, 60, False)}'''))

recto = K.page(3, 3, "Recto", "Arnaques et solutions de secours",
    "Reconnaître les faux messages « box » et « forfait ». Et quoi faire si la box tombe en panne.",
    K.sec("ARNAQUES", "Box et forfait : les arnaques", K.row(
        K.cell(SMS, "Le faux SMS", "Une urgence (« sous 24 h ») et un lien à cliquer : c'est une arnaque."),
        K.cell(CALL, "Le faux technicien", "Personne ne prend la main sur mon ordinateur après un appel imprévu."))
      + K.hint("", "Je signale le SMS : je le transfère au 33700 (gratuit), puis je le supprime.",
               "Un doute ? J'appelle moi-même le numéro écrit sur ma facture.", tone="blue"))
    + K.sec("LES BONS RÉFLEXES", "Les bons réflexes", K.row(
        K.cell(KEYLAB, "La clé Wi-Fi", "Elle est sur l'étiquette de la box. Je peux la donner à mes proches, chez moi."),
        K.cell(CONSO, "Mon forfait", "Je regarde ma consommation dans les Réglages. Les vidéos : en Wi-Fi !"),
        K.cell(PLANE, "Le mode avion", "Internet ne marche plus ? Je vérifie d'abord qu'il n'est pas activé."))),
    foot="Prenez votre temps")

# ---------- VERSO ----------
SHARE1 = svg("0 0 200 136", phone(44, 2, 0.86, f'''{text(54, 30, "Réglages", 11, 900, INK, "middle")}
<rect x="12" y="44" width="84" height="48" rx="8" fill="#fff" stroke="{O}" stroke-width="3.5"/>{text(18, 60, "Partage de", 11.5, 900)}{text(18, 73, "connexion", 11.5, 900)}{toggle(58, 74, True)}
{wifi_waves(54, 128, 0.6, G)}'''))
SHARE2 = svg("0 0 200 130", laptop_side(6, 4, 1.0, '') + f'''<rect x="60" y="8" width="54" height="56" fill="#fff"/>
{text(24, 22, "Wi-Fi", 11, 900)}<rect x="22" y="28" width="82" height="20" rx="5" fill="#fff" stroke="{O}" stroke-width="3"/>{text(28, 42, "Téléphone", 10.5, 900)}
<rect x="22" y="52" width="82" height="10" rx="3" fill="#e2e8f0"/>{phone(140, 10, 0.4)}''' + text(100, 110, "le nom du téléphone", 12.5, 900, O, "middle"))
SHARE3 = svg("0 0 200 130", f'''{field(10, 40, 180, "Mot de passe du partage", "••••••••")}{eye(172, 52)}
<rect x="40" y="82" width="120" height="30" rx="8" fill="{C}"/>{text(100, 102, "Se connecter", 13, 900, "#fff", "middle")}''')

def ic(k):
    if k == "sms": b = bubble(12, 6, 48, 28, text(36, 26, "24 h", 11, 900, R, "middle"))
    elif k == "tel": b = phone(22, 2, 0.31) + cross(54, 34, 11)
    elif k == "share": b = phone(10, 2, 0.3) + wifi_waves(54, 32, 0.4, G)
    else: b = plane(36, 25, 0.8, INK)
    return svg("0 0 72 50", b)

verso = K.page(3, 3, "Verso", "Le partage de connexion",
    "La box est en panne ? Le téléphone peut devenir une box de secours pour l'ordinateur.",
    K.sec("PARTAGE", "Le téléphone, box de secours", K.row(
        K.cell(SHARE1, f"{K.tag('1', C)} Sur le téléphone", "Réglages › Partage de connexion. Il crée un Wi-Fi, avec un nom et un mot de passe."),
        K.cell(SHARE2, f"{K.tag('2', C)} Sur l'ordinateur", "Menu Wi-Fi › le nom du téléphone."),
        K.cell(SHARE3, f"{K.tag('3', C)} Le mot de passe", "Celui du partage. Comme pour une box !"))
      + K.hint("", "Ça consomme le forfait.", "Je m'en sers pour un formulaire, un e-mail… et je coupe le partage à la fin."))
    + K.sec("À GARDER", "Que faire ?", K.recap([
        (ic("sms"), "Un SMS urgent avec un lien", "C'est une arnaque : je le transfère au 33700, puis je le supprime."),
        (ic("tel"), "Un « technicien » appelle", "Je raccroche. Personne ne prend la main sur mon ordinateur."),
        (ic("share"), "La box est en panne", "Le partage de connexion du téléphone, puis je le coupe."),
        (ic("plane"), "Plus d'Internet", "Je vérifie d'abord le mode avion.")]) + '<style>.recap td.g{width:200px}</style>')
    + K.keep("L'urgence et un lien à cliquer : c'est une arnaque.", "Un doute ? J'appelle moi-même le numéro de ma facture."),
    foot="Prenez votre temps")

K.render([recto, verso], "wifi-seance-3.pdf")
