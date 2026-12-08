from kit import *
from draw_a import *
K = Kit("clavinator")
P = K.C

# Lettre vs email
LETTER = svg("0 0 220 110", envelope(14, 30, 1.3) + '<rect x="40" y="16" width="26" height="20" rx="2" fill="#fde68a" stroke="#b45309"/>' +
             arrow(106, 56, 150, 56, MUTE, 3) + text(188, 50, "plusieurs", 14, 900, MUTE, "middle") + text(188, 68, "jours", 14, 900, MUTE, "middle"))
EMAIL = svg("0 0 220 110", screen(6, 14, 92, 64, envelope(28, 30, 0.8, "#fff", P)) +
            arrow(106, 46, 150, 46, O, 3.5) + phone(160, 4, 0.55, envelope(14, 46, 1.2, "#fff", P)) +
            text(150, 104, "quelques secondes", 13, 900, O, "middle"))
PJ = svg("0 0 140 70", envelope(10, 16, 1.2, "#fff", P) + '<path d="M92 14 v26 a8 8 0 0 1 -16 0 v-22 a5 5 0 0 1 10 0 v20" fill="none" stroke="#334155" stroke-width="3" stroke-linecap="round"/>' +
         doc(98, 8, "", 0.7, "JPG", "#16a34a"))

# Les parties d'un email : formulaire légendé
def callout(n, x, y):
    return f'<circle cx="{x}" cy="{y}" r="11" fill="{O}"/><text x="{x}" y="{y+5}" font-size="13" font-weight="900" fill="#fff" text-anchor="middle">{n}</text>'
def line(y, lab, val, n):
    return (text(20, y + 16, lab, 13, 900, MUTE) + f'<rect x="78" y="{y}" width="190" height="24" rx="5" fill="#fff" stroke="#94a3b8" stroke-width="1.5"/>' +
            text(86, y + 17, val, 12.5, 700) + callout(n, 284, y + 12))
FORM = svg("0 0 300 300",
    '<rect x="4" y="4" width="292" height="292" rx="12" fill="#fff" stroke="#334155" stroke-width="2"/>' +
    '<rect x="4" y="4" width="292" height="30" rx="12" fill="#e2e8f0"/><rect x="4" y="22" width="292" height="12" fill="#e2e8f0"/>' +
    text(18, 25, "Nouveau message", 13, 900) +
    line(44, "De", "jean@exemple.fr", 1) + line(74, "À", "marie@exemple.fr", 2) + line(104, "Objet", "Bonjour", 3) +
    '<rect x="20" y="136" width="248" height="104" rx="6" fill="#fff" stroke="#94a3b8" stroke-width="1.5"/>' +
    text(30, 156, "Bonjour Marie,", 12.5, 700) + text(30, 174, "Je suis bien arrivé à la maison.", 12, 600, MUTE) +
    text(30, 192, "Merci beaucoup pour le café.", 12, 600, MUTE) + text(30, 210, "Bonne journée.", 12, 600, MUTE) + callout(4, 284, 176) +
    text(30, 232, "Jean", 12.5, 900, P) + callout(5, 284, 228) +
    '<rect x="20" y="250" width="140" height="30" rx="6" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1.5"/>' +
    '<path d="M34 256 v14 a5 5 0 0 1 -10 0 v-12 a3 3 0 0 1 6 0 v11" fill="none" stroke="#334155" stroke-width="2" stroke-linecap="round" transform="translate(4,0)"/>' +
    text(48, 270, "photo.jpg", 12, 800) + callout(6, 176, 265))

PARTS = [("1", "De", "La personne qui envoie : c'est vous."), ("2", "À", "La personne qui reçoit le message."),
         ("3", "Objet", "Le titre du message. Court et clair."), ("4", "Message", "Le texte : ce qu'on a à dire."),
         ("5", "Signature", "Le nom et les coordonnées, tout en bas."), ("6", "Pièce jointe", "Un fichier attaché : photo, PDF, document…")]
parts_html = ''.join(f'<div style="display:flex;gap:8px;align-items:flex-start;margin:0 0 7px"><span style="flex:0 0 24px;height:24px;border-radius:50%;background:{O};color:#fff;font-weight:900;display:flex;align-items:center;justify-content:center;font-size:11.5pt">{n}</span><div><b style="color:{K.D}">{t}</b> : {d}</div></div>' for n, t, d in PARTS)

# Règles d'or : adresse décomposée
ADDR = svg("0 0 300 70", text(150, 34, "marie", 24, 900, INK, "end") + text(152, 34, "@", 28, 900, O) + text(180, 34, "exemple", 24, 900, INK) +
           f'<circle cx="161" cy="25" r="20" fill="none" stroke="{O}" stroke-width="3"/>' + text(150, 62, "un @", 13, 900, O, "middle") )
MONO = 'font-family="ui-monospace,Menlo,Consolas,monospace"'
ADDR = svg("0 0 420 70", f'<text x="80" y="34" font-size="26" font-weight="900" fill="{INK}" {MONO}>marie<tspan fill="{O}">@</tspan>exemple<tspan fill="{O}">.</tspan>fr</text>'  +
           text(80+5.5*15.6, 64, "un @", 14, 900, O, "middle") + text(80+13.5*15.6, 64, "un point", 14, 900, O, "middle"))

def rule(n, t, d):
    return f'<div style="display:flex;gap:10px;align-items:center;background:#fff;border:2px solid #e2e8f0;border-radius:12px;padding:6px 10px;margin-top:6px"><span style="flex:0 0 30px;height:30px;border-radius:50%;background:{P};color:#fff;font-weight:900;display:flex;align-items:center;justify-content:center;font-size:13pt">{n}</span><div><b>{t}</b> {d}</div></div>'

# Les cinq dossiers : barre latérale
def fold_row(y, name, hl=False):
    return (f'<rect x="8" y="{y}" width="184" height="28" rx="6" fill="{"#fde68a" if hl else "#fff"}" stroke="{O if hl else "#e2e8f0"}" stroke-width="2"/>' +
            folder(16, y + 1, "", 0.42) + text(48, y + 19, name, 12.5, 800))
SIDEBAR = svg("0 0 200 186", '<rect x="2" y="2" width="196" height="182" rx="12" fill="#f1f5f9" stroke="#94a3b8"/>' +
              fold_row(10, "Boîte de réception", True) + fold_row(44, "Éléments envoyés") + fold_row(78, "Brouillons") +
              fold_row(112, "Indésirables") + fold_row(146, "Corbeille"))

def mini_fold(): return svg("0 0 72 50", folder(12, 2, "", 0.8))
FOLDERS = [("Boîte de réception", "Les mails reçus. Ce qu'on voit en premier."), ("Éléments envoyés", "Les mails que vous avez déjà envoyés."),
           ("Brouillons", "Les mails commencés mais pas encore envoyés."), ("Indésirables", "Les mails suspects ou publicitaires, rangés tout seuls."),
           ("Corbeille", "Les mails supprimés. Récupérables pendant un moment.")]

recto = K.page(1, 2, "Recto", "Les emails : les bases", "Un email, c'est un message écrit envoyé par Internet. Vous savez déjà écrire une lettre : c'est la même chose, en plus rapide.",
    K.sec("C'EST QUOI ?", "Une lettre… qui arrive tout de suite",
        K.row(K.cell(LETTER, "La lettre", "Par la poste : elle met plusieurs jours."),
              K.cell(EMAIL, "L'email", "Par Internet, depuis un ordinateur ou un téléphone : il arrive en quelques secondes.")) +
        K.hint(PJ, "On peut y joindre des fichiers.", "Une photo, un document : c'est la pièce jointe.", 120, "blue")) +
    K.sec("6 ZONES", "Les parties d'un email",
        K.lead("Un email a toujours les mêmes zones. Que vous écriviez à la mairie, au médecin ou à votre famille, elles sont toujours là.") +
        K.row(K.cell(FORM, flex=1.1), f'<div class="cell" style="flex:1"><div class="d" style="font-size:12pt">{parts_html}</div></div>')))

verso = K.page(1, 2, "Verso", "Bien écrire, bien ranger", "Cinq règles pour être compris, et cinq dossiers pour s'y retrouver.",
    K.sec("RÈGLES D'OR", "Écrire un email que l'on comprend",
        K.cell(ADDR) +
        rule(1, "Une adresse a toujours un @ et un point.", "Exemple : marie@exemple.fr") +
        rule(2, "L'objet est court et clair.", "Quelques mots suffisent.") +
        rule(3, "Un email poli commence par « Bonjour ».", "« Salut » ou « Coucou », c'est entre amis proches.") +
        rule(4, "Il se termine par « Bonne journée » ou « Cordialement ».", "") +
        rule(5, "Je me relis avant d'envoyer,", "pour corriger les fautes de frappe.")) +
    K.sec("DOSSIERS", "Les cinq dossiers",
        K.row(K.cell(SIDEBAR, flex=0.75),
              '<div class="cell" style="flex:1.25"><div class="d" style="font-size:12pt">' + ''.join(f'<div style="margin:0 0 7px"><b style="color:{K.D}">{n}</b> : {d}</div>' for n, d in FOLDERS) + '</div></div>')) +
    K.keep("Une erreur n'est jamais grave.", "On peut toujours effacer et recommencer. Prenez votre temps."))

K.render([recto, verso], "clavinator-seance-1.pdf")
