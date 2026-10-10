#!/usr/bin/env python3
"""Supplied-input finite original-law certificates; no stochastic/native cast."""
from pathlib import Path
import importlib.util
import json
import sys
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
P=HERE.parents[1]/'theory367'/'clock-object'/'certified_cut_v1.py'
spec=importlib.util.spec_from_file_location('theory367_cut_necessary_input',P)
C=importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
QQ,RF,RB,CB=C.QQ,C.RF,C.RB,C.CB


def supplied_clock(request):
    required={'u','x','bmin','bmax','tolerance','eval_limit'}
    if set(request)!=required:
        raise ValueError('Supply exact u,x,cutoffs,tolerance and finite budget; no hidden defaults')
    vals,receipt=C.clock(**request)
    receipt['schema']='Theory368SuppliedOriginalCutCertificate-v1'
    receipt['positive_rate_mixture']=QQ(request['u'])<=2
    receipt['sharp_rate_proof']='rate-endpoint-Mellin-cancellation-proof-v1.md'
    receipt['all_inputs_supplied']=True
    receipt['native_stochastic_or_heat_binding']=False
    return vals,receipt


def psi_family(smin,smax,R,tolerance,eval_limit):
    smin,smax=QQ(smin),QQ(smax)
    if not 0<=smin<=smax:
        raise ValueError('Ordered nonnegative original Psi parameter family required')
    lo,lrec=C.psi(smin,R,tolerance,eval_limit)
    hi,hrec=C.psi(smax,R,tolerance,eval_limit)
    return RF(lo.lower(),hi.upper()),dict(smin=str(smin),smax=str(smax),
        endpoint_certificates=[lrec,hrec],authority='Outward endpoint integrals and proved monotonicity',
        exact_original_law=True,automatic_promotions=0)


def jump_kernel(u,a,R=32,tolerance=QQ(1)/10**12,eval_limit=20000):
    u,a,R,tolerance=map(QQ,(u,a,R,tolerance))
    if u<=0 or a<0 or R<=0 or tolerance<=0 or type(eval_limit) is not int or eval_limit<1:
        raise ValueError('u>0,a>=0,positive cutoff/tolerance and finite budget required')
    if a==0:
        z=RF(u/2)
        return z,dict(exact_endpoint=True,answer=C.enclosure(z),automatic_promotions=0)
    f=lambda x,analytic:(-x-CB(4*a/3)*x*x).exp()*CB(u/2)
    center=C.real_enclosure(CB.integral(f,0,R,abs_tol=RB(tolerance),
        rel_tol=RB(tolerance),eval_limit=eval_limit))
    tail=RF(u/2)*(-RF(R)).exp()
    ans=RF(center.lower(),(center+tail).upper())
    return ans,dict(u=str(u),a=str(a),R=str(R),answer=C.enclosure(ans),
        omitted_tail=C.enclosure(tail),finite_first_scale_moment_required=False,
        authority='Sage/FLINT outward positive integral; analytic Stein identity separate',
        automatic_promotions=0)


def main():
    cases=[]
    for u in (2,4):
        request=dict(u=u,x=1,bmin=QQ(1)/2**28,bmax=10,
            tolerance=QQ(1)/10**10,eval_limit=30000)
        v,r=supplied_clock(request)
        assert v['density'].lower()>0 and 0<v['cdf'].lower()<v['cdf'].upper()<1
        assert r['positive_rate_mixture']==(u==2)
        cases.append(r)
    family,frec=psi_family(1,2,32,QQ(1)/10**12,20000)
    k0,k0rec=jump_kernel(1,0)
    k1,k1rec=jump_kernel(1,1)
    assert k0==RF(QQ(1)/2) and 0<k1.lower()<k1.upper()<QQ(1)/2
    out=dict(schema='Theory368ClockSuppliedIntervalReceipt-v1',status='PASS',
        original_cut_cases=cases,psi_parameter_family=dict(answer=C.enclosure(family),**frec),
        compact_jump_kernel=[k0rec,k1rec],automatic_promotions=0,
        source_owner_calls=0,native_sampler=False,analytic_proof_kernel_verified=False)
    with (HERE/'supplied-interval-receipt-v1.json').open('x') as f:
        json.dump(out,f,indent=2,sort_keys=True);f.write('\n')
    print('PASS supplied-input u2/u4 original law intervals, compact Psi family and actual infinite-mean jump kernel')
    print('jump kernel(1,1)',k1,'Psi family',family)


if __name__=='__main__':main()
