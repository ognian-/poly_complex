from sage.all import *
from pathlib import Path
import json,importlib.util
P=Path(__file__).parent
# Current Cech coefficients at changed precision36; exact model is the existing400 input.
spec=importlib.util.spec_from_file_location('cech','campaign-code/theory401/geometry/cech_frobenius_service_v1.py');cech=importlib.util.module_from_spec(spec);spec.loader.exec_module(cech)
r=cech.run({'schema':cech.SCHEMA,'receiver':'C11-Z3-original-Theory396-Cech','precision':36});assert r['status']=='checked'
Q3=Qp(3,38);rt=next(x for x in Q3(-11).sqrt(all=True)if (x-1).valuation()>0);K=QuadraticField(-11,'r');emb=K.hom([rt],Q3)
data=json.load(open('campaign-code/theory400/geometry/remaining-junctions-v1.json'))['crystalline_exact_model'];model={int(k):emb(K(v))for k,v in data['matrix_coefficients'].items()};weights=[1,2,3,4,5,10,9,8,7,6];actual={weights[row['column']]:Q3(row['F_residue'])+O(3**36)for row in r['sparse_entries']};gg={1:Q3(1)};cycle=[1,3,9,5,4]
for k in cycle[:-1]:gg[3*k%11]=gg[k]*actual[k]/model[k]
assert (gg[cycle[-1]]*actual[cycle[-1]]/model[cycle[-1]]-gg[1]).valuation()>=30
for k in cycle:gg[11-k]=-1/(2*gg[k])
checks={k:int((actual[k]*gg[k]-gg[3*k%11]*model[k]).valuation())for k in weights};assert min(checks.values())>=30
assert all(gg[k].valuation()==0 for k in weights);assert all(((-2)*gg[k]*gg[11-k]-1).valuation()>=30 for k in range(1,6))
gauge={'chosen_g1':'1','chosen_g_minus1':'-1/2','equation':'F_Cech G = G F_model; G^t cup_Cech G = cup_model','coefficient_rule':'g_(3k)=f_k g_k/m_k on orbit(1,3,9,5,4); g_-k=-1/(2g_k)','serialized_precision':28,'gauge_residues':{str(k):int(gg[k].lift())%(3**28)for k in weights},'F_equation_valuation_bounds':checks,'all_diagonal_units':True,'source_F_precision':36,'exact_proof_requirement':'Cycle closure uses actual Weil polynomial and orbit valuations, not only finite agreement.'}
# Flat conductor modules in both projective charts.
R=PolynomialRing(QQ,names=('t','l','a','u'));t,l,a,u=R.gens();x=t*t-l;y=t*x
for z,aa,bb in [(a+t,a,R(1)),(1+u*t,R(1),u)]:
 assert x*z-aa*x-bb*y==0;assert y*z-bb*(x+l)*x-aa*y==0
assert (a+t)*(a-t)-(a*a-l)==-x
# Global moment suspension, written in chart with retained signs.
R=PolynomialRing(QQ,names=('th','eta','q1','ph1','q2','ph2'));vs=R.gens();th,eta,q1,ph1,q2,ph2=vs;trans=[th,eta-q2,q1,ph1,q2,ph2-th];J=matrix(R,[[f.derivative(v)for v in vs]for f in trans]);Om=matrix(R,6,6,0)
for i,j,s in [(0,1,1),(2,3,-1),(4,5,1)]:Om[i,j]=s;Om[j,i]=-s
assert J.transpose()*Om*J==Om
# Changed p-power torsion level in actual supersingular model.
E=EllipticCurve(GF(3),[-1,0]);p9=E.formal_group().mult_by_n(9,prec=90);assert p9.valuation()==81
out={'schema':'Theory402GeometryJunctions-v1','Cech_gauge':gauge,'conductor':{'receiver':'R=k[lambda]+(t^2-lambda)k[lambda,t], char0','module':'M_[a:b]=k[lambda](a+bt)+(t^2-lambda)k[lambda,t] inside normalization; projective line of conductor subspaces','flat_family':'Kernel(B→(B/I)/tautological_line) over P1×A_lambda, flat because quotient is a line bundle and B is flat.','nonfree_boundary':'a^2-lambda*b^2=0','boundary_total_space':'On b=1 it is lambda=a^2, a ramified double cover; special length2 remains nonreduced.','two_chart_syzygies_checked':True,'global_universal15_6':False},'moment':{'symplectic_suspension':'(theta,eta,y1,y2)→(theta,eta-mu(y2),y1,rho_-theta(y2))','chart_map':[str(z)for z in trans],'symplectic_exact_check':True,'L_image':'zero section S1 in T*S1 times diagonal(P1×A5)','metric_isometry_claim':False,'Maslov2_curvature':'Zero for this monotone spin brane since minimum Maslov4; this is not a computation of the six constrained quilt responses.','full_physical_Fourier_normal_comparison':False},'puncture_tower':{'receiver':'E²/F3 withE:y²=x³-x, level9 torsion','actual_9_series':str(p9),'length':81**2,'geometric_support_points':1,'cotangent':'[R² --0--> R²] in degrees-1,0 for R=F3[t1,t2]/(t1^81,t2^81)','transition_9_to3':'Map t_i→[3](t_i)=unit*t_i^9; differential on degree0 vanishes, conormal degree-1 map is a unit on each factor.','nearby_geometric_stalk_rank':81**2,'reduced_nearby_rank':81**2-1,'nearby_scope':'Prime-to3 coefficients and proper finite-flat torsion scheme of the characteristic-zero good lift; no integral3-adic or originalA5 identification.'},'automatic_promotions':0}
(P/'junctions-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS: chosen original-Cech/model gauge at28digits, flat conductor module equations, global symplectic suspension, level9 derived torsion')
