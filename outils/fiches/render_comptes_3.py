from kit import *
from draw_cfc import *
K = Kit("comptes"); C = K.C

# --- recto ---
PWD = svg("0 0 200 120", f'''<rect x="4" y="4" width="192" height="112" rx="10" fill="#fff" stroke="#cbd5e1"/>
{field(14, 10, 172, "Mot de passe", "••••••••", dots=True, hl=True)}{button(14, 56, 172, "Se connecter", C, 26, 12.5)}
{num(100, 102, 1, C)}''')
SMS = svg("0 0 200 120", f'''{sms_phone(52, 0, 0.78, "Mon site", "Votre code :", "482 913")}
{num(166, 102, 2, C)}''')
BLOCK = svg("0 0 200 120", f'''{hacker(56, 52, 1.2)}{key_icon(10, 88, 0.7)}
{phone(122, 14, 0.5)}{cross(150, 52, 22)}{text(150, 112, "pas de code", 12, 900, R, "middle")}''')
GIVE = svg("0 0 150 80", f'''<rect x="4" y="18" width="78" height="40" rx="10" fill="#dcfce7" stroke="{G}" stroke-width="2.5"/>{text(43, 44, "482 913", 16, 900, INK, "middle")}
{arrow(86, 38, 104, 38, R)}<g transform="translate(110,22)"><path d="M2 8 q0 -6 6 -8 l6 0 l3 9 l-5 4 q3 7 10 10 l4 -5 l9 3 l0 6 q-2 6 -8 6 q-26 -4 -25 -25 z" fill="{INK}"/></g>{cross(132, 66, 12)}''')

FCPAGE = svg("0 0 300 120", f'''{browser(2, 2, 296, 116, "impots.gouv.fr")}
{text(16, 52, "Connexion", 13, 900, INK)}{fc_btn(16, 62, 200, h=38)}
<rect x="10" y="56" width="212" height="50" rx="11" fill="none" stroke="{O}" stroke-width="3" stroke-dasharray="6 4"/>{cursor(196, 86)}
{arrow(232, 82, 262, 82, O)}{key_icon(244, 40, 0.65)}''')
ADDR = svg("0 0 140 90", f'''<rect x="2" y="20" width="136" height="30" rx="15" fill="#fff" stroke="{O}" stroke-width="3"/>
{lock(10, 26, 0.38)}{text(30, 40, "impots.gouv.fr", 13, 900, INK)}{magnifier(110, 70, 0.8)}''')

def mini(body): return svg("0 0 72 50", body)
RECAP = [
 (mini(f'<rect x="6" y="8" width="60" height="34" rx="9" fill="#dcfce7" stroke="{G}" stroke-width="2.5"/>' + text(36, 32, "SMS", 15, 900, G, "middle")), "Le code SMS", "Je dis oui quand un site le propose. Je le tape moi-même, je ne le donne jamais."),
 (mini(f'<g transform="translate(16,6) scale(1.1)"><path d="M2 8 q0 -6 6 -8 l6 0 l3 9 l-5 4 q3 7 10 10 l4 -5 l9 3 l0 6 q-2 6 -8 6 q-26 -4 -25 -25 z" fill="{R}"/></g>'), "Un appel urgent", "Je raccroche. Doute ? J'appelle le numéro au dos de ma carte."),
 (mini(key_icon(2, 12, 0.75) + text(64, 38, "?", 28, 900, O, "middle")), "Oubli", "« Mot de passe oublié ? », jamais deviner au hasard."),
]

recto = K.page(3, 3, "Recto", "Codes, oublis et pirates",
  "Le code par SMS protège mon compte. Je le garde pour moi.",
  K.sec("2 CLÉS", "La double sécurité : le code par SMS",
    K.row(K.cell(PWD, "Le mot de passe", "La 1<sup>re</sup> clé : <b>ce que je sais</b>."),
          K.cell(SMS, "Le code reçu par SMS", "La 2<sup>e</sup> clé : <b>ce que j'ai</b>, mon téléphone."),
          K.cell(BLOCK, "Le pirate est bloqué", "Même avec mon mot de passe volé, il n'a pas mon téléphone. Quand un site le propose, <b>je dis oui !</b>")) +
    K.hint(GIVE, "Le code par SMS ne se donne JAMAIS", "Je le tape moi-même, sur le site. Aucun conseiller, aucun technicien, aucune banque ne me le demandera par téléphone.", w=140, tone="red")) +
  K.sec("FRANCECONNECT", "Une seule clé pour l'État",
    K.cellhz(FCPAGE, "Comment ça marche", "Sur impots.gouv.fr, ameli, la CAF… je clique sur « S'identifier avec FranceConnect », puis je choisis un compte que j'ai déjà (ameli, les impôts…). <b>Une seule clé</b> pour tous les services publics, et c'est l'État qui gère la sécurité. Comme toujours, <b>je vérifie le vrai nom du site</b> avant.", 300) +
    "") +
  K.sec("À GARDER", "Mes réflexes", K.recap(RECAP)))

# --- verso ---
CALL = svg("0 0 330 160", f'''{call_phone(4, 2, 1.0, "Service fraude", "de votre banque")}
{bubble(124, 14, 200, 104, ["« Un paiement suspect", "de 849 € est en cours.", "Lisez-moi vite le code", "reçu par SMS pour", "l'annuler ! »"], "#fef2f2", R, 12, tail="none")}
<path d="M124 60 l-12 8 l12 6" fill="#fef2f2" stroke="{R}" stroke-width="2"/>{warn(300, 140, 0.8, R)}''')
URG = svg("0 0 120 70", f'''{clock(40, 35, 1.6)}{text(94, 45, "vite !", 18, 900, R, "middle")}''')
CODE = svg("0 0 120 70", f'''<rect x="10" y="12" width="76" height="46" rx="10" fill="#dcfce7" stroke="{G}" stroke-width="2"/>{text(48, 43, "482 913", 17, 900, INK, "middle")}{cross(96, 22, 16)}''')
NAME = svg("0 0 120 70", f'''{id_card(10, 6, 0.9)}{text(110, 40, "?", 28, 900, O, "middle")}''')

FORGOT = svg("0 0 300 112", f'''<rect x="2" y="2" width="296" height="108" rx="10" fill="#fff" stroke="#cbd5e1"/>
{field(14, 6, 272, "Mot de passe", "", h=22)}{button(14, 48, 272, "Se connecter", C, 26, 12.5)}
<rect x="60" y="80" width="180" height="24" rx="7" fill="none" stroke="{O}" stroke-width="3"/>
{text(150, 97, "Mot de passe oublié ?", 13, 900, B, "middle")}<path d="M88 99 h124" stroke="{B}" stroke-width="1.5"/>{cursor(226, 92)}''')
HACKED = svg("0 0 300 112", f'''{hacker(40, 54, 1.1)}
{num(110, 22, 1, C)}{lock(126, 6, 0.65)}{text(162, 28, "nouveau mot de passe", 12, 800, INK)}
{num(110, 58, 2, C)}{envelope(128, 46, 0.5)}{text(162, 64, "je préviens", 12, 800, INK)}
{num(110, 94, 3, C)}{phone(130, 78, 0.18)}{text(162, 100, "code par SMS", 12, 800, INK)}''')

verso = K.page(3, 3, "Verso", "Le faux conseiller, l'oubli, le piratage",
  "Pas de panique : il y a toujours une solution.",
  K.sec("PIÈGE", "Le faux conseiller",
    K.row(K.cell(CALL, flex=1.6),
          f'<div style="flex:1;display:flex;flex-direction:column;gap:8px">' +
          K.cellhz(URG, "Il me presse", "Pour m'empêcher de réfléchir.", 74) +
          K.cellhz(CODE, "Il veut le code", "Le donner, c'est valider le vol.", 74) +
          K.cellhz(NAME, "Il connaît mon nom ?", "Ça se vole : ça ne prouve rien.", 74) + '</div>') +
    K.hint("", "Le réflexe : je raccroche", "Si j'ai un doute, j'appelle le numéro au dos de ma carte. La vraie banque me confirmera que tout va bien.", tone="blue")) +
  K.sec("PAS DE PANIQUE", "Oubli et piratage",
    K.row(K.cell(FORGOT, "Mot de passe oublié", "Sous « Se connecter », le lien « Mot de passe oublié ? ». Un e-mail arrive avec un lien, valable peu de temps, pour en choisir un nouveau. Je ne devine pas au hasard : le compte pourrait se bloquer."),
          K.cell(HACKED, "Compte piraté ?", "Messages bizarres en mon nom, connexion inconnue, mot de passe qui ne marche plus… Je change le mot de passe (en allant moi-même sur le site), je préviens mes contacts, j'active le code par SMS.")) +
    "") +
  K.keep("Le code par SMS, je ne le donne jamais.", "Un souci ? Aucune honte, et de l'aide gratuite : cybermalveillance.gouv.fr… et votre médiateur numérique !"))

K.render([recto, verso], "comptes-seance-3.pdf")
