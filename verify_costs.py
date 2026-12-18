"""Check the cost decomposition in Part 3 and constants in Table 10 against the archived trial outputs."""
import pandas as pd, numpy as np, zipfile
from pathlib import Path
for i,names in [(1,['U001_Results.csv']),(2,['U002_Results.csv','U002_Stress.csv'])]:
 with zipfile.ZipFile(f'evidence/Unification_Gate00{i}.zip') as z:
  for name in names:assert z.read(name)==Path(name).read_bytes()
a=pd.read_csv('U001_Results.csv').query("mode=='recurrent' and task<=20")
u=a.groupby('arm')[['raw','section','reuse','discovery','verify','extension','exact','deploy_ns']].sum()
v=u.loc[['unified','no_delta','replay','symbolic']].copy()
assert (v.raw==v[['section','reuse','discovery','verify','extension']].sum(axis=1)).all()
assert v.exact.eq(474).all()
assert v.raw.tolist()==[118440,115331,115275,118440]
assert v.reuse.tolist()==[20838,8733,8559,20838]
g=a.query("kind=='delta'").groupby('arm').raw.sum()
assert g.no_delta-g.unified==3837
v['deploy_ms_per_task']=v.deploy_ns/480e6
print(v.to_string());v.to_csv('reuse_costs.csv')
print('unrounded execution time ratio',v.deploy_ns.unified/v.deploy_ns.symbolic)
with zipfile.ZipFile('evidence/Learning_Gate001_Source.zip') as z:
 t=pd.read_csv(z.open('means.csv'),index_col=0)
 k=t.loc[['p20','p21','p22'],['legacy','novel','stress']]
 assert k.idxmin().tolist()==['p20','p22','p21']
 assert k.min().round(3).tolist()==[1.583,1.644,1.559]
 print('Panel-specific least costly strategies after the controlled prefix',k.idxmin())
