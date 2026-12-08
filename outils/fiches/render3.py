import sys, html, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '/tmp/claude-0/-home-claude/5c7e3275-da02-5035-9d98-3a8709b534a1/scratchpad/gen')
from content3 import CHAPTERS, FICHES
from render2 import ICON, COLOR, S
from playwright.sync_api import sync_playwright

ICON = dict(ICON)
ICON["x"] = '<path d="M6 6l12 12M18 6L6 18"/>'
ICON["back"] = '<path d="M15 6l-6 6 6 6"/><path d="M9 12h11"/>'
OUT = "/home/claude/numerique-administratif/fiches"

def tint(hexc, a):  # mélange avec le blanc (a = part de couleur)
    r, g, b = int(hexc[1:3], 16), int(hexc[3:5], 16), int(hexc[5:7], 16)
    m = lambda v: round(255 + (v - 255) * a)
    return f"#{m(r):02x}{m(g):02x}{m(b):02x}"

CSS = """
@page { size: A4; margin: 11mm 13mm; }
* { box-sizing: border-box; }
body { margin: 0; font-family: system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif; color: #1e293b; font-size: 13pt; }
.top { display: flex; justify-content: space-between; font-size: 10pt; letter-spacing: .12em; text-transform: uppercase; font-weight: 700; border-bottom: 2px solid #1e293b; padding-bottom: 5px; }
.top span:last-child { color: #64748b; font-weight: 600; }
h1 { font-size: 40pt; font-weight: 800; line-height: 1.02; margin: 14px 0 4px; letter-spacing: -.01em; }
h1 em { font-style: normal; }
.lead { font-size: 15pt; margin: 0 0 12px; color: #475569; line-height: 1.35; }
.label { display: flex; align-items: center; gap: 10px; font-size: 10.5pt; letter-spacing: .14em; text-transform: uppercase; font-weight: 800; margin: 14px 0 8px; }
.label::after { content: ""; flex: 1; height: 1.5px; background: #cbd5e1; }
.grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.card { border: 1.5px solid #dbe2ea; border-radius: 14px; padding: 12px 14px; display: flex; gap: 12px; break-inside: avoid; background: #fff; }
.card.tinted { background: var(--t); border-color: transparent; }
.ico { flex: 0 0 60px; height: 60px; border-radius: 12px; display: flex; align-items: center; justify-content: center; background: var(--t); color: var(--c); }
.ico svg { width: 36px; height: 36px; }
.num { flex: 0 0 34px; height: 34px; border-radius: 50%; background: var(--c); color: #fff; font-weight: 800; font-size: 15pt; display: flex; align-items: center; justify-content: center; }
.card h2 { font-size: 15.5pt; margin: 0 0 3px; font-weight: 800; color: #0f172a; line-height: 1.2; }
.card .bold { font-weight: 700; color: #0f172a; margin: 0 0 3px; line-height: 1.35; }
.card ul { list-style: none; margin: 0; padding: 0; }
.card li { font-size: 12.5pt; color: #334155; line-height: 1.35; margin: 2px 0; }
.card li b { color: #0f172a; }
kbd { font-family: Consolas, monospace; font-size: 11pt; border: 1px solid #94a3b8; border-bottom-width: 2px; border-radius: 5px; padding: 0 5px; background: #fff; white-space: nowrap; }
.keep { margin-top: 16px; background: var(--c); color: #fff; border-radius: 14px; padding: 14px 16px; display: flex; gap: 14px; align-items: center; }
.keep .ck { flex: 0 0 42px; height: 42px; border-radius: 50%; background: #fff; color: var(--c); display: flex; align-items: center; justify-content: center; }
.keep .ck svg { width: 24px; height: 24px; }
.keep .t { font-size: 16pt; font-weight: 800; line-height: 1.2; }
.keep .d { font-size: 12.5pt; margin-top: 3px; opacity: .95; }
footer { margin-top: 12px; font-size: 9.5pt; color: #64748b; border-top: 1px solid #cbd5e1; padding-top: 5px; display: flex; justify-content: space-between; text-transform: uppercase; letter-spacing: .08em; }
"""

def esc_keep(x):  # texte simple ou HTML (b, kbd)
    return x if '<' in x else html.escape(x)

def title_html(t, c):
    m = re.match(r'^(.*?[:,])\s*(.+)$', t)
    if m:
        return f'{html.escape(m.group(1))}<br><em style="color:{c}">{html.escape(m.group(2))}</em>'
    return html.escape(t)

def card_html(style, idx, icon, head, lead, lines, c):
    body = f'<h2>{html.escape(head)}</h2>'
    if lead: body += f'<p class="bold">{esc_keep(lead)}</p>'
    if lines: body += '<ul>' + ''.join(f'<li>{esc_keep(x)}</li>' for x in lines) + '</ul>'
    if style == "num":
        mark = f'<div class="num">{idx}</div>'
        cls = 'card tinted'
    else:
        mark = f'<div class="ico">{S % ICON.get(icon, ICON["info"])}</div>'
        cls = 'card'
    return f'<div class="{cls}" style="--t:{tint(c,0.10)};--c:{c}">{mark}<div>{body}</div></div>'

def page(chap_id, n, total, title, lead, groups, keep):
    c = COLOR[chap_id]; chap = CHAPTERS[chap_id]
    sections = []
    for label, style, cards in groups:
        cs = ''.join(card_html(style, i + 1, ic, h, ld, ls, c) for i, (ic, h, ld, ls) in enumerate(cards))
        sections.append(f'<div class="label" style="color:{c}">{html.escape(label)}</div><div class="grid">{cs}</div>')
    kt, kd = keep
    kd_html = f'<div class="d">{esc_keep(kd)}</div>' if kd else ''
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{html.escape(chap)} — séance {n}</title>
<style>{CSS}</style></head><body>
<div class="top" style="color:{c}"><span>{html.escape(chap)} · Fiche mémo</span><span>Séance {n} / {total}</span></div>
<h1>{title_html(title, c)}</h1>
<p class="lead">{html.escape(lead)}</p>
{''.join(sections)}
<div class="keep" style="--c:{c}"><div class="ck">{S % ICON['check']}</div><div><div class="t">{html.escape(kt)}</div>{kd_html}</div></div>
<footer><span>Prenez votre temps</span><span>Médiathèque La Tour Maubourg</span></footer>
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
                h = page(chap_id, n, total, title, lead, groups, keep).replace('<body>', f'<body style="zoom:{scale}">')
                pg.set_content(h, wait_until="load")
                pg.pdf(path=path, format="A4", print_background=True, prefer_css_page_size=True)
                pages = int(re.search(r"/Count (\d+)", open(path, 'rb').read().decode('latin-1')).group(1))
                if pages == 1: break
            report.append((fname, scale, pages))
        b.close()
    for r in report:
        if r[1] != 1.0 or r[2] != 1: print(r)
    print("rendered", len(report))

if __name__ == "__main__":
    main()
