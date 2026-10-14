"""Intrinsic filtered precision and the actual conjugate/derived comparison."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json
D=Path(__file__).resolve().parent
def v3(n):
 v=0
 while n and n%3==0:v+=1;n//=3
 return v
rows=[]
for a in [2,4,6]:
 for i in [0,1,2,4,7]:
  for q in[Q(0),Q(1,3),Q(17,3),Q(29,3)]:
   for n in[0,1,2,4,7,9]:
    j=(3*q)//10;qp=3*q-10*j;np=3*n+j;coef=factorial(np)//factorial(n);assert v3(coef)==n
    domain_exp=max(i-n,0);out_exp=max(n-i,0);unit=coef//3**n
    out=(3**out_exp*unit)%3**a
    # Input coordinates are in intrinsic generators 3^domain_exp e(q,n).
    assert (3**domain_exp*coef)//3**i==3**out_exp*unit
    kernel_exp=max(a-out_exp,0)
    assert (out*3**kernel_exp)%3**a==0
    if kernel_exp:assert (out*3**(kernel_exp-1))%3**a!=0
    rows.append({'a':a,'i':i,'q':str(q),'n':n,'intrinsic_generator_power':domain_exp,'target_q':str(qp),'target_n':np,'divided_phi_modulus':3**a,'divided_phi_coefficient':out,'kernel_coefficient_divisibility':3**kernel_exp,'nonzero_in_graded':n<=i})
conjugate=[]
for i in range(8):
 for target_n in range(3*(i+1)):
  j=target_n%3;n=target_n//3
  for qp in[Q(0),Q(1,3),Q(29,3)]:
   q=(qp+10*j)/3;assert 0<=q<10 and n<=i
   unit=(factorial(target_n)//factorial(n))//3**n;assert unit%3
   conjugate.append({'i':i,'target':[str(qp),target_n],'source':[str(q),n],'unit_mod3':unit%3,'inverse_unit_mod3':pow(unit,-1,3)})
out={'schema':'Theory410IntrinsicNygaardDerivedAdapter-v1','automatic_promotions':0,'checks':rows,'conjugate_inverse_checks':conjugate,'actual_receiver':'A=F3[x^(1/3^infinity)]/(x10), canonicalAflat=Phat and canonical p-completed PD envelope E from409','universal_formula':'For intrinsic generator b_i(q,n)=3^max(i-n,0)e(q,n), phi_i(b_i)=3^max(n-i,0) u(q,n)e(T(q,n)), with u=(3n+j)!/(3^n n!) a3-adic unit. At modulus3^a the kernel coordinate has divisibility3^max(a-max(n-i,0),0).','new_derived_adapter':'The actual regular ideal(x10) in perfectPhat proves A is quasiregular semiperfect. BMS2 Theorem8.14 identifies this E, with phi and Nygaard, with derived deRham–Witt LW Omega_A. This is an actual theorem-instantiated derived equivalence, not an ordinary Witt-ring equality or a native cochain algorithm.','graded_conjugate_map':'phi_i modulo3 gives an explicit isomorphism N^i/N^(i+1) to Fil_conj_i(E/3): n<=i maps bijectively to target nprime<3(i+1), with the displayed unit; restricted finite support is preserved at each grade.','hostile_controls':[{'input':'i2,a4,q0,n1; ambient81e1','ambient_value':0,'intrinsic_coordinate':27,'divided_phi_mod81':54,'status':'REJECT ambient quotient substitution'},{'input':'ordinaryW(A)=derivedLW Omega_A','status':'REJECT ordinary Witt torsion versus canonical E torsionfree'},{'input':'Nygaard completion=3-adic completion','status':'REJECT inherited sum gamma_n completion defect'}],'guards':['The BMS theorem is source authority plus verified receiver hypotheses; no Lean kernel proof.','This does not supply the original Galois/K_n/solid tensor/limit arrows or a chain-level original-source crystalline map.','AS3 marked q0 selection and polarization remain separate; six abstract models are not selected by coefficient agreement.','All precisions are intrinsic filtered quotients; ambient reductions discard required digits.'],'native_composable':False}
(D/'nygaard-precision-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(rows),'intrinsic precision checks;',len(conjugate),'graded conjugate inverses')
