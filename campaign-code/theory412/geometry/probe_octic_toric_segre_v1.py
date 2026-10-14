from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;rows=[]
for n in [8,3,1]:
 Q=matrix(ZZ,n,n,lambda i,j:(-1 if i==n-1 else -2)if i==j else (1 if abs(i-j)==1 else 0));d=vector(ZZ,range(1,n+1));assert d*Q*d==-n
 assert list(Q*d)==[0]*(n-1)+[-1] and abs(Q.det())==1
 rays=[vector(ZZ,[j,1])for j in range(1,n+1)]
 assert all(matrix(ZZ,[a,b]).det()==-1 for a,b in zip([vector(ZZ,[0,1])]+rays,rays+[vector(ZZ,[1,0])]))
 # Each smooth toric chart: q=s^a t^b,z=s^c t^d with consecutive ray valuations.
 chart=[];R=PolynomialRing(QQ,names=('s','t'));s,t=R.gens()
 fan=[vector(ZZ,[0,1])]+rays+[vector(ZZ,[1,0])]
 for v,w in zip(fan,fan[1:]):
  qq=s**v[0]*t**w[0];zz=s**v[1]*t**w[1];common=s**min(v[0],n*v[1])*t**min(w[0],n*w[1]);gs=[qq//common,zz**n//common];assert R.ideal(gs)==R.ideal(1)
  chart.append({'rays':[list(map(int,v)),list(map(int,w))],'q':str(qq),'z':str(zz),'common_base_factor':str(common),'resolved_generators':list(map(str,gs))})
 rows.append({'n':n,'actual_octic':n==8,'smooth_resolution_charts':chart,'exceptional_intersection_matrix':[list(map(int,r))for r in Q],'base_divisor_multiplicities':list(map(int,d)),'base_divisor_square':-n,'Segre_degree':n,'normalized_exceptional_self_intersection':str(-QQ(1)/n),'Rees_q_chart_singularity':f'A{n-1}'if n>1 else 'smooth'})
out={'schema':'Theory412OcticExactToricSegre-v1','actual_receiver':'The inherited actual transverse base ideal(q,z^8), on the same smooth two-dimensional slice','rows':rows,'unbounded_proof':'The regular fan with rays(j,1),1<=j<=n principalizes(q,z^n). Every consecutive determinant is1 in absolute value and every residual ideal isunit. Its exceptional intersection chain has(-2,...,-2,-1), and D=sum j E_j has D²=-n. The zero-dimensional Segre degree is therefore n.','new_result':'For the actual octic slice, normalized blowup chart qv=z8 retains an A7 singularity. Its smooth toric resolution has eight base valuations1,...,8 and Segre degree8. Replacing the thick center by its reduction gives degree1 and loses7.','global_qualification':'These toric Ej labels are slice valuations, not the original global E1,E2a,E2b,E3 marking. No24 global columns or global refined-Gysin assembly is inferred.','hostile':'A smooth base does not make the Rees blowup smooth; using the reduced point or determinant-only transition changes the Segre degree. n3 andn1 are changed receivers, not extra original boundary components.','remaining':'Join actual original global coordinate overlap polynomials, retain the sharedlength4 branch, and compute saturation/refined Segre gluing with all24 marked columns.','automatic_promotions':0}
(D/'octic-toric-Segre-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual(q,z8) toric resolution and Segre degree8')
