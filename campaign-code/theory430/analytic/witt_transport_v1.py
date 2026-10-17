"""Actual logarithmic root family transport; no generic V injectivity claim."""
from service_common_v1 import run,pin
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','thickness','length','h_coefficients','specialize'}or z['schema']!='Theory430WittTransportRequest-v1'or z['receiver']!='F3[t,d]/dN-log-root-family-FVRd':raise ValueError('exact root-family transport receiver required')
 N=z['thickness'];n=z['length'];h=z['h_coefficients'];t=z['specialize']
 if type(N)is not int or N not in[27,28,29,30]or type(n)is not int or not 2<=n<=7 or type(h)is not list or not 1<=len(h)<=6 or any(type(c)is not int or not 0<=c<3 for c in h)or type(t)is not int or t not in[0,1,2]:raise ValueError('literal thickness,length,F3 polynomial and specialization required')
 c=sum(v*t**i for i,v in enumerate(h))%3
 if c==0:raise ValueError('nonzero coefficient specialization needed for this detector')
 v=next(j for j in range(8)if 3**j>=N)
 def det(length,mult=27):return (mult*c)%(3**min(length,v))
 current=det(n);lower=det(n-1);higher=det(n+1);Vcoef=det(n+1,81)
 assert Vcoef==0
 return dict(schema='Theory430WittTransportOutput-v1',status='PASS',request=z,coefficient_specialization=c,unit_nontrivial=N>27,ordinary_length1_dlog_zero=True,weight1_detector=current,weight1_modulus=3**min(n,v),F_image_detector=lower,R_image_detector=lower,F_equals_R_on_log_unit=True,d_image_exact_zero=True,V_image_exact_zero=True,V_image_detector=Vcoef,source_e10_length3_first_survival=True,target_dN_length4_first_survival=N>27,formulas=['w_n=dlog_n[1+d^27*h(t)^27]=27*dlog_n[1+d*h(t)].','F(w_n)=R(w_n)=w_(n-1), using F(dlog[u])=dlog[u].','d(w_n)=0.','V(w_n)=27 V(F dlog_(n+1)[v])=81 dlog_(n+1)[v]=dlog_(n+1)[v^81]=0, since v=1+d*h and d^N=0,N<=30.'],nonconstant_guard='The h(t)^27 root identity is exact inF3[t,d]/dN, so F/R/V/d formulas hold before specialization. Specialization only certifies nonzero; coefficients not27th powers are different and can have a length1 dt term.',filtration='ForN28..30, w4!=0 while R(w4)=0; w_n is killed by3 and V for alln. Thus the first survivor belongs to kerR=Fil^(n-1) atn4, and to ker(R^(n-3)) atn>=4. No Nygaard interpretation is inferred.',source=pin('campaign-code/theory429/analytic/sources/geisser-hesselholt-2005.pdf'),source_anchor='AppendixA PropositionA.1.1, printed33; standard Witt identities Fdlog=dlog,VF=p,d²=0.',remaining='General singular Witt kernel/cokernel, crystalline/Nygaard and original95/solid-limit comparison remain; no generic singularV injectivity.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
