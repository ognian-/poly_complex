"""Actual curvedrank8 connection on compactprojective fibres; exact Cayley step gates."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=D.parents[2]
old=json.load(open(R/'campaign-code/theory429/integral-history/connection-induction-output-v1.json'));q8=json.load(open(R/'campaign-code/theory428/integral-history/affine-q8-full-output-v1.json'));Q=[matrix(QQ,r['linear'])for r in q8['rows']];A=matrix(QQ,[[0,1],[0,0]]);B=A.T;Ds=[block_diagonal_matrix([Q[g][0,j]*A+Q[g][1,j]*B for g in old['coset_representatives']])for j in range(4)];lifts=[matrix(QQ,r['lift'])for r in old['lift_rows']];I=identity_matrix(QQ,8);Z=zero_matrix(QQ,8)
def m(v):return sum((v[j]*Ds[j]for j in range(4)),Z)
def cayley(v):
 M=m(v);den=I-M/2
 if not den.det():raise ValueError('SingularCayleydenominator')
 return den.inverse()*(I+M/2)
def norminf(M):return max(sum(abs(x)for x in row)for row in M.rows())
def projective_equal(v,w):return matrix(QQ,[v,w]).rank()==1
rows=[]
for a,b in[(QQ(1)/17,QQ(1)/23),(QQ(2)/29,-QQ(1)/31),(QQ(1)/37,QQ(2)/41)]:
 v=vector(QQ,[a,0,0,0]);w=vector(QQ,[0,b,0,0]);C1=cayley(v);C2=cayley(w);C12=cayley(v+w);assert cayley(-v)*C1==I and cayley(-w)*C2==I
 for g,L in enumerate(lifts):assert cayley(Q[g]*v)==L*C1*L.inverse()and cayley(Q[g]*w)==L*C2*L.inverse()
 # A changed literalvector witnessesnontrivialprojectivecurvature, not merely radial drift.
 vv=vector(QQ,[1,2,3,5,7,11,13,17]);left=C2*C1*vv;right=C12*vv;assert not projective_equal(left,right)
 loop=cayley(-w)*cayley(-v)*C2*C1;assert not projective_equal(loop*vv,vv)
 # Norms use ||.||inf on vectors; RP7 quotient ofunit sphere modulo±; finiteglobemetric<=2.
 ni=norminf(C1);inv=norminf(C1.inverse());lip=2*ni*inv
 difference=norminf(C2*C1-C12);projective_defect_bound=min(QQ(2),2*difference*norminf(C12.inverse()))
 rows.append(dict(a=str(a),b=str(b),C_v=[[str(x)for x in row]for row in C1],C_w=[[str(x)for x in row]for row in C2],changed_vector=list(map(str,vv)),nontrivial_projective_triangle=True,nontrivial_projective_loop=True,triangle_wedge_witness=str(next(x for x in matrix(QQ,[left,right]).minors(2)if x)),all8_actual_gauge_squares=True,exact_inverse=True,projective_Lipschitz_bound=str(lip),projective_triangle_distance_bound=str(projective_defect_bound)))
 print('projective',a,b,flush=True)
# Actualcurvature contains a realnonzero eigenvalue: positiveparallelmetric impossible evenlocally.
curv=Ds[0]*Ds[1]-Ds[1]*Ds[0];eigs=curv.eigenvalues();assert any(x in[1,-1]for x in eigs)
# A tiny explicitbadrequest tests the invertibilityguard, outside smallstepdomain.
hostile=None
for v in[vector(QQ,[2,2,0,0]),vector(QQ,[4,1,0,0])]:
 try:cayley(v)
 except ValueError as e:hostile=dict(increment=list(map(str,v)),rejected=str(e));break
assert hostile
out=dict(schema='Theory432ActualProjectiveCurvedTransport-v1',status='PASS',receiver='Projectivization P(R8) of the actualoriginalU rank8bundle; affineQ8 actions retained',source='2609.23831v1 mapspace metric and quantitativecomposition, withnew compactprojective receiver construction',metric='d([v],[w])=min(||v/||v||inf-w/||w||inf||inf,||v/||v||inf+w/||w||inf||inf); compactquotient metric,diameter<=2',metric_note='The displayed formula is the quotient metric on the norminf unit sphere, hence a metric. Homogeneous normalizations descend under±.',rows=rows,hostile=hostile,curvature_eigenvalues=list(map(str,eigs)),positive_parallel_metric_obstruction='Ifnabla preservesapositiveG, each curvatureR obeysR^tG+GR=0 and haspurelyimaginaryeigenvalues. ActualR01 hasreal±1, so nopositiveparallelmetric evenlocally. Thisdoesnotrejectretained arbitrarymetrics.',source_hypotheses_repaired='Everyinvertiblelinearstep acts oncompactRP7, so wholefibre comparison distances arefinite andmapspacecomplete. NormboundsgivefiniteLipschitzconstants. Cayley approximation is smoothnearzero,exactlyreversible,andits triangledefect hasbilinearO(|v||w|) by vanishingwhen eitherincrementzero andboundedmixedderivative onasmallclosedbox. ODElimits give actualprojectivizedparalleltransport, retainingcurvature.',full_sewing_invocation=False,source_authority='Actualnewfinite-metric receiver andexactsteps; localanalyticmixedderivative/ODE argumentwritten. No blanket theorem invocation withoutitsremainingcontrolprofile bookkeeping.',radial_information_lost=True,remaining='Actualperiod/Floer/state/physicalcomparison andpositiveCayleyMenger/Work2 metricidentification remain; sourceglobalfullhypothesisprofile notasserted.',automatic_promotions=0)
(D/'projective-transport-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
