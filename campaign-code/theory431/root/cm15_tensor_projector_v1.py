"""Actual donor-endomorphism projector for the doubled CM15 infinity type."""
from sage.all import *
from pathlib import Path
import json,itertools
D=Path(__file__).resolve().parent
C3=matrix(QQ,[[0,-1],[1,-1]])
J15=matrix(QQ,[[0,-15],[1,0]])
C5=companion_matrix(cyclotomic_polynomial(5),format='right')
assert C3**2+C3+1==0 and J15*J15==-15 and sum((C5**k for k in range(5)),zero_matrix(QQ,4))==0
def tensor(ms):
 r=matrix(QQ,[[1]])
 for m in ms:r=r.tensor_product(m)
 return r
ids=[identity_matrix(QQ,n)for n in [2,2,4,4]]
def act(i,m):
 a=list(ids);a[i]=m;return tensor(a)
I=identity_matrix(QQ,64);A=act(0,C3);J=act(1,J15);B=act(2,C5);C=act(3,C5**2)
sqrt3=I+2*A;sqrt5=I+2*(B+B**4);target=sqrt3*sqrt5
assert target*target==-15*I
equad=(I-J*target/15)/2
ratio=B*C**4;efive=sum((ratio**k for k in range(5)),zero_matrix(QQ,64))/5
P=equad*efive
assert P*P==P and P.rank()==8 and equad*efive==efive*equad
assert (J-target)*P==0 and (B-C)*P==0
T=A**2*B**2;assert T**15==I
rows=[];typ=[]
for a,b in itertools.product(range(2),range(4)):
 g=pow(11,a,15)*pow(7,b,15)%15
 mu3=int(a==0);mu15=int((a+b)%2==0);mu5=int(b in [0,1]);mu5prime=int(b in [1,2])
 degree=mu3+mu15+mu5+mu5prime;targetmu=int(g in [1,2,4,7])
 assert degree==1+2*targetmu
 rows.append(dict(g=g,donor_holomorphic_degrees=[mu3,mu15,mu5,mu5prime],tensor_hodge_type=[degree,4-degree]))
 typ.append(degree)
assert sorted(typ)==[1]*4+[3]*4
den=lcm(v.denominator()for v in P.list())
# Exact integral image lattice and restriction of the cyclotomic action.
L=matrix(ZZ,den*P).column_module().saturation();basis=L.basis_matrix().transpose()
coords=basis.solve_right(T*basis);assert basis*coords==T*basis
assert coords.charpoly()==cyclotomic_polynomial(15)
out=dict(schema='Theory431CM15DonorTensorProjector-v1',status='PASS',
 donors=['E3 H1 with zeta3 deck','one actual doubled orderminus60 elliptic factor H1, sqrtminus15','C5:y²=x5−1 H1 with standard zeta5 deck','same C5 H1 with square-of-deck K5 action'],
 tensor_rank=64,projector_rank=8,projector_denominator=int(den),projector_sparse=[[int(i),int(j),str(v)]for(i,j),v in P.dict().items()],
 projector_formula='(1-J15*(1+2T3)*(1+2(T5+T5^4))/15)/2 * (sum_{k=0}^4(T5*T5prime^(-1))^k)/5',
 retained_K_generator='zeta15=zeta3^2*zeta5^2',selected_K_characteristic_polynomial=str(coords.charpoly()),
 integral_image_basis=[[str(v)for v in r]for r in basis.rows()],hodge_rows=rows,
 Hodge_numbers={'3,1':4,'2,2':0,'1,3':4},Tate_twisted_Hodge_numbers={'2,0':4,'1,1':0,'0,2':4},
 actual_cycle_construction='External products and rational sums of graphs of the named algebraic CM/deck endomorphisms, composed with curve pi1=Delta−P0xC−CxP0 projectors. These are correspondence projectors on the product of four curves.',
 hostile_zero_middle_Hodge_dimension=True,index2_not_removed=True,
 guards=['The orderminus60 endomorphism is algebraically defined by the chosen elliptic CM structure; its rational coordinate formula remains missing.','An actual algebraic correspondence projector is not a cycle of the desired primitiveCM15 class.','The projected H4 has no(2,2)part; it supplies a squared-character object, whose comparison with the CM15 symmetric-square factor is a separate Hodge/algebraic-correspondence problem.','Tate twisting and rational division do not extract a tensor square root.','No original open-product topology or primitiveCM15H1map supplied.'],automatic_promotions=0)
(D/'cm15-tensor-projector-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS',P.rank(),den,coords.charpoly())
