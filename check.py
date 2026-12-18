import pandas as pd,numpy as np
a=pd.read_csv('U001_Results.csv')
print(a[a.task<=20].groupby(['mode','arm'])[['raw','exact']].sum())
out=[]
for study in ['Results','Stress']:
 d=pd.read_csv('U002_'+study+'.csv')
 d=d[~d.step.isin([35,60])].copy()
 d['score']=100*d.held_win/d.held_n
 m=d.pivot(index=['seed','game'],columns='arm',values='score')
 print(m.groupby('game').mean().T.round(2))
 delta=pd.DataFrame(dict(demo=m.active-m.free_active,after=m.active-m.imitation,target=m.active-m.uniform,teacher=m.active-m.teacher))
 if study=='Results':delta['interaction']=delta.target-(m.free_active-m.free_uniform)
 draws=np.random.default_rng(260018).integers(0,24,(20000,24))
 for game in ['rook','nim','wythoff','mean']:
  v=delta.groupby('seed').mean() if game=='mean' else delta.xs(game,level='game')
  assert len(v)==24
  for k in v:
   x=v[k].to_numpy()
   out.append([study,game,k,x.mean(),*np.percentile(x[draws].mean(1),[.5,99.5])])
r=pd.DataFrame(out,columns=['study','game','contrast','mean','low','high'])
r.to_csv('paired.csv',index=False)
print(r.round(2))
import matplotlib.pyplot as plt
import numpy as np
fig,ax=plt.subplots(figsize=(10,4.05))
fig.subplots_adjust(left=.24,right=.97,top=.84,bottom=.16)
for j,(k,c,lab) in enumerate([('demo','#007568','Final minus teacher-free exploration'),('after','#b24d21','Final minus imitation')]):
 s=r[(r.contrast==k)&(r.game!='mean')]
 y=np.array([6,5,4,2.5,1.5,.5])+.13-j*.26
 ax.errorbar(s['mean'],y,xerr=[s['mean']-s.low,s.high-s['mean']],fmt='o' if j==0 else 's',ms=6,capsize=3,color=c,label=lab)
ax.axvline(0,color='#213750',lw=1)
ax.axhline(3.25,color='#bad0d5')
ax.set_yticks([6,5,4,2.5,1.5,.5],['Primary    /    Chess','Nim','Wythoff','Trained teacher    /    Chess','Nim','Wythoff'])
ax.set_xticks(range(-20,101,20))
ax.set_xlim(-34,102)
ax.set_ylim(.05,6.45)
ax.set_xlabel('Change in forced wins (percentage points)')
ax.legend(frameon=False,loc='lower center',bbox_to_anchor=(.44,1.01),ncol=2)
ax.tick_params(length=0,labelsize=11)
ax.spines[:].set_visible(False)
ax.grid(axis='x',alpha=.2)
fig.savefig('contrasts.png',dpi=210)
