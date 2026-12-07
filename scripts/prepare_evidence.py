"""Read existing artifacts only. Never run retrieval, models, training or paid APIs."""
import argparse, collections, hashlib, json, shutil, subprocess, sys
from pathlib import Path

HERE=Path(__file__).resolve().parents[1]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return json.loads(p.read_text(encoding='utf-8'))
def lines(p): return [json.loads(x) for x in p.read_text(encoding='utf-8').splitlines() if x.strip()]
def run(project):
    sys.path.insert(0,str(project)); sys.dont_write_bytecode=True
    from legal_rag.eval.metrics import QuestionResult,score_behavior,citation_scores,article_key,joint_strict,recall_at_k,full_recall_at_k,reciprocal_rank,hit_at_1,aggregate
    e=HERE/'evidence'; (e/'original').mkdir(parents=True,exist_ok=True)
    inputs=['data/eval/final_report.json','data/eval/final_report.md','data/eval/slide_table.md','data/eval/results.json','data/index/manifest.json','data/index/embeddings_meta.json','docs/BASELINE.md','docs/demo/UI_TEST_CHECKLIST.md','docs/experiments/W1-B1-CHUNK-AUDIT.md','data/eval/final/run_log/cau_hinh.txt','data/eval/final/run_log/moi_truong.txt']
    for folder in ['legal_rag/eval','legal_rag/generate']:
        inputs += [p.relative_to(project).as_posix() for p in (project/folder).glob('*.py')]
    inputs+=['legal_rag/config.py','legal_rag/index/retriever.py','legal_rag/index/rerank.py','scripts/run_final_eval.py']
    sets=['questions','robustness','ood_hard','ambiguous','demo_questions']
    reports={}; inventory=[]; checks=[]
    for s in sets:
        inputs.append('data/eval/'+s+'.jsonl')
        for variant in ['hybrid','bm25','dense','hybrid_no_article','llm']:
            path=('data/eval/results.json' if s=='questions' else f'data/eval/final/{s}/results.json') if variant=='hybrid' else f'data/eval/final/{"llm" if variant=="llm" else "compare/"+variant}/{s if variant!="llm" else s}/results.json'
            inputs.append(path); r=read(project/path); reports[(variant,s)]=r
            assert r['k']==10 and r['warmup']==3
            assert r['n_questions']==len(r['per_question'])
            assert r['index']['chunks']==3281 and r['index']['dense']
            assert r['index_manifest_hash']==read(project/'data/eval/results.json')['index_manifest_hash']
            assert r['dataset']['sha256']==read(project/('data/eval/results.json' if s=='questions' else f'data/eval/final/{s}/results.json'))['dataset']['sha256']
            for x in r['per_question']:
                rr=score_behavior(QuestionResult.from_dict(x)); assert rr.metrics['behavior_correct']==x['metrics']['behavior_correct']
                if x['answerable']:
                    gold={article_key(x['doc_id'],a) for a in x['gold_articles']}; ranked=[article_key(z['doc_id'],z['article_no']) for z in x['retrieved']]
                    cites=[article_key(z['doc_id'],z['article_no']) for z in x['citations']]
                    cp,cr,cf=citation_scores(cites,gold)
                    for key,val in [('citation_precision',cp),('citation_recall',cr),('citation_f1',cf),('recall@10',recall_at_k(ranked,gold,10)),('full_recall@10',full_recall_at_k(ranked,gold,10)),('mrr@10',reciprocal_rank(ranked,gold,10)),('hit@1',hit_at_1(ranked,gold))]:
                        assert abs(x['metrics'][key]-val)<0.00011,(variant,s,x['id'],key)
                    js=joint_strict(x['metrics']['full_recall@10'],cr,len(gold),x['metrics']['contains_all'],x.get('claim_support') if x['llm_used'] else None)
                    assert js==x['metrics']['joint_strict']
            recalculated=aggregate([QuestionResult.from_dict(x) for x in r['per_question']],k=10)
            def compare(a,b,path=''):
                if isinstance(a,dict):
                    for kk in a: compare(a[kk],b[kk],path+'/'+kk)
                elif isinstance(a,(int,float)) and not isinstance(a,bool):
                    assert abs(a-b)<(.021 if 'latency' in path or 'ms' in path else .00011),(variant,s,path,a,b)
                else: assert a==b,(variant,s,path,a,b)
            for block in ['retrieval','citations','joint','behavior','answers','latency_ms','generation','claims']:
                compare(recalculated[block],r[block],block)
            if variant=='llm':
                assert all(a['retrieved']==b['retrieved'] for a,b in zip(r['per_question'],reports[('hybrid',s)]['per_question']))
            checks.append({'variant':variant,'set':s,'per_question_metrics_verified':True,'retrieval_identical_to_extractive':True if variant=='llm' else None})
    for name in sorted(set(inputs)):
        p=project/name; dest=e/'original'/name; dest.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(p,dest)
        inventory.append({'path':name,'sha256_local_file':sha(p),'size':p.stat().st_size})
    # Select exact persisted cases, including source labels.
    examples=[]
    for s,qid in [('questions','q05'),('questions','q25'),('robustness','r05'),('ood_hard','o08'),('ambiguous','a01')]:
        rr=next(x for x in reports[('hybrid',s)]['per_question'] if x['id']==qid)
        gold=next(x for x in lines(project/f'data/eval/{s}.jsonl') if x['id']==qid)
        examples.append({'set':s,'label':gold,'result':rr})
    chunks=lines(project/'data/index/chunks.jsonl'); parents=lines(project/'data/index/parents.jsonl')
    sample={'chunks':[x for x in chunks if x['doc_id']=='bo-luat-lao-dong-2019' and x['article_no']=='139'],'parent':next(x for x in parents if x['doc_id']=='bo-luat-lao-dong-2019' and x['article_no']=='139')}
    (e/'chunk-example.json').write_text(json.dumps(sample,ensure_ascii=False,indent=2),encoding='utf-8')
    (e/'cases.json').write_text(json.dumps(examples,ensure_ascii=False,indent=2),encoding='utf-8')
    summary={v:{s:{k:r[k] for k in ['n_questions','n_answerable','retrieval','citations','answers','joint','behavior','latency_ms','generation','claims','settings']} for (vv,s),r in reports.items() if vv==v} for v in ['hybrid','bm25','dense','hybrid_no_article','llm']}
    (e/'plot-data.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    final=read(project/'data/eval/final_report.json')
    for s in sets:
        assert final['sets'][s]['retrieval']==reports[('hybrid',s)]['retrieval'] or reports[('hybrid',s)]['n_answerable']==0
        assert final['sets'][s]['behavior']==reports[('hybrid',s)]['behavior']
    provenance={'system_checkout':subprocess.check_output(['git','-c','safe.directory='+project.as_posix(),'-C',str(project),'rev-parse','HEAD'],text=True).strip(),'original_run':final['snapshot'],'rescore':final['rescored'],'checks':checks,'files':inventory,'selection':'Baseline only. B2 rebuilt differs from original B2; excluded from quantitative tables. No inference rerun.','screenshot':{'path':'docs/demo/ui-home.png','sha256':sha(project/'docs/demo/ui-home.png'),'scope':'Existing real home screenshot; no answer shown; not evidence of final benchmark outputs.'}}
    (e/'provenance.json').write_text(json.dumps(provenance,ensure_ascii=False,indent=2),encoding='utf-8')
    (HERE/'figures').mkdir(exist_ok=True)
    shutil.copy2(project/'docs/demo/ui-home.png',HERE/'figures/ui-home.png')
    print('Verified 25 reports; copied selected artifacts and scoring code; no inference run.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--project',type=Path,required=True); run(parser.parse_args().project.resolve())
