from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,names=('x','y','s'));x,y,s=R.gens();f=y*y-s*x*y-x**3;phi=matrix(R,[[-y,-x*x-s*y],[x,y]]);assert phi*phi==f*identity_matrix(R,2)
T=PolynomialRing(QQ,names=('q','s'));q,ss=T.gens();xq=q*(q-ss);yq=q*xq
pp=phi.apply_map(lambda a:a(xq,yq,ss));base=matrix(T,[[-q,-q*q],[1,q]]);assert pp==xq*base
assert base.transpose()*vector(T,[1,q])==0
J=matrix(T,[[0,0],[1,ss]]);assert J*J==ss*J
rows=[]
for sv in [0,1,2]:
 jj=J.apply_map(lambda a:a(q,sv));rows.append({'s':sv,'q_multiplication':[[str(a)for a in row]for row in jj],'minimal_polynomial':'T²'if sv==0 else 'T(T−%s)'%sv,'length':2})
out={'schema':'Theory406ConductorCrossExt-v1','surface_equation':str(f),'matrix_factorization':[[str(a)for a in row]for row in phi],'normalization':['x=q(q−s)','y=q²(q−s)'],'local_cross_Ext_positive_degrees':'B/(q(q−s)) after trivializing source and target normalization line bundles; kernel B(1,q),image q(q−s)B(1,q)','rows':rows,'global_Ext1_on_genus2_curve':{'same_normalization_line':3,'nontrivial_degree0_ratio':2,'proof':'Local-to-global Ext exact sequence has H1(E,L^-1M) plus H0(length2 sheaf Ext1), and H2Hom=0.'},'relative_Poincare_ratio_at_cusp':'Cross-Ext relative to fixed L retains Poincare|2p, the nontrivial E2 from405; self-End cancels the line ratio.','fourfold_graph_Ext_inferred':False,'original_universal15_6_map':False,'automatic_promotions':0}
(D/'conductor-crossExt-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# Exact torus flux obstruction on actual compact moment receiver.
Om=matrix(ZZ,[[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]])
flux=[]
for v in [vector(ZZ,[1,0,0,0]),vector(ZZ,[0,1,1,0]),vector(ZZ,[0,0,0,0])]:
 periods=2*v*Om;flux.append({'normal_translation':list(map(int,v)),'periods':list(map(int,periods)),'Hamiltonian_possible':periods.is_zero()})
(D/'moment-flux-output-v1.json').write_text(json.dumps({'schema':'Theory406MomentFlux-v1','actual_receiver':'S1×S2×A diagonal moment Lagrangian, retained symplectic form on A×Abar','translation_flux_rows':flux,'theta_Hamiltonians':'df_j exact, all five H1 periods zero; f0 constant has zero normal insertion','result':'Nonzero anti-diagonal A translation has nonzero flux and cannot equal any global scalar Hamiltonian insertion.','physical_response_claim':False,'six_disks_or_quilts_computed':False,'automatic_promotions':0},indent=2)+'\n')
print('PASS conductor exact matrix factorization/crossExt and changed torus flux')
