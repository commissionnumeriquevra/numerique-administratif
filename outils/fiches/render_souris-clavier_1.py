from kit import *
from draw_a import *
K = Kit("souris-clavier")

# --- Avant de commencer
BUOY = svg("0 0 260 70", lifebuoy(130, 35, 22))
TARG = svg("0 0 260 70", target(126, 35, 28) + cursor(130, 35, 1.2))
HAND = svg("0 0 260 70", raised_hand(124, 36, 1.0))

# --- Votre souris : un grand dessin légendé
def mouse_labels(hl, label, side):
    a = {"left": arrow(8, 12, 54, 36, O, 4.5), "right": arrow(170, 12, 96, 36, O, 4.5), "wheel": arrow(130, 2, 80, 30, O, 4.5)}[hl]
    return svg("0 0 180 134", mouse(40, 16, 0.85, hl) + a)

LEFT = mouse_labels("left", "sous l'index", "r")
RIGHT = mouse_labels("right", "sous le majeur", "r")
WHEEL = mouse_labels("wheel", "la petite roue", "r")

# --- Bien tenir la souris : la main posée (doigts sur les boutons)
def finger(cx, cy, n):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="11" ry="20" fill="#fde68a" stroke="#b45309" stroke-width="2"/><circle cx="{cx}" cy="{cy-26}" r="10" fill="{K.C}"/><text x="{cx}" y="{cy-21.5}" font-size="13" font-weight="900" fill="#fff" text-anchor="middle">{n}</text>'
HOLD = svg("0 0 300 170", mouse(110, 26, 1.0) +
           finger(132, 46, "1") + finger(168, 46, "2") +
           '<path d="M112 140 C96 160 204 160 188 140" fill="#fde68a" stroke="#b45309" stroke-width="2" opacity=".85"/>' +
           text(20, 52, "l'index", 14, 900) + text(20, 70, "bouton gauche", 12, 600, MUTE) +
           text(205, 52, "le majeur", 14, 900) + text(205, 70, "bouton droit", 12, 600, MUTE) +
           text(205, 150, "poignet posé,", 12, 700, MUTE) + text(205, 166, "sans serrer", 12, 700, MUTE))

LIFT = svg("0 0 210 120", '<rect x="4" y="80" width="200" height="34" rx="8" fill="#e2e8f0" stroke="#94a3b8" stroke-width="2"/>' +
           mouse(140, 6, 0.55) + f'<path d="M50 70 C60 10 120 0 140 30" fill="none" stroke="{O}" stroke-width="3" stroke-dasharray="6 4"/>' +
           mouse(24, 30, 0.42, None) + arrow(124, 18, 140, 30, O, 3) + text(104, 108, "le tapis", 12, 800, MUTE, "middle"))

AIM = svg("0 0 210 120", target(60, 56, 34) + cursor(62, 56, 1.4) +
          text(116, 48, "1. je vise", 16, 900, K.D) + text(116, 76, "2. je clique", 16, 900, O) +
          text(116, 98, "sans bouger", 12, 700, MUTE))

# --- Agir ou explorer
ACT = svg("0 0 240 140", '<rect x="2" y="2" width="236" height="136" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>' +
          mouse(14, 20, 0.62, "left") + folder(110, 30, "Photos", 1.0) + cursor(150, 62, 1.1) +
          check(210, 40, 16) + text(140, 124, "ouvert !", 16, 900, G, "middle"))
EXPLORE = svg("0 0 240 140", '<rect x="2" y="2" width="236" height="136" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>' +
              mouse(14, 20, 0.62, "right") + cursor(96, 22, 1.0) +
              ctxmenu(100, 30, ["Ouvrir", "Renommer", "Imprimer", "Faire pivoter"], hl=None, w=128, ih=22))
ESC = svg("0 0 150 60", keycap(4, 6, "Échap", 70, 44, hl=True, size=15) + text(86, 28, "ou un clic", 13, 800) + text(86, 46, "à côté", 13, 800))

def mini(kind):
    if kind in ("left", "right", "wheel"): return svg("0 0 72 50", mouse(20, 3, 0.34, kind))
    return svg("0 0 72 50", mouse(30, 6, 0.3) + '<path d="M14 44 C10 20 18 8 30 10" fill="none" stroke="#f59e0b" stroke-width="3"/><path d="M26 4 l8 6 l-9 4 z" fill="#f59e0b"/>')

recto = K.page(1, 3, "Recto", "La souris", "Personne n'est né en sachant utiliser une souris. Ici, on a le droit de se tromper.",
    K.sec("AVANT", "On commence tranquillement",
        K.row(K.cell(BUOY, "Rien ne peut se casser", "Ce sont des simulations : j'essaie, je recommence."),
              K.cell(TARG, "Chacun son rythme", "D'abord bien viser. La vitesse viendra toute seule."),
              K.cell(HAND, "Je lève la main", "Il n'y a pas de question bête."))) +
    K.sec("MA SOURIS", "Deux boutons et une petite roue",
        K.row(K.cell(LEFT, "Le clic gauche agit", "Le bouton sous l'index. Ouvrir, valider, choisir."),
              K.cell(RIGHT, "Le clic droit explore", "Le bouton sous le majeur. Il ouvre un menu avec les options."),
              K.cell(WHEEL, "La molette", "La petite roue. Elle fait défiler la page, vers le haut ou le bas."))) +
    K.sec("BIEN LA TENIR", "La main posée, sans serrer",
        K.row(K.cell(HOLD, flex=1.35),
              K.cell(LIFT, "Au bord du tapis ?", "Je soulève la souris et je la repose plus loin : en l'air, la flèche ne bouge pas."))))

verso = K.page(1, 3, "Verso", "Agir ou explorer ?", "Avant chaque clic, une seconde : est-ce que je veux agir, ou voir les options ?",
    K.hint(AIM, "Pour cliquer : je vise d'abord, je clique ensuite.", "Et la souris ne bouge pas pendant le clic. Avant chaque clic, je me demande : agir, ou voir les options ?", 170, "blue") +
    K.sec("2 BOUTONS", "Agir ou explorer",
        K.row(K.cell(ACT, "Clic gauche : j'agis", "J'ouvre, je valide, je coche, je suis un lien."),
              K.cell(EXPLORE, "Clic droit : j'explore", "Un menu s'ouvre avec toutes les actions possibles : renommer, imprimer, faire pivoter…")) +
        K.hint(ESC, "Le clic droit ne casse rien.", "Il ouvre seulement un menu. Pour le refermer sans rien faire : la touche Échap, ou un clic à côté.", 150)) +
    K.sec("À GARDER", "Ma souris en 4 gestes",
        K.recap([(mini("left"), "Clic gauche", "J'agis : ouvrir, valider, choisir."),
                 (mini("right"), "Clic droit", "J'explore : un menu avec les options."),
                 (mini("wheel"), "Molette", "Je fais défiler la page."),
                 (mini("lift"), "Soulever", "Au bord du tapis, je soulève la souris et je la repose plus loin.")])) +
    K.keep("Clic gauche : j'agis. Clic droit : j'explore.", "Je vise d'abord, je clique ensuite. Et si je me trompe, je recommence."))

K.render([recto, verso], "souris-clavier-seance-1.pdf")
