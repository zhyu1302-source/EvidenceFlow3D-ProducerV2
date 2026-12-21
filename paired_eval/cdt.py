"""CDT evaluation template. All losses use lower-is-better orientation.
Run python cdt.py for a synthetic check. Requires numpy and scipy.
Rows are independent objects. Keep all methods and repeats in identical order.
"""
import numpy as np
from scipy.stats import t

def stability(u,f):
    """Columns are repeated evaluations, column zero is the original."""
    u,f=np.asarray(u,float),np.asarray(f,float)
    if u.shape!=f.shape or u.ndim!=2 or min(u.shape)<2 or not np.isfinite([u,f]).all():
        raise ValueError("Expected complete matched object-by-repeat matrices")
    g=u-f
    def report(x):
        return np.quantile(abs(x[:,1:]-x[:,[0]]),[.5,.95],axis=0)
    return dict(gain=g.mean(0),same_mesh=report(u),paired_change=report(g),
                flips=(np.sign(g[:,1:])!=np.sign(g[:,[0]])).sum(0))

def screen(excess,margins,hard_checks,alpha=.05):
    """Each column is one required F-minus-comparator loss contrast.
    Include all networks and comparators in one family. Missing blocks defer.
    Bonferroni one-sided t bounds assume independent objects.
    """
    x=np.asarray(excess,float)
    tau=np.asarray(margins,float)
    if x.ndim!=2 or x.shape[0]<2 or not x.shape[1] or tau.shape!=(x.shape[1],) or not 0<alpha<1:
        raise ValueError("Check dimensions and alpha")
    if not np.isfinite(x).all() or not np.isfinite(tau).all() or hard_checks is None:
        return 'unresolved',None
    n,k=x.shape
    upper=x.mean(0)+t.ppf(1-alpha/k,n-1)*x.std(0,ddof=1)/np.sqrt(n)
    return ('eligible' if np.all(upper<=tau) and hard_checks else 'withhold'),upper

if __name__=='__main__':
    a=np.arange(12).reshape(6,2)
    assert not stability(a,a-1)['paired_change'].any()
    assert screen(np.column_stack([-a[:,0],a[:,1]]),[0,0],True)[0]=='withhold'
    print('Checks passed')

