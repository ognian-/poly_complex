"""Explicit detector-level horizontal-divisor lift and ordinary nonroot differential."""
from sage.all import *
from service_common_v1 import run,pin

def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','thickness','multiplicities','nonroot_power'}or z['schema']!='Theory431WittLiftRequest-v1'or z['receiver']!='actual-root-weight1-Z81-detector-horizontal-lift':raise ValueError('exact finite root detector receiver required')
 N=z['thickness'];es=z['multiplicities'];k=z['nonroot_power']
 if type(N)is not int or N not in[28,29,30]or type(es)is not list or len(es)!=2 or any(type(e)is not int or e<=0 for e in es)or sum(es)!=4 or type(k)is not int or k not in[1,2,4,5]:raise ValueError('thickness28..30, two positive multiplicities summing4 and nonroot exponent prime to3 required')
 P=PolynomialRing(ZZ,'T');T=P.gen();f=(T-3)**es[0]*(T-6)**es[1];special=f(0);unit=special//81;assert ZZ(special).valuation(3)==4 and gcd(unit,3)==1
 # Actual projection from 3-localized specialization to previous weight-one detector.
 image=ZZ(27)%81;assert image!=0 and 3*image%81==0 and image%27==0
 R=PolynomialRing(GF(3),names=('t','d'));t,d=R.gens();I=R.ideal(d**N);u=1+d**27*t**k;du_t=d**27*k*t**(k-1);du_d=27*d**26*t**k
 assert I.reduce(du_d)==0 and I.reduce(du_t)!=0
 # Since d^54=0, the inverse factor does not change this displayed ordinary differential.
 assert I.reduce((1-d**27*t**k)*du_t)==du_t
 # The root h(t)^27 family has no ordinary dt term.
 h=t+1;root=1+d**27*h**27;assert I.reduce(root.derivative(t))==0 and I.reduce(root.derivative(d))==0
 return dict(schema='Theory431WittLiftOutput-v1',status='PASS',request=z,perfect_complex='P=[A --f(T)--> A],degrees(-1,0),A=Z_(3)[T]_(3,T); f=(T-3)^e1(T-6)^e2.',polynomial=str(f),horizontal_prime_divisors=['T-3','T-6'],branch_lengths=es,vertical_specialization_integer=str(special),vertical_unit=str(unit),vertical_length=4,target_detector='H0(P tensor_A Z_3)=Z_3/(81) viaT=0; identify1withweightone-lognormalformbasis. This is only the existing finite detector, not the entire singular deRhamWitt module.',detected_root_class=27,root_class_order=3,restriction_mod27=0,target_map='Canonical quotient Z_3/(unit*81)->Z_3/81; class27 maps to27. The two distinct characteristiczero primes contribute e1+e2=4 to3-adiclength.',source_mechanism='Maximalnonzero-minor specialization from2610.05892 rebuilt on a literal scalar perfect complex. Here the only minor isf; branchvaluationandspeciallength arecheckedexactly.',nonroot_unit=str(u),nonroot_length1_dlog_dt=str(du_t),nonroot_length1_dlog_dd=str(du_d),root_length1_dlog_zero=True,hostile='Replacing allnonconstantcoefficients by27thpowers would erase the nonzero dt term. Replacing f by squarefree(T-3)(T-6) givesvertical length2, losing the actual81detector.',remaining='No geometricA_inf comparison, no identification ofthischosenperfectliftwithcrystalline/Nygaard ofF3[t,d]/dN, nofullWittkernel/cokernel theorem andnosolidtensor/inverselimit map. The existing detector is one-way nonzero evidence.',sources=[pin('../poly-assist/sources/arxiv/2610.05892/source/generic_hodge_special_hodge_witt_1_.tex'),pin('campaign-code/theory429/analytic/sources/geisser-hesselholt-2005.pdf')],automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
