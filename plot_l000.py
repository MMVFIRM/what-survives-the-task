import pandas as pd,numpy as np,matplotlib.pyplot as plt
navy='#142f49';teal='#00766d';rust='#bd521c';blue='#526fa7'
plt.rcParams.update({'text.color':navy,'xtick.color':navy,'ytick.color':navy,'font.size':11,'axes.titlecolor':navy})
def get(path):
 import zipfile
 with zipfile.ZipFile('evidence/Learning_Gate000_Source.zip') as z:t=pd.read_csv(z.open(path+'trials.csv'))
 t['cost']=t.queries/(t.n-1)
 return t[t.family!=7].pivot_table(index=['stream','family'],columns='arm',values='cost')
m=get('');f=get('more/')
fig,axs=plt.subplots(1,2,figsize=(12,4.75))
fig.subplots_adjust(left=.065,bottom=.215,top=.77,right=.98,wspace=.24)
fig.text(.016,.915,'Early gains leveled off as different tasks pulled in opposite directions',size=16,weight='bold')
fig.text(.016,.838,'Mean probes per non-goal state. Lower is better. Checkpoints are equally spaced for readability.',size=11)
steps=[0,1,4,16,64,256,1024]
for ax in axs:
 ax.spines[:].set_visible(False);ax.set_xticks(range(7),steps);ax.grid(axis='y',alpha=.22);ax.tick_params(length=0)
 ax.set_ylim(1.35,2.31);ax.set_yticks([1.4,1.6,1.8,2,2.2])
 ax.set_xlabel('Previous training worlds',color=navy)
for b,k,label,col,shape in [(m,6,'Primary',teal,'o'),(f,7,'Fresh streams',blue,'s')]:
 p=b.groupby('stream').mean()[['e'+str(j) for j in steps[:k]]]
 axs[0].errorbar(np.arange(k),p.mean(),yerr=p.sem(),label=label,color=col,marker=shape,capsize=3,lw=2)
axs[0].axhline(m['return'].mean(),color=rust,ls='--',label='Static Return')
for k,label,col,shape in [(4,'Hanoi',teal,'o'),(5,'Swaps',rust,'s'),(6,'Shift register',blue,'^')]:
 p=f.xs(k,level=1)[['e'+str(j) for j in steps]]
 axs[1].plot(range(7),p.mean(),label=label,color=col,marker=shape,lw=2)
for a in axs:a.legend(loc='upper center',bbox_to_anchor=(.5,-.2),ncol=3,frameon=False,fontsize=10,columnspacing=.9)
fig.savefig('Learning_Gate000.png',dpi=170)
