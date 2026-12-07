"""Show rendered slides at native 1024x768 in real Chromium Fullscreen API.

This is a QA viewer, not presentation content or a demonstration guide.
"""
import argparse,json,os
from pathlib import Path
def main():
    p=argparse.ArgumentParser();p.add_argument('--renders',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    expected=json.loads((Path(__file__).resolve().parents[1]/'data/storyboard.json').read_text(encoding='utf-8'))['slide_count']
    images=sorted(a.renders.resolve().glob('slide-*.png'));assert len(images)==expected
    out=a.out.resolve();out.mkdir(parents=True,exist_ok=True)
    temp=out/'temp';temp.mkdir(exist_ok=True)
    for key in ['TEMP','TMP','TMPDIR']:os.environ[key]=str(temp)
    html=out/'viewer.html'
    html.write_text('''<!doctype html><meta charset="utf-8"><style>
html,body{margin:0;width:100%;height:100%;background:#000;overflow:hidden}
img{display:block;width:100vw;height:100vh;object-fit:contain}
button{position:absolute;top:20px;left:20px}html:fullscreen button{display:none}
</style><button onclick="document.documentElement.requestFullscreen()">Fullscreen</button><img id="slide">''',encoding='utf-8')
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path='C:/Program Files/Google/Chrome/Application/chrome.exe',headless=True)
        context=browser.new_context(viewport={'width':1024,'height':768},screen={'width':1024,'height':768},device_scale_factor=1)
        page=context.new_page();page.goto(html.as_uri())
        page.locator('button').click();page.wait_for_function('!!document.fullscreenElement')
        records=[]
        for i,image in enumerate(images,1):
            page.locator('#slide').evaluate('(el,url)=>{el.src=url}',image.as_uri())
            page.wait_for_function('document.querySelector("img").complete && document.querySelector("img").naturalWidth===1024')
            assert page.evaluate('!!document.fullscreenElement')
            page.screenshot(path=str(out/f'slide-{i:02}.png'))
            records.append({'slide':i,'fullscreen':True,'viewport':page.viewport_size})
        context.close();browser.close()
    (out/'check.json').write_text(json.dumps({'method':'Chromium Fullscreen API, 1024x768, device scale 1, entire slide fit; no zoom','slides':records},indent=2),encoding='utf-8')
    print(f'Captured all {expected} complete slides in Chromium fullscreen at 1024x768.')
if __name__=='__main__':main()
