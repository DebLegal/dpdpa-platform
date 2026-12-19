from playwright.sync_api import sync_playwright
import shutil,hashlib
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=shutil.which('chromium'))
    pages=[]
    for port in (3118,3000):
        t=b.new_page()
        t.clock.set_fixed_time('2026-12-19T12:00:00Z')
        t.goto(f'http://127.0.0.1:{port}/dashboard',wait_until='networkidle')
        t.evaluate('document.fonts.ready')
        pages.append(t)
    for w,h in [(1440,960),(1024,768),(768,1024),(390,844)]+[(x+i,900) for x in (1100,900,620,420) for i in (0,1)]:
        hashes=[]
        for t in pages:
            t.set_viewport_size(dict(width=w,height=h))
            t.wait_for_timeout(500)
            t.evaluate("document.fonts.ready")
            hashes.append(hashlib.sha256(t.screenshot(animations='disabled')).hexdigest())
        print(w,h,*hashes,flush=True)
        assert hashes[0]==hashes[1]
