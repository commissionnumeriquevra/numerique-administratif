"""Dessins propres au chapitre « Fichiers et dossiers » (complètent kit.py)."""
from kit import *

SIDE = ["Ce PC", "Bureau", "Téléchargements", "Documents", "Images"]

def explorer(x, y, w, h, path="Ce PC › Documents", side=None, side_hl=False, body="",
             search=None, hl=(), sb=100, fs=11):
    """Fenêtre de l'Explorateur. side = élément de gauche sélectionné ; side_hl = l'entourer en orange.
    hl : ensemble parmi 'back', 'path', 'search'. Zone de contenu : x+sb+8 … x+w-8, y+40 … y+h-6."""
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="#64748b" stroke-width="2"/>',
         f'<path d="M{x} {y+10} a10 10 0 0 1 10 -10 h{w-20} a10 10 0 0 1 10 10 v24 h-{w} z" fill="#f1f5f9"/>',
         f'<path d="M{x} {y+34} h{w}" stroke="#cbd5e1" stroke-width="1.5"/>']
    bf = O if 'back' in hl else "#fff"
    o.append(f'<circle cx="{x+18}" cy="{y+17}" r="11" fill="{bf}" stroke="#334155" stroke-width="1.8"/>'
             f'<path d="M{x+24} {y+17} h-11 m5 -5 l-5 5 l5 5" fill="none" stroke="#0f172a" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>')
    sw = 92 if search is not None else 0
    px1 = x + 36; px2 = x + w - 8 - (sw + 6 if sw else 0)
    ps = O if 'path' in hl else "#cbd5e1"; pw = 2.5 if 'path' in hl else 1.2
    o.append(f'<rect x="{px1}" y="{y+6}" width="{px2-px1}" height="22" rx="6" fill="#fff" stroke="{ps}" stroke-width="{pw}"/>'
             f'<text x="{px1+8}" y="{y+21.5}" font-size="{fs}" font-weight="700" fill="#334155">{path}</text>')
    if sw:
        ss = O if 'search' in hl else "#cbd5e1"; swd = 2.5 if 'search' in hl else 1.2
        sx = x + w - 8 - sw
        o.append(f'<rect x="{sx}" y="{y+6}" width="{sw}" height="22" rx="6" fill="#fff" stroke="{ss}" stroke-width="{swd}"/>'
                 f'{magnifier(sx+12, y+16, 0.42)}<text x="{sx+24}" y="{y+21.5}" font-size="{fs}" font-weight="700" fill="#0f172a">{search}</text>')
    o.append(f'<rect x="{x+2}" y="{y+35}" width="{sb-2}" height="{h-37}" fill="#f8fafc"/><path d="M{x+sb} {y+35} v{h-36}" stroke="#e2e8f0" stroke-width="1.5"/>')
    for i, it in enumerate(SIDE):
        iy = y + 42 + i * 20
        if iy + 18 > y + h: break
        if it == side:
            o.append(f'<rect x="{x+5}" y="{iy}" width="{sb-10}" height="18" rx="5" fill="#bfdbfe" stroke="{O if side_hl else "#bfdbfe"}" stroke-width="{2.5 if side_hl else 1}"/>')
        o.append(f'<text x="{x+11}" y="{iy+13}" font-size="{fs-0.5}" font-weight="{800 if it == side else 600}" fill="#0f172a">{it}</text>')
    o.append(body)
    return ''.join(o)

def winlogo(x, y, s=1.0, col="#0ea5e9"):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="0" y="0" width="9" height="9" fill="{col}"/><rect x="11" y="0" width="9" height="9" fill="{col}"/>'
            f'<rect x="0" y="11" width="9" height="9" fill="{col}"/><rect x="11" y="11" width="9" height="9" fill="{col}"/></g>')

def taskbar(x, y, w, hl=True):
    """Barre du bas de l'écran avec l'icône dossier jaune (entourée en orange si hl)."""
    cx = x + w / 2
    ring = f'<rect x="{cx-4}" y="{y+3}" width="38" height="34" rx="8" fill="none" stroke="{O}" stroke-width="3"/>' if hl else ''
    return (f'<rect x="{x}" y="{y}" width="{w}" height="40" rx="8" fill="#1e293b"/>{winlogo(cx-40, y+10, 1.0)}'
            f'{folder(cx+2, y+8, "", 0.5)}{ring}')

def trash(x, y, s=1.0, full=False, col="#64748b"):
    """Corbeille 50x62."""
    papers = (f'<path d="M12 10 l6 -9 l8 6 z" fill="#fff" stroke="#334155" stroke-width="1.5"/>'
              f'<path d="M26 8 l10 -8 l6 9 z" fill="#fde68a" stroke="#334155" stroke-width="1.5"/>') if full else ''
    return (f'<g transform="translate({x},{y}) scale({s})">{papers}<rect x="2" y="10" width="46" height="8" rx="3" fill="{col}"/>'
            f'<rect x="19" y="5" width="12" height="6" rx="2" fill="none" stroke="{col}" stroke-width="2.5"/>'
            f'<path d="M6 20 h38 l-4 40 a3 3 0 0 1 -3 2 h-24 a3 3 0 0 1 -3 -2 z" fill="#e2e8f0" stroke="{col}" stroke-width="2.5"/>'
            f'<path d="M17 27 v28 M25 27 v28 M33 27 v28" stroke="{col}" stroke-width="2.5" stroke-linecap="round"/></g>')

def dialog(x, y, w, h, lines, buttons, fs=11):
    """Petite fenêtre d'avertissement ; buttons = [(texte, en_orange), …]."""
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="#334155" stroke-width="2"/>',
         warn(x+22, y+28, 0.62)]
    for i, l in enumerate(lines):
        o.append(f'<text x="{x+42}" y="{y+22+i*fs*1.25:.1f}" font-size="{fs}" font-weight="{800 if i == 0 else 600}" fill="#0f172a">{l}</text>')
    bw = 52; bx = x + w - 10 - len(buttons) * (bw + 8) + 8
    for t, hlb in buttons:
        o.append(f'<rect x="{bx}" y="{y+h-30}" width="{bw}" height="22" rx="6" fill="{O if hlb else "#f1f5f9"}" stroke="{"#b45309" if hlb else "#94a3b8"}" stroke-width="2"/>'
                 f'<text x="{bx+bw/2}" y="{y+h-15}" font-size="{fs+1}" font-weight="900" fill="#0f172a" text-anchor="middle">{t}</text>')
        bx += bw + 8
    return ''.join(o)

def ctxmenu(x, y, items, hl=None, w=110, fs=11.5):
    o = [f'<rect x="{x+3}" y="{y+3}" width="{w}" height="{len(items)*22+8}" rx="8" fill="#cbd5e1"/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{len(items)*22+8}" rx="8" fill="#fff" stroke="#64748b" stroke-width="1.5"/>']
    for i, it in enumerate(items):
        iy = y + 4 + i * 22
        if it == hl:
            o.append(f'<rect x="{x+4}" y="{iy}" width="{w-8}" height="21" rx="5" fill="#fde68a" stroke="{O}" stroke-width="2"/>')
        o.append(f'<text x="{x+12}" y="{iy+15}" font-size="{fs}" font-weight="{900 if it == hl else 600}" fill="#0f172a">{it}</text>')
    return ''.join(o)

def namebox(x, y, w, txt, fs=12, caret=True, col=O):
    c = f'<path d="M{x+10+len(txt)*fs*0.55:.0f} {y+5} v16" stroke="#0f172a" stroke-width="2"/>' if caret else ''
    return (f'<rect x="{x}" y="{y}" width="{w}" height="26" rx="5" fill="#fff" stroke="{col}" stroke-width="2.5"/>'
            f'<text x="{x+8}" y="{y+18}" font-size="{fs}" font-weight="800" fill="#0f172a">{txt}</text>{c}')

def button(x, y, w, txt, hl=False, fs=12, h=26, fill=None):
    f = fill or (O if hl else "#f1f5f9"); st = "#b45309" if hl else "#94a3b8"
    tc = "#fff" if fill else "#0f172a"
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{f}" stroke="{st}" stroke-width="2"/>'
            f'<text x="{x+w/2}" y="{y+h/2+fs*0.36}" font-size="{fs}" font-weight="900" fill="{tc}" text-anchor="middle">{txt}</text>')

def num(cx, cy, n, r=11, col=O):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" stroke="#fff" stroke-width="2"/>'
            f'<text x="{cx}" y="{cy+r*0.42}" font-size="{r*1.15}" font-weight="900" fill="#fff" text-anchor="middle">{n}</text>')

def stepframe(n, body, cap, C, vb_h=150, cap_size=13.5):
    return svg(f"0 0 200 {vb_h}", f'''<rect x="2" y="2" width="196" height="{vb_h-4}" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>
{body}<circle cx="22" cy="22" r="14" fill="{C}"/><text x="22" y="27.5" font-size="15" font-weight="900" fill="#fff" text-anchor="middle">{n}</text>
<text x="100" y="{vb_h-10}" font-size="{cap_size}" font-weight="900" fill="#0f172a" text-anchor="middle">{cap}</text>''')

def calendar(x, y, s=1.0, txt="09", col=R):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="0" y="6" width="44" height="40" rx="6" fill="#fff" stroke="#334155" stroke-width="2.5"/>'
            f'<path d="M2 12 a4 4 0 0 1 4 -4 h32 a4 4 0 0 1 4 4 v6 h-40 z" fill="{col}"/><path d="M12 2 v10 M32 2 v10" stroke="#334155" stroke-width="3" stroke-linecap="round"/>'
            f'<text x="22" y="40" font-size="16" font-weight="900" fill="#0f172a" text-anchor="middle">{txt}</text></g>')

def photo(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="0" y="0" width="56" height="42" rx="5" fill="#bfdbfe" stroke="#2563eb" stroke-width="2"/>'
            f'<circle cx="40" cy="12" r="5" fill="#fbbf24"/><path d="M4 38 l14 -16 l10 10 l7 -7 l17 13 z" fill="#16a34a"/></g>')

def download_tray(x, y, s=1.0, col="#0e7490"):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M25 0 v28" stroke="{col}" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M12 18 l13 14 l13 -14" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M3 32 v12 a4 4 0 0 0 4 4 h36 a4 4 0 0 0 4 -4 v-12" fill="none" stroke="#334155" stroke-width="5" stroke-linecap="round"/></g>')
