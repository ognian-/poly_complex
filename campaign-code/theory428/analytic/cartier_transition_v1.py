"""Relative Frobenius variance and all-map truncation valuation controls."""
from sage.all import *
from service_common_v1 import run
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','target_thickness','scaling_index'}or z['schema']!='Theory428CartierTransitionRequest-v1'or z['receiver']!='original-e10-to-dN-retained-e9-PD-Cartier':raise ValueError('exact retained nilpotent receiver required')
 N=z['target_thickness'];idx=z['scaling_index']
 if type(N)is not int or not 27<=N<=30 or type(idx)is not int or not 1<=idx<=7:raise ValueError('thickness27..30 and nonzero F9 scaling index1..7 required')
 F=GF(9,'a');u=F.multiplicative_generator()**idx;v=ceil(QQ(N)/10);survives=9*v<N
 # Finite field naturality uses f^(1)(d')=u^3*d', not u*d'.
 signs=[];wrong=[]
 for i in range(9):
  left=u**(3*i+3);right=(u**3)**(i+1);assert left==right
  signs.append(str(left));wrong.append(left==u**(i+1))
 # gamma3(a*d9)=a^3*c*d18, f(d)=u*d. This exact equation fixes target operation.
 ct=u**(-9);assert u**18==u**27*ct
 # The singular Cartier matrix has domain Omega rank27 and image H1 rank9.
 C=matrix(F,9,27,lambda i,j:1 if i==j and j<9 else 0);assert C.rank()==9 and C.right_kernel().dimension()==18
 P=PolynomialRing(GF(3),'s');s=P.gen();K=P.fraction_field();assert K(s).derivative()!=0
 # Cube rational functions have derivative0 in char3; s is not a cube.
 return dict(schema='Theory428CartierTransitionOutput-v1',status='PASS',request=z,field=str(F),scaling=str(u),twisted_scaling=str(u**3),target_gamma3_coefficient=str(ct),H1_scaling=signs,naive_untwisted_naturality_checks=wrong,singular_Cartier_rank=9,singular_Cartier_kernel_dimension=18,polynomial_relative_Cartier='For K[x], C^-1:Omega_(K[x]^(1)/K)->H(Omega_(K[x]/K)) is K-linear and bijective, x''^i dx'' maps to x^(3i+2)dx, with coefficients unchanged in the twisted presentation. No perfectness is required for this relative statement.',imperfect_hostile='K=F3(s): s*x^2 dx is not in the image of the printed untwisted coefficient-cubing map, since every coefficient there is a cube and d(s)/ds=1. Over F9 the same map is bijective semilinear but not K-linear.',all_map_valuation=dict(source_nilpotence=10,target_nilpotence=N,minimum_possible_nonzero_d_valuation=int(v),e9_survives_possible=bool(survives),universal_original27_conclusion='Every F3[t]-algebra map F3[t,e]/e^10 -> F3[t,d]/d^27 sends e into(d^3), hence e^9 to0. By functoriality dlog[1+e^9*g] maps to0 in every deRham-Witt length. This is stronger than testing only e->d^3.',changed_target='For N28..30, e->d^3 is a valid ring map and d^27 is nonzero. The unit1+d^27*g survives, but its ordinary differential vanishes; a higher-Witt nonzero detector is not supplied.'),remaining='Actual source/target filtered crystalline lifts, original95 and polarization, higher-Witt nonzero image on changed thickness, Nygaard and solid tensor/limit maps remain.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
