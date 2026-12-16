"""Replay the final count correction and plot original frozen-rubric metrics.
Requires matplotlib for PNG/PDF output; no refitting or changed metric rules.
"""
import json
from metrics import P, read, score
import matplotlib.pyplot as plt
f=json.loads(read('frozen_features.json'))
history=json.loads(read('scores.json'))
v5=json.loads(read('scores_v5.json'))['original']['v5']
r,l=read('resume_v6.txt'),read('letter_v5.txt')
v6={'resume':score(r,f),'letter':score(l,f),'combined':score(r+'\n'+l,f)}
history.update({'v5':v5,'v6':v6})
(P/'scores_v6.json').write_text(json.dumps({'scores':v6,'change':'RMMFB in-the-wild candidate corpus count now 106,830, applicant reported; 3,331 classified images unchanged. Letter unchanged from v5.'},indent=2)+'\n')
fig, axes=plt.subplots(2,2,figsize=(12,8),layout='constrained')
fig.set_facecolor('#f6f8fb')
fig.suptitle('LlamaIndex application — metric evolution',fontsize=19,fontweight='bold',color='#153448')
metrics=[('lexical_cosine','Frozen TF–IDF cosine similarity','Cosine',False),('requirement_coverage','Weighted requirement coverage','Coverage (%)',True),('evidence_strength','Weighted evidence strength','Evidence (%)',True),('evidence_density_per_100_words','Evidence density','Weighted points / 100 words',False)]
colors={'resume':'#1976a3','letter':'#cc7731','combined':'#26423c'}
for ax,(k,title,ylabel,pct) in zip(axes.flat,metrics):
    ax.set_facecolor('white')
    for doc in ('resume','letter','combined'):
        ys=[history[f'v{i}'][doc][k]*(100 if pct else 1) for i in range(7)]
        ax.plot(range(7),ys,marker='o',linewidth=2.5 if doc=='combined' else 1.6,markersize=5,color=colors[doc],label=doc.capitalize(),linestyle='-' if doc=='combined' else '--')
    ax.set_title(title,loc='left',fontsize=13,fontweight='bold',color='#153448')
    ax.set_ylabel(ylabel)
    ax.set_xticks(range(7),[f'v{i}' for i in range(7)])
    ax.grid(axis='y',alpha=.23)
    ax.spines[['top','right']].set_visible(False)
    if pct: ax.set_ylim(0,100)
    elif k=='lexical_cosine': ax.set_ylim(0,max(.17,ax.get_ylim()[1]))
    else: ax.set_ylim(0,ax.get_ylim()[1])
axes[0,0].legend(loc='upper left',frameon=False,ncol=3,fontsize=8.5)
fig.text(.5,.003,'v0 = general 3-page CV + prior letter; v3 = compressed résumé; v5 = final tailored PDF v3; v6 = 106,830-image correction. Original rubric throughout. Résumé and combined curves coincide in coverage and strength. Semantic cosine unavailable.',ha='center',fontsize=7.5,color='#46566c')
fig.get_layout_engine().set(rect=(0,.045,1,.94))
fig.savefig(P/'llamaindex_metric_evolution.png',dpi=200,bbox_inches='tight')
fig.savefig(P/'llamaindex_metric_evolution.pdf',bbox_inches='tight')
for i,d in history.items(): print(i, [d['combined'][k] for k,*_ in metrics])
