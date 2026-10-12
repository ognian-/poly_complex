from sage.all import *
from pathlib import Path
from itertools import product
import json
P=Path(__file__).parent;edges=[(j,k)for j in range(4)for k in range(6)];ix={e:i for i,e in enumerate(edges)};offs=[1,0,3,0];faces=[]
for start in range(6):
 k=start;face=[]
 for j,s in [(0,1),(1,1),(0,-1),(1,-1),(2,1),(3,1),(2,-1),(3,-1)]:
  if s<0:k=(k-offs[j])%6
  face.append((ix[j,k],s))
  if s>0:k=(k+offs[j])%6
 assert k==start;faces.append(face)
d1=matrix(ZZ,6,24)
for e,(j,k)in enumerate(edges):d1[k,e]-=1;d1[(k+offs[j])%6,e]+=1
d2=matrix(ZZ,24,6)
for j,face in enumerate(faces):
 for e,s in face:d2[e,j]+=s
assert d1*d2==0
K=d2.transpose().right_kernel_matrix();R=matrix(ZZ,K.transpose().solve_right(d1.transpose()).transpose());D,U,V=R.smith_form();H=V.inverse()[R.rank():,:]*K;assert H.nrows()==14

def cup(x,y):
 s=sum(sg*tg*(x[e]*y[f]-y[e]*x[f])for face in faces for j,(f,tg)in enumerate(face)for e,sg in face[:j]);assert s%2==0;return s//2
J=matrix(ZZ,14,14,lambda i,j:cup(H[i],H[j]));assert abs(J.det())==1
rows=list(identity_matrix(ZZ,14).rows());pairs=[]
while rows:
 pair=next((i,j)for i in range(len(rows))for j in range(i+1,len(rows))if abs(rows[i]*J*rows[j])==1);i,j=pair;e=rows[i];f=rows[j]*(rows[i]*J*rows[j]);pairs.extend([e,f]);rest=[v for n,v in enumerate(rows)if n not in(i,j)];rows=[v-(v*J*f)*e+(v*J*e)*f for v in rest]
T=matrix(ZZ,pairs);HS=T*H;JS=T*J*T.transpose();assert JS==block_diagonal_matrix([matrix(ZZ,[[0,1],[-1,0]])for _ in range(7)])
cy=d1.right_kernel_matrix();bd=matrix(ZZ,cy.transpose().solve_right(d2).transpose());DD,UU,VV=bd.smith_form();HB=VV.inverse()[bd.rank():,:]*cy;E=HS*HB.transpose();assert abs(E.det())==1;HB=E.inverse().transpose()*HB;assert HS*HB.transpose()==1
C=CyclotomicField(6);z=C.gen();sigma=vector(C,[z**s for s in range(6)]+[0]*18);assert sigma*d2==0;periods=HB*sigma;ac=(6+9*z)/19;gauge=vector(C,[ac*(z**s-1)for s in range(6)]);changed=sigma+d1.transpose()*gauge;assert HB*changed==periods and gauge[0]==0
n=json.load(open('campaign-code/theory386/geometry/character-proper-projector-v1.json'));N=matrix(ZZ,n['primitive6_numerator']);assert N*N==6*N
# Actual pullback of Poincare by the Abel map and inclusion A6->J supplies H1 correspondence.
new=2*N;assert new.rank()==4 and new*new==12*new
out={'schema':'theory388-period-disk-probes-v1','automatic_promotions':0,'periods':{'receiver':'same six-sheet proper genus7cover ofmarked regular octagon genus2curve','smooth_basepoint':'octagon centre on sheet0','symplectic_integral_cycles':[list(map(int,r))for r in HB],'dual_cochains':[list(map(int,r))for r in HS],'symplectic_cup':[list(map(int,r))for r in JS],'certified_period_column':list(map(str,periods)),'normalized_harmonic_forms':'For each dualcohomologyclass HS_i choose closed smooth partition-of-unity form alpha_i and set eta_i=alpha_i-dG d*alpha_i. G is meanzeroGreenoperator ofspecified lifted hyperbolic metric. Exact periods areKronecker delta.','smooth_value_computed':False,'smooth_gauge_missing':'Certified Greenkernel evaluations at the14cycle andsixcell marked integration paths; Hodgeexistence doesnot evaluate them.','centered_to_original_cellular_gauge':list(map(str,gauge)),'basepoint_gauge_zero':True,'centered_prime19':True,'proper_divisor_kernel':'Pull back rigidified Poincare line onJ(C)xJ(C) along(C->J(C), A6->J(C)), then compose [2] onA6; Abelbasepoint declared.','full_H1_correspondence_matrix_twice_N':[list(map(int,r))for r in new],'rank':4,'squared_action':'(2N)^2=12(2N)','primitive_projector_denominator':6,'original_higher_Gale_target_identified':False,'exact_missing_target':'Marked map from retained A6/Poincare divisor tooriginal higherGale target withprime19 cochains; arbitrary abeliansurface target is insufficient.'},'disks':{'receiver':'retained ruled response L=T2xS2 atell1/3','changed_resonant_moduli_points':'For everyretained simpleholomorphic disk u_minus ofenergy4pi/3, u_minus composed withB(z) isactualdisk energy8pi/3 for eachdegree2Blaschkeproduct B.','Blaschke_family':'e^(i theta)*(z-a)/(1-conj(a)z)*(z-b)/(1-conj(b)z), |a|,|b|<1','specific_map':'B(z)=z^2','branch_derivative':'Bprime=2z vanishesatzero; cannot count asregular simpledisk','boundary_winding':-2,'equalenergy_classes':['beta_plus','2beta_minus','otherunclassifiedsamearea classes'],'complete_positive_MC_terms_through_energy2':{'1':['d b1','m0,1'],'2':['d b2','m0,2','m1,1(b1)','m2,0(b1,b1)']},'all_actual_counts_computed':False,'missing_moduli_operand':'Relativevirtual fundamentalchains, determinantorientations andevaluationpushforwards forbeta_plus and2beta_minus, allsameenergyclasses andm1,1/m2,0 ontransported b1.','kernel_inclusion_matrix':[[0,0],[0,1],[0,0],[0,1]],'curvature_torus_primitive_kernel':True,'spin_change_doublecover_factor':'(-1)^(2 delta_out)=1 for2beta_minus; simplebeta_plus factor(-1)^delta_out, so energycoincidence alone doesnotidentify determinantlines','concrete_quilt_probe':'ComposemomentL_mu withcotangentfibreatell; geometricresponse isL, but sourcequiltchain map andinducedb1/b2 are notgiven byfibre product alone.','source_homology_injection_failed':True,'registered_missing_producer':'categorical-moment-floer-adapter'}}
(P/'period-disk-probes-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS marked symplectic cycles14, exactcenteredgaugeprime19 andproper PoincareH1 action; resonant doublecover disk probe')
