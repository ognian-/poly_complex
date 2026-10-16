"""Actual Gamma quantile mesh from retained bits, with source-bit entropy bound."""
from sage.all import *
from pathlib import Path
import importlib.util
from service_common_v1 import run,rational,pin
p=Path('campaign-code/theory423/analytic/gamma_quantile_v1.py');sp=importlib.util.spec_from_file_location('quantile423',p);g=importlib.util.module_from_spec(sp);sp.loader.exec_module(g);R=g.R
def evaluate(z):
    if type(z)is not dict or set(z)!={'schema','receiver','shape','mesh_power','bits'}or z['schema']!='Theory427GammaPrefixCostRequest-v1'or z['receiver']!='original-Gamma-GEM-external-iid-retained-quantile':raise ValueError('exact actual quantile receiver required')
    a=rational(z['shape'],QQ,QQ(1)/8,8);j=z['mesh_power'];bits=z['bits']
    if type(j)is not int or not 1<=j<=12 or type(bits)is not str or not 2<=len(bits)<=64 or any(c not in '01'for c in bits):raise ValueError('meshpower1..12 and literal2..64 bit prefix required')
    h=QQ(1)/2**j;history=[];accepted=None;calls=0;terms=0
    for n in range(2,len(bits)+1):
      q=ZZ(bits[:n],base=2);lo=QQ(q)/2**n;hi=QQ(q+1)/2**n
      if lo==0 or hi==1:history.append(dict(bits=n,status='REFINE-ENDPOINT'));continue
      xlo=g.quantile(a,lo,h/64);xhi=g.quantile(a,hi,h/64);calls+=xlo['comparisons']+xhi['comparisons']
      left=QQ(xlo['bracket'][0]);right=QQ(xhi['bracket'][1]);kl=floor(left/h);kr=floor(right/h)
      history.append(dict(bits=n,uniform_interval=[str(lo),str(hi)],quantile_interval=[str(left),str(right)],mesh_indices=[int(kl),int(kr)]))
      if kl==kr:
        F0,n0=g.cdf(a,kl*h);F1,n1=g.cdf(a,(kl+1)*h);calls+=2;terms+=n0+n1
        assert F0.upper()<lo and hi<F1.lower()
        accepted=dict(bits=n,retained_prefix=bits[:n],unread_supplied_tail=bits[n:],mesh_index=int(kl),quantile_enclosure=[str(kl*h),str((kl+1)*h)],CDF_boundary_proof=[str(F0),str(F1)]);break
    bound=(1+R(a/h)).log()/R(2).log()+1/R(2).log()+4
    return dict(schema='Theory427GammaPrefixCostOutput-v1',status='PASS'if accepted else'REFINE',request=z,accepted=accepted,actual_history=history,actual_CDF_comparisons=calls,final_boundary_series_terms=terms,expected_source_bits_upper=str(bound),expected_source_bits_proof='K=floor(Q_a(U)/h) has mean<=a/h. Its discrete entropy H_2(K)<=log2(1+a/h)+1/log(2), by comparison with a geometric law. Conditional on a CDF bin of length p, a retained dyadic cell crosses an endpoint with probability<=min(1,2^(1-n)/p); summing gives E[bits|bin]<=log2(1/p)+4. Thus the displayed expectation bounds source-bit localization with exact CDF comparisons.',inner_cost_boundary='The public finite run actually executes certified positive-series CDF comparisons and records their counts. The all-input expectation bounds fair-source bits only; it does not bound rational arithmetic, near-CDF-boundary comparison precision, inverse-transform runtime or physical recorder time.',GEM_composition='Both actual G_alpha and independent threshold Gamma(a) ports admit this bound at mesh2^-j. The retained GEM marks still require logarithm/power error propagation and amplification by reciprocal exponential marks; the original expected-attempt theorem does not alone justify multiplying unconditional cost expectations at the stopped attempt.',input=pin(p),remaining='Joint/stopped expected arithmetic bit complexity for all GEM coordinates, actual native unbounded refiner and original physical clock remain.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
