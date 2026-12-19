import tempfile, shutil, subprocess, time, re, urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path('platform').resolve()
def start(work):
    proc=subprocess.Popen(['node','node_modules/next/dist/bin/next','start','-H','127.0.0.1','-p','3117'],cwd=work)
    for _ in range(60):
        if proc.poll()!=None: raise RuntimeError('startup failed')
        try:
            urllib.request.urlopen(base,timeout=2).close()
            return proc
        except OSError: time.sleep(.2)
    proc.terminate()
    raise RuntimeError('timeout')
base='http://127.0.0.1:3117'
with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
    work=Path(tmp)
    for name in ['node_modules','library','app','lib','src']:
        (work/name).symlink_to(root/name)
    shutil.copytree(root/'.next',work/'.next',ignore=shutil.ignore_patterns('cache'))
    for name in ['package.json','next.config.mjs']: shutil.copy(root/name,work)
    browser=pw.chromium.launch(executable_path=shutil.which('chromium'))
    t=browser.new_page()
    proc=start(work)
    try:
        routes=['/'+str(p.parent.relative_to(root/'app')).replace('.','') for p in (root/'app').rglob('page.tsx')]
        links=set()
        for path in sorted(routes,key=lambda x:'[' in x):
            url=path
            if '[' in path:
                pattern=re.sub(r'\[\w+\]',r'[^/?#]+',path)
                url=next(x for x in sorted(links) if re.fullmatch(pattern,x))
            print(path,url,flush=True)
            assert t.goto(base+url).status==200
            assert t.locator('main').inner_text().strip()
            links.update(t.locator('a[href]').evaluate_all('els=>els.map(a=>a.getAttribute("href"))'))
            if path=='/assessment': assert t.url==base+'/assess'
            if path=='/dashboard':
                body=t.locator('body').inner_text()
                for value in ['11 of 87','3 processing activities, 4 flows and 3 systems','10 gaps · 1 open question','4\nHigh gaps','6\nMedium gaps']: assert value in body
                t.screenshot(path='review/dashboard.png',full_page=True)
        assert len(routes)==25
        assert t.request.get(base+'/files/missing/missing.pdf').status==404
        t.goto(base)
        client=t.locator('input[name=client]')
        assert not client.evaluate('el=>el.checkValidity()')
        client.fill('Fictional Blue Orchard')
        client.press('Enter')
        t.wait_for_url('**/scoping',timeout=6000)
        proc.terminate()
        proc.wait()
        proc=start(work)
        t.goto(base)
        assert 'Fictional Blue Orchard' in t.locator('body').inner_text()
        print('Restart and persistence passed')
    finally:
        proc.terminate()
        proc.wait()
