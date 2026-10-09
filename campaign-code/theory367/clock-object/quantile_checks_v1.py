#!/usr/bin/env python3
"""Actual finite original-clock quantile brackets; no random sampling semantics."""
from pathlib import Path
import importlib.util,json,time
from sage.all import QQ
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('theory367_cut',HERE/'certified_cut_v1.py')
cut=importlib.util.module_from_spec(spec);spec.loader.exec_module(cut)

def quantile_bracket(u,q,width=QQ(1)/1024,max_steps=20):
    u,q,width=map(QQ,(u,q,width))
    if not u>0 or not 0<q<1 or not width>0 or type(max_steps) is not int or max_steps<1:
        raise ValueError('positive time/tolerance, interior q and bounded integer steps required')
    lo=QQ(0);hi=QQ(16);left=cut.RF(0)
    right,meta=cut.clock(u,hi,bmin=QQ(1)/2**32,bmax=12,tolerance=QQ(1)/10**12)
    right=right['cdf'];history=[{'x':str(hi),'cdf':cut.enclosure(right),'right_endpoint':True}]
    if not right.lower()>q:raise ArithmeticError('initial finite upper endpoint not certified')
    for n in range(max_steps):
        if hi-lo<=width:break
        mid=(lo+hi)/2
        v,meta=cut.clock(u,mid,bmin=QQ(1)/2**32,bmax=12,tolerance=QQ(1)/10**12)
        cdf=v['cdf'];history.append({'x':str(mid),'cdf':cut.enclosure(cdf)})
        if cdf.upper()<q:lo=mid;left=cdf
        elif cdf.lower()>q:hi=mid;right=cdf
        else:raise ArithmeticError('midpoint overlaps q; requires dovetailed strict-pair refinement')
    if hi-lo>width:raise ArithmeticError('finite step budget did not certify requested width')
    assert left.upper()<q<right.lower()
    return {'schema':'Theory367FiniteOriginalQuantileBracket-v1','u':str(u),'q':str(q),
      'lower':str(lo),'upper':str(hi),'width':str(hi-lo),'requested_width':str(width),
      'lower_CDF':cut.enclosure(left),'upper_CDF':cut.enclosure(right),'history':history,
      'Fermat_uniform_coordinate':'U=4 Re z1+1/2','endpoint_null_marks':'Pi=0 on U=0 or U=1',
      'pushed_geometric_likelihood_bounds':['961/964','964/961'],
      'literal_original_law':True,'random_sampler':False,'automatic_promotions':0}

def main():
    started=time.monotonic();rows=[quantile_bracket(1,q) for q in [QQ(1)/4,QQ(1)/2,QQ(3)/4]]
    failures=[]
    for q in [0,1,-1]:
        try:quantile_bracket(1,q)
        except ValueError:failures.append(str(q))
        else:raise AssertionError('endpoint target admitted as finite positive quantile')
    out={'schema':'Theory367ActualQuantileOperationalReceipt-v1','rows':rows,'hard_rejected_q':failures,
       'elapsed_seconds':time.monotonic()-started,'automatic_promotions':0,
       'scope':'actual u1 law; broader all-u theorem and finite resource guards separate'}
    (HERE/'quantile-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS actual original u1 CDF quantile brackets width<=1/1024')
    for row in rows:print(row['q'],row['lower'],row['upper'])
    print('elapsed seconds:',round(out['elapsed_seconds'],3))
if __name__=='__main__':main()
