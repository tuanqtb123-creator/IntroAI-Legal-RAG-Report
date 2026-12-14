"""Recreate quantitative figures from verified, persisted evaluation summaries."""
import argparse, json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
d=json.loads((ROOT/'evidence/plot-data.json').read_text(encoding='utf-8'))
display=json.loads((ROOT/'evidence/metric-display-data.json').read_text(encoding='utf-8'))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
colors=['#173b5e','#79848c','#bd6a2e']
parser=argparse.ArgumentParser()
parser.add_argument('--generation-only',action='store_true',help='Preserve existing retrieval/behavior figures.')
parser.add_argument('--retrieval-only',action='store_true',help='Regenerate only the retrieval comparison figure.')
args=parser.parse_args()
def save(fig,name):
    if (not args.generation_only and not args.retrieval_only) or (args.generation_only and name=='generation-comparison.pdf') or (args.retrieval_only and name=='retrieval-comparison.pdf'):
        fig.savefig(ROOT/'figures'/name,bbox_inches='tight')
    plt.close(fig)

# R04: preserve all 27 values and the data source; lay out the panels vertically.
fig, axs = plt.subplots(3, 1, figsize=(6.15, 7.15), sharey=True)
x = np.arange(3)
w = .25
for ax, (s, label) in zip(axs, [('questions','Dev (25)'), ('robustness','Robustness (18)'), ('demo_questions','Demo (11)')]):
    for j, v in enumerate(['bm25','dense','hybrid']):
        r = display[v][s]
        vals = [r['hit@1'], r['mrr@10'], r['full_recall@10']]
        bars = ax.bar(x+(j-1)*w, vals, w*.94, label=['BM25','Dense','Hybrid'][j], color=colors[j], hatch=['','//','..'][j], edgecolor='white', linewidth=.4)
        for bar, val in zip(bars, vals):
            ax.annotate(f'{val:.3f}'.replace('.',','), (bar.get_x()+bar.get_width()/2, val), xytext=(0,3), textcoords='offset points', ha='center', va='bottom', fontsize=9, clip_on=False)
    ax.set_xticks(x, ['Hit@1','MRR','Full Recall@10'])
    ax.set_ylim(0, 1.13)
    ax.set_yticks([0,.2,.4,.6,.8,1])
    ax.yaxis.set_major_formatter(FuncFormatter(lambda a,_: f'{a:.1f}'.replace('.',',')))
    ax.set_title(label, loc='left', fontsize=11, fontweight='semibold', pad=5)
    ax.grid(axis='y', alpha=.17)
    ax.set_axisbelow(True)
    ax.set_ylabel('Điểm (0–1)', fontsize=9)
handles, labels = axs[0].get_legend_handles_labels()
fig.legend(handles, labels, ncol=3, loc='upper center', bbox_to_anchor=(.5,.995), frameon=False, fontsize=10)
fig.subplots_adjust(left=.12, right=.98, bottom=.055, top=.92, hspace=.65)
if not args.generation_only:
    fig.savefig(ROOT/'figures'/'retrieval-comparison.pdf', bbox_inches='tight', pad_inches=.04)
plt.close(fig)

fig,axs=plt.subplots(1,2,figsize=(7,3.0),gridspec_kw={'width_ratios':[1.1,1]})
x=np.arange(2)
for j,v in enumerate(['hybrid','llm']):
    r=display[v]['questions']; b=axs[0].bar(x+(j-.5)*.33,[r['citation_f1'],r['joint_strict']],.33,color=colors[j],hatch=['','//'][j],label=['Extractive','LLM + fallback'][j]); axs[0].bar_label(b,labels=[f'{z.get_height():.3f}'.replace('.',',') for z in b],padding=3,fontsize=8)
axs[0].set_xticks(x,['Citation F1','Joint strict']); axs[0].set_ylim(0,1.15); axs[0].set_ylabel('Điểm, 25 câu có đáp án'); axs[0].legend(frameon=False,fontsize=8,loc='lower left',bbox_to_anchor=(-.04,1.03),ncol=2)
for j,v in enumerate(['hybrid','llm']):
    r=d[v]['questions']['latency_ms']; values=[r['p50']/1000,r['p95']/1000]
    positions=x+(j-.5)*.16
    axs[1].scatter(positions,values,color=colors[j],marker=['o','s'][j],s=48)
    for position,value in zip(positions,values):
        axs[1].annotate(f'{value:.3f}'.replace('.',','),(position,value),xytext=(0,7),textcoords='offset points',ha='center',fontsize=8)
axs[1].set_xticks(x,['p50','p95']); axs[1].set_xlim(-.4,1.4)
axs[1].set_yscale('log'); axs[1].set_ylim(.09,100)
axs[1].set_yticks([.1,1,10,100],['0,1','1','10','100']); axs[1].grid(axis='y',which='major',alpha=.25)
axs[1].set_ylabel('Độ trễ tổng (giây), 30 câu\nTrục logarit (cơ số 10)'); fig.tight_layout(w_pad=2)
save(fig,'generation-comparison.pdf')

fig,ax=plt.subplots(figsize=(6.5,3.1)); labels=['Dev: từ chối\n(n=5)','Ngoài miền khó\n(n=27)','Mơ hồ\n(n=10)']; x=np.arange(3)
for j,v in enumerate(['hybrid','llm']):
    cells=[d[v]['questions']['behavior']['refuse'],d[v]['ood_hard']['behavior']['refuse'],d[v]['ambiguous']['behavior']['clarify']]
    b=ax.bar(x+(j-.5)*.32,[z['accuracy'] for z in cells],.32,color=colors[j],hatch=['','//'][j],label=['Extractive','LLM + fallback'][j])
    ax.bar_label(b,labels=[f"{z['correct']}/{z['n']}" for z in cells],padding=3,fontsize=9)
ax.set_xticks(x,labels); ax.set_ylim(0,1.17); ax.yaxis.set_major_formatter(FuncFormatter(lambda value,_:f'{value:.1f}'.replace('.',','))); ax.set_ylabel('Tỷ lệ không khẳng định theo quy tắc cũ'); ax.legend(frameon=False,ncol=2,loc='upper center',fontsize=9)
save(fig,'behavior-comparison.pdf')
print('Created generation figure only' if args.generation_only else 'Created 3 vector figures from verified evidence')
