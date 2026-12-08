from kit import *
from email_common import *

K = Kit("email")

def field(y, label, value, hl=False, n=None):
    b = badge(30, y + 2, n, r=12) if n else ''
    st = O if hl else "#cbd5e1"
    return f'''{text(56, y+7, label, 14, 900, ED)}
<rect x="110" y="{y-12}" width="290" height="28" rx="6" fill="#fff" stroke="{st}" stroke-width="{2.5 if hl else 1.5}"/>
{text(120, y+7, value, 13, 600)}{b}'''

COMPOSE = svg("0 0 420 330", f'''
{win(4, 4, 412, 322, "Nouveau message")}
{field(50, "À", "mediatheque@exemple.fr", True, 1)}
{field(88, "Cc", "claire.dupont@exemple.fr", False, 2)}
{field(126, "Cci", "paul.roux@exemple.fr", False, 3)}
{field(164, "Objet", "Inscription atelier jeudi", True, 4)}
<rect x="20" y="190" width="380" height="88" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>
{text(46, 212, "Bonjour,", 13, 600)}
{text(46, 232, "Je souhaite m'inscrire à l'atelier de jeudi.", 13, 500)}
{text(46, 254, "Cordialement,", 13, 600)}{text(46, 272, "Marie", 13, 600)}
{badge(32, 206, 5, r=12)}
<rect x="20" y="288" width="120" height="30" rx="15" fill="{E}"/>{plane(30, 292, 0.7, "#fff", E)}{text(94, 308, "Envoyer", 13.5, 900, "#fff", "middle")}
{ring(16, 284, 128, 38, O, 3, 19)}
{clip(170, 290, 0.85)}{text(190, 308, "Joindre un fichier", 12.5, 700, MUTE)}''')

def leg(n, t, d):
    return f'''<div style="display:flex;gap:8px;align-items:flex-start;margin:0 0 7px">
<span style="flex:0 0 24px;height:24px;border-radius:50%;background:{O};color:#fff;font-weight:900;text-align:center;line-height:24px">{n}</span>
<div style="font-size:12pt;line-height:1.3"><b>{t}</b><br>{d}</div></div>'''

LEGEND = ''.join([
 leg(1, "À", "la personne à qui j'écris."),
 leg(2, "Cc", "une copie, <b>visible</b> par tous."),
 leg(3, "Cci", "une copie <b>cachée</b> : les autres ne la voient pas."),
 leg(4, "Objet", "le résumé en quelques mots."),
 leg(5, "Le message", "poli et clair. Puis <b>Envoyer</b>."),
])

def msg_card(ok):
    col = G if ok else R
    if ok:
        body = f'''{text(14, 26, "Objet : Inscription atelier jeudi", 13, 900)}
<path d="M14 36 h272" stroke="#e2e8f0"/>
{text(14, 58, "Bonjour,", 13, 600)}{text(14, 78, "Je souhaite m'inscrire à l'atelier", 13, 500)}
{text(14, 96, "de jeudi 14 h.", 13, 500)}{text(14, 118, "Cordialement,", 13, 600)}{text(14, 136, "Marie Dupont", 13, 600)}'''
        mark = check(272, 26, 15)
    else:
        body = f'''{text(14, 26, "Objet :", 13, 900)}{ring(70, 10, 104, 24, O, 3, 6)}{text(80, 27, "(vide)", 13, 600, "#94a3b8")}
<path d="M14 36 h272" stroke="#e2e8f0"/>
{text(14, 70, "JE VEUX VENIR JEUDI", 17, 900)}{ring(8, 50, 210, 30, O, 3, 6)}
{text(14, 112, "Pas de bonjour, pas de nom,", 12, 600, MUTE)}{text(14, 130, "des MAJUSCULES : on dirait un cri.", 12, 600, MUTE)}'''
        mark = cross(272, 26, 15)
    return svg("0 0 300 150", f'<rect x="2" y="2" width="296" height="146" rx="10" fill="#fff" stroke="{col}" stroke-width="2.5"/>{body}{mark}')

recto = K.page(2, 5, "Recto", "Écrire un message",
    "Un message poli et clair, que je relis avant d'envoyer.",
    K.sec("LA FENÊTRE", "Les cases d'un nouveau message",
        K.row(K.cell(COMPOSE, flex=1.4), f'<div class="cell" style="flex:1">{LEGEND}</div>'))
    + K.sec("BIEN ÉCRIRE", "Le bon message… et le mauvais",
        K.row(K.cell(msg_card(True), K.tag("Clair et poli", G)), K.cell(msg_card(False), K.tag("Pas d'objet, en MAJUSCULES", R))))
    + K.sec("RÈGLES", "Un message bien écrit",
        K.row(K.cellhz(svg("0 0 50 40", f'<rect x="2" y="6" width="46" height="28" rx="6" fill="#ecfeff" stroke="{E}" stroke-width="2"/>{text(25, 25, "Objet", 12, 900, ED, "middle")}'), "Un objet clair", "Le résumé en quelques mots.", 50),
              K.cellhz(svg("0 0 50 40", person(25, 24, 0.9, E)), "Bonjour… Cordialement", "Poli, et je signe avec mon nom.", 50))
        + K.row(K.cellhz(svg("0 0 50 40", f'{text(25, 27, "ABC", 17, 900, R, "middle")}<path d="M4 34 L46 6" stroke="{R}" stroke-width="3.5"/>'), "Pas de MAJUSCULES", "Écrire en majuscules = crier.", 50),
              K.cellhz(svg("0 0 50 40", magnifier(22, 18, 1.0)), "Je relis", "Avant d'appuyer sur Envoyer.", 50))))

# --- Répondre / tous / transférer : un exemple concret par bouton (comme dans la leçon) ---
PC = {"Moi": "#7c3aed", "Médiathèque": "#2563eb", "Claire": "#db2777", "Paul": "#16a34a", "Sophie": "#ea580c", "Plombier": "#0d9488"}
GREEN_BG = "#dcfce7"; YEL_BG = "#fef3c7"

def chip(x, y, name):
    w = 22 + len(name) * 7.2
    return f'<rect x="{x}" y="{y-11}" width="{w:.0f}" height="20" rx="10" fill="#f8fafc" stroke="#e2e8f0"/>{person(x+10, y+3, 0.45, PC[name])}{text(x+21, y+4, name, 12, 800)}', w

def mrow(x, y, w, label, names=None, val=None, bg=None, note=None, note_bg=GREEN_BG, note_col="#15803d"):
    out = f'<rect x="{x+1}" y="{y-12}" width="{w-2}" height="23" fill="{bg}"/>' if bg else ''
    out += text(x + 8, y + 4, label, 11, 900, MUTE)
    cx = x + 50
    for n in (names or []):
        c, cw = chip(cx, y, n); out += c; cx += cw + 4
    if val: out += text(cx, y + 4, val, 12.5, 800)
    if note:
        nw = len(note) * 6.2 + 12
        out += f'<rect x="{x+w-nw-5}" y="{y-8}" width="{nw:.0f}" height="16" rx="8" fill="{note_bg}"/>' + text(x + w - nw / 2 - 5, y + 3.5, note, 10, 900, note_col, "middle")
    return out

def mailbox(x, y, w, title, rows, body, reply=False, pj=None):
    h = 32 + len(rows) * 24 + 26 + (22 if pj else 0)
    st = B if reply else "#94a3b8"
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="#fff" stroke="{st}" stroke-width="{2.5 if reply else 1.5}"/>'
    out += f'<path d="M{x} {y+9} a9 9 0 0 1 9 -9 h{w-18} a9 9 0 0 1 9 9 v13 h-{w} z" fill="#e2e8f0"/>' + text(x + 10, y + 16, title, 12, 900)
    yy = y + 38
    for r in rows:
        out += mrow(x, yy, w, *r[:2], **(r[2] if len(r) > 2 else {})); yy += 24
    out += text(x + 10, yy + 6, body, 12.5, 700)
    if pj: out += f'<rect x="{x+8}" y="{yy+14}" width="{len(pj)*7+30}" height="19" rx="5" fill="#eff6ff" stroke="#bfdbfe"/>{clip(x+12, yy+16, 0.5, B)}' + text(x + 26, yy + 28, pj, 11.5, 800, B)
    return out, h

def pill(cx, cy, label):
    w = len(label) * 7.4 + 20
    return f'<rect x="{cx-w/2:.0f}" y="{cy-14}" width="{w:.0f}" height="28" rx="14" fill="#eef2ff" stroke="#6366f1" stroke-width="2"/>' + text(cx, cy + 5, label, 12.5, 900, "#3730a3", "middle")

def recv(x, y, w, items):
    h = 30 + len(items) * 30
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="#fff" stroke="#cbd5e1" stroke-width="1.5"/>' + text(x + 10, y + 18, "Qui reçoit ?", 12, 900)
    yy = y + 30
    for name, ok in items:
        out += f'<rect x="{x+5}" y="{yy-1}" width="{w-10}" height="26" rx="7" fill="{"#f0fdf4" if ok else "#f8fafc"}"/>'
        out += person(x + 18, yy + 16, 0.5, PC[name] if ok else "#94a3b8") + text(x + 30, yy + 17, name, 11 if len(name) > 8 else 12, 800, INK if ok else "#94a3b8")
        out += (check(x + w - 14, yy + 12, 8) if ok else cross(x + w - 14, yy + 12, 8, "#94a3b8")); yy += 30
    return out, h

def example(received, reply, who, button):
    W = 660
    a, ha = mailbox(0, 2, 205, "① Je reçois", *received[:2], pj=received[2] if len(received) > 2 else None)
    b, hb = mailbox(310, 2, 212, "③ Ma réponse", *reply[:2], reply=True, pj=reply[2] if len(reply) > 2 else None)
    c, hc = recv(536, 2, 124, who)
    H = max(ha, hb, hc) + 4
    mid = 2 + 52
    body = a + b + c + text(257, mid - 22, "② Je clique sur", 11.5, 900, MUTE, "middle") + pill(257, mid, button) + arrow(209, mid + 26, 305, mid + 26, O, 3.5) + arrow(524, mid + 26, 533, mid + 26, O, 3)
    return svg(f"0 0 {W} {H:.0f}", body)

EX1 = example(
    ([("De", ["Médiathèque"]), ("À", ["Moi"]), ("Objet", None, {"val": "Atelier de jeudi"})], "« Venez-vous jeudi ? »"),
    ([("À", ["Médiathèque"], {"bg": GREEN_BG}), ("Objet", None, {"val": "RE : Atelier…", "bg": GREEN_BG, "note": "tout seul"})], "« Oui, je serai là. »"),
    [("Médiathèque", True)], "Répondre")
EX2 = example(
    ([("De", ["Claire"]), ("Cc", ["Paul", "Sophie"]), ("Objet", None, {"val": "Repas dimanche"})], "« Qui apporte quoi ? »"),
    ([("À", ["Claire"], {"bg": GREEN_BG, "note": "tout seul"}), ("Cc", ["Paul", "Sophie"], {"bg": GREEN_BG}), ("Objet", None, {"val": "RE : Repas…", "bg": GREEN_BG})], "« J'apporte le dessert ! »"),
    [("Claire", True), ("Paul", True), ("Sophie", True)], "Répondre à tous")
EX3 = example(
    ([("De", ["Plombier"]), ("À", ["Moi"]), ("Objet", None, {"val": "Votre facture"})], "« Voici la facture. »", "facture.pdf"),
    ([("À", ["Claire"], {"bg": YEL_BG, "note": "je le tape", "note_bg": "#fde68a", "note_col": "#92400e"}), ("Objet", None, {"val": "TR : Votre…", "bg": GREEN_BG, "note": "tout seul"})], "« Peux-tu regarder ? »", "facture.pdf"),
    [("Claire", True), ("Plombier", False)], "Transférer")

def exsec(tag, title, pic, note):
    return K.sec(tag, title, f'<div class="cell">{pic}<div class="d" style="margin-top:6px;font-size:11.5pt">{note}</div></div>')

verso = K.page(2, 5, "Verso", "Répondre et transférer",
    "Avant de cliquer, une seule question : <b>qui doit lire ma réponse ?</b>",
    exsec("RÉPONDRE", "Seulement à la personne qui m'a écrit", EX1, "En <span style='background:#dcfce7;padding:0 4px;border-radius:4px'>vert</span> : rempli tout seul. L'objet commence par « <b>RE :</b> ». Je n'écris que mon texte.")
    + exsec("RÉPONDRE À TOUS", "À elle, et à ceux en copie", EX2, "Claire (ma fille) écrit, Paul et Sophie sont en copie : tous les trois reçoivent ma réponse.")
    + exsec("TRANSFÉRER", "À quelqu'un qui n'était pas dans le message", EX3, "La case « À » est vide : <b>je tape l'adresse</b> (en <span style='background:#fef3c7;padding:0 4px;border-radius:4px'>jaune</span>). Objet « <b>TR :</b> », la pièce jointe suit.")
    + K.keep("Qui doit lire ma réponse ?", "Elle seule → Répondre · Tout le monde → Répondre à tous · Quelqu'un d'autre → Transférer"))

K.render([recto, verso], "email-seance-2.pdf")
