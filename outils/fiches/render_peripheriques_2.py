from kit import *
from draw_a import *
K = Kit("peripheriques")

def frame(n, body, h=130):
    return svg(f"0 0 220 {h}", f'<rect x="2" y="2" width="216" height="{h-4}" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>'
               f'<circle cx="22" cy="22" r="14" fill="{K.C}"/><text x="22" y="27.5" font-size="15" font-weight="900" fill="#fff" text-anchor="middle">{n}</text>{body}')

# 1 Je la branche : portable vu de côté + clé qui entre dans la prise
PLUG = frame(1, '<rect x="14" y="50" width="110" height="50" rx="8" fill="#e2e8f0" stroke="#334155" stroke-width="2.5"/>'
         f'<rect x="108" y="66" width="18" height="16" rx="3" fill="#fff" stroke="{O}" stroke-width="3"/>'
         + usb_key(0, 0, 0.9).replace('translate(0,0) scale(0.9)', 'translate(214,89) scale(0.9) rotate(180)') + arrow(150, 112, 128, 112, O, 3.5))
# 2 Je COPIE : le fichier reste sur l'ordinateur ET va sur la clé
COPYF = frame(2, screen(30, 34, 80, 56, doc(52, 42, "", 0.65)) + arrow(118, 64, 150, 64, O, 3.5)
          + usb_key(150, 80, 0.7) + doc(160, 34, "", 0.65) + check(98, 44, 9))
# 3 J'éjecte : menu clic droit
EJECT = frame(3, usb_key(30, 50, 0.8) + cursor(96, 50, 1.0) + ctxmenu(100, 40, ["Ouvrir", "Éjecter"], hl=1, w=100, ih=26))

FOUND = svg("0 0 140 80", '<path d="M6 70 h128" stroke="#94a3b8" stroke-width="3"/>' + usb_key(30, 46, 0.8, "#64748b").replace('translate(30,46) scale(0.8)', 'translate(30,52) scale(0.8) rotate(-12)') + cross(110, 26, 16))

# --- Mieux voir
def zoom_box(sz, label, keyl, hl=True):
    return svg("0 0 200 112", keycap(6, 4, "Ctrl", 58, 40, hl=True, size=15) + plus(76, 31, O, 20) + keycap(88, 4, keyl, 40, 40, size=20) +
               f'<rect x="6" y="56" width="188" height="50" rx="8" fill="#fff" stroke="#94a3b8" stroke-width="1.5"/>' +
               text(100, 81 + sz * 0.35, "Bonjour", sz, 900, INK, "middle") + text(186, 100, label, 11, 800, MUTE, "end"))
ZIN = zoom_box(28, "", "+")
ZOUT = zoom_box(14, "", "–")
ZRESET = zoom_box(20, "100 %", "0")
CTRLWHEEL = svg("0 0 150 70", keycap(4, 14, "Ctrl", 60, 42, hl=True, size=15) + plus(76, 41, O, 20) + mouse(90, 2, 0.48, "wheel"))

SETTINGS = svg("0 0 300 70", ''.join(
    f'<rect x="{x}" y="18" width="{w}" height="32" rx="8" fill="{"#fde68a" if i==2 else "#fff"}" stroke="{O if i==2 else "#94a3b8"}" stroke-width="2"/>' + text(x + w / 2, 39, t, 13, 900, INK, "middle") + (arrow(x + w + 2, 34, x + w + 14, 34, MUTE, 2.5) if i < 2 else '')
    for i, (x, w, t) in enumerate([(4, 92, "Paramètres"), (112, 76, "Système"), (204, 90, "Affichage")])))
LOUPE = svg("0 0 200 60", keycap(4, 8, "⊞", 46, 42, hl=True, size=20) + plus(62, 35, O, 20) + keycap(74, 8, "+", 42, 42, size=22) + magnifier(160, 26, 1.3))

def mini(l):
    return svg("0 0 72 50", keycap(14, 4, l, 44, 42, hl=True, size=20 if len(l) < 3 else 13))

recto = K.page(2, 2, "Recto", "La clé USB et l'écran", "Copier sur une clé sans rien perdre, et agrandir ce qui est trop petit.",
    K.sec("CLÉ USB", "La clé USB en 3 étapes",
        K.row(K.cell(PLUG, "Je la branche", "Elle apparaît dans l'Explorateur, sous « Ce PC » (Clé USB E:)."),
              K.cell(COPYF, "Je COPIE mes fichiers", "Copier, puis Coller dans la clé : le fichier reste aussi sur l'ordinateur."),
              K.cell(EJECT, "J'éjecte, puis je la retire", "Clic droit sur la clé › Éjecter. Sinon, le fichier peut être abîmé.")) +
        K.hint(FOUND, "Une clé trouvée par terre ? Je ne la branche jamais.", "Elle peut contenir un virus. Je la rapporte à l'accueil.", 130, "red")) +
    K.sec("ZOOM", "Mieux voir une page Internet",
        K.row(K.cell(ZIN, "Ctrl + +", "Agrandir."), K.cell(ZOUT, "Ctrl + –", "Réduire."), K.cell(ZRESET, "Ctrl + 0", "Revenir à 100 %.")) +
        K.hint(CTRLWHEEL, "Ou : Ctrl + la molette de la souris.", "Je garde Ctrl enfoncée et je tourne la molette.", 130, "blue")))

verso = K.page(2, 2, "Verso", "Tout l'ordinateur, et mes raccourcis", "Le confort de l'écran pour tout l'ordinateur, et l'aide-mémoire à garder.",
    '<style>.recap td{padding:6px 10px;font-size:13.5pt}.recap td.g{font-size:14.5pt}.recap svg{width:62px}</style>' +
    K.sec("CONFORT", "Pour tout l'ordinateur",
        K.row(K.cell(SETTINGS, "Paramètres › Système › Affichage", "Taille du texte, luminosité, éclairage nocturne.", flex=1.3),
              K.cell(LOUPE, "La Loupe", "⊞ + + pour l'ouvrir. ⊞ + Échap pour la fermer."))) +
    K.sec("À GARDER", "Mon aide-mémoire des raccourcis",
        K.recap([(mini("C"), "Ctrl + C / V", "Copier / coller."),
                 (mini("Z"), "Ctrl + Z", "Annuler."),
                 (mini("A"), "Ctrl + A", "Tout sélectionner."),
                 (mini("P"), "Ctrl + P", "Imprimer."),
                 (mini("+"), "Ctrl + + / 0", "Zoom / revenir à 100 %."),
                 (mini("@"), "Alt Gr + à 0", "L'arobase @.")])) +
    K.keep("Je copie sur la clé, puis j'éjecte.", "Le fichier reste aussi sur l'ordinateur. Et une clé inconnue, je ne la branche pas."))

K.render([recto, verso], "peripheriques-seance-2.pdf")
