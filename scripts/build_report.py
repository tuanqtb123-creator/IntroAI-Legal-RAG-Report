"""Compile locally with XeLaTeX/BibTeX. No network or model execution."""
import argparse,os,subprocess
from pathlib import Path
def build(source,out,texbin=None):
    source=source.resolve();out=out.resolve();out.mkdir(parents=True,exist_ok=True)
    env=os.environ.copy();env['BIBINPUTS']=source.as_posix()+';'
    temp=out/'temp';temp.mkdir(exist_ok=True)
    for name in ['TEMP','TMP','TMPDIR']:env[name]=str(temp)
    if texbin:
        texbin=texbin.resolve();env['PATH']=str(texbin)+os.pathsep+env['PATH']
        texroot=texbin.parents[1]
        for key,subdir in {'TEXMFVAR':'texmf-var','TEXMFSYSVAR':'texmf-var','TEXMFCONFIG':'texmf-config','TEXMFSYSCONFIG':'texmf-config','TEXMFHOME':'texmf-local'}.items():env[key]=(texroot/subdir).as_posix()
    for name,program in [('xe1','xelatex'),('bib','bibtex'),('xe2','xelatex'),('xe3','xelatex')]:
        cmd=[str(texbin/(program+'.exe')) if texbin else program]
        cmd+=['main'] if program=='bibtex' else ['-interaction=nonstopmode','-halt-on-error','-file-line-error','-recorder','-output-directory='+out.as_posix(),'main.tex']
        p=subprocess.run(cmd,cwd=out if program=='bibtex' else source,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (out/(name+'.txt')).write_bytes(p.stdout);print(name,p.returncode,flush=True)
        if p.returncode:print(p.stdout.decode('utf-8',errors='replace')[-3500:]);raise SystemExit(p.returncode)
    for n in range(2):
        log=(out/'main.log').read_text(encoding='utf-8',errors='replace')
        if 'Label(s) may have changed' not in log and 'Rerun to get' not in log:break
        p=subprocess.run(cmd,cwd=source,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (out/('stabilize'+str(n)+'.txt')).write_bytes(p.stdout);print('stabilize',n,p.returncode,flush=True)
        if p.returncode:raise SystemExit(p.returncode)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--out',type=Path,required=True);p.add_argument('--texbin',type=Path);a=p.parse_args();build(a.source,a.out,a.texbin)
