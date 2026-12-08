import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from fichiers_draw import *

K = Kit("fichiers"); C, D = K.C, K.D

# ---------- RECTO : un bon nom ----------
def tile(y, name, ok, kind="PDF", col=R):
    mark = check(20, y + 14, 11) if ok else cross(20, y + 14, 11)
    return f'{mark}{doc(38, y, "", 0.5, kind=kind, color=col)}<text x="68" y="{y+19}" font-size="12.5" font-weight="800" fill="{"#14532d" if ok else "#7f1d1d"}">{name}</text>'

BAD = svg("0 0 250 108", f'<rect x="2" y="2" width="246" height="104" rx="10" fill="#fef2f2" stroke="#fecaca" stroke-width="2"/>'
          + tile(8, "document (3).pdf", False) + tile(40, "scan0001.pdf", False) + tile(72, "IMG_4821.jpg", False, "JPG", B))
GOOD = svg("0 0 280 108", f'<rect x="2" y="2" width="276" height="104" rx="10" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="2"/>'
           + tile(8, "facture_edf_2026-09.pdf", True) + tile(40, "attestation_mutuelle_2026.pdf", True)
           + tile(72, "photo_anniversaire_lucas.jpg", True, "JPG", B))

def part(x, w, txt, lab, col):
    return (f'<rect x="{x}" y="6" width="{w}" height="34" rx="7" fill="#fff" stroke="{col}" stroke-width="3"/>'
            f'<text x="{x+w/2}" y="29" font-size="17" font-weight="900" fill="#0f172a" text-anchor="middle">{txt}</text>'
            f'<text x="{x+w/2}" y="60" font-size="13" font-weight="900" fill="{col}" text-anchor="middle">{lab}</text>')

RECIPE = svg("0 0 520 68", part(4, 120, "facture", "Ce que c'est", "#7c3aed") + '<text x="130" y="30" font-size="18" font-weight="900">_</text>'
             + part(144, 90, "edf", "De qui", B) + '<text x="240" y="30" font-size="18" font-weight="900">_</text>'
             + part(254, 120, "2026-09", "La date", G) + part(380, 70, ".pdf", "La famille", O))

# ---------- RECTO : renommer ----------
FILE_SEL = f'<rect x="58" y="40" width="84" height="80" rx="8" fill="#bfdbfe" stroke="#2563eb" stroke-width="2"/>{doc(76, 46, "", 1.0)}<text x="100" y="116" font-size="12" font-weight="800" fill="#0f172a" text-anchor="middle">facture.pdf</text>'
R1 = stepframe(1, FILE_SEL + cursor(110, 72), "Un clic : il devient bleu", C)
R2 = stepframe(2, f'{doc(22, 50, "", 0.8)}' + ctxmenu(70, 50, ["Ouvrir", "Renommer"], hl="Renommer", w=118) + cursor(150, 80), "Clic droit › Renommer", C)
R3 = stepframe(3, f'{doc(76, 34, "", 0.8)}' + namebox(18, 86, 164, "facture_edf.pdf", 13) + keycap(132, 46, "Entrée", 58, 32, hl=True, size=12), "Je tape, puis Entrée", C)

RENAME_OK = svg("0 0 300 46", f'''<text x="4" y="28" font-size="15" font-weight="800" fill="{MUTE}">facture.pdf</text>
{arrow(96, 23, 124, 23, G, 3)}<text x="132" y="28" font-size="15" font-weight="900" fill="#14532d">facture_edf<tspan fill="{O}">.pdf</tspan></text>{check(282, 23, 13)}''')
WARN_DLG = svg("0 0 250 84", dialog(2, 2, 246, 80, ["Le fichier risque", "de ne plus s'ouvrir."], [("Oui", False), ("Non", True)], fs=15))

recto_body = (
    K.sec("NOMMER", "Un bon nom de fichier",
          K.row(K.cell(BAD, "Je ne sais pas ce que c'est", ""), K.cell(GOOD, "Je comprends tout de suite", ""))
          + '<div class="cell" style="margin-top:8px">' + RECIPE + '</div>'
          + K.hint(svg("0 0 150 50", f'<text x="75" y="22" font-size="17" font-weight="900" fill="{R}" text-anchor="middle">\\ / : * ? " &lt; &gt; |</text><text x="75" y="44" font-size="13" font-weight="900" fill="{R}" text-anchor="middle">interdits</text>'),
                   "Ces signes sont interdits dans un nom.", "Pour une date, j'écris <b>2026-09</b> (l'année, puis le mois), pas 09/2026.", w=150, tone="red"))
    + K.sec("RENOMMER", "Renommer… sans casser",
            K.row(K.cell(R1), K.cell(R2), K.cell(R3))
            + K.lead('<span style="font-size:11.5pt">Étape 2, au choix : « Renommer » dans la barre du haut, <b>ou</b> clic droit › Renommer, <b>ou</b> la touche <b>F2</b>.</span>')
            + K.row(K.cell(RENAME_OK, "Je garde la fin : «&nbsp;.pdf&nbsp;», «&nbsp;.jpg&nbsp;»…", "C'est parfait.", flex=1),
                    K.cellhz(WARN_DLG, "J'ai effacé la fin&nbsp;?", "Windows prévient. Je réponds <b>«&nbsp;Non&nbsp;»</b>.", 200, flex=1.25)))
)

# ---------- VERSO : ranger ----------
NEW_FOLDER = svg("0 0 300 104", explorer(2, 2, 296, 100, "Ce PC › Documents", side="Bureau", sb=104, body=
                 button(114, 42, 96, "＋ Nouveau", hl=True, fs=12.5) + ctxmenu(122, 70, ["Dossier"], hl="Dossier", w=84)
                 + folder(228, 40, "", 0.62) + namebox(214, 74, 78, "Santé", 12.5)))
MOVE = svg("0 0 300 104", f'''<rect x="2" y="2" width="296" height="100" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>
{doc(26, 14, "facture.pdf", 0.95, opacity=.3)}<path d="M66 34 C116 4 166 4 196 30" fill="none" stroke="{O}" stroke-width="3.5" stroke-dasharray="7 5"/>
<path d="M190 20 l10 12 l-14 2 z" fill="{O}"/>{folder(196, 30, "Santé", 1.05)}{doc(212, 14, "", 0.66)}{cursor(232, 36)}''')

SIX = svg("0 0 330 56", ''.join(folder(4 + i * 55, 2, n, 0.72) for i, n in enumerate(["Santé", "Impôts", "Maison", "Banque", "Papiers", "Photos"])))

# ---------- VERSO : la Corbeille ----------
DEL = svg("0 0 200 84", f'''{doc(8, 8, "", 1.0)}{arrow(62, 30, 96, 30, O, 4)}{trash(104, 4, 1.15, full=True)}{keycap(52, 48, "Suppr", 50, 30, hl=True, size=12)}''')
RESTORE = svg("0 0 200 84", f'''{trash(8, 4, 1.15, full=True)}{arrow(70, 36, 104, 36, G, 4)}{doc(110, 8, "", 1.0)}{button(110, 54, 86, "Restaurer", hl=True, fs=12.5)}''')
EMPTY = svg("0 0 200 84", f'''{trash(40, 4, 1.15)}{warn(140, 36, 1.0)}''')

recap = K.recap([
    (svg("0 0 72 50", f'{doc(8, 0, "", 0.75)}' + keycap(40, 8, "F2", 30, 28, size=13)), "Renommer", "Clic, « Renommer » ou F2, je tape, Entrée. Je garde «&nbsp;.pdf&nbsp;»."),
    (svg("0 0 72 50", folder(10, 2, "", 0.8) + '<text x="58" y="30" font-size="20" font-weight="900" fill="#b45309">+</text>'), "Nouveau dossier", "＋ Nouveau › Dossier, je tape son nom, Entrée."),
    (svg("0 0 72 50", f'{doc(2, 0, "", 0.55)}{arrow(30, 18, 46, 18, O, 3)}{folder(44, 6, "", 0.45)}'), "Ranger", "Je glisse le fichier sur le dossier. Ou Couper, puis Coller."),
])

RECAP_CSS = '<style>.recap svg{width:44px!important}</style>'
verso_body = RECAP_CSS + (
    K.sec("RANGER", "Créer un dossier, puis y ranger",
          K.row(K.cell(NEW_FOLDER, "Créer un dossier", "Dans Documents : <b>＋ Nouveau › Dossier</b>. Je tape son nom (« Santé »), puis Entrée."),
                K.cell(MOVE, "Y ranger un fichier", "Je le <b>glisse</b> sur le dossier, clic appuyé. Ou : Couper, j'ouvre le dossier, Coller.")))
    + K.sec("CORBEILLE", "La Corbeille, mon filet de sécurité",
            K.row(K.cell(DEL, "Supprimer", "Clic sur le fichier, puis la touche Suppr. Il part dans la Corbeille."),
                  K.cell(RESTORE, "Restaurer", "Dans la Corbeille : clic sur le fichier, <b>Restaurer</b>. Il revient à sa place !"),
                  K.cell(EMPTY, "Vider", "« Vider la Corbeille » supprime pour de bon. Je regarde avant."))
            + K.hint(usb_key and svg("0 0 110 40", usb_key(6, 4, 1.05)), "Sur une clé USB, attention :", "souvent, c'est supprimé pour de bon. Je lis avant de dire oui.", w=110, tone="red"))
    + K.sec("À GARDER", "Les gestes du rangement", recap)
    + K.keep("Un nom clair, quelques dossiers simples.", "Santé, Impôts, Maison, Papiers… Et la Corbeille me rend mon fichier.")
)

pages = [K.page(2, 3, "Recto", "Nommer et renommer", "Un bon nom : je retrouve le fichier tout de suite.", recto_body),
         K.page(2, 3, "Verso", "Ranger, et se rattraper", "Créer quelques dossiers, y glisser mes fichiers, et la Corbeille en cas d'erreur.", verso_body)]
if __name__ == "__main__":
    K.render(pages, "fichiers-seance-2.pdf")
