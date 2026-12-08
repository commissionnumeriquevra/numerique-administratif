import sys, runpy, kit
from playwright.sync_api import sync_playwright
cap = {}
orig = kit.Kit.render
def fake(self, pages, filename, expect=None):
    cap['h'] = self.html(pages)
kit.Kit.render = fake
runpy.run_path(sys.argv[1], run_name="__main__")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 711, 'height': 1000})
    pg.set_content(cap['h']); pg.emulate_media(media='print')
    for i, r in enumerate(pg.evaluate("[...document.querySelectorAll('.page')].map(p=>[p.offsetHeight,[...p.children].map(e=>(e.querySelector('h2')||e).textContent.slice(0,18)+':'+e.offsetHeight)])")):
        print('page', i+1, r[0], r[1])
    b.close()
