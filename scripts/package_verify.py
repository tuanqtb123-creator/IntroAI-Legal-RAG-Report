"""Package only compilation resources; compile and inspect extracted ZIP locally."""
import argparse,hashlib,json,re,shutil,zipfile
from pathlib import Path
import fitz
from build_report import build

def verify(source,out,texbin):
    source=source.resolve();out=out.resolve();out.mkdir(parents=True,exist_ok=True)
    build(source,out/'source',texbin)
    tex={p:p.read_text(encoding='utf-8') for p in source.rglob('*.tex') if not (p.relative_to(source).parts[0] in ['evidence','tmp','slides'])}
    alltex='\n'.join(tex.values())
    assert len(re.findall(r'\\chapter\{',alltex))==4
    assert alltex.count(r'\unnumchapter{TÓM TẮT}')==1 and alltex.count(r'\unnumchapter{PHỤ LỤC: HỒ SƠ TÁI LẬP}')==1
    assert not re.search(r'\\(?:subsection|subsubsection)\*?\{',alltex)
    labels=re.findall(r'\\label\{([^}]+)\}',alltex)
    assert len(labels)==len(set(labels))
    assert not set(re.findall(r'\\(?:eqref|ref)\{([^}]+)\}',alltex))-set(labels)
    bib=(source/'references.bib').read_text(encoding='utf-8')
    cites={x for g in re.findall(r'\\cite\{([^}]+)\}',alltex) for x in g.split(',')}
    keys=set(re.findall(r'@\w+\{([^,]+),',bib));assert cites<=keys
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
    extract=out/'unpacked';extract.mkdir(exist_ok=True)
    with zipfile.ZipFile(zpath) as z:
        assert z.testzip() is None;names=z.namelist();z.extractall(extract)
    assert 'main.tex' in names and 'report.pdf' not in names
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
    # Require the pinned provenance (not merely allow arbitrary SHA strings).
    for token in (
        '92c170ac859d060109e2f183c7263b7edd9daac3',
        '29224ae8536c7a6df95521e3dc67e47279da2fa0',
        '71c4c060b3375c6345a1deb5b7e76e9bc01d9830',
        '8ea5b356f4333b59819e01e91710d8cedaa556d5c981ab248acab0ba6b96c341',
        '97b96ddc2032184a8c7fb15f28d0b3482a7512337e38529407724c6e656c02c8',
        'fd9fcdcf81d4de7b2ea9898568863287baff7d17bdc3b895b3d09d6afb44f059',
        'e92db880601a73ec1903b385c0725676b98f54a8c82896e03b638a4c585f1a4b',
        '2026-12-06T13:20:17Z','2026-12-06T15:03:44Z',
    ): assert token in compact,token
    assert not re.search(r'922834e|checksum|working tree|checkout|03/12/2026|khảo sát repository',text,re.I)
    base_url='https://github.com/Terivn/Ai_Project'
    pin='92c170ac859d060109e2f183c7263b7edd9daac3'
    pinned={f'{base_url}/tree/{pin}'}|{f'{base_url}/blob/{pin}/{path}' for path in (
        'data/eval/results.json','data/eval/final/robustness/results.json',
        'data/eval/final/demo_questions/results.json','data/eval/final_report.json',
        'data/eval/final/llm/ood_hard/results.json','data/eval/questions.jsonl',
        'data/eval/final/run_log/chi_muc/audit_chunks_b2.txt',
        'legal_rag/eval/metrics.py','data/corpus/documents.jsonl')}
    corpus_urls={
        'https://datafiles.chinhphu.vn/cpp/files/vbpq/2024/9/31-2024-qh15_1.pdf',
        'https://luatvietnam.vn/lao-dong/bo-luat-lao-dong-2019-so-45-2019-qh14-179015-d1.html',
        'https://datafiles.chinhphu.vn/cpp/files/vbpq/2024/01/luat27.pdf',
        'https://datafiles.chinhphu.vn/cpp/files/vbpq/2024/01/luat26.pdf',
        'https://datafiles.chinhphu.vn/cpp/files/vbpq/2024/9/41-2024-qh15.pdf',
        'https://luatvietnam.vn/hon-nhan-gia-dinh/luat-hon-nhan-va-gia-dinh-2014-so-52-2014-qh13-87930-d1.html',
        'https://luatvietnam.vn/doanh-nghiep/luat-doanh-nghiep-2020-so-59-2020-qh14-186272-d1.html',
    }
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
    assert {u for _,u in external}==pinned|corpus_urls|bib_urls|{base_url},external
    outlines=b.get_toc()
    assert outlines and all(1<=x[2]<=len(b) for x in outlines),outlines
    for title in ('TÓM TẮT','MỞ ĐẦU','KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN','PHỤ LỤC: HỒ SƠ TÁI LẬP','TÀI LIỆU THAM KHẢO'):
        assert sum(title==x[1] for x in outlines)==1,title
    for name in ['Trương Thế Anh','Phạm Dương Hoàng','Lê Huy Anh Dũng','Nguyễn Ngọc Tuấn','Nguyễn Hải Vinh','23001829','23001880','23001846','23001948','MAT1206E']:
        assert re.sub(r'\s+','',name) in compact,name
    toc=(out/'zip/main.toc').read_text(encoding='utf-8')
    bibstart=int(re.search(r'\{TÀI LIỆU THAM KHẢO\}\{(\d+)\}',toc)[1])
    introstart=int(re.search(r'\{MỞ ĐẦU\}\{(\d+)\}',toc)[1])
    abstractstart=int(re.search(r'\{TÓM TẮT\}\{(\d+)\}',toc)[1])
    appendixstart=int(re.search(r'\{PHỤ LỤC: HỒ SƠ TÁI LẬP\}\{(\d+)\}',toc)[1])
    conclusionstart=int(re.search(r'\{KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN\}\{(\d+)\}',toc)[1])
    assert abstractstart==2 and abstractstart<introstart<conclusionstart<appendixstart<bibstart
    mainpages=appendixstart-introstart
    appendixpages=bibstart-appendixstart
    assert mainpages>0 and appendixpages>0
    # Commands must be copyable, including literal argument separators.
    # Check exact lines, not the whitespace-stripped provenance text.
    appendix_commands=(
        'python scripts/audit_final_numbers.py',
        'python scripts/make_tables.py',
        'python scripts/draw_results.py',
        'python scripts/package_verify.py --out build-review',
    )
    for name,doc in (('source',a),('zip',b)):
        # Printed page n is physical page n+1, with the cover unnumbered.
        command_lines=[line.strip() for i in range(appendixstart,bibstart)
                       for line in doc[i].get_text().splitlines()]
        for command in appendix_commands:
            assert command_lines.count(command)==1,(name,'invalid appendix command',command)
    assert all(i>appendixstart and i<=bibstart for i,u in external if u in pinned|corpus_urls)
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
    result={'total_pages':len(b),'main_content_pages':mainpages,'appendix_pages':appendixpages,'appendix_command_spacing_verified':True,'chapters':4,'bookmarks':len(outlines),'internal_links':internal,'external_https_links':len(external),'page_numbering_continuous':True,'numbered_figures':len(re.findall(r'\\label\{fig:',alltex)),'numbered_tables':len(re.findall(r'\\label\{tab:',alltex)),'github_presentations':gh,'zip_members':names,'zip_extraction_build':'passed','source_and_zip_pdf_text_identical':True,'overfull_boxes':0,'undefined_citations_refs':0,'missing_glyphs':0,'underfull_boxes':len(re.findall('Underfull',log)),'direct_overleaf_test':False,'pdf_sha256':hashlib.sha256((source/'report.pdf').read_bytes()).hexdigest()}
    (evidence/'validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--out',type=Path,required=True);p.add_argument('--texbin',type=Path);x=p.parse_args();verify(x.source,x.out,x.texbin)
