"""Recreate R02 tables and derived candidate evidence from pinned saved outputs."""
import hashlib
import json
import statistics
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

R = Path(__file__).resolve().parents[1]
E = R / 'evidence'
O = E / 'original'
d = json.loads((E / 'plot-data.json').read_text(encoding='utf-8'))
display = json.loads((E / 'metric-display-data.json').read_text(encoding='utf-8'))
SNAPSHOT = '92c170ac859d060109e2f183c7263b7edd9daac3'
summary_path = O / 'data/eval/final_report.json'
summary = json.loads(summary_path.read_text(encoding='utf-8'))['comparisons']['candidate']
index_summary = summary['candidate']

def f(x):
    return str(Decimal(str(x)).quantize(Decimal('0.001'), rounding=ROUND_HALF_UP)).replace('.', ',')

def table(name, cols, header, rows):
    (R / 'tables' / name).write_text(
        '\\begin{tabularx}{\\textwidth}{' + cols + '}\n\\toprule\n' + header
        + '\\\\\\midrule\n' + '\n'.join(' & '.join(map(str, row)) + r'\\' for row in rows)
        + '\n\\bottomrule\n\\end{tabularx}\n', encoding='utf-8')

def key(doc, article):
    return doc or '', str(article or '').strip().lower()

def candidate_metrics(result):
    rows = []
    for x in result['per_question']:
        if not x['answerable']:
            continue
        gold = {key(x['doc_id'], a) for a in x['gold_articles']}
        ranked = list(dict.fromkeys(key(t['doc_id'], t['article_no']) for t in x['retrieved'] if t['article_no']))[:10]
        citations = {key(t['doc_id'], t['article_no']) for t in x['citations']}
        precision = len(citations & gold) / len(citations) if citations else 0
        recall = len(citations & gold) / len(gold)
        rows.append({
            'hit@10': float(bool(set(ranked) & gold)),
            'mrr@10': next((1 / i for i, item in enumerate(ranked, 1) if item in gold), 0.0),
            'citation_f1': 2 * precision * recall / (precision + recall) if precision + recall else 0.0,
            'joint_strict': x['metrics']['joint_strict'],
        })
    assert len(rows) == result['n_answerable']
    return {k: statistics.mean(row[k] for row in rows) for k in rows[0]}

candidate = {
    'kind': 'candidate_rebuilt',
    'system_snapshot': SNAPSHOT,
    'original_run_commit': '29224ae8536c7a6df95521e3dc67e47279da2fa0',
    'rescore_commit': '71c4c060b3375c6345a1deb5b7e76e9bc01d9830',
    'source_summary_url': f'https://github.com/Terivn/Ai_Project/blob/{SNAPSHOT}/data/eval/final_report.json',
    'source_summary_sha256_local': hashlib.sha256(summary_path.read_bytes()).hexdigest(),
    'corpus_sha256': index_summary['corpus_sha256'],
    'original_B2_corpus_sha256': summary['verification']['reference']['corpus_sha256'],
    'index_manifest_identity': index_summary['index_manifest_hash'],
    'index_manifest_file_sha256': index_summary['manifest_file_sha256'],
    'index': {'documents': index_summary['n_docs'], 'chunks': index_summary['n_chunks'], 'parents': index_summary['n_parents']},
    'candidate_build_settings': index_summary['config_snapshot'],
    'rounding': 'Calculate from per_question, round once to 3 decimals; p50 ms to nearest integer for display; do not reround aggregate.',
    'sets': {},
}
for s, label in [('questions', 'Dev'), ('robustness', 'Robustness'), ('demo_questions', 'Demo')]:
    path = O / f'data/eval/final/candidate/{s}/results.json'
    raw = json.loads(path.read_text(encoding='utf-8'))
    assert raw['index_manifest_hash'] == candidate['index_manifest_identity']
    assert (raw['index']['chunks'], raw['index']['parents']) == (6981, 1216)
    values = candidate_metrics(raw)
    candidate['sets'][s] = {
        'label': label, 'n_questions': raw['n_questions'], 'n_answerable': raw['n_answerable'],
        'dataset': raw['dataset'], 'settings': raw['settings'],
        'source_path': path.relative_to(O).as_posix(),
        'source_url': f'https://github.com/Terivn/Ai_Project/blob/{SNAPSHOT}/data/eval/final/candidate/{s}/results.json',
        'source_sha256_local': hashlib.sha256(path.read_bytes()).hexdigest(),
        'metrics_full': values,
        'p50_ms_full': raw['latency_ms']['p50'],
        'display': {k: f(v) for k, v in values.items()} | {'p50_ms': round(raw['latency_ms']['p50'])},
    }
(E / 'candidate-rebuilt.json').write_text(json.dumps(candidate, ensure_ascii=False, indent=2), encoding='utf-8')

sets = [('questions', 'Dev (25)'), ('robustness', 'Robustness (18)'), ('demo_questions', 'Demo (11)')]
variants = [('bm25', 'BM25'), ('dense', 'Dense'), ('hybrid', 'Hybrid'), ('hybrid_no_article', 'Hybrid tắt mức Điều')]
retrieval, e2e = [], []
for s, label in sets:
    for v, name in variants:
        a = display[v][s]
        retrieval.append([label, name, *[f(a[k]) for k in ('recall@10', 'full_recall@10', 'mrr@10', 'hit@1')]])
        e2e.append([label, name, f(a['citation_f1']), f(a['joint_strict']), round(d[v][s]['latency_ms']['p50'])])
table('retrieval.tex', 'Ylrrrr', 'Bộ & Cấu hình & Hit@10 & Full Recall@10 & MRR@10 & Hit@1', retrieval)
table('retrieval-e2e.tex', 'Ylrrr', 'Bộ & Cấu hình & Citation F1 & Joint strict & p50 (ms)', e2e)

rows = []
for s, label in [('questions', 'Dev'), ('robustness', 'Robustness'), ('demo_questions', 'Demo')]:
    b, c = display['hybrid'][s], candidate['sets'][s]
    pairs = [(f(b['recall@10']), c['display']['hit@10']), (f(b['mrr@10']), c['display']['mrr@10']),
             (f(b['citation_f1']), c['display']['citation_f1']), (f(b['joint_strict']), c['display']['joint_strict']),
             (round(d['hybrid'][s]['latency_ms']['p50']), c['display']['p50_ms'])]
    rows.append([label, *[f'{left}$\\to${right}' for left, right in pairs]])
table('candidate.tex', r'@{}l*{5}{>{\raggedleft\arraybackslash}X}@{}', 'Bộ & Hit@10 B$\\to$C & MRR B$\\to$C & F1 B$\\to$C & Joint strict B$\\to$C & p50 ms B$\\to$C', rows)

rows = []
for s, label in [('questions', 'Dev'), ('robustness', 'Robustness'), ('demo_questions', 'Demo')]:
    for v, name in [('hybrid', 'Trích xuất'), ('llm', 'LLM + fallback')]:
        a = display[v][s]
        rows.append([label, name, *[f(a[k]) for k in ('citation_precision', 'citation_recall', 'citation_f1', 'joint_strict')]])
table('generation.tex', 'Ylrrrr', 'Bộ & Cấu hình & $P_C$ & $R_C$ & F1 & Joint strict', rows)

rows = []
for s, label in [('questions', 'Dev'), ('robustness', 'Robustness'), ('ood_hard', 'Ngoài miền khó'), ('ambiguous', 'Mơ hồ'), ('demo_questions', 'Demo')]:
    r = d['llm'][s]; g = r['generation']
    rows.append([label, r['n_questions'], g['llm_tokens']['n_calls'], g['llm_used'], g['llm_fallback'], r['n_questions'] - g['llm_tokens']['n_calls']])
table('llm-usage.tex', 'Yrrrrr', 'Bộ & Tổng & Số câu có gọi & Mode LLM cuối & Fallback & Không gọi', rows)

ci_rows = []
for s, label, v, name in [('questions', 'Dev (25)', 'hybrid', 'Extractive'), ('robustness', 'Robustness (18)', 'hybrid', 'Extractive'), ('robustness', 'Robustness (18)', 'llm', 'LLM'), ('demo_questions', 'Demo (11)', 'hybrid', 'Extractive')]:
    source = O / ('data/eval/results.json' if s == 'questions' and v == 'hybrid' else f'data/eval/final/{"llm/" if v == "llm" else ""}{s}/results.json')
    raw = json.loads(source.read_text(encoding='utf-8'))
    low, high = raw['ci95']['joint_strict']
    ci_rows.append([label, name, f(display[v][s]['joint_strict']), f'[{f(low)}; {f(high)}]'])
table('ci.tex', 'Ylrr', 'Bộ & Cấu hình & Joint strict & CI 95\\%', ci_rows)

rows = []
for s, label, beh in [('questions', 'Dev', 'refuse'), ('ood_hard', 'Ngoài miền khó', 'refuse'), ('robustness', 'Robustness', 'answer'), ('ambiguous', 'Mơ hồ', 'clarify'), ('demo_questions', 'Demo (answer)', 'answer'), ('demo_questions', 'Demo (refuse)', 'refuse'), ('demo_questions', 'Demo (clarify)', 'clarify')]:
    cells = [d[v][s]['behavior'][beh] for v in ('hybrid', 'llm')]
    title = 'Trả lời + đủ cụm' if beh == 'answer' else 'Không khẳng định'
    rows.append([label, title, *[f'{a["correct"]}/{a["n"]}' for a in cells]])
table('behavior.tex', 'YYrr', 'Bộ & Tiêu chí hành vi & Trích xuất & LLM', rows)
table('ood-split.tex', 'Yrrrl', 'Nhóm kỳ vọng từ chối & n & Không khẳng định & Vẫn khẳng định & Mode cuối', [
    ['o01--o21 (phiên bản, ngoài corpus, thiếu dữ kiện)', 21, 21, 0, 'LLM'],
    ['o22--o27 (nêu số Điều, thuộc tính không có)', 6, 0, 6, 'article-lookup'],
    ['Tổng', 27, 21, 6, 'hỗn hợp'],
])

mapping = json.loads((E / 'mapping.json').read_text(encoding='utf-8'))
mapping.update({
    'tables/retrieval.tex': 'metric-display-data.json; 12 baseline variant/set rows; n_answerable 25/18/11',
    'tables/retrieval-e2e.tex': 'metric-display-data.json citation_f1/joint_strict; plot-data.json latency_ms.p50 on all 30/18/14 questions',
    'tables/candidate.tex': 'candidate-rebuilt.json, candidate results at pinned snapshot; distinct from original B2',
    'tables/ci.tex': 'ci95.joint_strict in pinned raw results, bootstrap seed 13, 1000 resamples',
    'bootstrap': 'Four ci95.joint_strict rows included in R02 PDF; pinned raw results; n_resamples=1000, seed=13',
    'tables/ood-split.tex': 'llm/ood_hard/results.json per_question by ID, mode, observed_behavior',
    'tables/generation.tex': 'metric-display-data.json; macro citation and joint_strict, 25/18/11 answerable',
    'tables/llm-usage.tex': 'plot-data.json generation.llm_tokens.n_calls, llm_used, llm_fallback; skipped = n - calls',
    'tables/behavior.tex': 'plot-data.json behavior by expected label; Demo answer/refuse/clarify separate',
    'figures/retrieval-comparison.pdf': 'metric-display-data.json; Dev/Robustness/Demo, BM25/Dense/Hybrid, Hit@1/MRR/Full Recall@10',
    'figures/generation-comparison.pdf': 'metric-display-data.json quality; plot-data.json latency; dot p50/p95 on log seconds',
    'figures/behavior-comparison.pdf': 'plot-data.json; three refuse/clarify groups, old-rule nonassertion with n/N',
    'error_cases_extra': 'cases-extra.json from pinned o22-o27, r08, q21/q22 saved rows',
})
(E / 'mapping.json').write_text(json.dumps(mapping, ensure_ascii=False, indent=2), encoding='utf-8')
print('Generated 8 R02 tables, candidate evidence and source mapping')
