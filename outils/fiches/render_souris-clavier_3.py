from kit import *
from draw_a import *
K = Kit("souris-clavier")

def combo(keys, result=None, rcol=None, vb_w=240):
    """Touches dessinées « A + B = résultat »."""
    x = 6; out = ''
    for i, (lab, w, hl) in enumerate(keys):
        if i: out += plus(x + 9, 33, O, 22); x += 20
        out += keycap(x, 8, lab, w, 42, hl=hl, size=15 if len(lab) > 2 else 19); x += w + 2
    if result:
        out += f'<text x="{x+10}" y="36" font-size="20" font-weight="900" fill="{MUTE}">=</text>'
        out += f'<text x="{x+30}" y="38" font-size="24" font-weight="900" fill="{rcol or K.C}">{result}</text>'
    return svg(f"0 0 {vb_w} 58", out)

MAJ = combo([("⇧ Maj", 66, True), ("a", 42, False)], "A")
VERR = combo([("⇩ Verr. Maj", 106, True)], "TOUT", vb_w=240)
AROB = combo([("Alt Gr", 62, True), ("à 0", 46, False)], "@")
BACK = combo([("⌫", 56, True)], "efface", K.C, vb_w=240)
ENTER = combo([("↵ Entrée", 92, True)], "valider", K.C, vb_w=240)
SPACE = combo([("Espace", 150, True)], vb_w=240)

CONSIGNE = svg("0 0 300 120", paper(6, 6, 284, 104,
    text(22, 38, "« Tapez la lettre a…", 16, 800) +
    '<rect x="18" y="52" width="262" height="48" rx="6" fill="#fde68a" stroke="#f59e0b" stroke-width="2"/>' +
    text(26, 72, "…Attention : ne tapez pas", 15, 900, "#92400e") + text(26, 92, "la lettre a. Tapez la lettre e. »", 15, 900, "#92400e")))
EYE = svg("0 0 120 70", '<path d="M10 35 C35 5 85 5 110 35 C85 65 35 65 10 35 Z" fill="#fff" stroke="#334155" stroke-width="3"/><circle cx="60" cy="35" r="16" fill="#1f3a93"/><circle cx="60" cy="35" r="7" fill="#0f172a"/><circle cx="65" cy="30" r="3" fill="#fff"/>')

# --- Verso : accents
ACCENTS = svg("0 0 316 46", numrow(4, 4, hl=("é", "è", "ç", "à"), w=28, gap=3))

def two_steps():
    s1 = keycap(6, 10, "^", 46, 42, hl=True) + text(29, 76, "je lâche", 14, 800, MUTE, "middle")
    s2 = keycap(110, 10, "e", 46, 42) + text(133, 76, "puis e", 14, 800, MUTE, "middle")
    res = f'<text x="200" y="44" font-size="20" font-weight="900" fill="{MUTE}">=</text><text x="222" y="46" font-size="30" font-weight="900" fill="{K.C}">ê</text>'
    return svg("0 0 260 84", '<circle cx="16" cy="8" r="0"/>' + s1 + arrow(60, 31, 102, 31, O, 3) + s2 + res)

CHAPEAU = two_steps()

def correction(before, cur, after_txt, title):
    return svg("0 0 300 100",
        field(8, 8, 284, before, cur=cur, size=16) +
        arrow(150, 42, 150, 62, O, 4) +
        field(8, 66, 284, after_txt, size=16, border="#16a34a"))

FIX1 = correction("Bonjoru", 7, "Bonjour", "Je clique après « Bonjoru », ⌫ ⌫, puis « ur »")
FIX2 = correction("Je suisà la gare", 7, "Je suis à la gare", "Je clique avant « à », puis Espace")
UNDO = combo([("Ctrl", 60, True), ("Z", 46, False)], vb_w=150)

def mini(lbl):
    return svg("0 0 72 50", keycap(14, 4, lbl, 44, 42, hl=True, size=20))

recto = K.page(3, 3, "Recto", "Le clavier", "Les touches utiles, et le bon réflexe : lire la consigne jusqu'au bout avant d'agir.",
    K.sec("TOUCHES", "Les touches magiques",
        K.row(K.cell(MAJ, "Maj + lettre", "UNE majuscule. Et aussi les chiffres du haut du clavier."),
              K.cell(VERR, "Verr. Maj", "TOUT en majuscules. Une fois pour allumer, une fois pour éteindre."),
              K.cell(AROB, "Alt Gr + à 0", "L'arobase @ des adresses e-mail.")) +
        K.row(K.cell(BACK, "Effacer", "Efface la lettre à gauche du curseur."),
              K.cell(ENTER, "Entrée", "Valider, ou aller à la ligne."),
              K.cell(SPACE, "Espace", "La grande barre en bas : entre deux mots."))) +
    K.sec("LIRE", "Lire avant d'agir",
        K.lead("Avant de taper ou de cliquer, je lis <b>toute</b> la consigne, jusqu'au bout.") +
        K.row(K.cell(CONSIGNE, flex=1.6),
              K.cell(svg("0 0 300 120", paper(6, 6, 284, 104,
                  text(22, 40, "« Si le rond est rouge…", 16, 800) + '<circle cx="256" cy="34" r="12" fill="#dc2626"/>' +
                  '<rect x="18" y="52" width="262" height="48" rx="6" fill="#fde68a" stroke="#f59e0b" stroke-width="2"/>' +
                  text(26, 72, "…tapez e. S'il est bleu,", 15, 900, "#92400e") + text(26, 92, "tapez a. »", 15, 900, "#92400e") +
                  '<circle cx="256" cy="86" r="12" fill="#2563eb"/>')), flex=1.6))) +
    K.sec("À GARDER", "Mon aide-mémoire du clavier",
        K.recap([(mini("A"), "Majuscule", "Maj + la lettre. Verr. Maj : tout en majuscules."),
                 (mini("@"), "Arobase @", "Je garde Alt Gr enfoncée et j'appuie sur à 0."),
                 (mini("⌫"), "Effacer", "La lettre à gauche du curseur."),
                 (mini("Z"), "Annuler", "Ctrl + Z : ce que je viens d'effacer revient.")])))

verso = K.page(3, 3, "Verso", "Accents et corrections", "Où trouver é, è, à, ç, ê et @… et comment corriger sans tout recommencer.",
    K.sec("ACCENTS", "Les accents : la rangée des chiffres",
        K.row(K.cell(ACCENTS, "é = 2 · è = 7 · ç = 9 · à = 0", "Je tape la touche directement, sans Maj. Le ù : la touche à droite du M.", flex=1.35),
              K.cell(CHAPEAU, "Le chapeau, en deux temps", "J'appuie sur ^ (à droite du P) et je lâche : rien ne s'affiche, c'est normal ! Puis e : ê. Le tréma ë : Maj + ^, puis e."))) +
    K.sec("CURSEUR", "Le curseur et les corrections",
        K.lead("Le <b>curseur</b>, c'est le petit trait qui clignote (en orange ici) : c'est là que le texte s'écrit. Je le place d'un clic, les flèches ← → l'ajustent.") +
        K.row(K.cell(FIX1, "Je clique après « Bonjoru », ⌫ ⌫, puis « ur »"), K.cell(FIX2, "Je clique avant « à », puis Espace")) +
        K.hint(UNDO, "J'ai tout effacé ? Ctrl + Z : tout revient.", "⌫ efface à gauche du curseur, Suppr efface à droite.", 120)) +
    K.hint(EYE, "Dans un vrai formulaire, c'est pareil.", "« sauf », « ne… pas », « en majuscules », « sans espace »… Ces petits mots changent tout !", 110, "blue") +
    K.keep("Avant de valider, je relis.", "Majuscule, accents, espaces, ponctuation."))

K.render([recto, verso], "souris-clavier-seance-3.pdf")
