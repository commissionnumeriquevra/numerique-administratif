from kit import *
from draw_cfc import *
K = Kit("comptes"); C = K.C

# --- recto ---
HOUSE = svg("0 0 210 92", f'''{house(4, 2, 0.9)}{mailbox(122, 34, 1.0, "12")}
<rect x="104" y="4" width="102" height="24" rx="6" fill="#fff" stroke="{O}" stroke-width="2.5"/>
{text(155, 21, "l'adresse", 13, 900, INK, "middle")}''')
KEY = svg("0 0 210 92", f'''{house(4, 2, 0.9)}{key_icon(108, 48, 1.3)}
<rect x="104" y="4" width="102" height="24" rx="6" fill="#fff" stroke="{O}" stroke-width="2.5"/>
{text(155, 21, "la clé", 13, 900, INK, "middle")}''')

def frame(n, body, cap):
    return svg("0 0 170 126", f'''<rect x="2" y="2" width="166" height="122" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>
{num(18, 18, n, C)}{body}''')

S1 = frame(1, f'''{field(36, 6, 126, "Nom", "Dupont", req=True, h=18)}{field(10, 44, 152, "Adresse e-mail", "marie@exemple.fr", hl=True, req=True, h=20)}
{field(10, 84, 152, "Téléphone", "", h=18)}''', "Je remplis les *")
S2 = frame(2, f'''{field(36, 6, 126, "Mot de passe", "••••••", dots=True, eye=True, h=20)}
{field(10, 50, 152, "Confirmer", "••••••", dots=True, eye=False, hl=True, h=20)}
<text x="85" y="114" font-size="12" font-weight="900" fill="{G}" text-anchor="middle">identiques ✔</text>''', "Je le tape 2 fois")
S3 = frame(3, f'''<rect x="10" y="38" width="152" height="80" rx="8" fill="#fff" stroke="#cbd5e1"/>
{checkbox(18, 48, True, "J'accepte les", hl=True, size=11.5)}<text x="39" y="74" font-size="11.5" font-weight="600" fill="{INK}">conditions</text>
{checkbox(18, 88, False, "La pub : non", size=11.5)}''', "J'accepte")
S4 = frame(4, f'''<rect x="10" y="34" width="152" height="86" rx="8" fill="#fff" stroke="#cbd5e1"/>
{envelope(18, 42, 0.62)}<text x="62" y="54" font-size="11.5" font-weight="800" fill="{INK}">Confirmez</text><text x="62" y="67" font-size="10.5" fill="{MUTE}">votre compte</text>
<rect x="20" y="82" width="132" height="26" rx="7" fill="{C}"/><text x="86" y="99" font-size="12" font-weight="800" fill="#fff" text-anchor="middle">Confirmer</text>
<rect x="16" y="78" width="140" height="34" rx="9" fill="none" stroke="{O}" stroke-width="3"/>{cursor(130, 96)}''', "Je clique le lien")

SPAM = svg("0 0 170 80", f'''<rect x="2" y="2" width="166" height="76" rx="10" fill="#fff" stroke="#cbd5e1"/>
{text(12, 22, "Réception", 13, 700, MUTE)}<rect x="6" y="30" width="158" height="24" rx="6" fill="#fff7ed" stroke="{O}" stroke-width="2.5"/>
{text(14, 47, "Indésirables (1)", 14, 900, "#9a3412")}{text(12, 72, "Envoyés", 13, 700, MUTE)}''')

recto = K.page(1, 3, "Recto", "Mon compte, c'est ma clé",
  "Comme une maison : une adresse pour la trouver, une clé pour entrer.",
  K.sec("L'IDÉE", "Identifiant et mot de passe",
    K.row(K.cell(HOUSE, f"{K.tag('Identifiant', B)} = l'adresse", "Il dit <b>quelle</b> maison. Souvent, c'est mon adresse e-mail. <b>Je peux le donner.</b>"),
          K.cell(KEY, f"{K.tag('Mot de passe', O)} = la clé", "Il prouve que la maison est bien à moi. <b>Il reste secret.</b>")) +
    K.hint("", "Le bon réflexe", "Je donne mon identifiant comme une adresse. Je garde mon mot de passe comme une clé. Jamais les deux à n'importe qui !", tone="blue")) +
  K.sec("PAS À PAS", "Créer un compte",
    K.row(K.cellhz(S1, "Je remplis le formulaire", "Nom, prénom, adresse e-mail. Les cases avec une étoile <b>*</b> sont obligatoires.", 170),
          K.cellhz(S2, "Je choisis un mot de passe, et je le confirme", "Le retaper vérifie qu'il n'y a pas de faute de frappe.", 170)) +
    K.row(K.cellhz(S3, "J'accepte les conditions d'utilisation", "Je laisse <b>décochée</b> la pub si je n'en veux pas.", 170),
          K.cellhz(S4, "Je clique sur le lien de l'e-mail de confirmation", "Il arrive dans ma messagerie.", 170)) +
    K.hint(SPAM, "L'e-mail de confirmation n'arrive pas ?", "Il est parfois rangé dans les <b>Indésirables</b>. Je regarde dans ce dossier.", w=160)))

# --- verso ---
EYE = svg("0 0 300 92", f'''<rect x="2" y="2" width="296" height="88" rx="10" fill="#fff" stroke="#cbd5e1"/>
{field(12, 6, 276, "Caché :", "••••••", dots=True, eye=True)}
{field(12, 46, 276, "Après un clic sur l'œil :", "Exemple-a-ne-pas-reprendre", eye=False)}''')
CAPS = svg("0 0 300 92", f'''{keycap(10, 18, "Verr. Maj", 110, 58, hl=True, size=17)}
<circle cx="108" cy="28" r="5" fill="{G}"/>
{text(150, 40, "Lilas", 22, 900, G)}{text(150, 80, "LILAS", 22, 900, R)}
{text(250, 66, "≠", 38, 900, INK)}''')
SHARED = svg("0 0 300 100", f'''{screen(8, 4, 130, 80)}{person(200, 50, 1.1)}{person(250, 50, 1.1, "#94a3b8")}
<rect x="17" y="22" width="106" height="24" rx="6" fill="{R}"/>{text(70, 38, "Se déconnecter", 11, 900, "#fff", "middle")}
<rect x="13" y="18" width="114" height="32" rx="9" fill="none" stroke="{O}" stroke-width="3"/>
{checkbox(18, 58, False, "Se souvenir", size=11)}<path d="M16 56 l20 20 M36 56 l-20 20" stroke="{R}" stroke-width="3" stroke-linecap="round"/>''')
HOME = svg("0 0 300 100", f'''{house(40, 6, 0.95)}{phone(170, 0, 0.64, lock(34, 46, 1.0))}
{check(258, 80, 16)}''')

def mini(body): return svg("0 0 72 50", body)
RECAP = [
 (mini(envelope(8, 6, 0.95)), "Identifiant", "L'adresse du compte, souvent mon e-mail. Je peux le donner."),
 (mini(key_icon(2, 10, 0.95)), "Mot de passe", "La clé. Il reste secret, je ne le donne à personne."),
  (mini(f'<path d="M14 25 q22 -20 44 0 q-22 20 -44 0 z" fill="#fff" stroke="{O}" stroke-width="3"/><circle cx="36" cy="25" r="6" fill="{O}"/>'), "Petit œil", "Il affiche ce que je tape, pour corriger."),
 (mini(f'<rect x="20" y="4" width="26" height="42" rx="3" fill="#ede9fe" stroke="{C}" stroke-width="3"/><path d="M40 25 h24" stroke="{R}" stroke-width="4" stroke-linecap="round"/><path d="M58 18 l8 7 l-8 7 z" fill="{R}"/>'), "Se déconnecter", "Toujours, en partant d'un ordinateur partagé."),
]

verso = K.page(1, 3, "Verso", "Se connecter sans stress",
  "Vérifier ce que je tape, et partir proprement.",
  K.sec("CONNEXION", "Vérifier ce que je tape",
    K.row(K.cell(EYE, "Le petit œil", "Il affiche ce que je tape : pratique pour corriger une faute."),
          K.cell(CAPS, "Attention à Verr. Maj", "Si elle est allumée, tout s'écrit en majuscules. « Lilas » et « LILAS », ce n'est pas pareil !"))) +
  K.sec("EN PARTANT", "Se déconnecter, ou pas ?",
    K.row(K.cell(SHARED, "Ordinateur partagé", "À la médiathèque, chez un ami, à l'hôtel : je me <b>déconnecte toujours</b> en partant. Je ne coche <b>jamais</b> « Se souvenir de moi »."),
          K.cell(HOME, "Mon ordinateur, mon téléphone", "S'ils sont protégés par un code, je peux rester connecté : c'est fait pour ça."))) +
  K.sec("À GARDER", "Les mots du compte", K.recap(RECAP)) +
  K.keep("Mon identifiant, je le donne. Mon mot de passe, je le garde.", "Comme l'adresse et la clé de ma maison."))

K.render([recto, verso], "comptes-seance-1.pdf")
