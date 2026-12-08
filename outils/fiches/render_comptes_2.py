from kit import *
from draw_cfc import *
K = Kit("comptes"); C = K.C

def site(x, y, name, w=70, col="#e2e8f0"):
    return f'''<rect x="{x}" y="{y}" width="{w}" height="46" rx="7" fill="#fff" stroke="#64748b" stroke-width="2"/>
<rect x="{x}" y="{y}" width="{w}" height="12" rx="6" fill="{col}"/><text x="{x+w/2}" y="{y+34}" font-size="12" font-weight="800" fill="{INK}" text-anchor="middle">{name}</text>'''

LEAK = svg("0 0 200 110", f'''{site(8, 8, "Site A", 76, "#fecaca")}{key_icon(18, 66, 0.55)}{key_icon(40, 82, 0.55)}
<path d="M46 56 l6 10" stroke="{R}" stroke-width="3"/>
{arrow(90, 40, 118, 22, R)}{arrow(90, 56, 118, 78, R)}
{site(122, 2, "Site B", 72)}{site(122, 60, "Site C", 72)}''')

COMMON = svg("0 0 200 110", f'''{screen(8, 4, 120, 86, "")}
{text(68, 30, "123456", 13, 900, R, "middle")}{text(68, 52, "azerty", 13, 900, R, "middle")}{text(68, 74, "soleil", 13, 900, R, "middle")}
{clock(166, 40, 1.3)}{text(166, 82, "quelques", 13, 900, R, "middle")}{text(166, 98, "secondes", 13, 900, R, "middle")}''')

POST = svg("0 0 200 110", f'''<rect x="6" y="4" width="128" height="100" rx="10" fill="#fff" stroke="#64748b" stroke-width="2"/>
{person(26, 26, 0.55)}{text(42, 24, "Ma publication", 10.5, 800, INK)}
<rect x="16" y="38" width="108" height="40" rx="6" fill="#e0f2fe"/>
<g transform="translate(46,44)"><ellipse cx="22" cy="20" rx="20" ry="11" fill="#b45309"/><circle cx="42" cy="12" r="9" fill="#b45309"/><path d="M46 4 l6 -4 l0 9 z" fill="#78350f"/><path d="M8 28 v8 M34 28 v8" stroke="#78350f" stroke-width="4"/></g>
{text(70, 96, "Rex, né en 1952 ?", 11, 800, INK, "middle")}
{hacker(170, 50, 0.95)}{magnifier(150, 86, 0.7)}''')

def bar(y, word, n, col, verdict, locked):
    return f'''<rect x="6" y="{y}" width="290" height="36" rx="8" fill="#fff" stroke="{col}" stroke-width="2.5"/>
<text x="18" y="{y+24}" font-size="15" font-weight="800" fill="{INK}">{word}</text>
{''.join(f'<rect x="{306+i*16}" y="{y+8}" width="12" height="20" rx="3" fill="{col if i < n else "#e2e8f0"}"/>' for i in range(6))}
{lock(412, y-2, 0.78, col) if locked else f'<g transform="translate(412,{y-2}) scale(0.78)"><path d="M9 22 v-8 a11 11 0 0 1 22 0" fill="none" stroke="{col}" stroke-width="5"/><path d="M31 14 l12 -8" stroke="{col}" stroke-width="5"/><rect x="2" y="20" width="36" height="28" rx="6" fill="{col}"/></g>'}
<text x="452" y="{y+24}" font-size="15" font-weight="900" fill="{col}">{verdict}</text>'''

PARADE = svg("0 0 640 140", f'''{bar(4, "Minou2014", 1, R, "Trouvé instantanément", False)}
{bar(50, "P@ssw0rd!", 1, R, "Trouvé tout de suite", False)}
{bar(96, "Trois tomates dansent sous la pluie !", 6, G, "Des siècles !", True)}''')

SCENE = svg("0 0 170 100", f'''<g transform="translate(40,2)"><path d="M10 34 a14 14 0 0 1 4 -27 a18 18 0 0 1 32 -2 a14 14 0 0 1 22 18 a10 10 0 0 1 -6 11 z" fill="#cbd5e1" stroke="#64748b" stroke-width="2"/></g>
{''.join(f'<path d="M{x} {y} l-4 9" stroke="#3b82f6" stroke-width="2.5" stroke-linecap="round"/>' for x, y in [(60,44),(78,50),(96,42),(114,50),(130,44)])}
{''.join(f'<g transform="translate({x},70) rotate({r})"><circle r="13" fill="{R}"/><path d="M-5 -13 l5 4 l5 -4" fill="none" stroke="{G}" stroke-width="3"/><path d="M-12 14 l-6 6 M12 14 l6 6" stroke="{INK}" stroke-width="2.5"/></g>' for x, r in [(38, -12), (85, 8), (132, -6)])}''')

recto = K.page(2, 3, "Recto", "Un mot de passe solide",
  "La force, c'est la longueur : plusieurs mots qui font une image.",
  K.sec("LES PIRATES", "Comment ils devinent un mot de passe",
    K.row(K.cell(LEAK, "1. Les fuites", "Un site se fait voler ses mots de passe. Les pirates les essaient ailleurs. Donc : <b>un mot de passe différent par site</b>."),
          K.cell(COMMON, "2. Les plus courants", "Un logiciel essaie d'abord 123456, azerty, soleil, motdepasse… en quelques secondes."),
          K.cell(POST, "3. Mes infos", "Il fouille ce que je publie : prénom d'un proche, animal, date de naissance, ville. Puis il teste.")) +
    K.hint(warn(0, 0, 1) and svg("-30 -28 60 52", warn(0, 0, 1)), "Il cherche la proie facile", "Un logiciel teste des milliards d'essais par seconde : « Rex1952 » tombe tout de suite. Mais si ça résiste, il passe à quelqu'un d'autre.", w=60)) +
  K.sec("LA PARADE", "La phrase de passe",
    K.lead("J'oublie le mot compliqué impossible à retenir. Je mets <b>plusieurs mots</b> qui font une image.") +
    K.cell(PARADE) +
    K.hint(SCENE, "Pour la retenir : j'imagine la scène", "Je choisis des mots <b>sans rapport avec ma vraie vie</b>. La phrase ci-dessus est l'exemple du cours : je ne la reprends pas, j'invente la mienne.", w=160)))

# --- verso ---
def safe(x, y, s=1.0):
    return f'''<g transform="translate({x},{y}) scale({s})"><rect x="0" y="0" width="80" height="70" rx="8" fill="#ede9fe" stroke="{C}" stroke-width="3"/>
<circle cx="38" cy="35" r="17" fill="#fff" stroke="{C}" stroke-width="3"/><path d="M38 22 v6 M38 42 v6 M25 35 h6 M45 35 h6" stroke="{C}" stroke-width="2.5"/>
<rect x="66" y="22" width="6" height="26" rx="3" fill="{C}"/><rect x="8" y="70" width="10" height="6" fill="{C}"/><rect x="62" y="70" width="10" height="6" fill="{C}"/></g>'''

INVENT = svg("0 0 200 110", f'''{safe(6, 14, 1.05)}{arrow(98, 50, 118, 50, O)}
<rect x="122" y="30" width="72" height="40" rx="8" fill="#fff" stroke="{O}" stroke-width="2.5"/>
{text(158, 56, "k7#Qp…", 15, 900, INK, "middle")}{text(158, 92, "au hasard", 12, 800, MUTE, "middle")}''')
SAVE = svg("0 0 200 110", f'''{cloud(92, 36, 1.4)}{text(100, 34, "Google", 12, 900, C, "middle")}{text(100, 48, "ou Apple", 12, 900, C, "middle")}
{arrow(66, 62, 48, 70, C, 3)}{arrow(132, 62, 150, 68, C, 3)}
{screen(8, 64, 80, 34)}{phone(140, 62, 0.32)}''')
FILL = svg("0 0 200 110", f'''<rect x="4" y="4" width="192" height="100" rx="10" fill="#fff" stroke="#cbd5e1"/>
{field(14, 8, 172, "Identifiant", "marie@exemple.fr")}{field(14, 50, 172, "Mot de passe", "••••••••", dots=True, hl=True)}
{burst(176, 64, "", O, 0.5)}{text(100, 100, "rempli tout seul", 11, 900, G, "middle")}''')

def mini(body): return svg("0 0 72 50", body)
RECAP = [
 (mini(site(4, 2, "A", 30) + site(38, 2, "B", 30)), "Un par site", "Un mot de passe différent pour chaque site."),
 (mini(''.join(f'<rect x="{4+i*11}" y="16" width="8" height="18" rx="2" fill="{G}"/>' for i in range(6))), "La longueur", "Plusieurs mots qui font une image : c'est ça, la force."),
 (mini(cross(36, 25, 18)), "Pas ma vie", "Pas de prénom, d'animal, de date ni de ville qui me concernent."),
 (mini(safe(14, 2, 0.6)), "Le coffre-fort", "Il invente, enregistre et remplit à ma place."),
]

verso = K.page(2, 3, "Verso", "Le coffre-fort à mots de passe",
  "Un mot de passe différent par site ? Le coffre-fort s'en souvient pour moi.",
  K.sec("LE COFFRE-FORT", "Il fait le travail à ma place",
    K.row(K.cell(INVENT, "1. Il invente", "Des mots de passe très solides, au hasard."),
          K.cell(SAVE, "2. Il enregistre", "Dans mon compte Google ou Apple. Je les retrouve sur tous mes appareils."),
          K.cell(FILL, "3. Il remplit", "Tout seul, à la connexion suivante. Je ne tape plus rien.")) +
    K.hint(svg("0 0 80 34", key_icon(4, 2, 1.0)), "Une seule clé à retenir", "Celle de mon compte Google ou Apple (et le code de l'appareil). Elle doit être très solide : <b>une phrase de passe</b> !", w=90)) +
  K.sec("À GARDER", "Les bonnes habitudes", K.recap(RECAP)) +
  K.keep("La force, c'est la longueur.", "Plusieurs mots qui font une image, et un mot de passe différent par site."))

K.render([recto, verso], "comptes-seance-2.pdf")
