from kit import *
from draw_a import *
K = Kit("clavinator")
P = K.C
MONO = 'font-family="ui-monospace,Menlo,Consolas,monospace"'

def combo(keys, result=None, vb_w=240):
    x = 6; out = ''
    for i, (lab, w, hl) in enumerate(keys):
        if i: out += plus(x + 9, 33, O, 22); x += 20
        out += keycap(x, 8, lab, w, 42, hl=hl, size=15 if len(lab) > 2 else 19); x += w + 2
    if result:
        out += f'<text x="{x+10}" y="36" font-size="20" font-weight="900" fill="{MUTE}">=</text><text x="{x+32}" y="39" font-size="28" font-weight="900" fill="{P}">{result}</text>'
    return svg(f"0 0 {vb_w} 58", out)

LETTERS = svg("0 0 260 58", ''.join(keycap(6 + i * 50, 8, l, 42, 42, hl=(i == 0)) for i, l in enumerate("alpmd")))
MAJ = combo([("⇧ Maj", 70, True), ("a", 42, False)], "A")
AROB = combo([("Alt Gr", 64, True), ("à 0", 46, False)], "@")
ENTER = combo([("↵ Entrée", 100, True)], vb_w=240)
ACC = svg("0 0 316 46", numrow(4, 4, hl=("é", "è", "ç"), w=28, gap=3))

# Curseur
def cur_field(txt, pos):
    return field(8, 8, 284, txt, cur=pos, size=16)
CURSOR = svg("0 0 300 92", cur_field("bonjour merci demain", 7) + arrow(80, 76, 80, 50, O, 3.5) + text(96, 80, "juste après « bonjour »", 13, 900, O))

# Adresse décomposée
ADDR = svg("0 0 330 92", f'<text x="40" y="40" font-size="26" font-weight="900" fill="{INK}" {MONO}>marie<tspan fill="{O}">@</tspan>exemple<tspan fill="{O}">.</tspan>fr</text>' +
           text(40 + 5.5 * 15.6, 72, "Alt Gr + à 0", 13, 900, O, "middle") + text(40 + 13.5 * 15.6, 72, "le point", 13, 900, O, "middle") +
           text(40 + 2.5 * 15.6, 88, "", 1))

WORDS = ["café", "élève", "français", "garçon", "père", "crème", "très", "déjà", "où", "à côté"]
def chip(w): return f'<span style="display:inline-block;border:2px solid #fbcfe8;background:#fff;border-radius:10px;padding:2px 10px;margin:3px;font-weight:800;font-size:13pt">{w}</span>'
NAMES = svg("0 0 300 60", text(20, 38, "M", 30, 900, O) + text(44, 38, "arie", 26, 900) + text(130, 38, "T", 30, 900, O) + text(150, 38, "hierry", 26, 900))

def mini(l): return svg("0 0 72 50", keycap(14, 4, l, 44, 42, hl=True, size=20 if len(l) < 3 else 13))

recto = K.page(2, 2, "Recto", "Échauffement clavier", "Lettres, majuscules, arobase, accents et Entrée : on prend le temps de bien trouver chaque touche.",
    K.sec("LETTRES", "Les lettres et les majuscules",
        K.row(K.cell(LETTERS, "Une lettre = une touche", "Je cherche la lettre, j'appuie une fois. a, l, p, m, d…"),
              K.cell(MAJ, "Une majuscule", "Je garde Maj enfoncée (la flèche vers le haut), et j'appuie sur la lettre."))) +
    K.sec("@", "L'arobase",
        K.row(K.cellhz(AROB, "Alt Gr + à 0", "Je garde Alt Gr enfoncée (à droite de l'Espace) et j'appuie sur la touche à 0. Sans @, pas d'adresse e-mail.", 230))) +
    K.sec("ACCENTS", "Les accents : la rangée des chiffres",
        K.row(K.cell(ACC, "é = touche 2 · è = touche 7 · ç = touche 9", "Je tape la touche directement, sans Maj.", flex=1.4),
              K.cell(ENTER, "La touche Entrée", "Elle valide, ou va à la ligne."))) +
    K.sec("CURSEUR", "Placer le curseur",
        K.row(K.cellhz(CURSOR, "Le petit trait qui clignote", "C'est là que le texte s'écrit. Je clique juste après le mot demandé.", 280))))

verso = K.page(2, 2, "Verso", "Des mots, des adresses, une dictée", "Taper juste, puis relire : majuscule, accents, @ et point.",
    K.sec("MOTS", "Les mots avec accents",
        f'<div class="cell">{"".join(chip(w) for w in WORDS)}</div>') +
    K.sec("ADRESSES", "Les adresses e-mail",
        K.row(K.cell(ADDR, flex=1.2),
              K.cell("", "Toujours un @ et un point", "Je recopie lettre par lettre : marie@exemple.fr · jean@mail.fr · contact@mairie.fr · info@sante.fr"))) +
    K.sec("PRÉNOMS", "Les prénoms",
        K.row(K.cellhz(NAMES, "Une majuscule au début", "Maj + la première lettre, puis le reste en minuscules : Marie, Thierry, Frédérique, Louiza, Jeannine.", 220))) +
    K.sec("À GARDER", "Mes touches à retenir",
        K.recap([(mini("A"), "Maj + lettre", "Une majuscule."), (mini("@"), "Alt Gr + à 0", "L'arobase @."),
                 (mini("é"), "2 · 7 · 9", "é · è · ç, sans Maj."), (mini("↵"), "Entrée", "Valider, ou aller à la ligne.")])) +
    K.keep("La dictée : je tape la phrase en entier, sans rien sauter.", "Puis je relis. Une erreur n'est jamais grave : j'efface et je recommence.") )

K.render([recto, verso], "clavinator-seance-2.pdf")
