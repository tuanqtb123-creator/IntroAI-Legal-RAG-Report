"""Recreate quantitative figures from verified, persisted evaluation summaries."""
import argparse, json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
d=json.loads((ROOT/'evidence/plot-data.json').read_text(encoding='utf-8'))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
colors=['#173b5e','#79848c','#bd6a2e']
parser=argparse.ArgumentParser()
parser.add_argument('--generation-only',action='store_true',help='Preserve existing retrieval/behavior figures.')
args=parser.parse_args()
def save(fig,name):
    if not args.generation_only or name=='generation-comparison.pdf':
        fig.savefig(ROOT/'figures'/name,bbox_inches='tight')
    plt.close(fig)

fig,ax=plt.subplots(figsize=(6.5,3.0)); x=np.arange(3); w=.24
for j,v in enumerate(['bm25','dense','hybrid']):
    r=d[v]['questions']; vals=[r['retrieval']['recall@10'],r['retrieval']['mrr@10'],r['retrieval']['hit@1']]
    b=ax.bar(x+(j-1)*w,vals,w,label=['BM25','Dense','Hybrid'][j],color=colors[j],hatch=['','//','..'][j])
    ax.bar_label(b,fmt='%.3f',padding=3,fontsize=8)
ax.set_xticks(x,['Recall@10 (hit rate)','MRR@10','Hit@1']); ax.set_ylim(0,1.12); ax.set_yticks(np.arange(0,1.1,.2)); ax.set_ylabel('Điểm (0–1)'); ax.legend(ncol=3,loc='lower center',bbox_to_anchor=(.5,1.03),frameon=False); ax.text(.01,-.23,'25 câu có đáp án; cùng chỉ mục và heuristic; xếp hạng theo Điều.',transform=ax.transAxes,fontsize=8)
save(fig,'retrieval-comparison.pdf')

fig,axs=plt.subplots(1,2,figsize=(7,3.0),gridspec_kw={'width_ratios':[1.1,1]})
x=np.arange(2)
for j,v in enumerate(['hybrid','llm']):
    r=d[v]['questions']; b=axs[0].bar(x+(j-.5)*.33,[r['citations']['f1'],r['joint']['joint_strict']],.33,color=colors[j],hatch=['','//'][j],label=['Extractive','LLM + fallback'][j]); axs[0].bar_label(b,fmt='%.3f',padding=3,fontsize=8)
axs[0].set_xticks(x,['Citation F1','Joint strict']); axs[0].set_ylim(0,1.15); axs[0].set_ylabel('Điểm, 25 câu có đáp án'); axs[0].legend(frameon=False,fontsize=8,loc='lower left',bbox_to_anchor=(-.04,1.03),ncol=2)
for j,v in enumerate(['hybrid','llm']):
    r=d[v]['questions']['latency_ms']; values=[r['p50']/1000,r['p95']/1000]
    positions=x+(j-.5)*.16
    axs[1].plot(positions,values,color=colors[j],marker=['o','s'][j],linestyle=['-','--'][j],linewidth=1.4)
    for position,value in zip(positions,values):
        axs[1].annotate(f'{value:.3f}',(position,value),xytext=(0,7),textcoords='offset points',ha='center',fontsize=8)
axs[1].set_xticks(x,['p50','p95']); axs[1].set_xlim(-.4,1.4)
axs[1].set_yscale('log'); axs[1].set_ylim(.09,100)
axs[1].set_yticks([.1,1,10,100],['0,1','1','10','100']); axs[1].grid(axis='y',which='major',alpha=.25)
axs[1].set_ylabel('Độ trễ tổng (giây), 30 câu\nTrục logarit (cơ số 10)'); fig.tight_layout(w_pad=2)
save(fig,'generation-comparison.pdf')

fig,ax=plt.subplots(figsize=(6.5,3.1)); labels=['Cơ sở: từ chối\n(n=5)','Ngoài miền khó\n(n=27)','Mơ hồ: không\nkhẳng định (n=10)']; x=np.arange(3)
for j,v in enumerate(['hybrid','llm']):
    vals=[d[v]['questions']['behavior']['refuse']['accuracy'],d[v]['ood_hard']['behavior']['refuse']['accuracy'],d[v]['ambiguous']['behavior']['clarify']['accuracy']]
    b=ax.bar(x+(j-.5)*.32,vals,.32,color=colors[j],hatch=['','//'][j],label=['Extractive','LLM + fallback'][j]); ax.bar_label(b,fmt='%.3f',padding=3,fontsize=9)
ax.set_xticks(x,labels); ax.set_ylim(0,1.17); ax.set_ylabel('Tỷ lệ đạt tiêu chí hành vi'); ax.legend(frameon=False,ncol=2,loc='upper center',fontsize=9)
save(fig,'behavior-comparison.pdf')
print('Created generation figure only' if args.generation_only else 'Created 3 vector figures from evidence/plot-data.json')
