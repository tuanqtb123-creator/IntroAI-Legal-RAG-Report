"""Extract chart CSV from frozen evaluation artifacts; no inference or source edits."""
import argparse,csv,hashlib,json
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def main():
    p=argparse.ArgumentParser();p.add_argument('--system',type=Path,required=True);a=p.parse_args();system=a.system.resolve()
    provenance=read(ROOT/'data/provenance.json')
    for f in provenance['source_files']:
        assert hashlib.sha256((system/f['path']).read_bytes()).hexdigest()==f['sha256_local_file'],f['path']
    base=read(system/'data/eval/results.json');dense=read(system/'data/eval/final/compare/dense/questions/results.json');bm=read(system/'data/eval/final/compare/bm25/questions/results.json');llm=read(system/'data/eval/final/llm/questions/results.json')
    assert all(r['k']==10 and r['warmup']==3 and r['n_answerable']==25 for r in [base,bm,dense,llm])
    assert all(r['index_manifest_hash']==base['index_manifest_hash'] and r['dataset']['sha256']==base['dataset']['sha256'] for r in [bm,dense,llm])
    assert all(x['retrieved']==y['retrieved'] for x,y in zip(base['per_question'],llm['per_question']))
    def write(name,header,rows):
        with (ROOT/'data'/name).open('w',newline='',encoding='utf-8') as f:
            w=csv.writer(f);w.writerow(header);w.writerows(rows)
    retrieval=[(label,*[r['retrieval'][k] for r in [bm,dense,base]]) for label,k in [('Recall@10','recall@10'),('MRR@10','mrr@10'),('Hit@1','hit@1')]]
    write('retrieval.csv',['metric','bm25','dense','hybrid'],retrieval)
    write('retrieval-rank.csv',['metric','bm25','dense','hybrid'],retrieval[1:])
    write('quality.csv',['metric','extractive','llm'],[(name,base[b][k],llm[b][k]) for name,b,k in [('Citation F1','citations','f1'),('Joint strict','joint','joint_strict')]])
    write('latency.csv',['metric','extractive','llm'],[(k,base['latency_ms'][k]/1000,llm['latency_ms'][k]/1000) for k in ['p50','p95']])
    behavior=[]
    for group,beh in [('ood_hard','refuse'),('ambiguous','clarify')]:
        ext=read(system/f'data/eval/final/{group}/results.json')['behavior'][beh]
        gen=read(system/f'data/eval/final/llm/{group}/results.json')['behavior'][beh]
        behavior.append([group,ext['correct']/ext['n'],gen['correct']/gen['n'],f"{ext['correct']}/{ext['n']}",f"{gen['correct']}/{gen['n']}"])
    write('behavior.csv',['group','extractive','llm','ext_label','llm_label'],behavior)
    sets=[]
    for name in ['questions','robustness','ood_hard','ambiguous','demo_questions']:
        rows=[json.loads(s) for s in (system/f'data/eval/{name}.jsonl').read_text(encoding='utf-8').splitlines() if s.strip()]
        counts=[sum(x.get('expected_behavior','answer' if x['answerable'] else 'refuse')==b for x in rows) for b in ['answer','refuse','clarify']]
        sets.append([name,len(rows),*counts])
    assert [sum(row[i] for row in sets) for i in [1,2,3,4]]==[99,54,34,11]
    write('datasets.csv',['set','total','answer','refuse','clarify'],sets)
    robust=[]
    for variant in ['bm25','dense','hybrid']:
        path=f'data/eval/final/compare/{variant}/robustness/results.json' if variant!='hybrid' else 'data/eval/final/robustness/results.json'
        report=read(system/path);assert report['n_answerable']==18
        assert report['index_manifest_hash']==base['index_manifest_hash']
        robust.append([variant,*[report['retrieval'][k] for k in ['recall@10','mrr@10','hit@1']]])
    write('robustness.csv',['method','recall','mrr','hit1'],robust)
    tables=ROOT/'tables';tables.mkdir(exist_ok=True)
    f=lambda v:format(v,'.3f').replace('.',',')
    lines=[r'\begin{tabular}{lrrr}\toprule Cấu hình & R@10 & MRR@10 & Hit@1\\\midrule']
    lines += [' & '.join([{'bm25':'BM25','dense':'Dense','hybrid':'Hybrid'}[row[0]],*[f(v) for v in row[1:]]])+r'\\' for row in robust]
    lines += [r'\bottomrule\end{tabular}'];(tables/'robustness.tex').write_text('\n'.join(lines),encoding='utf-8')
    example=[(name,b,d,Fraction(1,60+b)+Fraction(1,60+d)) for name,b,d in [('A',1,3),('B',2,1),('C',3,2)]]
    example.sort(key=lambda x:x[3],reverse=True)
    write('rrf-example.csv',['candidate','bm25_rank','dense_rank','rrf','fused_rank'],[[name,b,d,float(score),rank] for rank,(name,b,d,score) in enumerate(example,1)])
    lines=[r'\begin{tabular}{crrrr}\toprule Ứng viên & Hạng BM25 & Hạng dense & Điểm RRF & Hạng RRF\\\midrule']
    lines += [f'{name} & {b} & {d} & '+format(float(score),'.5f').replace('.',',')+f' & {rank}'+r'\\' for rank,(name,b,d,score) in enumerate(example,1)]
    lines += [r'\bottomrule\end{tabular}'];(tables/'rrf-example.tex').write_text('\n'.join(lines),encoding='utf-8')
    r=read(system/'data/eval/final/llm/robustness/results.json');scores=[]
    for x in r['per_question']:
        if not x['answerable']:continue
        gold={(x['doc_id'],str(z).lower()) for z in x['gold_articles']};cites={(z['doc_id'],str(z['article_no']).lower()) for z in x['citations']}
        scores.append(Fraction(2*len(gold&cites),len(gold)+len(cites)) if cites else Fraction(0))
    assert sum(scores)/len(scores)==Fraction(79,108)
    (ROOT/'data/verified.json').write_text(json.dumps({'source_hashes_verified':len(provenance['source_files']),'same_baseline_and_questions':True,'retrieval_same_extractive_llm':True,'sets_total':[99,54,34,11],'robustness_llm_f1_exact':'79/108','robustness_llm_f1_3dp':'0.731','raw_inference_rerun':False,'result':'passed'},indent=2),encoding='utf-8')
    print('Verified original artifact hashes and chart CSV; no benchmark rerun.')
if __name__=='__main__': main()
