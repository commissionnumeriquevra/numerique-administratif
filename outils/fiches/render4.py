import sys, html, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '/tmp/claude-0/-home-claude/5c7e3275-da02-5035-9d98-3a8709b534a1/scratchpad/gen')
from content3 import CHAPTERS, FICHES
from render2 import ICON as ICON0, COLOR, S
from playwright.sync_api import sync_playwright

ICON = dict(ICON0)
ICON["x"] = '<path d="M6 6l12 12M18 6L6 18"/>'
ICON["back"] = '<path d="M15 6l-6 6 6 6"/><path d="M9 12h11"/>'
OUT = "/home/claude/numerique-administratif/fiches"
PALETTE = ["#2563eb", "#e11d48", "#16a34a", "#f59e0b", "#7c3aed", "#0891b2"]
CHAP_ICON = {"souris-clavier": "mouse", "email": "mail", "navigateurs": "globe", "comptes": "key",
             "fichiers": "folder", "wifi": "wifi", "peripheriques": "usb", "franceconnect": "shield", "clavinator": "keyboard"}

def mix(hexc, other, a):  # a = part de hexc
    r1,g1,b1 = (int(hexc[i:i+2],16) for i in (1,3,5)); r2,g2,b2 = (int(other[i:i+2],16) for i in (1,3,5))
    f = lambda x,y: round(x*a + y*(1-a))
    return f"#{f(r1,r2):02x}{f(g1,g2):02x}{f(b1,b2):02x}"
def tint(c, a=0.10): return mix(c, "#ffffff", a)
def dark(c): return mix(c, "#0f172a", 0.75)

CSS = """
@page { size: A4; margin: 9mm 11mm; }
* { box-sizing: border-box; }
body { margin: 0; font-family: system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif; color: #1e293b; font-size: 13pt; }
.band { position: relative; overflow: hidden; border-radius: 18px; padding: 20px 24px; color: #fff; background: linear-gradient(120deg, var(--c), var(--d)); display: flex; justify-content: space-between; align-items: center; gap: 16px; }
.band .kick { font-size: 10.5pt; letter-spacing: .16em; text-transform: uppercase; font-weight: 800; opacity: .9; }
.band h1 { font-size: 34pt; font-weight: 900; line-height: 1.02; margin: 6px 0 6px; letter-spacing: -.01em; }
.band .lead { font-size: 14pt; margin: 0; opacity: .95; line-height: 1.35; max-width: 470px; }
.band .big { flex: 0 0 96px; height: 96px; border-radius: 50%; background: rgba(255,255,255,.18); border: 2px solid rgba(255,255,255,.4); display: flex; align-items: center; justify-content: center; }
.band .big svg { width: 54px; height: 54px; }
.band::after { content: ""; position: absolute; right: -40px; bottom: -60px; width: 200px; height: 200px; border-radius: 50%; background: rgba(255,255,255,.08); }
.label { display: inline-flex; align-items: center; gap: 8px; font-size: 10.5pt; letter-spacing: .12em; text-transform: uppercase; font-weight: 900; color: #fff; background: var(--c); border-radius: 999px; padding: 4px 12px; margin: 16px 0 9px; }
.grid { display: grid; grid-template-columns: 1fr 1fr; gap: 11px; }
.card { border-radius: 16px; padding: 13px 14px; display: flex; gap: 12px; break-inside: avoid; background: var(--t); border: 1.5px solid var(--b); }
.badge { flex: 0 0 56px; height: 56px; border-radius: 15px; display: flex; align-items: center; justify-content: center; background: var(--k); color: #fff; box-shadow: 0 3px 0 rgba(0,0,0,.12); }
.badge svg { width: 30px; height: 30px; }
.num { flex: 0 0 40px; height: 40px; border-radius: 50%; background: var(--k); color: #fff; font-weight: 900; font-size: 17pt; display: flex; align-items: center; justify-content: center; box-shadow: 0 3px 0 rgba(0,0,0,.12); }
.card h2 { font-size: 15.5pt; margin: 1px 0 3px; font-weight: 900; color: var(--d); line-height: 1.2; }
.card .bold { font-weight: 700; color: #0f172a; margin: 0 0 3px; line-height: 1.35; }
.card:last-child:nth-child(odd) { grid-column: 1 / -1; }
.card ul { list-style: none; margin: 0; padding: 0; }
.card li { font-size: 12.5pt; color: #334155; line-height: 1.35; margin: 2px 0; }
.card li b { color: #0f172a; }
kbd { font-family: Consolas, monospace; font-size: 11pt; border: 1px solid #94a3b8; border-bottom-width: 2px; border-radius: 5px; padding: 0 5px; background: #fff; white-space: nowrap; }
.keep { margin-top: 16px; border-radius: 18px; padding: 16px 18px; display: flex; gap: 14px; align-items: center; color: #fff; background: linear-gradient(120deg, var(--c), var(--d)); }
.keep .ck { flex: 0 0 46px; height: 46px; border-radius: 50%; background: #fff; color: var(--c); display: flex; align-items: center; justify-content: center; }
.keep .ck svg { width: 26px; height: 26px; }
.keep .t { font-size: 17pt; font-weight: 900; line-height: 1.2; }
.keep .d { font-size: 13pt; margin-top: 3px; opacity: .95; }
footer { margin-top: 12px; font-size: 9.5pt; color: #64748b; border-top: 2px solid #e2e8f0; padding-top: 6px; display: flex; justify-content: space-between; text-transform: uppercase; letter-spacing: .08em; font-weight: 700; }
footer b { color: var(--c); }
"""

def esc_keep(x): return x if '<' in x else html.escape(x)

def card_html(style, idx, icon, head, lead, lines, c, i):
    k = PALETTE[i % len(PALETTE)]
    body = f'<h2>{html.escape(head)}</h2>'
    if lead: body += f'<p class="bold">{esc_keep(lead)}</p>'
    if lines: body += '<ul>' + ''.join(f'<li>{esc_keep(x)}</li>' for x in lines) + '</ul>'
    if style == "num":
        mark = f'<div class="num" style="--k:{k}">{idx}</div>'
    else:
        mark = f'<div class="badge" style="--k:{k}">{S % ICON.get(icon, ICON["info"])}</div>'
    return f'<div class="card" style="--t:{tint(k,0.07)};--b:{tint(k,0.30)};--d:{dark(k)};--k:{k}">{mark}<div>{body}</div></div>'

def page(chap_id, n, total, title, lead, groups, keep):
    c = COLOR[chap_id]; d = dark(c); chap = CHAPTERS[chap_id]
    sections = []
    i = 0
    for label, style, cards in groups:
        cs = ''
        for j, (ic, h, ld, ls) in enumerate(cards):
            cs += card_html(style, j + 1, ic, h, ld, ls, c, i); i += 1
        sections.append(f'<div class="label" style="--c:{c}">{html.escape(label)}</div><div class="grid">{cs}</div>')
    kt, kd = keep
    kd_html = f'<div class="d">{esc_keep(kd)}</div>' if kd else ''
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{html.escape(chap)} — séance {n}</title>
<style>{CSS}</style></head><body style="--c:{c};--d:{d}">
<div class="band"><div><div class="kick">{html.escape(chap)} · Séance {n} / {total}</div><h1>{html.escape(title)}</h1><p class="lead">{html.escape(lead)}</p></div>
<div class="big">{S % ICON[CHAP_ICON[chap_id]]}</div></div>
{''.join(sections)}
<div class="keep"><div class="ck">{S % ICON['check']}</div><div><div class="t">{html.escape(kt)}</div>{kd_html}</div></div>
<footer><span><b>Prenez votre temps</b></span><span>Médiathèque La Tour Maubourg</span></footer>
</body></html>"""

def main(only=None):
    os.makedirs(OUT, exist_ok=True)
    report = []
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for chap_id, n, total, title, lead, groups, keep in FICHES:
            if only and chap_id not in only: continue
            fname = f"{chap_id}-seance-{n}.pdf"; path = os.path.join(OUT, fname)
            for scale in (1.0, 0.94, 0.88, 0.82, 0.76):
                h = page(chap_id, n, total, title, lead, groups, keep).replace('<body style="', f'<body style="zoom:{scale};', 1)
                pg.set_content(h, wait_until="load")
                pg.pdf(path=path, format="A4", print_background=True, prefer_css_page_size=True)
                pages = int(re.search(r"/Count (\d+)", open(path, 'rb').read().decode('latin-1')).group(1))
                if pages == 1: break
            report.append((fname, scale, pages))
        b.close()
    bad = [r for r in report if r[2] != 1]
    print("rendered", len(report), "two-page:", bad)

if __name__ == "__main__":
    main()
