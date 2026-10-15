from sage.all import *
import json,pathlib
O=pathlib.Path('campaign-code/theory415/geometry')
K=GF(3**6,'a');a=K.gen();g=K.multiplicative_generator();E=EllipticCurve(K,[0,0,0,1,0]);zero=E(0)
assert E.cardinality()==784
tors=[P for P in E.points() if 7*P==zero]
assert len(tors)==49
frob=lambda P:zero if P==zero else E(P[0]**3,P[1]**3)
P=next(P for P in tors if P!=zero and frob(P)==2*P)
Q=next(P for P in tors if P!=zero and frob(P)==5*P)
zeta=g**104
pair=P.weil_pairing(Q,7)
scale=next(k for k in range(1,7) if pair**k==zeta);Q=scale*Q
assert P.weil_pairing(Q,7)==zeta
F=GF(7);U=matrix(F,[[0,1],[-1,0]]);J=block_diagonal_matrix([U,U,U]);Pi=matrix(F,6)
for i in range(3):
 for j,c in enumerate([2,5]):Pi[2*((i+1)%3)+j,2*i+j]=c
assert Pi.transpose()*J*Pi==3*J
sumrows=matrix(F,[[1,0,1,0,1,0],[0,1,0,1,0,1]])
ker=sumrows.right_kernel();B=ker.basis_matrix();assert B.nrows()==4
assert (B*J*B.transpose()).rank()==4
eigen={}
for lam in [1,3,4,6]:
 V=(Pi-lam*identity_matrix(F,6)).right_kernel().intersection(ker)
 assert V.dimension()==1
 v=V.basis()[0];eigen[lam]=v
for l in eigen:
 for m in eigen:
  assert (eigen[l]*J*eigen[m]==0)==(l*m%7!=3)
def point(v):
 return [int(v[2*i])*P+int(v[2*i+1])*Q for i in range(3)]
def ser(P):return 'O' if P==zero else [str(P[0]),str(P[1])]
candidates=[]
for l in [1,3]:
 for m in [4,6]:
  rows=matrix(F,[eigen[l],eigen[m]])
  assert rows.rank()==2 and (rows*J*rows.transpose()).is_zero()
  pts=[point(v)for v in rows]
  assert all(sum(pts[k],zero)==zero for k in range(2))
  candidates.append({'Frobenius_eigenvalues':[l,m],'coordinate_generators':[[int(x)for x in v]for v in rows], 'named_target_generators':[[ser(P)for P in triple]for triple in pts],'order':49,'maximal_isotropic_for_eG':True})
out={'schema':'Theory415CM11NamedTargetSevenCandidates-v1','status':'PASS','receiver':'B=Res_F27/F3(Eprime), Eprime:y²=x³+x; target of actual f:J7->B','field':{'order':729,'generator':'a','modulus':str(K.modulus()),'multiplicative_generator':str(g)},'elliptic_group_order':784,'torsion_order':49,'P_plus':ser(P),'P_minus':ser(Q),'Frobenius_on_P_plus':2,'Frobenius_on_P_minus':5,'Weil_pairing':str(zeta),'split_restriction_Frobenius':[[int(x)for x in row]for row in Pi],'G':'21I-6J_allones','kernel_G_at7':'sum of the three elliptic coordinates is zero','kernel_dimension':4,'commutator_pairing':'On the sum-zero 7-torsion, e_G=e_7,product^3, since G restricts to 21I. Scalar3 preserves isotropic subspaces.','Frobenius_multiplier':3,'stable_Lagrangian_count':4,'all_four_candidates':candidates,'actual_kernel_status':'ker(f^dagger)_7 must be one of these four named rational subgroup schemes; the actual Hermitian correspondence has not yet been evaluated on the named points, so none is selected.','changed_receiver_gain':'The target prime-to-3 kernel is narrowed from an unnamed abstract order49 subgroup to four explicit Frobenius-stable maximal isotropic candidates.','nonclaims':['No original J7 crystalline basis or embedded 3-primary kernel is supplied.','No particular one of the four candidates is asserted to be the actual kernel.','No determinant55/Plucker service or original AS3 comparison is supplied.'],'automatic_promotions':0}
(O/'CM11-named-seven-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS named target 7-torsion, four Frobenius-stable Lagrangians')
