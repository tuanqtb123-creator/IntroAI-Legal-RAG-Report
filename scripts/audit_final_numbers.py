"""Independently recompute report metrics from frozen rows, without project imports.

This verifies arithmetic and rule implementation, not semantic legal correctness.
No model, inference, network or original system write is involved.
"""
import collections, hashlib, json, re, statistics, unicodedata
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
R=Path(__file__).resolve().parents[1]; E=R/'evidence'; O=E/'original'
def read(p): return json.loads(p.read_text(encoding='utf-8'))
def norm(s): return ' '.join(''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('đ','d')) if not unicodedata.combining(c)).split())
def key(d,a): return d or '',str(a or '').strip().lower()
def near(a,b,tol=.00011): assert abs(a-b)<=tol,(a,b)
def fmt(x): return str(Decimal(str(x)).quantize(Decimal('0.001'),rounding=ROUND_HALF_UP)).replace('.',',')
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
plot=read(E/'plot-data.json')
for name,label in [('questions','Dev (25)'),('robustness','Robustness (18)'),('demo_questions','Demo (11)')]:
    for v,title in [('bm25','BM25'),('dense','Dense'),('hybrid','Hybrid'),('hybrid_no_article','Hybrid tắt mức Điều')]:
        a=calculated[v,name]['averages']; table_row('retrieval.tex',[label,title,*[fmt(a[k]) for k in ['recall@10','full_recall@10','mrr@10','hit@1']]])
        table_row('retrieval-e2e.tex',[label,title,fmt(a['citation_f1']),fmt(a['joint_strict']),round(plot[v][name]['latency_ms']['p50'])])
for name,label in [('questions','Dev'),('robustness','Robustness'),('demo_questions','Demo')]:
    for v,title in [('hybrid','Trích xuất'),('llm','LLM + fallback')]:
        a=calculated[v,name]['averages'];table_row('generation.tex',[label,title,*[fmt(a[k]) for k in ['citation_precision','citation_recall','citation_f1','joint_strict']]])
for name,label in zip(sets,['Dev','Robustness','Ngoài miền khó','Mơ hồ','Demo']):
    a=calculated['llm',name];table_row('llm-usage.tex',[label,a['n'],a['calls'],a['used'],a['fallback'],a['n']-a['calls']])
for name,label,beh,title in [('questions','Dev','refuse','Không khẳng định'),('ood_hard','Ngoài miền khó','refuse','Không khẳng định'),('robustness','Robustness','answer','Trả lời + đủ cụm'),('ambiguous','Mơ hồ','clarify','Không khẳng định'),('demo_questions','Demo (answer)','answer','Trả lời + đủ cụm'),('demo_questions','Demo (refuse)','refuse','Không khẳng định'),('demo_questions','Demo (clarify)','clarify','Không khẳng định')]:
    cells=[calculated[v,name]['behaviors'][beh] for v in ['hybrid','llm']]
    table_row('behavior.tex',[label,title,*[f'{sum(a)}/{len(a)}' for a in cells]])
candidate=read(E/'candidate-rebuilt.json')
assert candidate['kind']=='candidate_rebuilt' and candidate['system_snapshot']=='92c170ac859d060109e2f183c7263b7edd9daac3'
assert candidate['corpus_sha256']!=candidate['original_B2_corpus_sha256']
assert candidate['index']=={'documents':7,'chunks':6981,'parents':1216}
summary_path=O/'data/eval/final_report.json';summary=read(summary_path)['comparisons']['candidate']
assert hashlib.sha256(summary_path.read_bytes()).hexdigest()==candidate['source_summary_sha256_local']
assert summary['candidate']['corpus_sha256']==candidate['corpus_sha256']
assert summary['verification']['reference']['corpus_sha256']==candidate['original_B2_corpus_sha256']
assert summary['candidate']['config_snapshot']==candidate['candidate_build_settings']
for name,label in [('questions','Dev'),('robustness','Robustness'),('demo_questions','Demo')]:
    path=O/f'data/eval/final/candidate/{name}/results.json';raw=read(path);item=candidate['sets'][name]
    assert hashlib.sha256(path.read_bytes()).hexdigest()==item['source_sha256_local']
    assert raw['index_manifest_hash']==candidate['index_manifest_identity'] and raw['dataset']==item['dataset'] and raw['settings']==item['settings']
    assert (raw['n_questions'],raw['n_answerable'])==(item['n_questions'],item['n_answerable'])
    rows=[]
    for x in raw['per_question']:
        if not x['answerable']:continue
        g={key(x['doc_id'],a) for a in x['gold_articles']}
        ranked=list(dict.fromkeys(key(t['doc_id'],t['article_no']) for t in x['retrieved'] if t['article_no']))[:10]
        c={key(t['doc_id'],t['article_no']) for t in x['citations']}
        p=len(c&g)/len(c) if c else 0.;r=len(c&g)/len(g)
        values={'hit@10':float(bool(set(ranked)&g)),'mrr@10':next((1/i for i,t in enumerate(ranked,1) if t in g),0.),'citation_f1':2*p*r/(p+r) if p+r else 0.,'joint_strict':x['metrics']['joint_strict']}
        for k,v in values.items():near(v,x['metrics']['recall@10' if k=='hit@10' else k])
        rows.append(values)
    assert len(rows)==raw['n_answerable']
    avg={k:statistics.mean(x[k] for x in rows) for k in rows[0]}
    for k,v in avg.items():near(v,item['metrics_full'][k],1e-12);assert fmt(v)==item['display'][k]
    near(raw['latency_ms']['p50'],item['p50_ms_full'],1e-12)
    b=calculated['hybrid',name]['averages'];pairs=[(fmt(b['recall@10']),fmt(avg['hit@10'])),(fmt(b['mrr@10']),fmt(avg['mrr@10'])),(fmt(b['citation_f1']),fmt(avg['citation_f1'])),(fmt(b['joint_strict']),fmt(avg['joint_strict'])),(round(plot['hybrid'][name]['latency_ms']['p50']),round(raw['latency_ms']['p50']))]
    table_row('candidate.tex',[label,*[f'{a}$\\to${z}' for a,z in pairs]])
assert candidate['sets']['robustness']['display']['mrr@10']=='0,856' and candidate['sets']['robustness']['display']['citation_f1']=='0,481'
assert fmt(calculated['bm25','demo_questions']['averages']['citation_f1'])=='0,848'
for name,label,variant,title in [('questions','Dev (25)','hybrid','Extractive'),('robustness','Robustness (18)','hybrid','Extractive'),('robustness','Robustness (18)','llm','LLM'),('demo_questions','Demo (11)','hybrid','Extractive')]:
    path=O/('data/eval/results.json' if name=='questions' and variant=='hybrid' else f'data/eval/final/{"llm/" if variant=="llm" else ""}{name}/results.json')
    raw=read(path);lo,hi=raw['ci95']['joint_strict']
    table_row('ci.tex',[label,title,fmt(calculated[variant,name]['averages']['joint_strict']),f'[{fmt(lo)}; {fmt(hi)}]'])
ood_path=O/'data/eval/final/llm/ood_hard/results.json';ood=read(ood_path)
groups=[ood['per_question'][:21],ood['per_question'][21:]]
assert [[x['id'] for x in group] for group in groups]==[[f'o{i:02d}' for i in range(1,22)],[f'o{i:02d}' for i in range(22,28)]]
assert all(x['answer_mode'].startswith('llm:') and x['observed_behavior']!='answer' for x in groups[0])
assert all(x['answer_mode']=='article-lookup' and x['observed_behavior']=='answer' and x['confidence']==.92 for x in groups[1])
for row in [['o01--o21 (phiên bản, ngoài corpus, thiếu dữ kiện)',21,21,0,'LLM'],['o22--o27 (nêu số Điều, thuộc tính không có)',6,0,6,'article-lookup'],['Tổng',27,21,6,'hỗn hợp']]:table_row('ood-split.tex',row)
for file,n in [('retrieval.tex',12),('retrieval-e2e.tex',12),('candidate.tex',3),('generation.tex',6),('llm-usage.tex',5),('ci.tex',4),('behavior.tex',7),('ood-split.tex',3)]:
    assert len([line for line in (R/'tables'/file).read_text(encoding='utf-8').splitlines() if line.endswith(r'\\')])==n,(file,n)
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
case_sources={
    'ood_hard':O/'data/eval/final/llm/ood_hard/results.json',
    'robustness':O/'data/eval/final/robustness/results.json',
    'questions':O/'data/eval/results.json',
}
case_ids={'ood_hard':[f'o{i:02d}' for i in range(22,28)],'robustness':['r08'],'questions':['q21','q22']}
extra={'system_snapshot':'92c170ac859d060109e2f183c7263b7edd9daac3','original_run_commit':'29224ae8536c7a6df95521e3dc67e47279da2fa0','rescore_commit':'71c4c060b3375c6345a1deb5b7e76e9bc01d9830','cases':[],'sources':{}}
for group,path in case_sources.items():
    raw=read(path);by_id={x['id']:x for x in raw['per_question']}
    rel=path.relative_to(O).as_posix()
    extra['sources'][group]={'path':rel,'url':'https://github.com/Terivn/Ai_Project/blob/92c170ac859d060109e2f183c7263b7edd9daac3/'+rel,'sha256_local':hashlib.sha256(path.read_bytes()).hexdigest()}
    for id in case_ids[group]:
        x=by_id[id]
        extra['cases'].append({'id':id,'source_group':group,'question':x['question'],'expected_behavior':x['expected_behavior'],'gold_articles':x['gold_articles'],'doc_id':x['doc_id'],'retrieved':x['retrieved'],'answer':x['answer'],'citations':x['citations'],'answer_mode':x['answer_mode'],'confidence':x['confidence'],'evidence_sufficient':x['evidence_sufficient'],'metrics':x['metrics'],'observed_behavior':x['observed_behavior']})
by_extra={x['id']:x for x in extra['cases']}
assert len(by_extra)==9
assert all(by_extra[f'o{i:02d}']['answer_mode']=='article-lookup' and by_extra[f'o{i:02d}']['metrics']['behavior_correct']==0 for i in range(22,28))
assert by_extra['r08']['gold_articles']==['75','113'] and [x['article_no'] for x in by_extra['r08']['citations']]==['47']
assert [(by_extra[q]['gold_articles'],by_extra[q]['metrics']['citation_f1'],by_extra[q]['metrics']['joint_strict']) for q in ['q21','q22']]==[(['66','99'],.6667,0.),(['68','100'],.6667,0.)]
(E/'cases-extra.json').write_text(json.dumps(extra,ensure_ascii=False,indent=2),encoding='utf-8')
source=read(E/'plot-data.json'); ext=source['hybrid']['questions']['latency_ms']; llm=source['llm']['questions']['latency_ms']
out={'method':'Independent standard-library formula implementation; no legal_rag imports; frozen per-question outputs and original labels.','checked_reports':checks,'table_checks':['4.1 configuration checked against run_log/settings (manual)','4.2 labels/counts 99/54/34/11','4.3 all 12 retrieval and 12 e2e rows','candidate rebuilt 3 rows, separately from original B2','4.4 all 6 generation rows','4 CI95 rows','4.5 all 5 usage rows','4.6 all 7 behavior rows','OOD route split 21+6','4.7 four original cases plus o22-o27, r08, q21/q22'],'latency_ratio_llm_over_extractive':{k:llm[k]/ext[k] for k in ['p50','p95']},'raw_inference_rerun':False,'semantic_legal_validation':False,'bootstrap_in_artifacts':True,'bootstrap_in_pdf':True,'result':'passed'}
assert not table_mismatches,table_mismatches
(E/'final-number-audit.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print('Independent audit passed: 25 baseline reports, 3 candidate reports, 8 tables, CI, OOD split, extra cases and latency ratios.')
