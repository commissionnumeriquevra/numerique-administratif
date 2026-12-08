import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from fichiers_draw import *

K = Kit("fichiers"); C, D = K.C, K.D

# --- l'armoire, la chemise, la feuille ---
def cabinet(x, y, s=1.0, hl=None, labels=True):
    names = ["Bureau", "Téléchargements", "Documents", "Images"]
    o = [f'<g transform="translate({x},{y}) scale({s})"><rect x="0" y="0" width="130" height="150" rx="8" fill="#a16207" stroke="#713f12" stroke-width="3"/>']
    for i, n in enumerate(names):
        dy = 10 + i * 34
        f = "#fde68a" if n == hl else "#fef3c7"; st = O if n == hl else "#92400e"
        o.append(f'<rect x="10" y="{dy}" width="110" height="28" rx="5" fill="{f}" stroke="{st}" stroke-width="{3 if n == hl else 2}"/>'
                 f'<rect x="52" y="{dy+20}" width="26" height="4" rx="2" fill="#92400e"/>'
                 + (f'<text x="65" y="{dy+15}" font-size="{12 if len(n) < 12 else 11}" font-weight="800" fill="#0f172a" text-anchor="middle">{n}</text>' if labels else ''))
    o.append('<rect x="8" y="148" width="14" height="8" fill="#713f12"/><rect x="108" y="148" width="14" height="8" fill="#713f12"/></g>')
    return ''.join(o)

ARMOIRE = svg("0 0 200 165", cabinet(35, 2, 1.0))
CHEMISE = svg("0 0 200 165", f'''{doc(62, 8, "", 1.1)}{doc(84, 14, "", 1.1, kind="JPG", color=B)}
{folder(40, 40, "", 2.0)}<text x="100" y="152" font-size="15" font-weight="900" fill="#78350f" text-anchor="middle">Santé</text>''')
FEUILLE = svg("0 0 200 165", f'''{doc(72, 18, "", 1.6)}<text x="100" y="152" font-size="14" font-weight="900" fill="#0f172a" text-anchor="middle">facture.pdf</text>''')

# --- l'Explorateur ---
EXPL_BODY = (f'{folder(124, 54, "Santé", 0.7)}{folder(178, 54, "Impôts", 0.7)}{folder(232, 54, "Maison", 0.7)}'
             f'{doc(130, 108, "", 0.62)}{doc(184, 108, "", 0.62, kind="JPG", color=B)}')
EXPLORER = svg("0 0 300 168", explorer(2, 2, 296, 164, "Ce PC › Documents", side="Documents", hl=("path", "back"), body=EXPL_BODY, sb=110)
               + num(96, 150, 1) + num(250, 8, 2) + num(34, 7, 3) + num(122, 54, 4))

OPEN = svg("0 0 260 56", f'''{taskbar(2, 8, 120)}<text x="138" y="34" font-size="15" font-weight="900" fill="{MUTE}">ou</text>
{keycap(166, 6, "", 40, 42)}{winlogo(176, 15, 1.0, "#0f172a")}<text x="214" y="34" font-size="16" font-weight="900" fill="{C}">+</text>{keycap(226, 6, "E", 32, 42)}''')

EXPL_STEPS = [
    ("1", "À gauche : les grands tiroirs", "Un clic pour y aller directement."),
    ("2", "En haut : le chemin", "Il dit où je suis : Ce PC › Documents."),
    ("3", "La flèche ← : revenir en arrière", "Je reviens d'où je viens."),
    ("4", "Double-clic = ouvrir", "Un dossier, ou un fichier."),
]
steps_html = ''.join(
    f'<div style="display:flex;gap:8px;align-items:flex-start;margin:3px 0"><span style="flex:0 0 24px;height:24px;border-radius:50%;background:{O};color:#fff;font-weight:900;display:flex;align-items:center;justify-content:center;font-size:12pt">{n}</span>'
    f'<div><b style="font-size:12.5pt">{t}</b><br><span style="font-size:11.5pt">{d}</span></div></div>' for n, t, d in EXPL_STEPS)

recto_body = (
    K.sec("IDÉE", "L'ordinateur, c'est une grande armoire",
          K.row(K.cell(ARMOIRE, "L'armoire = « Ce PC »", "Tout ce que l'ordinateur garde, rangé dans des tiroirs."),
                K.cell(CHEMISE, "La chemise = un DOSSIER", "Elle range des feuilles… et même d'autres chemises."),
                K.cell(FEUILLE, "La feuille = un FICHIER", "Une lettre, une photo, une facture."))
          + K.hint(svg("0 0 130 60", f'{folder(4, 4, "", 0.9)}{doc(20, 0, "", 0.55)}<text x="66" y="38" font-size="22" font-weight="900" fill="{C}">→</text>{cabinet(90, 2, 0.36, labels=False)}'),
                   "Exactement comme à la maison.",
                   "Je range les feuilles (les fichiers) dans des chemises (les dossiers), dans les tiroirs de l'armoire.", w=130))
    + K.sec("OUTIL", "L'Explorateur de fichiers : pour ouvrir l'armoire",
          K.row(K.cell(EXPLORER, flex=1.35), f'<div class="cell" style="flex:1">{steps_html}</div>')
          + K.hint(OPEN, "Pour l'ouvrir :", "l'icône dossier jaune en bas de l'écran, ou les touches Windows + E.", w=250)
          + K.hint(None, "On ne peut rien casser en se promenant !", "Ouvrir des dossiers et regarder, c'est sans risque. La flèche ← me ramène en arrière.", tone="blue"))
)

# --- verso : les 4 tiroirs ---
def drawer_pic(body):
    return svg("0 0 140 82", f'<rect x="2" y="2" width="136" height="78" rx="10" fill="#fff7ed" stroke="#fde68a" stroke-width="2"/>{body}')

T_DL = drawer_pic(download_tray(45, 14, 1.0, C))
T_DOC = drawer_pic(f'{doc(36, 12, "", 0.95)}{doc(58, 16, "", 0.95, kind="DOCX", color=B)}')
T_IMG = drawer_pic(f'{photo(28, 14, 1.0)}{photo(56, 26, 1.0)}')
T_BUR = drawer_pic(screen(30, 6, 80, 54, f'{folder(40, 14, "", 0.28)}{doc(60, 13, "", 0.28)}{doc(76, 13, "", 0.28)}{folder(90, 14, "", 0.28)}{doc(42, 36, "", 0.28)}{folder(58, 37, "", 0.28)}{doc(76, 36, "", 0.28)}{doc(92, 36, "", 0.28)}'))

tiroirs = (K.row(K.cellhz(T_DL, "Téléchargements", "Tout ce qui vient d'Internet arrive ici. <b>Le premier endroit où chercher !</b>", 110),
                 K.cellhz(T_DOC, "Documents", "Mes papiers, rangés pour les garder : santé, impôts, maison…", 110))
           + K.row(K.cellhz(T_IMG, "Images", "Mes photos.", 110),
                   K.cellhz(T_BUR, "Bureau", "L'écran d'accueil. Pratique… mais j'évite d'y entasser mes fichiers.", 110)))

EXT = svg("0 0 300 70", f'''<text x="150" y="34" font-size="26" font-weight="900" fill="#0f172a" text-anchor="end">facture_edf</text>
<rect x="152" y="8" width="66" height="36" rx="8" fill="#fde68a" stroke="{O}" stroke-width="3"/>
<text x="185" y="34" font-size="26" font-weight="900" fill="#9a3412" text-anchor="middle">.pdf</text>
<path d="M185 48 v8" stroke="{O}" stroke-width="3"/><text x="185" y="68" font-size="13" font-weight="900" fill="#9a3412" text-anchor="middle">l'extension</text>''')

def fam(kind, col, warnit=False):
    w = warn(56, 30, 0.6) if warnit else ''
    return svg("0 0 72 50", f'{doc(6, 0, "", 0.85, kind=kind, color=col)}{w}')

recap = K.recap([
    (fam("PDF", R), ".pdf", "Un document à lire, à imprimer."),
    (fam("JPG", B), ".jpg · .png", "Une photo, une image."),
    (fam("DOCX", "#1d4ed8"), ".docx", "Un document Word, modifiable."),
    (fam("ZIP", "#7c3aed"), ".zip", "Un « colis » : plusieurs fichiers emballés."),
    (fam("EXE", "#334155", True), ".exe", "Un programme : <b>prudence !</b>"),
])

DEGUISE = svg("0 0 200 56", f'''<text x="4" y="26" font-size="15" font-weight="900" fill="#0f172a">facture_colis.pdf</text>
<rect x="136" y="6" width="50" height="28" rx="6" fill="#fecaca" stroke="{R}" stroke-width="3"/><text x="161" y="26" font-size="15" font-weight="900" fill="#991b1b" text-anchor="middle">.exe</text>
<text x="161" y="52" font-size="12" font-weight="900" fill="{R}" text-anchor="middle">ça compte !</text>''')

verso_body = (
    K.sec("TIROIRS", "Les 4 grands tiroirs", tiroirs)
    + K.sec("FAMILLE", "La famille d'un fichier : l'extension",
            K.row(K.cellhz(EXT, "La fin du nom, après le point", "Elle dit quel genre de fichier c'est. Pour voir les extensions : <b>Afficher › Extensions</b>.", 300))
            + recap
            + K.hint(DEGUISE, "Attention au déguisement !", "Seule la <b>dernière</b> extension compte : c'est un programme déguisé en facture. Je ne l'ouvre pas.", w=200, tone="red"))
    + K.keep("Les feuilles dans des chemises, les chemises dans l'armoire.", "Fichier = une feuille. Dossier = une chemise. Et en me promenant, je ne casse rien.")
)

pages = [K.page(1, 3, "Recto", "Mon armoire numérique", "L'ordinateur range tout comme à la maison. Je vais apprendre à ouvrir l'armoire et à m'y retrouver.", recto_body),
         K.page(1, 3, "Verso", "Les tiroirs et les familles", "Où arrivent mes fichiers, et comment savoir quel genre de fichier j'ai devant moi.", verso_body)]
if __name__ == "__main__":
    K.render(pages, "fichiers-seance-1.pdf")
