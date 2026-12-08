from kit import *
from email_common import *

K = Kit("email")

def fish(x, y, s=1.0, col="#38bdf8"):
    return f'''<g transform="translate({x},{y}) scale({s})"><path d="M0 10 C8 0 24 0 32 10 C24 20 8 20 0 10 Z" fill="{col}" stroke="#0c4a6e" stroke-width="1.6"/>
<path d="M32 10 L42 2 V18 Z" fill="{col}" stroke="#0c4a6e" stroke-width="1.6" stroke-linejoin="round"/><circle cx="8" cy="8" r="2" fill="#0c4a6e"/></g>'''

FISHING = svg("0 0 400 150", f'''
<rect x="0" y="56" width="400" height="94" rx="12" fill="#e0f2fe"/>
<path d="M0 60 q20 -8 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0" fill="none" stroke="#7dd3fc" stroke-width="3"/>
{person(30, 30, 1.1, "#334155")}
<path d="M44 26 L200 4" stroke="#78350f" stroke-width="5" stroke-linecap="round"/>
<path d="M200 4 L206 74" stroke="#334155" stroke-width="1.5"/>
{envelope(186, 72, 0.6, "#fff7ed", O)}{ring(180, 66, 48, 36, O, 3, 6)}
{fish(40, 84, 1.2)}{fish(110, 106, 1.1)}{fish(260, 80, 1.2)}{fish(320, 108, 1.1)}{fish(330, 68, 0.9)}{fish(130, 72, 0.9)}
{text(200, 142, "l'appât : un faux message", 15, 900, "#0c4a6e", "middle")}''')

def listsvg(items, col, mark):
    rows = ''.join(f'{mark(16, 22 + i*30, 10)}{text(34, 27 + i*30, t, 14, 700)}' for i, t in enumerate(items))
    return svg(f"0 0 300 {12 + len(items)*30}", rows)

SAFE = listsvg(["Recevoir un faux message", "L'ouvrir et le lire", "Le supprimer", "Le mettre dans les Indésirables"], G, check)
DANGER = listsvg(["Cliquer sur le lien", "Ouvrir une pièce jointe inattendue", "Donner un code, une carte", "Appeler le numéro indiqué", "Payer"], R, cross)

DOOR = svg("0 0 300 160", f'''
<rect x="16" y="10" width="96" height="144" rx="6" fill="#d97706" stroke="#78350f" stroke-width="3"/>
<circle cx="96" cy="86" r="5" fill="#fde68a"/>{text(64, 44, "fermée", 17, 900, "#fff", "middle")}
{person(196, 84, 1.7, "#475569")}
<rect x="166" y="90" width="60" height="28" rx="4" fill="#fff" stroke="{O}" stroke-width="3"/>{text(196, 110, "BADGE", 13, 900, INK, "middle")}
{clock(262, 36, 18, "#9a3412", "#fff7ed")}''')

recto = K.page(4, 5, "Recto", "Les arnaques : comprendre",
    "Recevoir un faux message ne veut pas dire que j'ai fait une erreur. Tout le monde en reçoit.",
    K.sec("L'IDÉE", "L'hameçonnage, c'est quoi ?",
        K.row(K.cell(FISHING, flex=1.3),
              f'<div class="cell" style="flex:1"><div class="d" style="font-size:12pt;line-height:1.35">L\'escroc lance un <b>appât</b> à des milliers de personnes, au hasard.<br><b>Je ne suis pas visé</b> : mon adresse est dans une liste, comme celle de tout le monde.<br>Son but : me faire <b>cliquer</b>, <b>payer</b> ou <b>donner un code</b>.</div></div>')
        + '<p class="lead" style="margin:6px 0 0;color:#475569">En anglais, on dit « phishing » (de « fishing », la pêche).</p>')
    + K.sec("RASSURANT", "Ce qui est sans danger… et ce qui l'est",
        K.row(K.cell(SAFE, K.tag("Sans danger", G)), K.cell(DANGER, K.tag("Danger : ce qu'on me demande", R))))
    + K.sec("COMME À LA PORTE", "Le faux agent",
        K.cellhz(DOOR, "« Je viens de la compagnie d'électricité, sinon on coupe ce soir ! »",
            "Je n'ouvre pas. J'appelle moi-même la compagnie, au numéro que je connais.<br>Un faux e-mail, c'est pareil : <b>un costume</b> (un nom connu), <b>de l'urgence</b>, <b>une demande</b>. J'ai toujours le droit de ne rien faire.", 240)))

# --- verso ---
FAKE = svg("0 0 660 116", f'''
{win(4, 4, 652, 108, "Ma messagerie")}
{text(20, 50, "Remboursement en attente", 16, 900)}
<circle cx="36" cy="82" r="16" fill="#0369a1"/>{text(36, 87, "AM", 12, 900, "#fff", "middle")}
{text(62, 80, "Assurance Maladie", 15, 900)}{ring(56, 62, 156, 26, "#94a3b8", 2, 6)}
{text(222, 80, "&lt;remboursement@ameli-securite.info&gt;", 15, 700, INK)}
{ring(338, 62, 186, 26, O, 3.5, 6)}
{text(62, 102, "À : moi · Aujourd'hui 08:14", 12, 600, MUTE)}

''')

def step(n, t, d):
    return f'''<div style="flex:1;display:flex;gap:8px;align-items:flex-start"><span style="flex:0 0 26px;height:26px;border-radius:50%;background:{O};color:#fff;font-weight:900;text-align:center;line-height:26px">{n}</span>
<div style="font-size:11.5pt;line-height:1.3"><b>{t}</b><br>{d}</div></div>'''

Q1 = '<div style="display:flex;gap:12px;margin-top:8px">' + step(1, "Le nom est un costume", "N'importe qui peut écrire « Assurance Maladie ».") + step(2, "L'adresse est la carte d'identité", "Je clique sur le nom, ou je le touche.") + step(3, "Je lis la fin, après le @", "ameli-securite.info n'est pas ameli.fr : c'est un faux.") + '</div>'

def q_icon(kind):
    if kind == 1: b = magnifier(26, 20, 1.0)
    elif kind == 2: b = f'{text(30, 32, "?", 30, 900, "#7c3aed", "middle")}'
    elif kind == 3: b = clock(30, 22, 16, "#9a3412", "#fff7ed")
    elif kind == 4: b = key_icon(14, 6, 1.1)
    else: b = link_icon(16, 12, 1.0)
    return svg("0 0 60 44", b)

FIVE = (lambda h: h.replace('class="g"', 'class="g" style="width:210px"'))(K.recap([
 (q_icon(1), "Qui m'écrit ?", "Je regarde l'adresse, pas seulement le nom."),
 (q_icon(2), "Je l'attendais ?", "Un colis, un remboursement… que je n'ai pas demandé ?"),
 (q_icon(3), "On me presse ?", "Urgence, menace, cadeau trop beau. Un vrai organisme laisse le temps."),
 (q_icon(4), "On me demande quoi ?", "Un code, une carte, un mot de passe, un paiement ?"),
 (q_icon(5), "Où mène le lien ?", "Je pose la souris dessus sans cliquer, je lis le vrai nom du site."),
]))

NEVER = svg("0 0 580 92", f'''
{key_icon(30, 16, 1.3)}{text(50, 80, "mot de passe", 13, 800, INK, "middle")}
{phone(140, 6, 0.4)}{text(162, 80, "code SMS", 13, 800, INK, "middle")}
{card_bank(250, 18, 1.2)}{text(276, 80, "carte bancaire", 13, 800, INK, "middle")}
<circle cx="396" cy="36" r="22" fill="#fde68a" stroke="#92400e" stroke-width="2.5"/>{text(396, 44, "€", 22, 900, "#92400e", "middle")}{text(396, 80, "payer", 13, 800, INK, "middle")}
{screen(484, 10, 64, 44)}{arrow(516, 22, 516, 42, R, 3)}{text(516, 84, "installer", 13, 800, INK, "middle")}
''')

verso = K.page(4, 5, "Verso", "La méthode des 5 questions",
    "Avant de cliquer, je me pose 5 questions.",
    K.sec("À GARDER", "Les 5 questions", FIVE)
    + K.sec("QUESTION 1", "Qui m'écrit vraiment ?", FAKE + Q1)
    + K.sec("QUESTION 4", "Jamais demandé par e-mail",
        NEVER + K.lead("Ni ma banque, ni les impôts, ni l'Assurance Maladie, ni La Poste, ni la police."))
    + K.keep("Si une seule réponse m'inquiète : je ne clique pas.", "Je vérifie par moi-même. J'ai toujours le droit de ne rien faire."))

K.render([recto, verso], "email-seance-4.pdf")
