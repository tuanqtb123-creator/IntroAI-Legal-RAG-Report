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
    assert not re.search(r'29224ae|71c4c06|92c170a|922834e|checksum|working tree|checkout|03/12/2026|06/12/2026|khảo sát repository',text,re.I)
    gh=[(i+1,l['uri']) for i,p in enumerate(b) for l in p.get_links() if 'github.com' in l.get('uri','')]
    assert gh==[(2,'https://github.com/Terivn/Ai_Project')],gh
    compact=re.sub(r'\s+','',text)
    for name in ['Trương Thế Anh','Phạm Dương Hoàng','Lê Huy Anh Dũng','Nguyễn Ngọc Tuấn','Nguyễn Hải Vinh','23001829','23001880','23001846','23001948','MAT1206E']:
        assert re.sub(r'\s+','',name) in compact,name
    toc=(out/'zip/main.toc').read_text(encoding='utf-8')
    bibstart=int(re.search(r'\{TÀI LIỆU THAM KHẢO\}\{(\d+)\}',toc)[1])
    introstart=int(re.search(r'\{MỞ ĐẦU\}\{(\d+)\}',toc)[1]);mainpages=bibstart-introstart
    assert 28<=mainpages<=32,mainpages
    assert b[1].get_text().strip().endswith('1')
    assert b[2].get_text().strip().endswith('2')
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
    result={'total_pages':len(b),'main_content_pages':mainpages,'chapters':4,'numbered_figures':len(re.findall(r'\\label\{fig:',alltex)),'numbered_tables':len(re.findall(r'\\label\{tab:',alltex)),'github_presentations':gh,'zip_members':names,'zip_extraction_build':'passed','source_and_zip_pdf_text_identical':True,'overfull_boxes':0,'undefined_citations_refs':0,'missing_glyphs':0,'underfull_boxes':len(re.findall('Underfull',log)),'direct_overleaf_test':False,'pdf_sha256':hashlib.sha256((source/'report.pdf').read_bytes()).hexdigest()}
    (evidence/'validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--out',type=Path,required=True);p.add_argument('--texbin',type=Path);x=p.parse_args();verify(x.source,x.out,x.texbin)
