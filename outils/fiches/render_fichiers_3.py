import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from fichiers_draw import *
import fichiers_draw as fd

def expl_with(side_items, *a, **k):
    old = fd.SIDE; fd.SIDE = side_items
    try: return explorer(*a, **k)
    finally: fd.SIDE = old


K = Kit("fichiers"); C, D = K.C, K.D

# ---------- RECTO : le dernier téléchargement ----------
D1 = stepframe(1, expl_with(["Téléchargements", "Documents"], 10, 38, 180, 70, "Téléchargements", side="Téléchargements", side_hl=True, sb=118, fs=11.5)
               .replace('>Ce PC<', '>Ce PC<'), "J'ouvre « Téléchargements »", C, vb_h=130)

def listing(x, y, w, hl_head=False, rows=(("document (3).pdf", "ce matin"), ("scan0001.pdf", "hier"))):
    hs = O if hl_head else "#cbd5e1"
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="24" rx="5" fill="{"#fde68a" if hl_head else "#f1f5f9"}" stroke="{hs}" stroke-width="{2.5 if hl_head else 1}"/>',
         f'<text x="{x+8}" y="{y+16}" font-size="12" font-weight="900" fill="#0f172a">Modifié le ▾</text>']
    for i, (n, d) in enumerate(rows):
        ry = y + 30 + i * 22
        fill = "#dcfce7" if i == 0 else "#fff"
        o.append(f'<rect x="{x}" y="{ry}" width="{w}" height="20" rx="4" fill="{fill}" stroke="#e2e8f0"/>'
                 f'<text x="{x+8}" y="{ry+14}" font-size="11" font-weight="{800 if i == 0 else 600}" fill="#0f172a">{n}</text>'
                 f'<text x="{x+w-8}" y="{ry+14}" font-size="11" fill="{MUTE}" text-anchor="end">{d}</text>')
    return ''.join(o)

D2 = stepframe(2, listing(12, 40, 176, hl_head=True) + cursor(132, 48), "Je trie par date", C, vb_h=130)
D3 = stepframe(3, f'{doc(30, 38, "", 1.05)}{arrow(92, 64, 118, 64, G, 4)}{folder(124, 40, "Maison", 1.0)}', "Je vérifie, renomme, range", C, vb_h=130)

BROWSER_DL = svg("0 0 220 66", browser(2, 2, 216, 62, "www.exemple.fr", lock=False)
                 + f'<rect x="184" y="4" width="0" height="0"/>'
                 + f'<g transform="translate(0,0)"><rect x="178" y="32" width="34" height="28" rx="7" fill="#fde68a" stroke="{O}" stroke-width="2.5"/>'
                 + f'<path d="M195 37 v12 M189 44 l6 6 l6 -6 M187 55 h16" fill="none" stroke="#0f172a" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></g>'
                 + mini_lines(14, 38, 3, 120, 8))

# ---------- RECTO : la loupe ----------
S1 = stepframe(1, explorer(10, 38, 180, 70, "Ce PC", side="Ce PC", side_hl=True, hl=("path",), sb=118, fs=11.5), "Je me place dans « Ce PC »", C, vb_h=130)
S2 = stepframe(2, f'<rect x="20" y="50" width="160" height="34" rx="8" fill="#fff" stroke="{O}" stroke-width="3"/>{magnifier(40, 67, 0.7)}'
               f'<text x="58" y="73" font-size="16" font-weight="900" fill="#0f172a">ordonnance</text><path d="M158 56 v22" stroke="#0f172a" stroke-width="2"/>', "Je tape UN seul mot", C, vb_h=130)
S3 = stepframe(3, f'''<rect x="12" y="42" width="176" height="42" rx="6" fill="#dcfce7" stroke="{G}" stroke-width="2"/>{doc(18, 46, "", 0.6)}
<text x="52" y="60" font-size="12.5" font-weight="900" fill="#0f172a">ordonnance_dr.pdf</text>
<text x="52" y="77" font-size="11" font-weight="800" fill="{O}">Documents › Santé</text>
''', "Dessous : où il est rangé", C, vb_h=130)

P1 = svg("0 1 200 72", f'''<circle cx="40" cy="37" r="26" fill="#fff" stroke="#334155" stroke-width="3"/><path d="M54 37 h-26 m10 -10 l-10 10 l10 10" fill="none" stroke="#0f172a" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
{folder(90, 12, "", 0.8)}{folder(140, 12, "", 0.8)}{check(184, 18, 12)}''')
P2 = svg("0 1 200 72", f'''{trash(18, 4, 1.05, full=True)}{arrow(80, 36, 112, 36, G, 4)}{doc(122, 8, "", 1.0)}''')
P3 = svg("0 1 200 72", dialog(2, 2, 196, 70, ["Autoriser cette", "application ?"], [("Oui", False), ("Non", True)], fs=13))

recto_body = (
    K.sec("TÉLÉCHARGÉ", "Où est passé mon téléchargement ?",
          K.lead("Tout ce qui vient d'Internet arrive dans <b>Téléchargements</b>, même avec un nom bizarre.")
          + K.row(K.cell(D1), K.cell(D2), K.cell(D3))
          + K.hint(BROWSER_DL, "Autre chemin :", "dans le navigateur, la petite flèche ⬇ en haut à droite montre aussi les derniers téléchargements.", w=210))
    + K.sec("LA LOUPE", "Retrouver un vieux fichier",
            K.row(K.cell(S1), K.cell(S2), K.cell(S3))
            + K.hint(None, "Pas besoin du nom exact.", "« ordonnance », « impot », « permis »… La recherche fouille le dossier ouvert et tout ce qu'il contient.", tone="blue"))
    + K.sec("PAS DE PANIQUE", "Je ne casse rien",
            K.row(K.cell(P1, "Se promener ne casse rien", "Ouvrir, regarder, trier : aucun risque. La flèche ← me ramène."),
                  K.cell(P2, "Une erreur se rattrape", "Supprimé ? La Corbeille. Mal renommé ? Je renomme encore."),
                  K.cell(P3, "La seule vraie prudence", "Un .exe pas attendu, ou cette fenêtre : je réponds <b>Non</b>, et je demande.")))
)

# ---------- VERSO : joindre ----------
def form(btn_hl=False, filled=False):
    f = (f'<text x="16" y="80" font-size="12" font-weight="800" fill="#0f172a">Justificatif de domicile</text>'
         + button(16, 88, 94, "Parcourir…", hl=btn_hl, fs=12.5))
    if filled:
        f += f'<text x="122" y="88" font-size="11.5" font-weight="800" fill="{G}">facture_edf.pdf</text>{check(176, 108, 9)}'
    else:
        f += f'<text x="116" y="106" font-size="11" fill="{MUTE}">aucun fichier</text>'
    return browser(4, 34, 192, 90, "site de la démarche", lock=False) + f

J1 = stepframe(1, form(btn_hl=True) + cursor(88, 102), "« Parcourir… »", C, vb_h=150)
J2 = stepframe(2, explorer(10, 38, 180, 80, "Documents › Maison", side="Documents", sb=96, fs=11,
                           body=f'{doc(112, 80, "", 0.55)}{doc(146, 80, "", 0.55)}'), "Je vais dans le bon dossier", C)
J3 = stepframe(3, f'''<rect x="14" y="40" width="172" height="50" rx="8" fill="#bfdbfe" stroke="#2563eb" stroke-width="2"/>{doc(22, 44, "", 0.75)}
<text x="64" y="70" font-size="12.5" font-weight="900" fill="#0f172a">facture_edf.pdf</text>{button(96, 98, 80, "Ouvrir", hl=True, fs=13)}{cursor(168, 112)}''', "Clic, puis « Ouvrir »", C)

def chk(icon, t, d):
    return f'<div class="cell hz" style="--pic:56px"><div class="pic">{icon}</div><div><div class="t">{t}</div><div class="d">{d}</div></div></div>'

CHECKS = ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px">'
          + chk(svg("0 0 56 56", doc(6, 0, "", 0.95)), "Le bon document", "Et le recto !")
          + chk(svg("0 0 56 56", calendar(5, 2, 1.0, "3")), "La date", "« Moins de 3 mois » ? Si le site le demande.")
          + chk(svg("0 0 56 56", doc(6, 0, "", 0.95, kind="JPG", color=B)), "Le format", "PDF, JPG ? Celui que le site demande.")
          + chk(svg("0 0 56 56", '<rect x="4" y="12" width="48" height="34" rx="8" fill="#ede9fe" stroke="#7c3aed" stroke-width="2.5"/><text x="28" y="35" font-size="15" font-weight="900" fill="#4c1d95" text-anchor="middle">5 Mo</text>'),
                "La taille", "5&nbsp;Mo maximum ? (1&nbsp;Mo&nbsp;=&nbsp;1&nbsp;000&nbsp;Ko)")
          + '</div>')

# ---------- VERSO : pas de panique ----------

recap = K.recap([
    (svg("0 0 72 50", download_tray(10, 0, 0.9, C)), "Un téléchargement", "Téléchargements, puis tri par « Modifié le »."),
    (svg("0 0 72 50", magnifier(28, 22, 1.1)), "Un vieux fichier", "Dans « Ce PC », la loupe, UN mot."),
    (svg("0 0 72 50", f'{doc(6, 0, "", 0.8)}{arrow(56, 44, 56, 8, O, 4)}'), "Joindre", "« Parcourir… », le bon dossier, clic, « Ouvrir »."),
])

verso_body = (
    K.sec("JOINDRE", "Envoyer un document à une démarche",
          K.row(K.cell(J1), K.cell(J2), K.cell(J3))
          + K.lead('<span style="display:block;margin-top:6px;font-size:11.5pt">Le bouton peut aussi s\'appeler « Choisir un fichier » ou « Ajouter une pièce ». À la fin, son nom apparaît sur le site.</span>')
          + '<div style="font-weight:900;color:#78350f;font-size:13pt;margin:2px 0 6px">✔ Avant d\'envoyer, je vérifie :</div>' + CHECKS)
    + K.sec("À GARDER", "Retrouver et envoyer", recap)
    + K.keep("Je cherche d'abord dans Téléchargements.", "Et avant d'envoyer, je vérifie : le bon document, la date, le format, la taille.")
)

pages = [K.page(3, 3, "Recto", "Retrouver mes fichiers", "Le dernier téléchargement, la loupe pour un vieux fichier, et pas de panique.", recto_body),
         K.page(3, 3, "Verso", "Envoyer, sans paniquer", "Joindre un document à une démarche, et les bons réflexes.", verso_body)]
if __name__ == "__main__":
    K.render(pages, "fichiers-seance-3.pdf")
