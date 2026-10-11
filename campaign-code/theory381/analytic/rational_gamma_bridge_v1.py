"""Conditional common-rate rational Gamma bridge with small-total failure guard.
Separately callable arithmetic service; no native/random-source certification.
"""
from pathlib import Path
from fractions import Fraction as Q
import argparse, json, runpy
ROOT = Path(__file__).resolve().parents[3]
BASE = runpy.run_path(str(ROOT/'campaign-code/theory380/review-analytic/gamma_fixed_bits_v2.py'))
q, certify, rat = (BASE[k] for k in ('q','certify','rat'))

def run(d):
    keys={'schema','shapes','labels','total','common_rate','bits','cutoff_bits','max_attempts','minimum_total','absolute_error','seed'}
    if not isinstance(d,dict) or set(d)!=keys or d['schema']!='Theory381RationalGammaBridgeInput-v1': raise ValueError('schema; one common rate is required')
    shapes,labels=d['shapes'],d['labels']
    if not isinstance(shapes,list) or not 2<=len(shapes)<=16 or not isinstance(labels,list) or len(labels)!=len(shapes): raise ValueError('shape/label count')
    aa=[q(a) for a in shapes]; g,b,eta,tol=[q(d[k]) for k in ('total','common_rate','minimum_total','absolute_error')]
    if not all(Q(1,2**32)<=a<=16 for a in aa): raise ValueError('shape range')
    if not all(Q(1,2**64)<=v<=2**64 for v in (g,b)) or not Q(1,2**64)<=eta<=1 or not Q(1,2**64)<=tol<=1: raise ValueError('positive bounded total/rate/threshold/error')
    underlying={'schema':'Theory380FixedBitGammaInput-v1','components':[{'label':l,'shape':str(a),'rate':'1'} for l,a in zip(labels,aa)],'bits':d['bits'],'cutoff_bits':d['cutoff_bits'],'max_attempts':d['max_attempts'],'absolute_error':str(min(Q(1),tol*eta/g)),'seed':d['seed']}
    r=BASE['run'](underlying); width=Q(r['certified_max_total_width']); A=sum(aa); t=eta+width
    # Chernoff at z=1/t: Pr(Gamma(A,1)<=t)<=e*(t/(1+t))**A.
    tail=certify(lambda R:R(1).exp()*((rat(R,t)/(1+rat(R,t))).log()*rat(R,A)).exp(),Q(1,2**100))[1]
    fail=min(Q(1),Q(r['fair_bit_failure_union_bound'])+tail)
    output={'schema':'Theory381RationalGammaBridgeOutput-v1','status':'budget-stop','reason':r.get('reason'),'masses':None,'total':str(g),'common_rate':str(b),'fair_bit_failure_union_bound':str(fail),'small_total_bound':str(tail),'maximum_l1_coupling_error':str(g*width/eta),'underlying':r,'exact_success_conditioned_law':False,'seed_certifies_randomness':False,'native_ports':0,'automatic_promotions':0}
    if r['status']!='checked-enclosed-sample':return output
    ints=[[Q(v) for v in z['interval']] for z in r['component_intervals']]; low=sum(z[0] for z in ints)
    if low<eta:
        output['reason']='certified lower total below minimum'; return output
    mids=[sum(z)/2 for z in ints]; total=sum(mids); masses=[g*z/total for z in mids]
    assert sum(masses)==g and g*width/eta<=tol
    output.update(status='checked-conditional-coupling',reason=None,masses=[{'label':l,'shape':str(a),'mass':str(v)} for l,a,v in zip(labels,aa,masses)],retained_gamma_midpoints=[str(v) for v in mids],retained_gamma_total=str(total),exact_mass_total=str(sum(masses)))
    return output

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);args=ap.parse_args()
    try:
        path=Path(args.input)
        if path.stat().st_size>100000:raise ValueError('input byte bound')
        result=run(json.loads(path.read_text()))
    except (ValueError,KeyError,TypeError,ZeroDivisionError) as e:
        print(json.dumps({'schema':'Theory381RationalGammaBridgeOutput-v1','status':'guard-rejected','reason':str(e),'automatic_promotions':0}));raise SystemExit(2)
    print(json.dumps(result,indent=2))
