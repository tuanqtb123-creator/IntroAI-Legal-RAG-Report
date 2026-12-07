import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]; d=json.loads((R/'evidence/plot-data.json').read_text(encoding='utf-8'))
display=json.loads((R/'evidence/metric-display-data.json').read_text(encoding='utf-8'))
def f(x):return f'{x:.3f}'.replace('.',',')
def table(name,cols,header,rows):
    (R/'tables'/name).write_text('\\begin{tabularx}{\\textwidth}{'+cols+'}\n\\toprule\n'+header+'\\\\\\midrule\n'+'\n'.join(' & '.join(map(str,row))+r'\\' for row in rows)+'\n\\bottomrule\n\\end{tabularx}\n',encoding='utf-8')
rows=[]
for s,label in [('questions','Cơ sở (25)'),('robustness','Diễn đạt khó (18)')]:
    for v,n in [('bm25','BM25'),('dense','Dense'),('hybrid','Hybrid'),('hybrid_no_article','Hybrid bỏ mức Điều')]:
        a=display[v][s]; rows.append([label,n,f(a['recall@10']),f(a['mrr@10']),f(a['hit@1'])])
table('retrieval.tex','Ylrrr','Bộ (có đáp án) & Cấu hình & R@10 & MRR@10 & Hit@1',rows)
rows=[]
for s,label in [('questions','Cơ sở'),('robustness','Diễn đạt khó'),('demo_questions','Minh họa')]:
    for v,n in [('hybrid','Trích xuất'),('llm','LLM + fallback')]:
        a=display[v][s]; rows.append([label,n,f(a['citation_precision']),f(a['citation_recall']),f(a['citation_f1']),f(a['joint_strict'])])
table('generation.tex','Ylrrrr','Bộ & Cấu hình & $P_C$ & $R_C$ & F1 & Joint',rows)
rows=[]
for s,label in [('questions','Cơ sở'),('robustness','Diễn đạt khó'),('ood_hard','Ngoài miền khó'),('ambiguous','Mơ hồ'),('demo_questions','Minh họa')]:
    r=d['llm'][s];g=r['generation'];rows.append([label,r['n_questions'],g['llm_tokens']['n_calls'],g['llm_used'],g['llm_fallback'],r['n_questions']-g['llm_tokens']['n_calls']])
table('llm-usage.tex','Yrrrrr','Bộ & Tổng & Gọi & Dùng LLM & Fallback & Bỏ gọi',rows)
rows=[]
for s,label,beh in [('questions','Cơ sở','refuse'),('ood_hard','Ngoài miền khó','refuse'),('robustness','Diễn đạt khó','answer'),('ambiguous','Mơ hồ','clarify'),('demo_questions','Minh họa','answer')]:
    b=d['hybrid'][s]['behavior'][beh];c=d['llm'][s]['behavior'][beh];rows.append([label,{'answer':'Trả lời + đủ cụm','refuse':'Không khẳng định','clarify':'Không khẳng định'}[beh],f"{b['correct']}/{b['n']}",f"{c['correct']}/{c['n']}"])
table('behavior.tex','YYrr','Bộ & Tiêu chí hành vi & Trích xuất & LLM',rows)
mapping={'figures/retrieval-comparison.pdf':'plot-data.json: bm25,dense,hybrid/questions/retrieval','figures/generation-comparison.pdf':'plot-data.json: hybrid,llm/questions/{citations,joint,latency_ms}','figures/behavior-comparison.pdf':'plot-data.json: hybrid,llm/{questions,ood_hard,ambiguous}/behavior','tables/retrieval.tex':'8 variant/set combinations, answerable denominator','tables/generation.tex':'hybrid,llm on questions(25),robustness(18),demo_questions(11); macro citation and joint','tables/llm-usage.tex':'generation.llm_tokens.n_calls, llm_used, llm_fallback; skipped = n - calls','tables/behavior.tex':'behavior.*.{correct,n}, rescore criteria','tables/corpus.tex':'original/data/eval/results.json:index.docs counts; 1216 article keys from baseline chunks; article 139 excerpt in chunk-example.json','figures/ui-home.png':'Existing real UI image; screenshot provenance in provenance.json','figures/chunk-parent.tex':'chunk-example.json, actual baseline article 139; abbreviated','error_cases':'cases.json, four cases q25,r05,o08,a01, hybrid baseline','worked_example':'cases.json, questions q05, stored answer excerpt'}
mapping.update({'figures/ui-q05.png':'ui-q05/response.json and capture.json; actual app, BM25/extractive k=6; two screenshot regions, source marker unchanged','tables/generation.tex':'metric-display-data.json: full-precision recomputation from frozen citations/gold; 3 decimals once; LLM robustness F1 0.731481... -> 0.731','tables/retrieval.tex':'metric-display-data.json: full-precision recalculation from original per-question retrieved/gold lists','worked_example':'cases.json q05; [1] displayed as [S1] in prose only; raw output unchanged','bootstrap':'original results ci95; metrics.py bootstrap_ci(n_resamples=1000, alpha=.05, seed=13); omitted from PDF because not used in analysis'})
(R/'evidence/mapping.json').write_text(json.dumps(mapping,ensure_ascii=False,indent=2),encoding='utf-8')
print('Generated 4 tables and source mapping')
