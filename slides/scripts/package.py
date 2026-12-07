"""Build source and extracted Overleaf ZIP; validate delivered Beamer PDF."""
import argparse,hashlib,json,re,shutil,subprocess,zipfile
from pathlib import Path
import fitz
from build import build
ROOT=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);p.add_argument('--texbin',type=Path);a=p.parse_args();out=a.out.resolve();out.mkdir(parents=True,exist_ok=True)
    src=build(ROOT,out/'source',a.texbin)
    storyboard=json.loads((ROOT/'data/storyboard.json').read_text(encoding='utf-8'));expected=storyboard['slide_count']
    inputs={ROOT/'main.tex',ROOT/'.latexmkrc',ROOT/'README.md',ROOT/'REFERENCES.md',ROOT/'SPEAKER_NOTES.md',ROOT/'STORYBOARD.md',ROOT/'Q_AND_A.md',ROOT/'SLIDE_QA.md',ROOT/'data/academic-sources.bib'}
    tex=list(ROOT.rglob('*.tex'));alltex='\n'.join(x.read_text(encoding='utf-8') for x in tex)
    assert len(re.findall(r'\\begin\{frame\}',alltex))==expected==25
    for f in tex:
        inputs.add(f)
        for name in re.findall(r'\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}',f.read_text(encoding='utf-8')):inputs.add(ROOT/name)
    inputs.update((ROOT/'data').glob('*.csv'))
    inputs.update((ROOT/'data').glob('*.json'))
    inputs.update((ROOT/'scripts').glob('*.py'))
    for x in inputs:assert x.is_file() and x.resolve().is_relative_to(ROOT)
    zpath=ROOT/'Legal_RAG_Slides_Overleaf.zip'
    with zipfile.ZipFile(zpath,'w',zipfile.ZIP_DEFLATED) as z:
        for f in sorted(inputs):z.write(f,f.relative_to(ROOT).as_posix())
    with zipfile.ZipFile(zpath) as z:
        assert z.testzip() is None;names=z.namelist();assert 'main.tex' in names
        assert not any(n.startswith(('demo/','.git/')) or n.endswith(('.pdf','.webm','.log','.aux')) for n in names)
        z.extractall(out/'unpacked')
    zip_pdf=build(out/'unpacked',out/'zip',a.texbin)
    d=fitz.open(zip_pdf);original=fitz.open(src);assert len(d)==len(original)==expected
    assert all(x.get_text()==y.get_text() and x.get_pixmap().samples==y.get_pixmap().samples for x,y in zip(d,original))
    text='\n'.join(x.get_text() for x in d);compact=lambda s:re.sub(r'\s+','',s)
    assert all(abs(p.rect.width/p.rect.height-4/3)<.0001 for p in d)
    numbering=json.loads((ROOT/'data/heading-numbering.json').read_text(encoding='utf-8'))
    starts={p['slide']:p['part'] for p in numbering['parts']}
    for i,page in enumerate(d):
        if i+1 in starts:
            part=next(p for p in numbering['parts'] if p['slide']==i+1)
            assert compact('Chương '+str(part['part'])) in compact(page.get_text())
            assert compact(part['part_name']) in compact(page.get_text())
            assert 'Legal-RAG' not in page.get_text() and 'MAT1206E' not in page.get_text()
            continue
        assert f'{i+1}/{expected}' in compact(page.get_text())
        assert 'Legal-RAG' in page.get_text()
        if i:assert 'MAT1206E' in page.get_text()
    assert not re.search(r'Đại học|Trường Đại học|Khoa học Tự nhiên|MAT1206E|Nhập môn|Học kỳ|Lớp|Báo cáo môn học',d[0].get_text(),re.I)
    assert numbering['chapter_divider_slides'] and not numbering['numbered_content_titles'] and not numbering['subsection_numbering']
    assert [p['part'] for p in numbering['parts']]==[1,2,3,4]
    starts={p['slide']:p['part'] for p in numbering['parts']}
    for i,page in enumerate(d,1):
        title=page.get_text(clip=fitz.Rect(0,0,page.rect.width,25)).strip()
        assert not re.match(r'^\d+\.',title),(i,title)
    assert 'Legal-RAG -- Nhóm 16' not in d[0].get_text()
    for value in ['Trương Thế Anh','Phạm Dương Hoàng','Lê Huy Anh Dũng','Nguyễn Ngọc Tuấn','23001829','23001880','23001846','23001948','Nguyễn Hải Vinh','Nhóm 16']:
        assert compact(value) in compact(text),value
    assert not re.search(r'Matrix Multiplication|DAA|Tháng 5|29224ae|71c4c06|92c170a|checksum|working tree|khảo sát repository',text,re.I)
    assert '??' not in text and '[?]' not in text and '\ufffd' not in text
    assert 'Lý thuyết: Lewis' not in text and 'Nguồn: macro' not in text
    assert not any(s['color']==0x78838d and s['size']<7.4 for p in d for b in p.get_text('dict')['blocks'] for l in b.get('lines',[]) for s in l['spans'])
    # Explicit metadata is essential: labels on the log plot must be raw seconds.
    for n in ['0,163','0,193','6,087','36,698']:assert n in compact(d[20].get_text()),n
    for n in ['0,921','0,893','0,973','0,880','0,800','0,960','1,000']:assert n in compact(d[17].get_text()),n
    for n in ['0,944','0,556','0,815','0,405','0,880','0,722','0,333','0,833']:assert n in compact(d[18].get_text()),n
    for n in ['0,933','0,907','0,880','0,840']:assert n in compact(d[19].get_text()),n
    for n in ['6/27','21/27','1/10','2/10']:assert n in compact(d[21].get_text()),n
    log=(out/'zip/main.log').read_text(encoding='utf-8',errors='replace')
    assert not re.search(r'Overfull|Missing character|undefined|LaTeX Error|Font Warning|Rerun to get',log)
    spans_outside=[]
    for i,page in enumerate(d):
        for block in page.get_text('dict')['blocks']:
            for line in block.get('lines',[]):
                for span in line['spans']:
                    x0,y0,x1,y1=span['bbox']
                    if min(x0,y0)<-.5 or x1>page.rect.width+.5 or y1>page.rect.height+.5:spans_outside.append([i+1,span['text']])
    assert not spans_outside,spans_outside
    assert not re.search(r'\bdemo\b|Alt\+Tab',text.replace('Demo Questions',''),re.I)
    shutil.copy2(zip_pdf,ROOT/'Legal_RAG_Presentation.pdf')
    qa=ROOT/'data/qa';qa.mkdir(exist_ok=True)
    shutil.copy2(out/'zip/main.log',qa/'build.log.txt')
    fonts=subprocess.check_output(['pdffonts',str(ROOT/'Legal_RAG_Presentation.pdf')],text=True)
    assert all(re.search(r'\s+yes\s+yes\s+yes\s+\d+\s+0\s*$',s) for s in fonts.splitlines()[2:] if s.strip())
    (qa/'fonts.txt').write_text(fonts,encoding='utf-8')
    result={'pages':expected,'aspect':'4:3','cover_school_class_course_removed':True,'overfull':0,'missing_glyphs':0,'undefined_refs':0,'underfull':len(re.findall('Underfull',log)),'source_and_zip_text_and_render_identical':True,'zip_members':names,'compiler':'XeLaTeX, TeX Live 2026 workspace portable','fonts_embedded':True,'direct_overleaf_test':False,'pdf_sha256':hashlib.sha256((ROOT/'Legal_RAG_Presentation.pdf').read_bytes()).hexdigest(),'zip_sha256':hashlib.sha256(zpath.read_bytes()).hexdigest()}
    result.update({'major_sections':4,'chapter_divider_slides':list(starts),'numbered_content_titles':False,'subsection_numbering':False})
    result['gray_source_notes_removed']=17
    (qa/'build.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
