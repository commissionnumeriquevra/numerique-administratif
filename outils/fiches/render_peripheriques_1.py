from kit import *
from draw_a import *
K = Kit("peripheriques")

def combo(keys, vb_w=150):
    x = 4; out = ''
    for i, (lab, w, hl) in enumerate(keys):
        if i: out += plus(x + 9, 33, O, 22); x += 20
        out += keycap(x, 8, lab, w, 42, hl=hl, size=16 if len(lab) > 2 else 20); x += w + 2
    return svg(f"0 0 {vb_w} 56", out)

# --- Ce qu'on branche
IN = svg("0 0 300 120", mouse(6, 14, 0.5) + kb_mini(56, 50, 70, 30) + mic(146, 58, 1.1) + webcam(186, 60, 1.0) + scanner(236, 62, 0.9) +
         arrow(20, 104, 280, 104, O, 4))
OUTP = svg("0 0 300 120", arrow(280, 104, 20, 104, O, 4) + screen(14, 8, 96, 62) + printer(132, 4, 0.82) + headphones(248, 40, 1.4))
USB = svg("0 0 120 60", usb_key(8, 16, 1.1) + arrow(40, 8, 80, 8, G, 2.5) + arrow(80, 56, 40, 56, G, 2.5))

# --- Copier / coller / annuler
def sel_text(state):
    if state == "copy":
        body = '<rect x="20" y="30" width="118" height="24" rx="3" fill="#bfdbfe"/>' + text(26, 47, "n° 4815-AB", 15, 800, INK)
    elif state == "paste":
        body = field(14, 26, 150, "n° 4815-AB", size=13, h=32) + '<rect x="160" y="32" width="2.5" height="20" fill="#f59e0b"/>'
    else:
        body = field(14, 26, 150, "n° 4815-", size=13, h=32) + f'<path d="M184 60 a14 14 0 1 0 -6 -24" fill="none" stroke="{O}" stroke-width="3.5"/><path d="M172 30 l8 8 l4 -10 z" fill="{O}"/>'
    return svg("0 0 200 72", body)

COPY = combo([("Ctrl", 60, True), ("C", 44, False)])
PASTE = combo([("Ctrl", 60, True), ("V", 44, False)])
UNDO = combo([("Ctrl", 60, True), ("Z", 44, False)])

# --- Fenêtre d'impression
def num(cx, cy, n):
    return f'<circle cx="{cx}" cy="{cy}" r="11" fill="{K.C}"/><text x="{cx}" y="{cy+5}" font-size="13" font-weight="900" fill="#fff" text-anchor="middle">{n}</text>'
def row(y, lab, val, n, hl=False):
    return (num(20, y + 12, n) + text(38, y + 17, lab, 13, 800) +
            f'<rect x="132" y="{y}" width="150" height="24" rx="5" fill="{"#fde68a" if hl else "#fff"}" stroke="{O if hl else "#94a3b8"}" stroke-width="2"/>' +
            text(140, y + 17, val, 12, 700) + '<path d="M268 %d l5 5 l5 -5" fill="none" stroke="#334155" stroke-width="2"/>' % (y + 10))
PRINTWIN = svg("0 0 300 166",
    '<rect x="2" y="2" width="296" height="162" rx="12" fill="#fff" stroke="#334155" stroke-width="2"/>' +
    text(14, 24, "Imprimer", 15, 900) +
    row(36, "Destination", "Mon imprimante", 2) + row(68, "Pages", "Personnalisées : 1", 3, True) +
    row(100, "Couleur", "Noir et blanc", 4) +
    f'<rect x="132" y="132" width="70" height="24" rx="6" fill="{K.C}"/>' + text(167, 149, "Imprimer", 12, 800, "#fff", "middle") +
    '<rect x="210" y="132" width="72" height="24" rx="6" fill="#fff" stroke="#94a3b8" stroke-width="2"/>' + text(246, 149, "Annuler", 12, 800, INK, "middle"))
CTRLP = svg("0 0 170 56", num(14, 28, 1) + keycap(32, 8, "Ctrl", 60, 42, hl=True, size=16) + plus(104, 35, O, 22) + keycap(116, 8, "P", 44, 42, size=20))

PDF = svg("0 0 170 70", printer(4, 2, 0.6) + cross(56, 14, 10) + arrow(70, 34, 104, 34, O, 3.5) + doc(114, 4, "", 1.0))

# --- Dépannage
TRAY = svg("0 0 200 106", printer(50, 6, 1.0) + '<rect x="60" y="88" width="80" height="14" rx="3" fill="#fde68a" stroke="#f59e0b" stroke-width="2"/>' + arrow(170, 95, 146, 95, O, 3))
POWER = svg("0 0 200 110", printer(30, 6, 1.0) + f'<circle cx="160" cy="40" r="18" fill="#fff" stroke="{O}" stroke-width="4"/><path d="M160 28 v12 M151 33 a12 12 0 1 0 18 0" fill="none" stroke="{O}" stroke-width="3.5" stroke-linecap="round"/>' +
          '<path d="M120 90 C150 100 160 80 190 92" fill="none" stroke="#334155" stroke-width="3"/>')
JAM = svg("0 0 200 110", printer(50, 30, 1.0) + '<path d="M72 30 L58 4 L114 4 L122 30" fill="#e2e8f0" stroke="#334155" stroke-width="2.5"/>' +
          '<path d="M86 20 l22 -14 l14 18 l-20 12 z" fill="#fff" stroke="#f59e0b" stroke-width="2.5"/>' + arrow(130, 14, 160, 0, O, 3))
TEN = svg("0 0 140 70", ''.join(f'<rect x="{10+i*7}" y="{8+i*3}" width="46" height="54" rx="3" fill="#fff" stroke="#334155" stroke-width="1.6"/>' for i in range(6)) +
          text(118, 46, "×10", 22, 900, R, "middle"))

def mini(k):
    return svg("0 0 72 50", {
        "c": keycap(14, 4, "C", 44, 42, hl=True, size=20), "v": keycap(14, 4, "V", 44, 42, hl=True, size=20),
        "z": keycap(14, 4, "Z", 44, 42, hl=True, size=20), "p": keycap(14, 4, "P", 44, 42, hl=True, size=20)}[k])

recto = K.page(1, 2, "Recto", "Copier, coller, imprimer", "Ce qu'on branche autour de l'ordinateur, et trois raccourcis qui évitent les fautes.",
    K.sec("BRANCHÉS", "Les périphériques, c'est quoi ?",
        K.lead("Tout ce qu'on branche autour de l'ordinateur pour lui parler… ou pour qu'il nous réponde.") +
        K.row(K.cell(IN, "➜ J'envoie des infos à l'ordinateur", "La souris, le clavier, le micro, la webcam, le scanner."),
              K.cell(OUTP, "⬅ L'ordinateur me répond", "L'écran, l'imprimante, le casque, les haut-parleurs.")) +
        K.hint(USB, "Et la clé USB ? Les deux !", "On y range des fichiers, et on les reprend. Les prises USB sont souvent devant l'ordinateur.", 120, "blue")) +
    K.sec("RACCOURCIS", "Copier, coller… et annuler",
        K.row(K.cell(COPY + sel_text("copy"), "Copier", "Je sélectionne (en bleu), puis Ctrl + C."),
              K.cell(PASTE + sel_text("paste"), "Coller", "Je clique où je veux écrire, puis Ctrl + V. Le texte arrive là où clignote le curseur."),
              K.cell(UNDO + sel_text("undo"), "Annuler", "Ctrl + Z annule la dernière action. Le bouton magique !")) +
        K.hint(None, "Zéro faute !", "Un numéro de dossier, une adresse e-mail, un IBAN : je le copie-colle au lieu de le recopier. Le clic droit propose aussi Copier et Coller.")))

verso = K.page(1, 2, "Verso", "Imprimer juste ce qu'il faut", "La fenêtre d'impression, le PDF sans papier, et les pannes.",
    K.sec("IMPRIMER", "La fenêtre d'impression",
        K.row(K.cell(PRINTWIN, flex=1.25),
              K.cell(CTRLP + '<div class="d" style="margin-top:6px"><b>1. Ctrl + P</b> ouvre cette fenêtre, presque partout.<br><b>2. Destination</b> : quelle imprimante ?<br><b>3. Pages</b> : Toutes, ou Personnalisées : « 1 », « 1-2 »…<br><b>4. Couleur</b> : noir et blanc pour un document, c\'est moins cher.</div>')) +
        K.hint(PDF, "« Imprimer » sans papier : le PDF.", "Ctrl + P › Destination : « Enregistrer au format PDF » › Enregistrer. Le fichier arrive dans Téléchargements : je peux l'envoyer par e-mail ou l'imprimer plus tard.", 130, "blue")) +
    K.sec("EN PANNE", "L'imprimante n'imprime pas",
        K.lead("Je lis d'abord l'écran de l'imprimante : elle dit ce qui ne va pas.") +
        K.row(K.cell(TRAY.replace("<svg ", '<svg style="max-height:80px" ', 1), "Plus de papier", "J'en remets dans le bac."),
              K.cell(POWER.replace("<svg ", '<svg style="max-height:80px" ', 1), "Hors connexion", "Je l'allume, je vérifie le câble."),
              K.cell(JAM.replace("<svg ", '<svg style="max-height:80px" ', 1), "Bourrage", "J'ouvre le capot, je retire la feuille doucement.")) +
        K.hint(TEN, "Le piège : recliquer 10 fois sur « Imprimer ».", "Une fois réparée, l'imprimante sortira… 10 exemplaires ! Dans la file d'attente, « Erreur » = document bloqué : je l'annule, puis je relance.", 120, "red")) +
    K.keep("Je copie-colle au lieu de recopier.", "Et avant d'imprimer, je choisis les pages."))

K.render([recto, verso], "peripheriques-seance-1.pdf")
