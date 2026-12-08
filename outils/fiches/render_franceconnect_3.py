from kit import *
from draw_cfc import *
K = Kit("franceconnect"); C = K.C

def post_office(x, y, s=1.0):
    return f'''<g transform="translate({x},{y}) scale({s})"><path d="M0 26 L45 2 L90 26 Z" fill="#fde68a" stroke="#92400e" stroke-width="2.5" stroke-linejoin="round"/>
<rect x="8" y="26" width="74" height="54" fill="#fff7ed" stroke="#92400e" stroke-width="2.5"/>
<rect x="34" y="50" width="22" height="30" fill="#fbbf24" stroke="#92400e" stroke-width="2"/>
<rect x="14" y="34" width="62" height="12" rx="2" fill="#fbbf24"/><text x="45" y="43.5" font-size="9" font-weight="900" fill="#78350f" text-anchor="middle">LA POSTE</text></g>'''

POSTE = svg("0 0 300 120", f'''{post_office(4, 14, 1.15)}{text(56, 118, "vérifiée une fois", 11.5, 800, MUTE, "middle")}
{arrow(116, 60, 146, 60, O)}
{phone(156, 4, 0.72, f'<text x="54" y="46" font-size="15" font-weight="900" fill="{INK}" text-anchor="middle">code</text><text x="54" y="74" font-size="22" fill="{INK}" text-anchor="middle" letter-spacing="3">••••</text>' + check(54, 108, 14))}
{text(270, 50, "je", 13, 900, G, "middle")}{text(270, 66, "valide", 13, 900, G, "middle")}''')
FRID = svg("0 0 300 120", f'''{id_card(8, 30, 1.3)}{text(66, 118, "format carte bancaire", 11.5, 800, MUTE, "middle")}
{''.join(f'<path d="M{140+i*9} {48-i*6} a{14+i*8} {14+i*8} 0 0 1 0 {26+i*12}" fill="none" stroke="{O}" stroke-width="3" stroke-linecap="round"/>' for i in range(3))}
{phone(184, 4, 0.72, text(54, 68, "France", 15, 900, C, "middle") + text(54, 88, "Identité", 15, 900, C, "middle"))}''')

NOTIF = svg("0 0 180 210", f'''<rect x="14" y="2" width="152" height="206" rx="22" fill="#1e293b"/><rect x="24" y="20" width="132" height="172" rx="8" fill="#f8fafc"/>
<rect x="30" y="28" width="120" height="156" rx="10" fill="#fff" stroke="#cbd5e1"/>
{text(90, 46, "L'Identité Numérique", 10, 800, MUTE, "middle")}
<rect x="36" y="56" width="108" height="26" rx="7" fill="#fff7ed" stroke="{O}" stroke-width="3"/>{text(90, 74, "Service des impôts", 11.5, 900, INK, "middle")}
{text(90, 98, "souhaite vérifier", 11, 600, INK, "middle")}{text(90, 112, "votre identité.", 11, 600, INK, "middle")}
{text(90, 134, "Est-ce bien vous ?", 12, 900, INK, "middle")}
<rect x="36" y="146" width="50" height="28" rx="7" fill="#fff" stroke="{R}" stroke-width="2"/>{text(61, 164, "Refuser", 10.5, 900, R, "middle")}
<rect x="92" y="146" width="52" height="28" rx="7" fill="{G}"/>{text(118, 164, "C'est moi", 10.5, 900, "#fff", "middle")}''')

YES = svg("0 0 60 60", check(30, 30, 26))
NO = svg("0 0 60 60", cross(30, 30, 26))

recto = K.page(3, 3, "Recto", "FranceConnect+ et les pièges",
  "Je valide sur mon téléphone seulement si c'est moi qui ai demandé.",
  K.sec("FRANCECONNECT+", "L'identité renforcée",
    K.row(K.cell(POSTE, "L'Identité Numérique La Poste", "Une application sur le téléphone. Mon identité est vérifiée une fois (au bureau de poste, par exemple). Pour me connecter : je valide sur le téléphone, avec mon code secret."),
          K.cell(FRID, "France Identité", "L'application de l'État, avec la carte d'identité au format carte bancaire : le téléphone lit sa puce.")) +
    K.hint(svg("-30 -28 60 56", shield(0, 0, 1.0, G)), "Pour les démarches sensibles", "Certains sites demandent FranceConnect+ : c'est la version renforcée de FranceConnect.", w=56, tone="blue")) +
  K.sec("SUR LE TÉLÉPHONE", "Je valide seulement si c'est moi",
    K.row(K.cell(NOTIF, "Le message reçu", "Je lis le nom du service qui demande.", flex=0.9),
          '<div style="flex:1.3;display:flex;flex-direction:column;gap:10px">' +
          K.cellhz(YES, "Je viens de cliquer sur FranceConnect+", "Le nom du service correspond : <b>je valide</b>, et je tape mon code.", 56) +
          K.cellhz(NO, "Je n'ai rien demandé", "<b>Je refuse.</b> Quelqu'un essaie peut-être d'utiliser mon identité.", 56) + '</div>')))

# --- verso ---
def tag(x, y, w=74):
    return f'<rect x="{x}" y="{y}" width="{w}" height="20" rx="10" fill="{R}"/><text x="{x+w/2}" y="{y+14}" font-size="11" font-weight="900" fill="#fff" text-anchor="middle">ARNAQUE</text>'

TRAP1 = svg("0 0 200 150", f'''<rect x="4" y="4" width="192" height="108" rx="10" fill="#fff" stroke="#94a3b8" stroke-width="1.5"/>
<g transform="translate(14,14)"><path d="M2 8 q0 -6 6 -8 l6 0 l3 9 l-5 4 q3 7 10 10 l4 -5 l9 3 l0 6 q-2 6 -8 6 q-26 -4 -25 -25 z" fill="{INK}"/></g>
{text(56, 30, "« Agent", 12, 900, INK)}{text(56, 44, "FranceConnect »", 12, 900, INK)}
<rect x="10" y="52" width="180" height="56" rx="8" fill="#fef2f2" stroke="{R}" stroke-width="2"/>
{text(18, 70, "Je finalise votre", 12, 700, INK)}{text(18, 84, "inscription.", 12, 700, INK)}{text(18, 100, "Votre n° de sécu ?", 12, 900, R)}
{tag(63, 120)}''')
TRAP2 = svg("0 0 200 150", f'''<rect x="4" y="4" width="192" height="108" rx="10" fill="#fff" stroke="#94a3b8" stroke-width="1.5"/>
{envelope(14, 14, 0.55)}{text(56, 30, "Compte suspendu", 12, 900, INK)}{text(56, 44, "sous 24 h", 12, 900, R)}
{text(14, 68, "Confirmez vos infos :", 12, 700, MUTE)}
<rect x="10" y="76" width="180" height="24" rx="6" fill="#fef2f2" stroke="{R}" stroke-width="2"/>{text(100, 92, "franceconnect-verification.com", 10.5, 800, R, "middle")}
{tag(63, 120)}''')
TRAP3 = svg("0 0 200 150", f'''<rect x="4" y="4" width="192" height="108" rx="10" fill="#fff" stroke="#94a3b8" stroke-width="1.5"/>
<rect x="12" y="12" width="150" height="62" rx="12" fill="#e2e8f0"/>{text(22, 32, "Remboursement", 12, 900, INK)}{text(22, 47, "en attente.", 12, 900, INK)}{text(22, 66, "Connectez-vous :", 12, 700, MUTE)}
<rect x="10" y="80" width="180" height="24" rx="6" fill="#fef2f2" stroke="{R}" stroke-width="2"/>{text(100, 96, "ameli-rembourse.info", 12, 800, R, "middle")}
{tag(63, 120)}''')

def mini(body): return svg("0 0 72 50", body)
HAND = '<g transform="translate(20,7) scale(1.0)"><path d="M2 8 q0 -6 6 -8 l6 0 l3 9 l-5 4 q3 7 10 10 l4 -5 l9 3 l0 6 q-2 6 -8 6 q-26 -4 -25 -25 z" fill="#dc2626"/></g>'
RECAP = [
 (mini(HAND), "Un appel ?", "Personne de FranceConnect ne m'appelle : je raccroche."),
 (mini(f'<path d="M14 25 h44" stroke="{B}" stroke-width="4"/><path d="M14 31 h44" stroke="{B}" stroke-width="0"/>' + cross(56, 25, 13)), "Un lien reçu ?", "Je ne passe jamais par un lien reçu : je vais moi-même sur le site, et je clique sur le bouton."),
 (mini(f'<rect x="2" y="12" width="68" height="26" rx="13" fill="#fff" stroke="{O}" stroke-width="2.5"/>' + text(36, 30, "gouv.fr", 14, 900, INK, "middle")), "Le vrai nom", "franceconnect.gouv.fr"),
 (mini(envelope(12, 6, 0.8) + text(64, 34, "?", 22, 900, O, "middle")), "Un e-mail bizarre ?", "« Vous vous êtes connecté(e) » alors que je n'ai rien fait ? Je change le mot de passe du compte utilisé."),
]

verso = K.page(3, 3, "Verso", "Les faux FranceConnect",
  "Trois pièges à reconnaître, et mes réflexes.",
  K.sec("LES PIÈGES", "Ils imitent FranceConnect",
    K.row(K.cell(TRAP1, "Le faux agent", "Il m'appelle et demande mon numéro de sécurité sociale."),
          K.cell(TRAP2, "Le faux e-mail", "Il fait peur (« compte suspendu ») et donne un lien."),
          K.cell(TRAP3, "Le faux SMS", "Il promet un remboursement et donne un lien."))) +
  K.sec("MES RÉFLEXES", "Ce que je fais", K.recap(RECAP)) +
  K.keep("Je ne valide jamais une demande que je n'ai pas faite.", "Et si je doute : je demande !"))

K.render([recto, verso], "franceconnect-seance-3.pdf")
