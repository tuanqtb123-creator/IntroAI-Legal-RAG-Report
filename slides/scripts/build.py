"""Build Beamer frames with workspace-local XeLaTeX; no global PATH changes."""
import argparse,os,subprocess
from pathlib import Path
def build(source,out,texbin=None):
    source=source.resolve();out=out.resolve();out.mkdir(parents=True,exist_ok=True)
    env=os.environ.copy();temp=out/'temp';temp.mkdir(exist_ok=True)
    for name in ['TEMP','TMP','TMPDIR']:env[name]=str(temp)
    if texbin:
        texbin=texbin.resolve();env['PATH']=str(texbin)+os.pathsep+env['PATH'];root=texbin.parents[1]
        for key,sub in {'TEXMFHOME':'texmf-local','TEXMFVAR':'texmf-var','TEXMFSYSVAR':'texmf-var','TEXMFCONFIG':'texmf-config','TEXMFSYSCONFIG':'texmf-config'}.items():env[key]=str(root/sub)
    exe=str(texbin/'xelatex.exe') if texbin else 'xelatex'
    for i in range(3):
        r=subprocess.run([exe,'-interaction=nonstopmode','-halt-on-error','-file-line-error','-recorder','-output-directory='+out.as_posix(),'main.tex'],cwd=source,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (out/f'pass{i+1}.txt').write_bytes(r.stdout);print('XeLaTeX',i+1,r.returncode,flush=True)
        if r.returncode:print(r.stdout.decode('utf-8',errors='replace')[-3000:]);raise SystemExit(r.returncode)
    return out/'main.pdf'
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--out',type=Path,required=True);p.add_argument('--texbin',type=Path);a=p.parse_args();build(a.source,a.out,a.texbin)
