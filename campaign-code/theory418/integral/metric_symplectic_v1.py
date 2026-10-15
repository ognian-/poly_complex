from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent
z=json.load(open('campaign-code/theory417/integral/work2-nonuniform-metric-v1.json'));G=matrix(QQ,z['dual_seam_metric']);J=matrix(QQ,[[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]])
A=J.inverse()*G;sig=- (A*A).trace()/2;det=G.det();Delta=sig**2-4*det;assert Delta>0
cp=A.charpoly();assert cp==cp.parent().gen()**4+sig*cp.parent().gen()**2+det
# For a scaled compatible metric G=c Omega I, I²=-1, (Omega^-1G)²=-c² id. Actual unequal symplectic eigenvalues obstruct this.
scalardef=A*A-sum((A*A)[i,i]for i in range(4))/4*identity_matrix(QQ,4);assert scalardef
# Standard marked product complex, common Chern forms.
C=json.load(open('campaign-code/theory417/integral/coupled-commutator-v1.json'));Ks=[matrix(ZZ,m)for m in C['coupled_quaternionic_matrices']]
I=-J;type_def=[I.T*K*I-K for K in Ks];assert type_def[0]==0 and all(x!=0 for x in type_def[1:])
# Four-dimensional commutant: all real Js preserving every K are orthogonal and commute with left quaternionic matrices once J²=-1.
# Positive three-plane wedge matrix forbids all three in H11 of the original orientation, whose intersection signature is (1,3).
pairs=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def wedge(a,b):return a[0]*b[5]+a[5]*b[0]-a[1]*b[4]-a[4]*b[1]+a[2]*b[3]+a[3]*b[2]
W=matrix(ZZ,3,3,lambda i,j:wedge(C['beta_matrix'][i],C['beta_matrix'][j]));assert W==2*identity_matrix(ZZ,3)
Iopp=block_diagonal_matrix(J[:2,:2],-J[2:,2:]);assert Iopp*Iopp==-identity_matrix(ZZ,4);assert all(Iopp.T*K*Iopp==K for K in Ks)
# Source-selected orthogonal surprise: common symplectic-frame derivative of actual edge perturbations at the unperturbed Work2 metric.
src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns);Ar,rows=ns['Ar'],ns['rows'];pd=json.load(open('campaign-code/theory413/integral-history/work2-poincare-metric-v2.json'));PD=matrix(ZZ,324)
for i,j,v in pd['PD_signed_permutation']:PD[i,j]=v
rhs=matrix(QQ,len(rows),4)
for i,j in enumerate(rows):
 if j>=81:rhs[i,j-81]=1
T=matrix(ZZ,pd['compact_period_to_dual_seam_matrix']);lift=Ar.T*(Ar*Ar.T).inverse()*rhs*T.inverse();G0=lift.T*lift;assert G0==identity_matrix(QQ,4)/9
# Envelope derivative of minimized energy is lift^T dW lift; actual edge0 and82.
H=[]
for e in [0,82]:
 row=(PD*lift).row(e);H.append(row.column()*row.row())
perm=[0,2,1,3]
def herm(M):
 N=M.matrix_from_rows_and_columns(perm,perm);return (N[:2,:2]+N[2:,2:])/2 # cross antisymmetric vanishes for these actual edges
h,k=map(herm,H);assert h+k==herm(H[0]+H[1])
# exact source inequality on the actual matrices, with algebraic ordered eigenvalues.
def eig(M):return sorted(M.eigenvalues(),key=lambda x:AA(x))
eh,ek,es=map(eig,[h,k,h+k]);diff=[es[i]-eh[i]for i in range(2)];assert sum(diff)==sum(ek);assert max(map(AA,diff))<=max(map(AA,ek))
out={'schema':'Theory418ActualWork2SymplecticMetric-v1','status':'PASS-SCOPED-OBSTRUCTION','automatic_promotions':0,'original_metric_input':'campaign-code/theory417/integral/work2-nonuniform-metric-v1.json','declared_geometric_receiver':'E_i²=(C/(Z+iZ))² with ordered loops(a1,b1,a2,b2), standard productprincipalpolarization J; explicitcompactseamassignment e_i->loop_i. Thischosenreceiver is not an identificationof theunspecifiedoriginalE orfullWork2cochains.', 'seam_pairing':list(map(list,J)),'metric_G':list(map(list,G)),'hamiltonian_characteristic_polynomial':str(cp),'symplectic_square_discriminant':str(Delta),'positive_discriminant':True,'scalar_compatibility_defect':list(map(list,scalardef)),'conclusion':'For the declared standard product pairing J on actual seam coordinates, this actual nonuniform current Gram is not c times a J-compatible Kähler/Hodge metric for any c>0, nor becomes one by a J-symplectic change of marking. Actual geometric map still absent.','coupled_Chern_wedge_Gram':list(map(list,W)),'standard_product_Hodge_defects':[list(map(list,x))for x in type_def],'common_type_orientation_obstruction':'The three classes span a positive definite3plane for the retained orientation; H11 on any same-oriented complex2torus has wedge signature(1,3), so all3 cannot have type(1,1). Oppositeorientation does allowthem and is an explicit hostile.','opposite_orientation_complex_structure':list(map(list,Iopp)),'source_surprise':{'source':'../poly-assist/sources/arxiv/2609.21620v1/source/lidskii-generalization-ELA.tex','mechanism':'Common-frame Hermitianization and multiplicity-local symplectic directional Lidskii','actual_receiver':'Unperturbed original Work2 compact minimum-current G0=I/9, perturb two actual edge resistances0and82','directions':[list(map(list,x))for x in H],'compressed':[list(map(list,x))for x in [h,k]],'eigenvalues':[list(map(str,e))for e in [eh,ek,es]],'block_majorization':True,'finite_direction_additivity_not_inferred':True},'remaining':'Actual Work2 geometric cochain/period/polarization identification; vary polarization or receiver only with marked supplied map. Source theorem supplies directional inequality, not geometric Hodge realization.'}
(D/'metric-symplectic-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print('PASS metric discriminant',Delta,'Hodgeorientation obstruction and source actualedge derivatives',flush=True)
