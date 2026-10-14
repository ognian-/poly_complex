"""Actual divisor pullback and lattice operands for the geometric isogeny proof."""
from sage.all import *
from pathlib import Path
import json,hashlib,time
D=Path(__file__).parent; start=time.time()
def load(p):return json.load(open(p))
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def mat(A):return [list(map(int,row))for row in A.rows()]
mp='campaign-code/theory410/root/marking/conic-elliptic-maps-output-v1.json'
tp='campaign-code/theory411/root/marking/conic-torsion-relations-output-v1.json'
bp='campaign-code/theory411/analytic/elliptic-betti-output-v1.json'
qp='campaign-code/theory412/integral-history/quotient-polarization-v1.json'
ip='campaign-code/theory410/analytic/curve-ribbon-output-v1.json'
a=load(mp); torsion=load(tp); betti=load(bp);quot=load(qp)
ids=[24,27,48,51];assert torsion['ordered_catalog_indices']==ids
Q0=PolynomialRing(QQ,'x');Kb=NumberField(Q0(a['field_polynomial']),'k');k=Kb.gen()
S=PolynomialRing(Kb,'rr');rr=S.gen();K=S.quotient(rr**3-3,'r');r=K.gen()
R=PolynomialRing(K,'x');x=R.gen();P=x*(x*x-1)*(x*x-4);env=dict(k=K(k),r=r,x=x)
divisors=[]
for idx in ids:
 row=next(row for row in a['maps']if row['catalog_index']==idx)
 q=R(sage_eval(row['Q2'],locals=env));b=R(sage_eval(row['B3'],locals=env))
 assert b*b-q**3==P and q.degree()==2 and b.degree()==3
 assert q.gcd(P)==1 and q.gcd(q.derivative())==1
 # These checks fix the local valuations used in the written divisor proof.
 divisors.append(dict(catalog_index=idx,norm_identity=True,Q_simple=True,Q_disjoint_from_branch=True,
  pullback_e_degree=6,pullback_O_degree=6,
  local_orders=dict(finite_branch=dict(v=1,x_minus_branch=6,X=-2,Y=-3),infinity=dict(x=-6,v=-5,X=-2,Y=-3)),
  divisor_identity='q^*(D_i-2 infinity_G) = f_i^*(e_omega-O) + div(v)',
  Picard_identity='q^*T_i=f_i^*(e_omega-O)'))
 print('literal divisor supports',idx,time.time()-start,flush=True)
L=QuadraticField(-1,'ii');ii=L.gen();E=EllipticCurve(L,[0,0,0,0,-1]);e=E(0,ii)
assert e!=E(0) and 3*e==E(0)
C=matrix(GF(3),torsion['coordinates_in_basis_24_27']).T
ker=C.right_kernel();assert C.rank()==2 and ker.cardinality()==9
specified=matrix(GF(3),[[2,1,1,0],[2,2,0,1]])
assert specified.row_space()==ker
points=[tuple(map(int,v))for v in ker];assert len(set(points))==9
assert (1,0,0,0)not in points
F=matrix(ZZ,betti['combined_Betti_matrix']);I=matrix(ZZ,load(ip)['intersection_matrix'])
J=block_diagonal_matrix([matrix(ZZ,[[0,1],[-1,0]])]*4)
transfer=I.inverse()*F.T*J;assert all(c in ZZ for c in transfer.list());transfer=matrix(ZZ,transfer)
B=matrix(ZZ,quot['primitive_six_basis_columns']);coeff=B.solve_right(transfer)
assert B*coeff==transfer and all(c in ZZ for c in coeff.list());coeff=matrix(ZZ,coeff)
assert abs(coeff.det())==9
assert transfer.T*I==J*F
q=quot['quotients'][0];p=quot['quotients'][1]
Q=matrix(ZZ,q['push_matrix']);T=matrix(ZZ,q['transfer_matrix']);P3=matrix(ZZ,p['push_matrix'])
assert Q*T==3*identity_matrix(ZZ,4) and Q*B==0 and P3*T==0 and P3*B==0
assert T.column_module()==T.column_module().saturation()
odd=P3.right_kernel_matrix().T;join=odd.solve_right(T.augment(B));assert all(c in ZZ for c in join.list())
assert abs(join.det())==81
assert list(map(abs,(B.T*I*B).smith_form()[0].diagonal()))==[2,2,2,2,6,6,6,6]
out=dict(schema='Theory412GeometricDualKernel-v1',status='PASS',automatic_promotions=0,
 receiver='C:v^6=x(x^2-1)(x^2-4), same ordered branch cycles and retained common K192 complex place',
 source_pins=[pin(p)for p in [mp,tp,bp,qp,ip]],ordered_maps=ids,divisor_checks=divisors,
 elliptic_target='E_omega:Y^2=X^3-1',torsion_generator=dict(point=['0','i'],exact_order=3),
 kernel_coordinate_matrix=mat(C),kernel_generators=mat(specified),kernel_points_in_e_coordinates=[list(v)for v in sorted(points)],
 kernel_order=9,dual_transfer_matrix=mat(transfer),primitive_six_transfer_coordinates=mat(coeff),
 transfer_index_in_saturated_primitive_six=9,primitive_six_polarization_type=[2,2,6,6],
 quotient='F6=im(sum f_i^*) is isomorphic to E_omega^4/K, with the displayed literal nine-point subgroup K',
 odd_prym_addition_degree=81,odd_prym_kernel='Graph of t -> -q^*t for all t in JG[3], inside JG x F6; first factor embedded by q^*',
 hostile_single_torsion_coordinate_not_in_kernel=True,
 authority='Exact polynomial and lattice checks plus written divisor/isogeny proof; requires independent review; not a formal proof',
 limits=['No expanded quotient equations or projective embedding of F6 supplied.','The earlier chosen coker(F_*) to genus2 isotropic-subgroup marking is not identified with a canonical geometric duality.','No global family monodromy or original Work2/de Rham marking follows.','Kernel order9 and full odd-Prym gluing order81 are distinct.'],elapsed_seconds=time.time()-start)
(D/'geometric-dual-kernel-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS actual nine-point kernel and81 gluing',time.time()-start,flush=True)
