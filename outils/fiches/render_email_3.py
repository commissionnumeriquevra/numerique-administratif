from kit import *
from email_common import *

K = Kit("email")

JOIN = svg("0 0 300 120", f'''{doc(14, 18, "lettre.pdf", 1.0)}
{arrow(74, 46, 120, 46, O, 4)}
<circle cx="146" cy="46" r="22" fill="#fff7ed" stroke="{O}" stroke-width="3"/>{clip(139, 31, 1.0, "#9a3412")}
{arrow(172, 46, 210, 46, O, 4)}
{envelope(220, 26, 1.15, "#ecfeff", E)}{plane(258, 4, 0.8, E, "#fff")}
{text(250, 92, "je l'envoie", 13, 900, ED, "middle")}''')

DOWNLOAD = svg("0 0 300 120", f'''{envelope(14, 26, 1.15, "#ecfeff", E)}{clip(56, 50, 0.7, "#9a3412")}
{text(48, 92, "je le reçois", 13, 900, ED, "middle")}
{arrow(96, 46, 168, 46, O, 4)}
<path d="M132 18 v18" stroke="{O}" stroke-width="4"/><path d="M125 32 l7 9 l7 -9 z" fill="{O}"/>
{folder(186, 22, "", 1.4)}
{text(228, 104, "Téléchargements", 13, 900, INK, "middle")}''')

def frame(n, body, cap):
    return svg("0 0 200 126", f'''<rect x="2" y="2" width="196" height="122" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>
<circle cx="22" cy="22" r="14" fill="{E}"/><text x="22" y="27.5" font-size="15" font-weight="900" fill="#fff" text-anchor="middle">{n}</text>
{body}''')

S1 = frame(1, f'''<rect x="40" y="16" width="148" height="104" rx="8" fill="#fff" stroke="#94a3b8"/>
{mini_lines(52, 30, 3, 110, 12)}
<rect x="52" y="78" width="60" height="22" rx="11" fill="{E}"/>{text(82, 93, "Envoyer", 10.5, 900, "#fff", "middle")}
<circle cx="146" cy="89" r="17" fill="#fff7ed" stroke="{O}" stroke-width="3"/>{clip(140, 76, 0.85, "#9a3412")}{cursor(150, 94, 0.9)}''', "Le trombone")

S2 = frame(2, f'''<rect x="40" y="16" width="148" height="104" rx="8" fill="#fff" stroke="#94a3b8"/>
<rect x="40" y="16" width="148" height="18" rx="8" fill="#e2e8f0"/>
{folder(52, 42, "", 0.42)}{text(82, 58, "Téléchargements", 11, 900)}
{ring(48, 40, 134, 26, O, 2.5, 6)}
{folder(52, 74, "", 0.42)}{text(82, 90, "Documents", 11, 700)}''', "Le dossier")

S3 = frame(3, f'''<rect x="40" y="16" width="148" height="104" rx="8" fill="#fff" stroke="#94a3b8"/>
<rect x="48" y="26" width="132" height="24" rx="5" fill="#bfdbfe" stroke="#2563eb" stroke-width="1.5"/>
{doc(54, 29, "", 0.33)}{text(74, 42, "facture.pdf", 11, 800)}
{mini_lines(54, 60, 2, 100, 11, "#e2e8f0")}
<rect x="118" y="88" width="56" height="22" rx="11" fill="{E}"/>{text(146, 103, "Ouvrir", 11, 900, "#fff", "middle")}
{ring(114, 84, 64, 30, O, 3, 14)}''', "Puis « Ouvrir »")

S4 = frame(4, f'''<rect x="40" y="16" width="148" height="104" rx="8" fill="#fff" stroke="#94a3b8"/>
{mini_lines(52, 28, 3, 110, 12)}
<rect x="50" y="72" width="128" height="30" rx="8" fill="#ecfeff" stroke="{O}" stroke-width="2.5"/>
{clip(57, 76, 0.7, "#9a3412")}{text(74, 86, "facture.pdf", 11, 900)}{text(74, 98, "120 Ko", 10, 600, MUTE)}
{check(172, 72, 11)}''', "Je vérifie")

# --- verso ---
NAME = svg("0 0 660 100", f'''
<rect x="4" y="8" width="652" height="50" rx="12" fill="#fff" stroke="{E}" stroke-width="2.5"/>
<rect x="20" y="16" width="270" height="34" rx="8" fill="#dbeafe"/><rect x="296" y="16" width="250" height="34" rx="8" fill="#fde68a"/><rect x="552" y="16" width="88" height="34" rx="8" fill="#fce7f3"/>
{text(155, 41, "facture_electricite", 22, 900, "#1e3a8a", "middle")}{text(421, 41, "_septembre_2026", 22, 900, "#92400e", "middle")}{text(596, 41, ".pdf", 22, 900, "#831843", "middle")}
{text(155, 84, "de quoi il s'agit", 15, 900, "#1e3a8a", "middle")}{text(421, 84, "la date", 15, 900, "#92400e", "middle")}{text(596, 84, "le type", 15, 900, "#831843", "middle")}''')

TRAP = svg("0 0 300 92", f'''{doc(10, 10, "", 1.0, "EXE", R)}
<rect x="70" y="20" width="222" height="40" rx="10" fill="#fff" stroke="{R}" stroke-width="2.5"/>
{text(84, 47, "facture.pdf", 19, 800, MUTE)}{text(196, 47, ".exe", 21, 900, R)}{ring(190, 24, 54, 32, O, 3, 8)}
{text(181, 86, "la fin compte", 17, 900, R, "middle")}''')

FAMILLES = K.row(
  K.cell(svg("0 0 300 110", doc(30, 14, ".pdf", 1.2, "PDF", R) + doc(120, 14, ".jpg", 1.2, "JPG", G) + doc(210, 14, ".docx", 1.2, "DOCX", B)),
         K.tag("Des documents", G), "Une facture, une photo, un texte."),
  K.cell(svg("0 0 300 110", doc(50, 14, ".exe", 1.2, "EXE", "#334155") + warn(118, 70, 0.8, R) + doc(170, 14, ".zip", 1.2, "ZIP", "#334155") + warn(238, 70, 0.8, R)),
         K.tag("Des programmes : prudence", R), "Reçus d'un inconnu, ou sans les attendre : <b>je n'ouvre pas</b>."))

FILES = K.recap([
 (svg("0 0 60 44", doc(17, 0, "", 0.75, "PDF", R)), ".pdf", "Un document, une facture. ✅"),
 (svg("0 0 60 44", doc(17, 0, "", 0.75, "JPG", G)), ".jpg / .png", "Une photo. ✅"),
 (svg("0 0 60 44", doc(17, 0, "", 0.75, "DOCX", B)), ".docx / .odt", "Un texte. ✅"),
 (svg("0 0 60 44", doc(17, 0, "", 0.75, "EXE", "#334155") + warn(48, 26, 0.5, R)), ".exe", "Un programme qui s'installe. ⛔ Reçu d'un inconnu : je n'ouvre pas."),
 (svg("0 0 60 44", doc(17, 0, "", 0.75, "ZIP", "#334155") + warn(48, 26, 0.5, R)), ".zip", "Un paquet de fichiers fermé. ⛔ Reçu sans l'attendre : je n'ouvre pas."),
])

verso = K.page(3, 5, "Verso", "Le bon fichier, sans danger",
    "Je lis le nom du fichier avant de l'envoyer… ou avant de l'ouvrir.",
    K.sec("2 FAMILLES", "Document… ou programme ?", FAMILLES)
    + K.sec("À GARDER", "Je lis la fin du nom", FILES
        + K.hint(TRAP, "Le piège du double nom", "<b>facture.pdf.exe</b> finit par .exe : c'est un programme déguisé en facture. Je n'ouvre pas.", 200, "red")
        + K.hint(svg("0 0 60 56", doc(4, 0, "", 1.0, "MP4", "#7c3aed") + warn(46, 38, 0.6, R)),
                 "Un fichier trop lourd ne passe pas.", "Les pièces jointes sont souvent limitées à 20 ou 25 Mo. Pour une grosse vidéo : un lien de partage.", 50))
    + K.keep("Avant d'envoyer, je vérifie le trombone 📎.", "Et je n'ouvre jamais un .exe ou un .zip reçu d'un inconnu."))

recto = K.page(3, 5, "Recto", "Les pièces jointes",
    "Le trombone 📎 sert à envoyer un fichier avec un message.",
    K.sec("2 MOTS", "Joindre ou télécharger ?",
        K.row(K.cell(JOIN, "Joindre", "J'ajoute un fichier au message que j'envoie : bouton « Joindre un fichier ».")
            , K.cell(DOWNLOAD, "Télécharger", "Je garde sur mon ordinateur un fichier que j'ai reçu. Il arrive dans le dossier « Téléchargements ».")))
    + K.sec("PAS À PAS", "Joindre un fichier",
        K.row(K.cell(S1, "", "Je clique sur le trombone."), K.cell(S2, "", "Je choisis le dossier."), K.cell(S3, "", "1 clic sur le fichier, puis « Ouvrir »."), K.cell(S4, "", "Le fichier est sous le message."))
        + K.hint(svg("0 0 60 60", f'<circle cx="30" cy="30" r="24" fill="#fff" stroke="{O}" stroke-width="3"/>' + clip(23, 15, 1.0, "#9a3412")),
                 "L'oubli du trombone est l'erreur la plus fréquente !",
                 "Avant d'envoyer, je vérifie que le fichier apparaît bien sous le message, avec son nom et sa taille. Sinon, je recommence.", 50))
    + K.sec("LE NOM", "Je lis le nom du fichier",
        NAME
        + K.row(K.cellhz(svg("0 0 50 50", f'<rect x="4" y="8" width="42" height="38" rx="6" fill="#fff" stroke="#334155" stroke-width="2.5"/><rect x="4" y="8" width="42" height="11" rx="5" fill="{R}"/>{text(25, 39, "3", 16, 900, INK, "middle")}'),
                  "La date compte", "« De moins de 3 mois » : je regarde le mois et l'année dans le nom, ou la colonne « Modifié le ».", 46),
                K.cellhz(svg("0 0 50 50", pencil(10, 10, 1.1)), "Bien nommer, c'est retrouver",
                  "<b>avis_impot_2026</b> plutôt que <b>scan001</b> : on retrouve tout de suite le bon document.", 46))))

K.render([recto, verso], "email-seance-3.pdf")
