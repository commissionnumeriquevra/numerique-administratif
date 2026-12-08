from kit import *
from email_common import *

K = Kit("email")

PC = svg("0 0 320 210", f'''
{win(4, 4, 312, 202, "Ma messagerie")}
{text(18, 46, "Votre colis est en attente", 14, 900)}
{text(18, 66, "Suivi Colis", 12, 800)}{text(90, 66, "&lt;notification@suivi-colis-express.top&gt;", 10.5, 600, MUTE)}
{text(18, 90, "Réglez les frais de 1,99 € pour recevoir votre colis.", 11.5, 500)}
<rect x="18" y="102" width="118" height="30" rx="8" fill="{E}"/>{text(77, 122, "Payer 1,99 €", 13, 900, "#fff", "middle")}
{cursor(110, 114, 1.0)}{text(150, 122, "je pose la souris,", 12, 800, O)}{text(150, 137, "sans cliquer", 12, 800, O)}
<rect x="4" y="168" width="250" height="24" fill="#f1f5f9" stroke="#cbd5e1"/>
{text(12, 185, "https://suivi-colis-express.top/paiement", 11.5, 800, INK)}
{ring(6, 166, 248, 28, O, 3.5, 4)}
{text(260, 178, "en bas", 11.5, 900, O)}{text(260, 192, "à gauche", 11.5, 900, O)}''')

PHONE = svg("0 0 200 210", phone(46, 6, 1.3, f'''
{text(54, 32, "Suivi Colis", 9, 800, MUTE, "middle")}
<rect x="14" y="40" width="80" height="18" rx="5" fill="{E}"/>{text(54, 53, "Payer 1,99 €", 9, 900, "#fff", "middle")}
<rect x="10" y="66" width="88" height="68" rx="6" fill="#fff" stroke="{O}" stroke-width="2.5"/>
{text(54, 82, "suivi-colis-", 8.5, 800, INK, "middle")}{text(54, 93, "express.top/…", 8.5, 800, INK, "middle")}
<path d="M14 100 h80" stroke="#e2e8f0"/>
{text(54, 113, "Ouvrir", 9, 700, "#94a3b8", "middle")}<path d="M30 110 h48" stroke="{R}" stroke-width="2"/>
{text(54, 127, "Copier le lien", 9, 700, MUTE, "middle")}'''))

def url_row(y, parts, ok, why):
    sp = ''.join((f'<tspan font-weight="900" fill="#c2410c" text-decoration="underline">{t}</tspan>' if hl else f'<tspan font-weight="600" fill="{MUTE}">{t}</tspan>') for t, col, hl in parts)
    mark = check(630, y - 6, 14) if ok else cross(630, y - 6, 14)
    c = G if ok else R
    return (f'<rect x="4" y="{y-28}" width="652" height="44" rx="10" fill="#fff" stroke="{c}" stroke-width="2"/>'
            f'<text x="18" y="{y}" font-size="16">{sp}</text>{mark}{text(606, y-1, why, 13, 900, c, "end")}')

URLS = svg("0 0 660 160", f'''
{url_row(34, [("https://www.", MUTE, False), ("impots.gouv.fr", INK, True), ("/accueil", MUTE, False)], True, "le vrai nom")}
{url_row(86, [("https://impots.gouv.fr.", MUTE, False), ("remboursement-dossier.com", INK, True), ("/accueil", MUTE, False)], False, "déguisement")}
{url_row(138, [("https://www.", MUTE, False), ("impots-gouv.fr", INK, True), ("/connexion", MUTE, False)], False, "un tiret")}''')

recto = K.page(5, 5, "Recto", "Où mène le lien ?",
    "Avant de cliquer, je regarde où le lien m'emmène vraiment. Sans cliquer.",
    K.sec("REGARDER", "Voir la vraie adresse, sans cliquer",
        K.row(K.cell(PC, "Sur l'ordinateur", "Je pose la souris sur le bouton, <b>sans cliquer</b>. La vraie adresse s'affiche <b>en bas à gauche</b>.", flex=1.6),
              K.cell(PHONE, "Sur le téléphone", "J'appuie <b>longtemps</b> sur le lien. Un aperçu montre l'adresse. Je n'appuie pas sur « Ouvrir ».")))
    + K.sec("LIRE", "Le vrai nom est juste avant le premier « / »",
        URLS + K.lead('<span style="display:block;margin-top:6px">Ce qui compte, c\'est <b>la fin du nom</b>, juste avant le premier « / ». Le début peut être un déguisement.</span>')
        + K.hint(svg("0 0 60 56", lock(10, 4, 1.0, "#64748b") + cross(48, 42, 11)), "Le cadenas 🔒 ne prouve rien.",
                 "Il veut dire « connexion chiffrée », pas « site honnête ». Un faux site peut l'avoir aussi.", 50, "red")))

# --- verso ---
def big(kind):
    if kind == 1:
        b = f'<circle cx="60" cy="50" r="40" fill="#fee2e2" stroke="{R}" stroke-width="4"/>{cursor(44, 26, 2.0)}<path d="M28 82 L92 18" stroke="{R}" stroke-width="7" stroke-linecap="round"/>'
    elif kind == 2:
        b = f'{phone(8, 6, 0.55)}{magnifier(86, 50, 1.6)}'
    else:
        b = f'{envelope(14, 24, 1.1)}{ban(92, 62, 18)}'
    return svg("0 0 120 100", b).replace('<svg ', '<svg style="max-height:76px" ', 1)

THREE = K.row(
    K.cell(big(1), "1. Je ne clique pas.", "Ni sur le lien, ni sur la pièce jointe, ni sur « Répondre »."),
    K.cell(big(2), "2. Je vérifie moi-même.", "Je tape moi-même l'adresse du site officiel, ou j'appelle le numéro que je connais (au dos de ma carte, sur un courrier reçu)."),
    K.cell(big(3), "3. Je range.", "« Indésirable » : les suivants iront au bon endroit. Je peux le signaler sur signal-spam.fr."))

CLICKED = K.recap([
 (svg("0 0 60 44", cursor(18, 6, 1.3)), "J'ai cliqué, rien rempli", "Je ferme la page. En général, ce n'est pas grave. Je garde mon ordinateur à jour."),
 (svg("0 0 60 44", key_icon(14, 6, 1.1)), "J'ai tapé mon mot de passe", "Je le change tout de suite, sur le vrai site (et partout où j'utilise le même)."),
 (svg("0 0 60 44", card_bank(8, 8, 1.0)), "J'ai donné ma carte ou un code SMS", "J'appelle ma banque <b>immédiatement</b> pour bloquer la carte (numéro au dos de la carte)."),
 (svg("0 0 60 44", f'<circle cx="30" cy="22" r="17" fill="#fde68a" stroke="#92400e" stroke-width="2.5"/>{text(30, 29, "€", 18, 900, "#92400e", "middle")}'), "J'ai perdu de l'argent", "Je préviens ma banque et je porte plainte (commissariat ou gendarmerie)."),
]).replace('class="g"', 'class="g" style="width:190px"')

verso = K.page(5, 5, "Verso", "Vérifier et réagir",
    "Dans le doute, 3 gestes. Et si je me suis fait avoir : pas de honte, j'agis calmement, et vite.",
    K.sec("DANS LE DOUTE", "3 gestes", THREE
        + K.hint(svg("0 0 60 50", person(20, 30, 0.9, E) + person(42, 30, 0.9, "#94a3b8")), "Je peux toujours demander.", "À un proche, ou au médiateur numérique de la médiathèque.", 50, "blue"))
    + K.sec("À GARDER", "Et si j'ai cliqué ?", CLICKED
        + K.hint(svg("0 0 60 56", shield(30, 30, 1.1)), "Aide gratuite et conseils", "<b>cybermalveillance.gouv.fr</b> · Signaler un e-mail : <b>signal-spam.fr</b> · Un SMS : le <b>33700</b>.", 50, "blue"))
    + K.keep("Se faire avoir n'est pas une honte.", "Ces escrocs sont des professionnels. J'agis calmement, et vite."))

K.render([recto, verso], "email-seance-5.pdf")
