from kit import *
from nw_draw import *

K = Kit("navigateurs")
C, D = K.C, K.D
MONO = 'font-family="DejaVu Sans Mono,monospace"'

# ---------- RECTO ----------
def addr_line(y, parts, ok, note):
    """parts = [(texte, couleur, poids, encadré?)] ; 13.5 px mono ≈ 8.1 px par caractère."""
    s = f'<rect x="8" y="{y}" width="560" height="34" rx="17" fill="#fff" stroke="#94a3b8" stroke-width="2"/>'
    x = 24; tsp = ''; boxes = ''
    for t, col, w, box in parts:
        wd = len(t) * 8.13
        tsp += f'<tspan fill="{col}" font-weight="{w}">{t}</tspan>'
        if box:
            boxes += f'<rect x="{x-3}" y="{y+4}" width="{wd+6}" height="26" rx="7" fill="none" stroke="{box}" stroke-width="2.5"/>'
        x += wd
    s += f'<text x="24" y="{y+22}" font-size="13.5" {MONO}>{tsp}</text>{boxes}'
    s += (check(600, y + 17, 15) if ok else cross(600, y + 17, 15)) + text(24, y + 50, note, 12.5, 800, G if ok else R)
    return s

NAMES = svg("0 0 660 174", addr_line(4, [("https://www.", "#94a3b8", 600, None), ("impots.gouv.fr", INK, 900, G), ("/mon-espace", "#94a3b8", 600, None)], True,
                                       "Le vrai nom, juste avant le premier « / ».")
    + addr_line(60, [("https://impots.gouv.fr.", "#94a3b8", 600, None), ("remboursement-dossier.com", R, 900, R), ("/connexion", "#94a3b8", 600, None)], False,
                "Le début est un déguisement. Le vrai nom : remboursement-dossier.com.")
    + addr_line(116, [("https://www.", "#94a3b8", 600, None), ("impots", INK, 900, None), ("-", R, 900, R), ("gouv.fr", INK, 900, None)], False,
                "Un tiret à la place du point : ce n'est pas le même site."))

ENV = svg("0 0 120 90", f'{envelope(14, 22, 1.5, "#dcfce7", G)}{lock(70, 36, 0.8)}')
POST = svg("0 0 120 90", f'''<rect x="10" y="16" width="96" height="62" rx="5" fill="#fff7ed" stroke="#9a3412" stroke-width="2.5"/>
<path d="M60 24 v46" stroke="#9a3412" stroke-width="1.5"/>{mini_lines(18, 30, 4, 36, 10, "#94a3b8")}<rect x="80" y="24" width="18" height="20" rx="2" fill="#fca5a5"/>
<path d="M66 54 h32 M66 64 h28" stroke="#94a3b8" stroke-width="2"/>{warn(100, 20, 0.55, R)}''')

FW = nav_window(4, 4, 652, 252, ["Remboursement"], "", "warn",
                addr_parts=[("http://", "#94a3b8", 600), ("impots-gouv-remboursement.com", R, 900), ("/dossier", "#94a3b8", 600)])
FAKE = f'''<rect x="5" y="64" width="650" height="190" fill="#fff"/>
{text(20, 90, "RÉPUBLIQUE FRANÇOISE · Impot", 13, 900, "#1e3a8a")}
{text(20, 116, "Remboursement d'impôt", 17, 900)}
{text(20, 138, "Vous ête éligible a un remboursement", 13, 600)}
{text(20, 156, "de 312,50 €.", 13, 600)}
<rect x="18" y="166" width="250" height="24" rx="6" fill="#fee2e2"/>{text(28, 183, "Votre dossier expire dans 14:59 !", 12.5, 900, R)}
{field(20, 214, 250, "Numéro de carte bancaire", "")}
{field(20, 254, 110, "Cryptogramme", "", h=0)}'''
FAKE = FAKE.replace(f'{field(20, 254, 110, "Cryptogramme", "", h=0)}', '')
ZON = f'''<rect x="224" y="37" width="300" height="26" rx="8" fill="none" stroke="{O}" stroke-width="3"/>{badge(1, 536, 50, r=10)}
<rect x="119" y="37" width="102" height="26" rx="8" fill="none" stroke="{O}" stroke-width="3"/>{badge(2, 128, 36, r=10)}
<rect x="14" y="74" width="232" height="22" rx="6" fill="none" stroke="{O}" stroke-width="3"/>{badge(3, 256, 85, r=10)}
<rect x="14" y="124" width="290" height="38" rx="6" fill="none" stroke="{O}" stroke-width="3"/>{badge(4, 314, 140, r=10)}
<rect x="14" y="162" width="260" height="32" rx="7" fill="none" stroke="{O}" stroke-width="3"/>{badge(5, 286, 178, r=10)}
<rect x="14" y="198" width="264" height="46" rx="7" fill="none" stroke="{O}" stroke-width="3"/>{badge(6, 290, 222, r=10)}'''
CALLS = [(1, "Le vrai nom", "ce n'est pas impots.gouv.fr"), (2, "« Non sécurisé »", "jamais sur un site officiel"),
         (3, "Un faux logo", "« Françoise » !"), (4, "Des fautes", "« Vous ête éligible a »"),
         (5, "Compte à rebours", "pour me presser"), (6, "Carte bancaire ?", "jamais pour un remboursement")]
for k, (n, t, l) in enumerate(CALLS):
    y = 70 + k * 30
    FAKE += f'<rect x="338" y="{y}" width="310" height="27" rx="8" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5"/>' + badge(n, 352, y + 13.5, r=9) \
        + text(366, y + 18, t, 12.5, 900, D) + text(484, y + 18, l, 10.5, 700, MUTE)
FAKESITE = svg("0 0 660 260", FW + FAKE + ZON)

recto = K.page(3, 3, "Recto", "Naviguer sans crainte",
    "Avant de taper quoi que ce soit, je lis le vrai nom du site.",
    K.sec("OÙ SUIS-JE ?", "Le vrai nom du site", f'<div class="cell" style="padding:6px">{NAMES}</div>'
        + K.hint("", "Le navigateur écrit le vrai nom plus foncé, le reste en gris.", "C'est lui que je lis, en entier.", tone="blue"))
    + K.sec("LE CADENAS", "Ce qu'il dit… et ce qu'il ne dit pas", K.row(
        K.cellhz(ENV, "Avec le cadenas", "Comme une enveloppe fermée : personne ne lit en chemin ce que je tape.", 84),
        K.cellhz(POST, "« Non sécurisé »", "Comme une carte postale : lisible en chemin. Je ne tape rien de personnel.", 84))
      + K.hint("", "Le cadenas ne dit PAS que le site est honnête.", "Les escrocs aussi ont des cadenas. Je lis toujours le vrai nom du site.", tone="red"))
    + K.sec("FAUX SITE", "Un faux site : les indices", f'<div class="cell" style="padding:6px">{FAKESITE}</div>'),
    foot="Prenez votre temps")

# ---------- VERSO ----------
ALERT = svg("0 0 300 150", f'''<rect x="4" y="4" width="292" height="142" rx="10" fill="#b91c1c"/>
{warn(40, 40, 1.1, "#fde047")}{text(76, 34, "ALERTE ! VOTRE", 15, 900, "#fff")}{text(76, 54, "ORDINATEUR EST BLOQUÉ", 15, 900, "#fff")}
{text(18, 84, "Virus détecté. N'éteignez pas.", 13, 700, "#fee2e2")}
<rect x="18" y="98" width="264" height="34" rx="8" fill="#fff"/>{text(150, 120, "Appelez le 09 00 00 00 00", 14, 900, R, "middle")}''')
CALM = svg("0 0 300 150", f'''{screen(90, 14, 120, 84, check(150, 56, 22))}{text(150, 140, "L'ordinateur n'a rien.", 15, 900, G, "middle")}''')

ESC = svg("-15 0 230 84", keycap(52, 4, "Échap", 96, 56, hl=True, size=20) + text(100, 80, "tout en haut à gauche", 11.5, 800, MUTE, "middle"))
TABX = svg("-15 0 230 84", f'''<rect x="4" y="6" width="192" height="72" rx="10" fill="#e2e8f0"/><path d="M14 54 v-24 a6 6 0 0 1 6 -6 h120 a6 6 0 0 1 6 6 v24 z" fill="#fff" stroke="#94a3b8"/>
{text(24, 45, "ALERTE !", 14, 900, R)}<circle cx="128" cy="39" r="12" fill="#fff" stroke="{O}" stroke-width="3"/>{xmark(128, 39, 5, INK, 3)}{cursor(130, 44, 1.0)}
<rect x="4" y="54" width="192" height="32" fill="#fecaca"/>''')
POWER = svg("-15 0 230 84", f'''<circle cx="100" cy="38" r="28" fill="#fde68a" stroke="#b45309" stroke-width="3"/>
<path d="M88 28 a17 17 0 1 0 24 0" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><path d="M100 20 v20" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
{text(100, 82, "appui long", 12.5, 900, MUTE, "middle")}''')

COOK = svg("0 0 90 80", f'''<circle cx="45" cy="40" r="32" fill="#d97706"/><circle cx="34" cy="30" r="5" fill="#78350f"/><circle cx="56" cy="34" r="4" fill="#78350f"/>
<circle cx="40" cy="54" r="5" fill="#78350f"/><circle cx="58" cy="52" r="3.5" fill="#78350f"/>''')
GIFT = svg("0 0 90 80", f'''<rect x="14" y="30" width="62" height="44" rx="4" fill="{R}"/><rect x="8" y="20" width="74" height="14" rx="3" fill="#ef4444"/>
<rect x="40" y="20" width="10" height="54" fill="#fde047"/><path d="M45 20 c-14 -16 -26 -4 -12 0 M45 20 c14 -16 26 -4 12 0" fill="none" stroke="#fde047" stroke-width="4"/>''')

def ic(kind):
    if kind == "tel":
        b = phone(22, 2, 0.31) + cross(54, 34, 11)
    elif kind == "off":
        b = f'<circle cx="36" cy="25" r="18" fill="#e2e8f0"/><path d="M29 18 a10 10 0 1 0 14 0" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/><path d="M36 12 v12" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>'
    elif kind == "bank":
        b = f'<path d="M14 20 L36 8 L58 20 Z" fill="#334155"/><rect x="18" y="22" width="6" height="16" fill="#334155"/><rect x="33" y="22" width="6" height="16" fill="#334155"/><rect x="48" y="22" width="6" height="16" fill="#334155"/><rect x="12" y="40" width="48" height="5" fill="#334155"/>'
    else:
        b = f'<circle cx="26" cy="25" r="10" fill="none" stroke="{O}" stroke-width="5"/><path d="M35 25 h24 M50 25 v8 M57 25 v6" stroke="{O}" stroke-width="5" stroke-linecap="round"/>'
    return svg("0 0 72 50", b)

CALLED = [
    (ic("tel"), "Je raccroche", "Même si la personne est polie, ou dit être de Microsoft."),
    (ic("off"), "On a pris la main ?", "J'éteins ou je débranche Internet. Puis je le fais vérifier."),
    (ic("bank"), "J'ai payé ?", "J'appelle vite ma banque (numéro au dos de la carte)."),
    (ic("key"), "Mots de passe", "Je les change, depuis un autre appareil."),
]

verso = K.page(3, 3, "Verso", "Fausses alertes et pièges",
    "Une page qui fait peur n'est qu'une page : je la ferme, sans cliquer dedans.",
    K.sec("FAUSSE ALERTE", "La fausse alerte virus", K.row(
        K.cellhz(ALERT, "L'ordinateur n'a RIEN.", "Sirène, plein écran, numéro à appeler : c'est une simple page web, faite pour faire peur. Au bout du fil : un escroc qui veut prendre la main ou faire payer un faux dépannage.", 215))
      + '<div class="row" style="margin-top:8px">'
      + K.cell(ESC, f"{K.tag('1', C)} La touche Échap", "Je sors du plein écran.")
      + K.cell(TABX, f"{K.tag('2', C)} Je ferme l'onglet", "Sa petite croix ✕.")
      + K.cell(POWER, f"{K.tag('3', C)} Ça bloque encore ?", "J'éteins l'ordinateur.") + '</div>'
      + K.hint("", "Une vraie alerte : petite fenêtre dans un coin, jamais de numéro.",
               "Ni Microsoft, ni ma banque, ni la police ne demandent d'appeler depuis une page.", tone="blue"))
    + K.sec("PIÈGES", "Cookies et fenêtres pièges", K.row(
        K.cellhz(COOK, "Les cookies", "« Tout refuser » : j'ai le droit, le site marche pareil.", 50),
        K.cellhz(GIFT, "« Vous avez gagné ! »", "Un piège : je ferme avec la petite croix ✕.", 50)))
    + K.sec("À GARDER", "J'ai appelé… que faire ?", K.recap(CALLED) + '<style>.recap td.g{width:180px}</style>')
    + K.keep("Aucune honte : ce sont des professionnels.", "Aide gratuite : cybermalveillance.gouv.fr… et votre médiateur numérique."),
    foot="Prenez votre temps")

K.render([recto, verso], "navigateurs-seance-3.pdf")
