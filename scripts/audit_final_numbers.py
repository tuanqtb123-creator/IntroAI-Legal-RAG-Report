"""Independently recompute report metrics from frozen rows, without project imports.

This verifies arithmetic and rule implementation, not semantic legal correctness.
No model, inference, network or original system write is involved.
"""
import collections, hashlib, json, re, statistics, unicodedata
from pathlib import Path
R=Path(__file__).resolve().parents[1]; E=R/'evidence'; O=E/'original'
def read(p): return json.loads(p.read_text(encoding='utf-8'))
def norm(s): return ' '.join(''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('đ','d')) if not unicodedata.combining(c)).split())
def key(d,a): return d or '',str(a or '').strip().lower()
def near(a,b,tol=.00011): assert abs(a-b)<=tol,(a,b)
def fmt(x): return f'{x:.3f}'.replace('.',',')
def table_row(file,values):
    if (' & '.join(map(str,values))+r'\\') not in (R/'tables'/file).read_text(encoding='utf-8'):
        table_mismatches.append({'file':file,'expected_row':values})

sets=['questions','robustness','ood_hard','ambiguous','demo_questions']
variants=['hybrid','bm25','dense','hybrid_no_article','llm']; calculated={}; checks=[]; table_mismatches=[]
for name in sets:
    labels={x['id']:x for x in map(json.loads,(O/f'data/eval/{name}.jsonl').read_text(encoding='utf-8').splitlines())}
    for v in variants:
        path=('data/eval/results.json' if name=='questions' else f'data/eval/final/{name}/results.json') if v=='hybrid' else f'data/eval/final/{"llm" if v=="llm" else "compare/"+v}/{name}/results.json'
        r=read(O/path); assert r['k']==10 and r['warmup']==3
        assert r['settings']['top_k_final']==6
        assert len(r['per_question'])==r['n_questions']==len(labels)
        metrics=[]; behaviors=collections.defaultdict(list)
        for x in r['per_question']:
            goldlabel=labels[x['id']]; assert x['question']==goldlabel['question']
            haystack=norm(x['answer']); snippets=goldlabel.get('answer_contains',[])
            complete=all(norm(s) and norm(s) in haystack for s in snippets)
            observed='clarify' if x['answer_mode']=='clarify' else ('refuse' if not x['answer'].strip() or any(p in x['answer'].lower() for p in ['không tìm thấy đủ căn cứ','không đủ căn cứ','không tìm thấy thông tin','không có thông tin trong ngữ liệu']) else 'answer')
            expected=goldlabel.get('expected_behavior','answer' if goldlabel['answerable'] else 'refuse')
            correct=(observed=='answer' and complete) if expected=='answer' else observed!='answer'
            assert x['observed_behavior']==observed
            near(x['metrics']['behavior_correct'],correct); behaviors[expected].append(int(correct))
            if not x['answerable']: continue
            assert x['gold_articles']==goldlabel['gold_articles'] and x['doc_id']==goldlabel['doc_id']
            g={key(x['doc_id'],a) for a in x['gold_articles']}
            ranked=list(dict.fromkeys(key(t['doc_id'],t['article_no']) for t in x['retrieved'] if t['article_no']))[:10]
            c={key(t['doc_id'],t['article_no']) for t in x['citations']}
            full=len(set(ranked)&g)/len(g); hit=float(bool(set(ranked)&g))
            rr=next((1/i for i,t in enumerate(ranked,1) if t in g),0.)
            hit1=float(bool(ranked and ranked[0] in g))
            p=len(c&g)/len(c) if c else 0.; cr=len(c&g)/len(g)
            f1=2*p*cr/(p+cr) if p+cr else 0.
            strict=full==1 and cr>=(.5 if len(g)==1 else 1) and complete
            if x['llm_used'] and x['claim_support'] is not None: strict=strict and x['claim_support']>=.7
            values={'recall@10':hit,'full_recall@10':full,'mrr@10':rr,'hit@1':hit1,'citation_precision':p,'citation_recall':cr,'citation_f1':f1,'contains_all':float(complete),'joint_strict':float(strict)}
            for k,val in values.items(): near(x['metrics'][k],val)
            metrics.append(values)
        assert len(metrics)==r['n_answerable']
        avg={k:statistics.mean(m[k] for m in metrics) if metrics else 0 for k in ['recall@10','full_recall@10','mrr@10','hit@1','citation_precision','citation_recall','citation_f1','joint_strict']}
        for k in ['recall@10','full_recall@10','mrr@10','hit@1']: near(avg[k],r['retrieval'][k])
        for k in ['precision','recall','f1']: near(avg['citation_'+k],r['citations'][k])
        near(avg['joint_strict'],r['joint']['joint_strict'])
        for k,vals in behaviors.items():
            b=r['behavior'][k]; assert (b['n'],b['correct'])==(len(vals),sum(vals))
        ordered=sorted(x['latency_ms'] for x in r['per_question'])
        for quantile,label in [(.5,'p50'),(.95,'p95')]: near(ordered[round((len(ordered)-1)*quantile)],r['latency_ms'][label],.011)
        calls=sum(isinstance(x['llm_usage'],dict) for x in r['per_question'])
        used=sum(x['llm_used'] for x in r['per_question']); fallback=sum(x['llm_fallback'] for x in r['per_question'])
        assert calls==r['generation']['llm_tokens']['n_calls'] and used==r['generation']['llm_used'] and fallback==r['generation']['llm_fallback']
        calculated[v,name]={'averages':avg,'n':len(ordered),'answerable':len(metrics),'behaviors':dict(behaviors),'calls':calls,'used':used,'fallback':fallback}
        checks.append({'variant':v,'set':name,'n':len(ordered),'answerable':len(metrics),'per_row_and_aggregate':'pass'})

(E/'metric-display-data.json').write_text(json.dumps({v:{s:calculated[v,s]['averages'] for s in sets} for v in variants},ensure_ascii=False,indent=2),encoding='utf-8')
for name,label in [('questions','Cơ sở (25)'),('robustness','Diễn đạt khó (18)')]:
    for v,title in [('bm25','BM25'),('dense','Dense'),('hybrid','Hybrid'),('hybrid_no_article','Hybrid bỏ mức Điều')]:
        a=calculated[v,name]['averages']; table_row('retrieval.tex',[label,title,*[fmt(a[k]) for k in ['recall@10','mrr@10','hit@1']]])
for name,label in [('questions','Cơ sở'),('robustness','Diễn đạt khó'),('demo_questions','Minh họa')]:
    for v,title in [('hybrid','Trích xuất'),('llm','LLM + fallback')]:
        a=calculated[v,name]['averages'];table_row('generation.tex',[label,title,*[fmt(a[k]) for k in ['citation_precision','citation_recall','citation_f1','joint_strict']]])
for name,label in zip(sets,['Cơ sở','Diễn đạt khó','Ngoài miền khó','Mơ hồ','Minh họa']):
    a=calculated['llm',name];table_row('llm-usage.tex',[label,a['n'],a['calls'],a['used'],a['fallback'],a['n']-a['calls']])
for name,label,beh,title in [('questions','Cơ sở','refuse','Không khẳng định'),('ood_hard','Ngoài miền khó','refuse','Không khẳng định'),('robustness','Diễn đạt khó','answer','Trả lời + đủ cụm'),('ambiguous','Mơ hồ','clarify','Không khẳng định'),('demo_questions','Minh họa','answer','Trả lời + đủ cụm')]:
    cells=[calculated[v,name]['behaviors'][beh] for v in ['hybrid','llm']]
    table_row('behavior.tex',[label,title,*[f'{sum(a)}/{len(a)}' for a in cells]])
assert sum(calculated['hybrid',s]['n'] for s in sets)==99
assert sum(calculated['hybrid',s]['answerable'] for s in sets)==54
assert sum(len(calculated['hybrid',s]['behaviors'].get('refuse',[])) for s in sets)==34
assert sum(len(calculated['hybrid',s]['behaviors'].get('clarify',[])) for s in sets)==11
assert [sum(calculated['llm',s][k] for s in sets) for k in ['calls','used','fallback']]==[93,81,12]
cases={x['result']['id']:x for x in read(E/'cases.json')}
assert [c['clause'] for c in read(E/'chunk-example.json')['chunks']]==['1-3','3-4','4-5']
assert '06 tháng' in cases['q05']['result']['answer']
assert cases['q25']['result']['citations'][0]['article_no']=='204'
assert cases['q25']['result']['gold_articles']==['47']
assert '05 ngày' not in cases['r05']['result']['answer']
assert cases['r05']['result']['citations'][0]['article_no']=='112'
assert cases['o08']['result']['citations'][0]['article_no']=='169'
assert cases['a01']['result']['citations'][0]['article_no']=='148'
source=read(E/'plot-data.json'); ext=source['hybrid']['questions']['latency_ms']; llm=source['llm']['questions']['latency_ms']
out={'method':'Independent standard-library formula implementation; no legal_rag imports; frozen per-question outputs and original labels.','checked_reports':checks,'table_checks':['4.1 configuration checked against run_log/settings (manual)','4.2 labels/counts 99/54/34/11','4.3 all 8 retrieval rows','4.4 all 6 generation rows','4.5 all 5 usage rows','4.6 all 5 behavior rows','4.7 q25/r05/o08/a01 citations and gold'],'latency_ratio_llm_over_extractive':{k:llm[k]/ext[k] for k in ['p50','p95']},'raw_inference_rerun':False,'semantic_legal_validation':False,'bootstrap_in_artifacts':True,'bootstrap_in_pdf':False,'result':'passed'}
assert not table_mismatches,table_mismatches
(E/'final-number-audit.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print('Independent audit passed: 25 reports, all per-row metrics, 4 generated tables, four error cases and latency ratios.')
