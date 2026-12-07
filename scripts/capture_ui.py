"""Capture the unmodified real UI from a separately staged local application.

Start the app on --url with BM25 available and extractive generation. This is
an interface illustration, not a replay of the hybrid/Qwen evaluation.
Requires Playwright and an installed Chromium browser; not needed by LaTeX.
"""
import argparse, hashlib, io, json
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--url',default='http://127.0.0.1:8765')
    p.add_argument('--browser',default='C:/Program Files/Google/Chrome/Application/chrome.exe')
    a=p.parse_args()
    question='Lao động nữ được nghỉ thai sản trước và sau khi sinh con bao lâu?'
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=a.browser,headless=True)
        page=browser.new_page(viewport={'width':820,'height':1500},device_scale_factor=2)
        page.goto(a.url,wait_until='networkidle')
        page.locator('#method').select_option('bm25')
        page.locator('#offlineLabel').click()
        assert page.locator('#offlineCheck').is_checked()
        page.locator('#question').fill(question)
        with page.expect_response(lambda r:'/ask' in r.url and r.request.method=='POST') as response:
            page.locator('#askBtn').click()
        raw=response.value.json()
        page.locator('#answerPane .citation').first.wait_for(state='visible')
        assert '06 tháng' in raw['answer']
        assert any(str(c['article_no'])=='139' and c['doc_id']=='bo-luat-lao-dong-2019' for c in raw['citations'])
        assert raw['mode']=='extractive',raw['mode']
        image=ROOT/'figures/ui-q05.png'
        # Retain the actual question/controls and the complete result; omit the
        # unrelated list of suggested questions between these two regions.
        q=page.locator('#question').bounding_box()
        controls=page.locator('.controls').bounding_box()
        result=page.locator('#result').bounding_box()
        left=min(q['x'],result['x']); width=max(q['x']+q['width'],result['x']+result['width'])-left
        regions=[{'x':left,'y':q['y'],'width':width,'height':controls['y']+controls['height']-q['y']},result]
        parts=[Image.open(io.BytesIO(page.screenshot(clip=r))) for r in regions]
        canvas=Image.new('RGB',(max(p.width for p in parts),sum(p.height for p in parts)+24),'white')
        y=0
        for part in parts:
            canvas.paste(part,((canvas.width-part.width)//2,y)); y+=part.height+24
        canvas.save(image)
        visible=page.locator('main').inner_text()
        assert question in visible and 'Điều 139' in visible and 'Bộ luật Lao động 2019' in visible
        health=page.request.get(a.url+'/health').json()
        evidence=ROOT/'evidence/ui-q05'; evidence.mkdir(parents=True,exist_ok=True)
        (evidence/'response.json').write_text(json.dumps(raw,ensure_ascii=False,indent=2),encoding='utf-8')
        (evidence/'capture.json').write_text(json.dumps({'question':question,'method':'bm25','offline':True,'provider':'extractive','dense_used':False,'runtime_embedder':'hashing-512 (dense disabled: incompatible signature)','top_k':6,'source_commit':'92c170ac859d060109e2f183c7263b7edd9daac3','application_code':'Unmodified copy of legal_rag/; private copies of baseline corpus/index.','screenshot':'figures/ui-q05.png','sha256':hashlib.sha256(image.read_bytes()).hexdigest(),'viewport':[820,1500],'device_scale_factor':2,'capture':'Two real screenshot regions from the same completed answer, vertically composed; suggestions omitted. No DOM/style/content changes. Native source marker [1] unchanged.','regions':regions,'health':health,'scope':'Functional illustration only; not the hybrid/LLM benchmark.'},ensure_ascii=False,indent=2),encoding='utf-8')
        browser.close()
        print('Captured verified real BM25/extractive q05 answer and saved response evidence.')
if __name__=='__main__': main()
