from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent;p=json.load(gzip.open('campaign-code/theory403/integral-history/building-coefficient-extension-v1.json.gz','rt'));B=[matrix(QQ,b)for b in p['full_lattice_vertices']];e=vector(QQ,[0,0,1]);n=len(B);q=[e*b for b in B];ideals=[gcd(v.list())for v in q];normalized=[v/d for v,d in zip(q,ideals)];actions=p['four_coefficient_actions'];rows=[];perms=[]
for a,levels in enumerate(actions):
 vertices=levels[0];assert len(vertices)==n;P=zero_matrix(QQ,n)
 for r in vertices:
  s,t=r['source'],r['target'];C=matrix(QQ,r['coefficient']);assert q[t]*C==q[s] and ideals[t]==ideals[s];assert normalized[t]*C==normalized[s];P[t,s]=1
 assert P.T*P==1;perms.append(P);rows.append(dict(generator=a,permutation=[r['target']for r in vertices],all373quotient_squares=True))
state=vector(QQ,[QQ(1)/n]*n);L=sum(perms,zero_matrix(QQ,n))-4*identity_matrix(QQ,n)
assert L*vector(QQ,[1]*n)==0 and state*L==0
# Even if supplied list is not inverse-closed, additive reversibilization gives exact positive energy.
K=(L+L.T)/2;assert K==K.T and K*vector(QQ,[1]*n)==0
x=vector(QQ,[i%11-5 for i in range(n)]);energy=-x*K*x/n;edge=sum((x-P*x)*(x-P*x)for P in perms)/(2*n);assert energy==edge and energy>0
# The retained boundary g acts nontrivially on constants: use its exact7corner.
z=json.load(open('campaign-code/theory416/integral/projective-compression-v1.json'));T=PolynomialRing(QQ,'r');K2=QuadraticField(2,'r');G=matrix(K2,[[K2(str(a).replace('rt','r'))for a in row]for row in z['compression7']]);v=vector(K2,[1]*7);overlap=(v*G*v)/7;defect=2-2*overlap;assert defect>0
out=dict(schema='Theory422OriginalBuildingRank1Quotient-v1',status='PASS-FINITE-CARRIER-WITH-BOUNDARY-OBSTRUCTION',automatic_promotions=0,root_adjudicated=False,receiver='All373originaldepth6vertices withfouractualorderedcoefficientactions.',quotient_covectors=[list(map(str,v))for v in normalized],ambient_quotient_ideals=list(map(str,ideals)),actions=rows,unitary_quotient_dimension=n,changed_state='Uniform counting state1/373 ontheactualfinitevertexquotient; notidentifiedwithoriginalPFstate.',actual_reversible_generator='K=(sum(Pa−I)+sum(Pa^t−I))/2',changed_vector_energy=str(energy),exact_energy_identity='−<x,Kx>_(uniform)=sum_a||x−Pa x||²/(2*373)',boundary_constant_overlap=str(overlap),boundary_constant_defect_norm_squared=str(defect),proof='e3^tBv is theactualambientthirdcoordinate quotient. Allfouractions satisfyqt Cv=qs, and theirimageidealsagree, so normalized integralquotients intertwineactualpermutations. The373dimensionalquotient isunitary andhasanexplicituniformstate/generator/energy. Thefurther scalar sum quotient istrivial. For noncompactg=diag(2,1,1), theactualboundaryunitary sendsconstants nontrivially (exactpositive normdefect). More strongly anyg-invariantL2vector would givefiniteabsolutelycontinuousginvariantmeasure|f|²mu. Poincare recurrence forces it onto thefixedplane{x0=0}orpoint[1:0:0], since everyotherprojectiveorbit converges tofixedplane and isnotrecurrent. ThissethasHaarmeasure0; hencef=0. Thus thetrivialscalarquotient cannotmapnontrivially tothisL2boundary.',remaining='Wholebuilding/nonlocal373quotient→boundaryintertwiner, originalPFstate/domain/energy/physicalclock andM6/M81/M162identificationsremain. Thefinitequotient isnotaninjectiveoriginalrank3fibretransport, andthetrivialscalarobstructiondoesnotexcludenonlocalmaps.')
(D/'building-rank1-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS373actualquotients,4actions, energy',energy,'boundary scalar defect',defect)
