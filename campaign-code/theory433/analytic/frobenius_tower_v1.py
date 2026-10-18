"""Actual detector lift: compatible pullback tower and derived reduction transitions."""
from sage.all import *
from service_common_v1 import run,pin
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','extension','height','reduction_level'}or z['schema']!='Theory433FrobeniusTowerRequest-v1'or z['receiver']!='actual-Z81-detector-horizontal-pullback-tower':raise ValueError('actual detector lift tower required')
 u=z['extension'];h=z['height'];k=z['reduction_level']
 if any(type(x)is not int for x in [u,h,k])or u not in [0,1,3,9]or not 1<=h<=4 or not 1<=k<=7:raise ValueError('declared extension and finite tower bounds required')
 A=PolynomialRing(ZZ,'T');T=A.gen();rows=[]
 for n in range(h):
  f=T**(3**n)-3;g=T**(3**n)-6;M=matrix(A,[[f*f,u],[0,g*g]]);Mp=M.apply_map(lambda x:x(T**3));expected=matrix(A,[[(T**(3**(n+1))-3)**2,u],[0,(T**(3**(n+1))-6)**2]]);assert Mp==expected
  rows.append(dict(level=n,degree=3**n,differential=[[str(x)for x in row]for row in M.rows()],exact_Frobenius_pullback=True))
 M0=matrix(ZZ,[[9,u],[0,36]]);sn=M0.smith_form()[0];vals=[valuation(abs(sn[i,i]),3)for i in range(2)if valuation(abs(sn[i,i]),3)>0];tor=[]
 for v in vals:
  # Resolve Z/3^k; quotient transition lifts to(id in degree0, times3 in degree-1).
  mod=3**v;ker=[a for a in range(mod)if (3**k*a)%mod==0];nextker=[a for a in range(mod)if(3**(k+1)*a)%mod==0];image=sorted(set((3*a)%mod for a in nextker));assert all(a in ker for a in image)
  tor.append(dict(exponent=v,H0_order=3**min(v,k),Tor1_order=len(ker),Tor_transition_image_order=len(image),Tor_transition='multiply by3 on subgroup of Z/3^v'))
 return dict(schema='Theory433FrobeniusTowerOutput-v1',status='PASS',request=z,horizontal_tower=rows,vertical_3primary_Smith_exponents=vals,derived_reduction=tor,detector_survives=(u==1),tower_statement='Over Z_(3)[T], phi(T)=T³ gives exact phi* C_n=C_(n+1), with C_n=[[ (T^(3^n)-3)²,u],[0,(T^(3^n)-6)²]]. This repairs support compatibility by changing the tower, not by an F-isomorphism on a fixed previous stage.',specialization='At T=0 every stage is the same original upper-triangular detector lift. Frobenius pullback compatibility commutes with this specialization. Unit extension preserves the Z/81 class27; other extension classes retain their distinct Fitting/Smith data.',derived_limit='The inverse system Tor1(M,Z/3^k) has transition multiplication3 in its kernel-subgroup realization, not identity. For k>=max exponent, repeated images vanish in at most max exponent steps. Hence lim Tor1=lim1 Tor1=0. H0 stabilizes to M, so Rlim_k(M tensorL Z/3^k)=M in degree0.',remaining='This is a chosen exact perfect-complex support tower. It is not a crystal, Nygaard filtration, deRham-Witt complex, F/R/V realization or original95/solid geometric comparison.',source=pin('../poly-assist/sources/arxiv/2610.05892/source/generic_hodge_special_hodge_witt_1_.tex'),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
