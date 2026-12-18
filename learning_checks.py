import pandas as pd,numpy as np,zipfile
def read(g,name):
 with zipfile.ZipFile('evidence/Learning_Gate00'+str(g)+'_Source.zip') as z:
  with z.open(name) as f:return pd.read_csv(f)
a=read(0,'trials.csv')
a['score']=a.queries/(a.n-1)
x=a.pivot_table(index=['stream','family'],columns='arm',values='score')
p=x.query('family!=7').mean()
assert round(100*(1-p.e256/p.e0),2)==9.67
print(p)
result=[]
for path in ['','confirm/']:
 t=read(1,path+'trials.csv')
 w=t.pivot(index='id',columns='arm',values='queries')
 n=t.groupby('id').n.first()
 a=read(1,path+'choices.csv').query('prefix==2').set_index('id').loc[w.index]
 chosen=a.e1024
 assert np.array_equal(chosen,a[['pred0','pred1','pred2']].values.argmin(1))
 arr=w[['p20','p21','p22']].to_numpy()
 w['E']=arr[np.arange(len(a)),chosen]
 z=w.div(n-1,axis=0)
 stats=read(1,path+'means.csv').set_index('arm')
 for panel,ks in [('legacy',[4,5,6]),('novel',[8,9,10,11]),('stress',[7])]:
  sub=z[np.isin(w.index%96//12+4,ks)]
  mean=sub.mean()
  assert np.allclose(mean,stats.loc[mean.index,panel])
  base=mean[['p20','p21','p22']].min()
  gain=base-mean.E;gap=base-mean.hybrid
  assert abs(gain-gap-(mean.hybrid-mean.E))<1e-10
  result.append([path or 'primary',panel,base,mean.E,mean.hybrid,gain,gap,gain-gap])
  ctx=read(1,path+'context.csv').query('prefix==2').set_index('id').loc[sub.index]
  print(path,panel,'simplified rule agreement',np.mean(chosen.loc[sub.index]==np.where(ctx.x5>=2,0,2)))
d=pd.DataFrame(result,columns=['study','panel','best_constant','learned','hybrid','selection_gain','baseline_gap','net'])
print(d.round(5).to_string(index=False))
d.to_csv('selection_accounting.csv',index=False)
