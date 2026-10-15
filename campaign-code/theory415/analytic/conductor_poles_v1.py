"""Exact punctured de Rham operands for the newly found same-W conductor."""
from sage.all import *
from pathlib import Path
import json,sys
D0=Path(__file__).resolve().parent;sys.path.insert(0,str(D0))
from elliptic_branch_poles_v1 import P,U,Q,reduce as branch_reduce
D=U*(U-QQ(1)/4)*(U-1)
assert gcd(D,Q)==1 and D.is_squarefree()
def reduce(A,m):
    original=A;F=P.fraction_field()(0)
    for k in range(m,1,-1):
        R=(A*(-(k-1)*Q*D.derivative()).inverse_mod(D))%D
        derivative=Q*D*R.derivative()+Q.derivative()*D*R/2-(k-1)*Q*D.derivative()*R
        A,rem=(A-derivative).quo_rem(D);assert rem==0;F+=R/D**(k-1)
    polynomial,residue=A.quo_rem(D)
    a,b,R,_=branch_reduce(polynomial,0);F+=R
    assert original/D**m==a+b*U+residue/D+Q*F.derivative()+Q.derivative()*F/2
    return a,b,residue,F
rows=[]
for m,A in [(1,P(1)),(2,Q*D.derivative()*-1+Q.derivative()*D/2),(3,U**7-2*U+1),(2,2*Q(QQ(1)/4)+Q.derivative()(QQ(1)/4)*(U-QQ(1)/4))]:
    a,b,R,F=reduce(A,m)
    residues=[{'U':str(c),'Q_at_U':str(Q(c)),'coefficient_over_chosen_V':str(R(c)/D.derivative()(c))} for c in [QQ(0),QQ(1)/4,QQ(1)]]
    rows.append({'pole_order':m,'numerator':list(map(str,A.list())),'omega':str(a),'eta':str(b),'simple_pole_numerator':list(map(str,R.list())),'primitive_factor_V':str(F),'paired_residues':residues,'second_kind':R==0,'meromorphically_exact':R==0 and a==0 and b==0})
assert rows[0]['second_kind']==False and rows[1]['meromorphically_exact']
coords=[]
for t in ['infinity','2','-1']:
    u=QQ(0) if t=='infinity' else 1/(QQ(t)+2)
    coords.append({'quartic_T':t,'Weierstrass_U':str(u),'Q_at_U':str(Q(u)),'unramified_U_coordinate':Q(u)!=0})
out={'schema':'Theory415SameWConductorPuncturedDeRham-v1','status':'PASS','receiver':'Same actual Eplus conductor branch/slope values from415 geometry, not merely the elliptic branch roots.','coordinate_change':'U=1/(T+2), V=Z/(T+2)^2 maps Z²=(T+2)(T³-3T+10/3) to the actual fixed Q.','marked_points':coords,'infinity_condition':'The conductor-thickness jump at(T,Z)=(-2,0) is U=infinity. These forms have zero residue there by local parity, but may have a pole; zero residue is not a regularity or Ext-extension assertion.','fixed_denominator':str(D),'checks':rows,'full_reduction':'Every A(U)/D(U)^m omega, m>=1, reduces uniquely modulo exact derivatives to a omega+b eta+R(U)/D(U) omega, deg R<3. The three paired residues are +/-R(c)/(Dprime(c)*sqrt(Q(c))). It is second kind iff R=0 and meromorphically exact iff also a=b=0.','proof_step':'Subtract d(V R_k/D^(k-1)); choose R_k moduloD by -(k-1)Q Dprime R_k congruent A moduloD. Coprimality gives the inverse, reduces pole order, and preserves the exact marked points and branches.','new_conductor_connection':'On the ordered conductor pair correspondence D3 x_Eplus D3, both pulled-back base differentials agree. The three residue pairs retain the ramification/slope divisors needed before any extension across singular conductor points. No unproved global Ext or semiregularity map is supplied.','hostile':'The Q^m branch-pole service does not admit these six unramified poles; blindly dropping R erases actual residues.','automatic_promotions':0,'native_composable':False}
(D0/'conductor-poles-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual conductor marked pole reduction, retaining three paired residues')
