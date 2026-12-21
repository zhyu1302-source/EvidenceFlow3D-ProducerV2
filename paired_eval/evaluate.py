from pathlib import Path
import pandas as pd,numpy as np
a=pd.read_csv(Path(__file__).with_name('scores.csv'))
assert a.groupby(['model','obj','m']).seed.apply(lambda v:sorted(v)==[0,1,2]).all()
def paired(v):
 x=np.asarray(v);r=np.random.default_rng(304).integers(len(x),size=(50000,len(x)))
 return np.round([x.mean(),*np.quantile(x[r].mean(1),[.025,.975])],2)
for m,g in a.groupby('model'):
 z=g.groupby(['obj','m']).cd.mean().unstack().dropna(axis=1)*1e6
 assert len(z)==64
 print(m,(z.free.mean()-z.mean()).round(2).to_dict())
 d=z.free-z.hard
 f=g.groupby('obj').faces.first();ii=f.sort_values().index
 print(f.min(),f.median(),f.max(),paired(d[ii[:32]]),paired(d[ii[32:]]),d.corr(f,method='spearman'))
 for k in ['scale','trajectory','gnn','flat','random','taubin']:
  if k in z:print(k,paired(z[k]-z.hard),sum(z[k]>z.hard))

