from kit import *
from email_common import *

K = Kit("email")

# --- Comme une lettre ---
LETTER = svg("0 0 300 120", f'''
<g transform="translate(10,22)"><rect x="0" y="0" width="96" height="62" rx="6" fill="#fff" stroke="#334155" stroke-width="2.5"/>
<path d="M2 3 L48 36 L94 3" fill="none" stroke="#334155" stroke-width="2.5"/>{stamp(70,6,1.0)}</g>
{text(58, 112, "1 à 3 jours", 13, 900, MUTE, "middle")}
{arrow(118, 52, 178, 52, O, 4)}
<path d="M140 30 l10 -14 l-3 12 h9 l-10 14 l3 -12 z" fill="{O}"/>
<g transform="translate(192,22)"><rect x="0" y="0" width="96" height="62" rx="6" fill="#ecfeff" stroke="{E}" stroke-width="2.5"/>
<path d="M2 3 L48 36 L94 3" fill="none" stroke="{E}" stroke-width="2.5"/>
<circle cx="48" cy="46" r="11" fill="{E}"/><text x="48" y="51" font-size="15" font-weight="900" fill="#fff" text-anchor="middle">@</text></g>
{text(238, 112, "quelques secondes", 12.5, 900, E, "middle")}''')

COMPARE = '<table style="width:100%;border-collapse:collapse;font-size:12pt">' + ''.join(
    f'<tr><td style="padding:5px 4px;border-bottom:1.5px solid #e2e8f0;color:#475569">{a}</td><td style="padding:5px 4px;border-bottom:1.5px solid #e2e8f0;color:#f59e0b;font-weight:900">→</td><td style="padding:5px 4px;border-bottom:1.5px solid #e2e8f0;font-weight:800;color:#164e63">{b}</td></tr>'
    for a, b in [("L'adresse postale", "l'adresse e-mail"), ("La boîte aux lettres", "la boîte de réception"),
                 ("Le facteur", "Internet"), ("Le timbre", "gratuit")]) + '</table>'

# --- Lire une adresse ---
ADDR = svg("0 0 660 120", f'''
<rect x="4" y="8" width="652" height="56" rx="28" fill="#fff" stroke="{E}" stroke-width="2.5"/>
<rect x="30" y="18" width="232" height="36" rx="8" fill="#dbeafe"/>
<rect x="268" y="18" width="50" height="36" rx="8" fill="#fde68a"/>
<rect x="324" y="18" width="192" height="36" rx="8" fill="#dcfce7"/>
<rect x="522" y="18" width="96" height="36" rx="8" fill="#fce7f3"/>
{text(146, 46, "marie.dupont", 26, 900, "#1e3a8a", "middle")}
{text(293, 47, "@", 28, 900, "#92400e", "middle")}
{text(420, 46, "laposte", 26, 900, "#14532d", "middle")}
{text(570, 46, ".net", 26, 900, "#831843", "middle")}
{text(146, 88, "l'identifiant", 15, 900, "#1e3a8a", "middle")}{text(146, 106, "le nom choisi", 13, 600, MUTE, "middle")}
{text(293, 88, "l'arobase", 15, 900, "#92400e", "middle")}{text(293, 106, "se lit « chez »", 13, 600, MUTE, "middle")}
{text(420, 88, "le fournisseur", 15, 900, "#14532d", "middle")}{text(420, 106, "gmail, orange, free…", 13, 600, MUTE, "middle")}
{text(570, 88, "l'extension", 15, 900, "#831843", "middle")}{text(570, 106, ".fr, .com, .net…", 13, 600, MUTE, "middle")}''')

ALTGR = svg("0 0 170 52", f'''{keycap(2, 4, "AltGr", 64, 42, True, 14)}{text(80, 33, "+", 20, 900, E, "middle")}
{keycap(96, 4, "", 70, 42, True)}<text x="131" y="22" font-size="15" font-weight="900" fill="{INK}" text-anchor="middle">0</text><text x="131" y="40" font-size="15" font-weight="900" fill="{INK}" text-anchor="middle">à  @</text>''')

def addr_case(addr, ok, why):
    w = 300
    mark = check(w - 18, 26, 13) if ok else cross(w - 18, 26, 13)
    col = G if ok else R
    return svg(f"0 0 {w} 74", f'''<rect x="2" y="8" width="{w-36}" height="36" rx="18" fill="#fff" stroke="{col}" stroke-width="2.5"/>
{text((w-34)/2+2, 32, addr, 16, 800, INK, "middle")}{mark}
{text((w-34)/2+2, 66, why, 15, 900, col, "middle")}''')

CASES = K.row(
    K.cell(addr_case("jean.martin@orange.fr", True, "Correcte")),
    K.cell(addr_case("marie dupont@gmail.com", False, "Il y a un espace")),
) + K.row(
    K.cell(addr_case("paul.roux.gmail.com", False, "Il manque l'arobase @")),
    K.cell(addr_case("élodie@free.fr", False, "Pas d'accent dans une adresse")),
)

recto = K.page(1, 5, "Recto", "Découvrir sa messagerie",
    "Un e-mail, c'est comme une lettre… mais il arrive en quelques secondes, et c'est gratuit.",
    K.sec("IDÉE", "Comme une lettre, en plus rapide",
          K.row(K.cell(LETTER, flex=1.15), K.cell(COMPARE, flex=1)))
    + K.sec("ADRESSE", "Lire une adresse e-mail",
          ADDR
          + K.hint(ALTGR, "Pour taper @ :", "je garde <b>AltGr</b> appuyée, puis j'appuie sur la touche <b>à / 0</b>.", 170)
          + '<div style="height:8px"></div>' + K.lead("<b>Les 4 règles :</b> jamais d'espace · jamais d'accent · une seule @ · tout en minuscules.")
          + CASES))

# --- La boîte de réception ---
def row_msg(y, who, subj, bold, clipit=False, sel=False):
    w = 900 if bold else 500
    bg = f'<rect x="168" y="{y-14}" width="190" height="34" fill="#e0f2fe"/>' if sel else ''
    dot = f'<circle cx="176" cy="{y-2}" r="4" fill="{E}"/>' if bold else ''
    cp = clip(340, y - 13, 0.6) if clipit else ''
    return f'''{bg}{dot}{text(186, y, who, 11.5, w)}{text(186, y+14, subj, 10.5, w if bold else 400, MUTE if not bold else INK)}{cp}
<path d="M168 {y+21} h190" stroke="#e2e8f0"/>'''

INBOX = svg("0 0 660 250", f'''
{win(4, 4, 652, 240, "Ma messagerie")}
<rect x="4" y="26" width="160" height="218" fill="#f8fafc"/><path d="M164 26 v218 M360 26 v218" stroke="#cbd5e1" stroke-width="1.5"/>
<rect x="14" y="38" width="140" height="30" rx="15" fill="{E}"/>{text(84, 58, "Nouveau message", 12, 900, "#fff", "middle")}
{tray(18, 82, 0.6)}{text(46, 96, "Réception", 12, 900)}<rect x="122" y="84" width="24" height="16" rx="8" fill="{E}"/>{text(134, 96, "2", 11, 900, "#fff", "middle")}
{plane(18, 112, 0.6)}{text(46, 124, "Envoyés", 12, 600)}
{pencil(19, 138, 0.6)}{text(46, 152, "Brouillons", 12, 600)}
{envelope(18, 168, 0.36)}{ban(36, 180, 6)}{text(46, 180, "Indésirables", 12, 600)}
{trash(19, 194, 0.6)}{text(46, 208, "Corbeille", 12, 600)}
{row_msg(46, "Médiathèque", "Votre inscription…", True, sel=True)}
{row_msg(90, "Claire", "Photos du week-end", True)}
{row_msg(134, "Mairie", "Programme", False, True)}
{row_msg(178, "Pharmacie", "Commande prête", False)}
{text(376, 48, "Votre inscription à l'atelier", 14, 900)}
{text(376, 66, "De : Médiathèque · Aujourd'hui 9 h 12", 11, 600, MUTE)}
<path d="M376 76 h264" stroke="#e2e8f0"/>
{text(376, 98, "Bonjour,", 12, 500)}{text(376, 116, "nous vous confirmons…", 12, 500)}
{mini_lines(376, 132, 4, 230, 14)}
{badge(156, 36, 1, r=13)}{badge(10, 96, 2, r=13)}{badge(354, 120, 3, r=13)}{badge(640, 40, 4, r=13)}''')

def _n(n): return f'<span style="display:inline-block;width:22px;height:22px;border-radius:50%;background:{O};color:#fff;font-weight:900;text-align:center;line-height:22px;margin-right:4px">{n}</span>'
LEGEND = ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:4px 16px;font-size:12pt;line-height:1.35">'
  f'<div>{_n(1)}<b>Nouveau message</b> : pour écrire.</div><div>{_n(3)}<b>La liste</b> : <b>en gras</b> = pas encore lu.</div>'
  f'<div>{_n(2)}<b>Les dossiers</b> : où sont rangés les messages.</div><div>{_n(4)}<b>La lecture</b> : le message ouvert.</div></div>')

FOLDERS = K.recap([
 (mini_icon("inbox"), "Réception", "Les messages que je reçois."),
 (mini_icon("sent"), "Envoyés", "Une copie de ce que j'ai envoyé."),
 (mini_icon("draft"), "Brouillons", "Les messages commencés, pas encore envoyés."),
 (mini_icon("spam"), "Indésirables", "Ou « Spam » : publicités et arnaques."),
 (mini_icon("trash"), "Corbeille", "Les messages supprimés… on peut encore les récupérer."),
])

verso = K.page(1, 5, "Verso", "La boîte de réception",
    "Tous mes messages au même endroit, rangés dans des dossiers.",
    K.sec("L'ÉCRAN", "Ce que je vois en ouvrant ma messagerie", INBOX + '<div style="height:8px"></div>' + LEGEND)
    + K.sec("À GARDER", "Les dossiers", FOLDERS
          + K.hint(svg("0 0 80 50", envelope(4, 6, 0.9) + ban(62, 34, 12)), "Un message important n'arrive pas ?", "Je regarde dans les <b>Indésirables</b> : il est peut-être rangé là par erreur.", 80))
    + K.keep("Un e-mail, c'est comme une lettre.", "Mais il arrive en quelques secondes. L'adresse : jamais d'espace, jamais d'accent, une seule @."))

K.render([recto, verso], "email-seance-1.pdf")
