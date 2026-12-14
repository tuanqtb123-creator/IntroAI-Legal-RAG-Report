"""Package only compilation resources; compile and inspect extracted ZIP locally."""
import argparse,hashlib,json,re,shutil,zipfile
from pathlib import Path
import fitz
from build_report import build

def verify(source,out,texbin):
    source=source.resolve();out=out.resolve();out.mkdir(parents=True,exist_ok=True)
    build(source,out/'source',texbin)
    tex={p:p.read_text(encoding='utf-8') for p in [source/'main.tex',source/'preamble.tex',*sorted((source/'chapters').glob('*.tex')),*sorted((source/'tables').glob('*.tex')),*sorted((source/'figures').glob('*.tex'))]}
    alltex='\n'.join(tex.values())
    assert len(re.findall(r'\\chapter\{',alltex))==4
    assert alltex.count(r'\unnumchapter{TÓM TẮT}')==1
    assert 'PHỤ LỤC: HỒ SƠ TÁI LẬP' not in alltex and 'fig:proposed-policy' not in alltex
    assert not (source/'chapters/appendix.tex').exists()
    assert not (source/'figures/proposed-policy.tex').exists()
    assert len(re.findall(r'\\label\{fig:',alltex))==7
    assert len(re.findall(r'\\label\{tab:',alltex))==21
    assert len(re.findall(r'\\subsection\{',alltex))==21
    labels=re.findall(r'\\label\{([^}]+)\}',alltex)
    assert len(labels)==len(set(labels))
    assert not set(re.findall(r'\\(?:eqref|ref)\{([^}]+)\}',alltex))-set(labels)
    bib=(source/'references.bib').read_text(encoding='utf-8')
    cites={x for g in re.findall(r'\\cite\{([^}]+)\}',alltex) for x in g.split(',')}
    keys=set(re.findall(r'@\w+\{([^,]+),',bib));assert cites==keys and len(keys)==9
    assert not {'projectcode','projectarchitecture','projectevaluation'}&keys
    required={source/'main.tex',source/'preamble.tex',source/'references.bib',source/'.latexmkrc'}
    for content in tex.values():
        for name in re.findall(r'\\input\{([^}]+)\}',content):
            p=source/(name if Path(name).suffix else name+'.tex');assert p.is_file();required.add(p)
        for name in re.findall(r'\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}',content):
            p=source/name;assert p.is_file();required.add(p)
    zpath=source/'report-overleaf.zip'
    with zipfile.ZipFile(zpath,'w',compression=zipfile.ZIP_DEFLATED) as z:
        for p in sorted(required):
            assert p.resolve().is_relative_to(source)
            z.write(p,p.relative_to(source).as_posix())
    extract=out/'unpacked';extract.mkdir()
    with zipfile.ZipFile(zpath) as z:
        assert z.testzip() is None;names=z.namelist();z.extractall(extract)
    assert 'main.tex' in names and 'report.pdf' not in names and len(names)==29
    assert not any(n.startswith(('evidence/','scripts/','project/','tmp/','references/')) for n in names)
    build(extract,out/'zip',texbin)
    log=(out/'zip/main.log').read_text(encoding='utf-8',errors='replace')
    assert not re.search(r'Overfull|Missing character|undefined|LaTeX Error|Package .+ Error|Label\(s\) may have changed',log)
    assert not re.search('Warning--',(out/'zip/main.blg').read_text(encoding='utf-8',errors='replace'))
    a=fitz.open(out/'source/main.pdf');b=fitz.open(out/'zip/main.pdf')
    assert len(a)==len(b) and [p.get_text() for p in a]==[p.get_text() for p in b]
    text='\n'.join(p.get_text() for p in b)
    assert '??' not in text and '[?]' not in text and '\ufffd' not in text
    for token in ('29224ae','71c4c06','06/12/2026'): assert token in text,token
    compact=re.sub(r'\s+','',text)
    # The appendix is intentionally removed; preserve and check pinned provenance
    # in the tracked evidence rather than requiring its full hashes in PDF text.
    evidence_text='\n'.join((source/'evidence'/name).read_text(encoding='utf-8') for name in
        ('README.md','provenance.json','candidate-rebuilt.json','candidate-token-audit.md'))
    for token in (
        '92c170ac859d060109e2f183c7263b7edd9daac3',
        '29224ae8536c7a6df95521e3dc67e47279da2fa0',
        '71c4c060b3375c6345a1deb5b7e76e9bc01d9830',
        '8ea5b356f4333b59819e01e91710d8cedaa556d5c981ab248acab0ba6b96c341',
        '97b96ddc2032184a8c7fb15f28d0b3482a7512337e38529407724c6e656c02c8',
        'fd9fcdcf81d4de7b2ea9898568863287baff7d17bdc3b895b3d09d6afb44f059',
        'e92db880601a73ec1903b385c0725676b98f54a8c82896e03b638a4c585f1a4b',
        '2026-12-06T13:20:17','2026-12-06T15:03:44',
    ): assert token in evidence_text,token
    base_url='https://github.com/Terivn/Ai_Project'
    pin='92c170ac859d060109e2f183c7263b7edd9daac3'
    pinned={f'{base_url}/tree/{pin}'}|{f'{base_url}/blob/{pin}/{path}' for path in (
        'data/corpus/documents.jsonl','data/eval/final/compare/dense/robustness/results.json',
        'data/eval/final/run_log/chi_muc/audit_chunks_b2.txt','data/eval/final_report.md','docs/DATA.md')}
    pinned.add('https://github.com/theanh-28/IntroAI-Legal-RAG-Report/tree/697325e4579d97011f9137e655e597a6c1309b80/evidence')
    gh=[];external=[];internal=0
    for i,p in enumerate(b,1):
        for l in p.get_links():
            if l['kind'] in (fitz.LINK_GOTO,fitz.LINK_NAMED):
                assert 0<=l.get('page',-1)<len(b),(i,l)
                internal+=1
            elif l['kind']==fitz.LINK_URI:
                uri=l['uri'];assert uri.startswith('https://'),(i,uri)
                external.append((i,uri))
                if 'github.com' in uri:gh.append((i,uri))
            else:raise AssertionError((i,l))
    assert {(i,u) for i,u in gh if u==base_url}=={(2,base_url)},gh
    assert {u for _,u in gh}==pinned|{base_url},gh
    bib_urls=set(re.findall(r'url\s*=\s*\{(https://[^}]+)\}',bib))
    assert {u for _,u in external}==pinned|bib_urls|{base_url},external
    outlines=b.get_toc()
    assert outlines and all(1<=x[2]<=len(b) for x in outlines),outlines
    for title in ('TÓM TẮT','MỞ ĐẦU','KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN','TÀI LIỆU THAM KHẢO'):
        assert sum(title==x[1] for x in outlines)==1,title
    assert not any('PHỤ LỤC' in x[1] or 'KL.1' in x[1] for x in outlines)
    assert 'Hình KL.1' not in text
    for name in ['Trương Thế Anh','Phạm Dương Hoàng','Lê Huy Anh Dũng','Nguyễn Ngọc Tuấn','Nguyễn Hải Vinh','23001829','23001880','23001846','23001948','MAT1206E']:
        assert re.sub(r'\s+','',name) in compact,name
    toc=(out/'zip/main.toc').read_text(encoding='utf-8')
    bibstart=int(re.search(r'\{TÀI LIỆU THAM KHẢO\}\{(\d+)\}',toc)[1])
    introstart=int(re.search(r'\{MỞ ĐẦU\}\{(\d+)\}',toc)[1])
    abstractstart=int(re.search(r'\{TÓM TẮT\}\{(\d+)\}',toc)[1])
    conclusionstart=int(re.search(r'\{KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN\}\{(\d+)\}',toc)[1])
    assert abstractstart==2 and abstractstart<introstart<conclusionstart<bibstart
    mainpages=bibstart-introstart
    appendixpages=0
    assert mainpages>0 and 'PHỤ LỤC' not in toc
    # Actual fonts in the PDF must match the release configuration.
    fonts={f[3].lower().replace('-','') for page in b for f in page.get_fonts()}
    assert any('texgyretermes' in f for f in fonts),fonts
    assert any('texgyreheros' in f for f in fonts),fonts
    assert any('lmmono' in f or 'latinmodernmono' in f for f in fonts),fonts
    assert not any('liberation' in f for f in fonts),fonts
    assert all(abs(page.rect.width-595.28)<1 and abs(page.rect.height-841.89)<1 for page in b)
    # Source and unpacked ZIP must both pass the build checks.
    for build_dir in (out/'source',out/'zip'):
        build_log=(build_dir/'main.log').read_text(encoding='utf-8',errors='replace')
        assert not re.search(r'Overfull|Missing character|undefined|LaTeX Error|Package .+ Error|Label\(s\) may have changed|destination with the same identifier',build_log)
        assert not re.search('Warning--',(build_dir/'main.blg').read_text(encoding='utf-8',errors='replace'))
    for i,p in enumerate(b):
        if i==0: continue
        footer=' '.join(span['text'] for block in p.get_text('dict')['blocks'] for line in block.get('lines',[]) for span in line.get('spans',[]) if span['bbox'][1]>p.rect.height-60)
        assert re.sub(r'\s+','',footer)==str(i),(i,footer)
    assert 'BÁO CÁO MÔN HỌC' in b[0].get_text()
    assert 'Hà Nội, 12/2026' in b[0].get_text()
    assert 'Thành viên thực hiện' in b[0].get_text()
    assert 'Phân công công việc' in b[1].get_text()
    for member in ['Trương Thế Anh','Phạm Dương Hoàng','Lê Huy Anh Dũng','Nguyễn Ngọc Tuấn','23001829','23001880','23001846','23001948']:
        assert re.sub(r'\s+','',member) in re.sub(r'\s+','',b[0].get_text()),member
    assert 'STT nhóm' in b[1].get_text() and 'Giảng viên bộ môn' not in b[1].get_text()
    assert not re.search(r'\\listof(?:figures|tables)',(source/'main.tex').read_text(encoding='utf-8'))
    outside=[]
    for i,p in enumerate(b):
        for block in p.get_text('dict')['blocks']:
            for line in block.get('lines',[]):
                for span in line['spans']:
                    x0,y0,x1,y1=span['bbox']
                    if x0<0 or y0<0 or x1>p.rect.width+1 or y1>p.rect.height+1:outside.append((i+1,span['text']))
    assert not outside,outside
    shutil.copy2(out/'zip/main.pdf',source/'report.pdf')
    evidence=source/'evidence/build';evidence.mkdir(exist_ok=True)
    for f in ['main.log','main.blg']:shutil.copy2(out/'zip'/f,evidence/(f+'.txt'))
    result={'total_pages':len(b),'main_content_pages':mainpages,'appendix_pages':appendixpages,'release_fonts_verified':True,'chapters':4,'bookmarks':len(outlines),'internal_links':internal,'external_https_links':len(external),'page_numbering_continuous':True,'numbered_figures':len(re.findall(r'\\label\{fig:',alltex)),'numbered_tables':len(re.findall(r'\\label\{tab:',alltex)),'github_presentations':gh,'zip_members':names,'zip_extraction_build':'passed','source_and_zip_pdf_text_identical':True,'overfull_boxes':0,'undefined_citations_refs':0,'missing_glyphs':0,'underfull_boxes':len(re.findall('Underfull',log)),'direct_overleaf_test':False,'zip_sha256':hashlib.sha256(zpath.read_bytes()).hexdigest(),'pdf_sha256':hashlib.sha256((source/'report.pdf').read_bytes()).hexdigest()}
    (evidence/'validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--out',type=Path,required=True);p.add_argument('--texbin',type=Path);x=p.parse_args();verify(x.source,x.out,x.texbin)
