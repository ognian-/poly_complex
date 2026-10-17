"""Exact candidate CM carrier and CM-type lattice probes; no promotion."""
from sage.all import *
from pathlib import Path
import json,hashlib
from itertools import product
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def rows(M):return [[str(x)for x in row]for row in M.rows()]
def pin(p):
    b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
src=ROOT/'campaign-code/theory429/root/quaternion-carrier-output-v1.json';old=json.loads(src.read_bytes())
B=matrix(QQ,old['original_lattice_basis']);case=old['cases'][4]
C=matrix(QQ,case['C']);E=matrix(ZZ,case['E'])
V=matrix(ZZ,[[1,-1,-2,-2],[0,2,1,0],[0,2,-1,-3],[0,-1,0,1]])
U=V.inverse();block=matrix(ZZ,[[-1,-2],[2,1]])
assert V.det()==-1 and U.base_ring()==QQ and all(x in ZZ for x in U.list())
assert U*C*V==block_diagonal_matrix([block,block])
polar=V.T*E*V
assert polar.T==-polar and (polar*block_diagonal_matrix([block,block])).is_positive_definite()
Ps=[U[:2,:],U[2:,:]]
assert all(P*C==block*P for P in Ps)
assert all(P*V[:,2*i:2*i+2]==identity_matrix(QQ,2) for i,P in enumerate(Ps))
# CRT labels: 11 generates C2 mod3; 7 generates C4 mod5.
ab=list(product(range(2),range(4)));G=[(11**a*7**b)%15 for a,b in ab]
Phi={1,2,4,7};h=vector(ZZ,[1 if g in Phi else -1 for g in G])
e3=vector(ZZ,[(-1)**a for a,b in ab]);e15=vector(ZZ,[(-1)**(a+b)for a,b in ab])
e5=vector(ZZ,[1 if b in (0,1) else -1 for a,b in ab]);e5s=vector(ZZ,[1 if b in (1,2)else -1 for a,b in ab])
assert 2*h==e3+e15+e5+e5s
one=vector(ZZ,[1]*8);mu=(one+h)/2
mus=[(one+x)/2 for x in [e3,e15,e5,e5s]]
assert 2*mu==sum(mus,zero_vector(QQ,8))-one
# Every tensor character is an integral combination of the Galois translates
# of constituent infinity types (and Tate). Test exact lattice, not Q-span.
def shift(v,a,b):return vector(ZZ,[v[ab.index(((c+a)%2,(d+b)%4))]for c,d in ab])
def lattice(types):
    v=[one]+[shift(t,a,b)for t in types for a,b in ab]
    return matrix(ZZ,v).row_module(ZZ)
Lold=lattice([mus[0],mus[2]]);Lnew=lattice(mus);Ltarget=lattice([mu])
Lall=lattice(mus+[mu])
rankold=Lold.rank();ranknew=Lnew.rank();index=Lnew.index_in(Lall)
assert mu not in Lold and mu not in Lnew and 2*mu in Lnew
assert rankold==4 and ranknew==5 and index==2
# Actual doubled original lattice, diagonal Q8, norm15 complex structure.
qsrc=ROOT/'campaign-code/theory428/integral-history/affine-q8-full-output-v1.json'
Q=[matrix(ZZ,r['linear'])for r in json.loads(qsrc.read_bytes())['rows']]
Gmetric=sum([q.T*q for q in Q],zero_matrix(ZZ,4));I=identity_matrix(ZZ,4);Z=zero_matrix(ZZ,4)
Cd=block_matrix([[Z,-15*I],[I,Z]]);Ed=block_matrix([[Z,Gmetric],[-Gmetric,Z]])
assert Cd*Cd==-15*identity_matrix(ZZ,8)
assert Ed.T==-Ed and (Ed*Cd).is_positive_definite()
assert Cd.T*Ed*Cd==15*Ed
assert all(block_diagonal_matrix([q,q])*Cd==Cd*block_diagonal_matrix([q,q]) and block_diagonal_matrix([q,q]).T*Ed*block_diagonal_matrix([q,q])==Ed for q in Q)
# Finite local obstruction: if x²+y²+z²=15w² in primitive integers,
# w odd is impossible mod8; w even forces x,y,z even mod4.
odd=[t for t in product(range(8),repeat=3)if sum(x*x for x in t)%8==7]
even=[t for t in product(range(4),repeat=3)if sum(x*x for x in t)%4==0 and any(x%2 for x in t)]
assert not odd and not even
H15=hilbert_class_polynomial(-15);H60=hilbert_class_polynomial(-60)
out=dict(schema='Theory430CMCarrierProbe-v1',status='EXACT-COMPUTATION-PENDING-INDEPENDENT-REVIEW',inputs=[pin(src),pin(qsrc)],CM3=dict(V=rows(V),det=int(V.det()),inverse=rows(U),sqrt_minus3_action=rows(U*C*V),polarization=rows(polar),projection_matrices=[rows(P)for P in Ps],elliptic_order_discriminant=-3,unpolarized_product_isomorphism=True,complex_orientation_opposite_original=True),CMtype=dict(CRT_units=G,CMtype=sorted(Phi),sign_vector=list(map(int,h)),directions=[list(map(int,v))for v in [e3,e15,e5,e5s]],twice_type_identity=True,old_tensor_lattice_rank=int(rankold),new_tensor_lattice_rank=int(ranknew),target_lattice_rank=int(Ltarget.rank()),index_after_adjoining_target=int(index),target_in_new_lattice=bool(mu in Lnew),twice_target_in_new_lattice=bool(2*mu in Lnew),new_lattice_basis=rows(Lnew.basis_matrix()),target_lattice_basis=rows(Ltarget.basis_matrix())),doubled=dict(complex_numerator=rows(Cd),polarization=rows(Ed),metric=rows(Gmetric),polarization_smith=[str(x)for x in Ed.smith_form()[0].diagonal()],all_Q8_invariant=True,elliptic_order_discriminant=-60,hilbert_polynomial=str(H60),maximal_order_discriminant=-15,maximal_order_hilbert_polynomial=str(H15),single_quaternion_receiver_norm15_impossible=True,mod8_odd_solutions=len(odd),mod4_primitive_even_solutions=len(even)),guards=['New chosen Hodge data and new doubled receiver are explicit.','Original open product divisor arrangement is not preserved by mixed complex structure.','CM character identity supplies no automatic cycle and no direct primitive C15 H1 map.','Order discriminantminus60 is not maximal orderminus15.'],automatic_promotions=0,root_adjudicated=False)
(D/'cm-carrier-probe-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status=out['status'],CM3_det=int(V.det()),tensor_ranks=[int(rankold),int(ranknew)],index=int(index),H60=str(H60))))
