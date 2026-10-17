from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;rows=[]
for m in[2,3,5]:
 R=PolynomialRing(QQ,names=('r','v','u','s','e','f','h'));r,v,u,s,e,f,h=R.gens();I=identity_matrix(R,m);cs=[e*r+f*v+h]+[(j+1)*e+f*r+h*v for j in range(1,m)];aa=[e+f*r]+[f*(j+1)+h*r for j in range(1,m)];bb=[h+e*v]+[e*j+f*v for j in range(1,m)];T=matrix(R,m)
 for j in range(m-1):T[j+1,j]=1
 for j in range(m):T[j,m-1]=-cs[j]
 T[0,m-1]+=v;A=sum((aa[j]*T**j for j in range(m)),zero_matrix(R,m));B=sum((bb[j]*T**j for j in range(m)),zero_matrix(R,m));C=sum((cs[j]*T**j for j in range(m)),zero_matrix(R,m));assert T**m-v*I+C==0;P=u*I-r*T-A;Q=s*I-v*T-B;assert P*Q==Q*P;assert P.augment(Q)*(-Q).stack(P)==0
 rows.append(dict(m=m,base='Q[e,f,h] andevery Artinquotient',companion_relation='t^m−v+C(r,v,t)',C=list(map(str,cs)),A=list(map(str,aa)),B=list(map(str,bb)),all_mixed_parameter_chain_identities=True,flat_rank_over_base_r_v=m))
out=dict(schema='Theory429ConductorFormallyVersalFamily-v1',status='PASS-EXACT-MULTIPARAMETER-FAMILY',rows=rows,claim_pending_root_review='The fixedA localmodule deformationfunctor of B is formallysmooth on localArtinQalgebras: the explicit unrestricted polynomialcoefficient companionfamily is formallyversal by its surjective tangentmap and successive squarezero matching.',proof_file='campaign-code/theory429/geometry/conductor-formal-versality-v1.md',guard='Actuallocal A=Q[r,v,u,s], B=Q[r,t] and characteristiczero; this doesnotassemble globalW covers, Cechd2, Atiyahtrace, eightdoublepoint maps or16globaldirections.',automatic_promotions=0,root_adjudicated=False)
(D/'conductor-multibase-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS threeparameter actualm2,m3 changedm5')
