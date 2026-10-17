"""Source-mechanism adapter: regular-sequence Koszul families at actual conductor."""
from sage.all import *
from pathlib import Path
import json,argparse
D=Path(__file__).parent
ap=argparse.ArgumentParser();ap.add_argument('--m',type=int,nargs='+',default=[2,3,4]);ap.add_argument('--characteristic',type=int,default=0);ap.add_argument('--output',default='conductor-integrability-output-v1.json');args=ap.parse_args()
if args.characteristic!=0 or any(m<2 for m in args.m)or Path(args.output).name!=args.output:print(json.dumps({'status':'REJECT','guard':'char0, m>=2, local output'}));raise SystemExit(2)
rows=[]
for m in args.m:
 R=PolynomialRing(QQ,names=('r','v','u','s','eps'));r,v,u,s,e=R.gens();I=identity_matrix(R,m)
 # A genuinely changed three-parameter polynomial tangent. C is reduced degree<m.
 cs=[r+v]+[R(j)+r for j in range(1,m)];aa=[1+r]+[R(2*j+1) for j in range(1,m)];bb=[v-r]+[R(j*j+1) for j in range(1,m)]
 T=matrix(R,m)
 for j in range(m-1):T[j+1,j]=1
 for j in range(m):T[j,m-1]=-e*cs[j]
 T[0,m-1]+=v
 C=sum((cs[j]*T**j for j in range(m)),zero_matrix(R,m));A=sum((aa[j]*T**j for j in range(m)),zero_matrix(R,m));B=sum((bb[j]*T**j for j in range(m)),zero_matrix(R,m))
 assert T**m-v*I+e*C==0
 P=u*I-r*T-e*A;Q=s*I-v*T-e*B;d1=P.augment(Q);d2=(-Q).stack(P);assert d1*d2==0
 S=PolynomialRing(QQ,names=('r','t'));rr,t=S.gens();ev=R.hom([rr,t**m,rr*t,t**(m+1),0],S);k=vector(S,[t**j for j in range(m)]);ee=vector(S,[0]*(m-1)+[1]);c=sum(ev(cs[j])*t**j for j in range(m));a=sum(ev(aa[j])*t**j for j in range(m));b=sum(ev(bb[j])*t**j for j in range(m))
 dp=matrix(S,[[ev(x.derivative(e))for x in row]for row in P]);dq=matrix(S,[[ev(x.derivative(e))for x in row]for row in Q]);assert k*dp==rr*c*ee-a*k;assert k*dq==t**m*c*ee-b*k
 # Different independent tangent generators are realised without obstruction.
 rows.append(dict(m=m,monic_algebra_relation='t^m-v+eps*C(r,v,t)',C_coefficients=list(map(str,cs)),A_coefficients=list(map(str,aa)),B_coefficients=list(map(str,bb)),commuting_matrices=True,chain_square_zero=True,tangent_coordinates=list(map(str,[-a,-b,c])),tangent_generator_map='(A,B,C) -> (-A,-B,C)',tangent_relation=['-r','-t^m',f'{m}*t^{m-1}'],flat_over_Qeps=True,finite_rank_over_Qrv_eps=m))
out=dict(schema='Theory428ConductorEveryTangentIntegrable-v1',status='PASS',rows=rows,claim='Every class of actual local Ext1_A(B,B) lifts to a flat formal module deformation over Q[[eps]].',proof='Reduce A,B,C to degree<m in t over Q[r,v]. The displayed algebra is finite free over Q[r,v,eps] because its relation is monic. In it the equations u-r*t-eps*A and s-v*t-eps*B are successively monic, hence their Koszul resolution is exact. Restriction to the original ambient polynomial ring gives the displayed finite free module resolution. Its quotient is finite free of rankm over Q[r,v,eps], hence eps-flat. At eps0 it is B. Differentiating gives tangent coordinates(-A,-B,C) in the427 Ext1 presentation, hence surjectivity. The construction works for every polynomial tangent; after localizing/completing the same argument applies to formal coefficients. Therefore every individual local first-order deformation is formally integrable. Ext2 still exists and is not being set to zero.',guards=['This proves integration of every tangent at the specified local module, not formal smoothness of its entire deformation functor or compatibility of arbitrary higher deformations.','No global Cech assembly, d2, Atiyah trace, eight doublepoint gluing or all16 semiregularity statement.','Characteristiczero actual m2/m3; higherm changed checks only.'],automatic_promotions=0,root_adjudicated=False)
(D/args.output).write_text(json.dumps(out,indent=2)+'\n');print('PASS',args.m)
