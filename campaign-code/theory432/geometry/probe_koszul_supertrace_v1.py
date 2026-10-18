from sage.all import *
from pathlib import Path
import json,itertools
D=Path(__file__).parent;P=PolynomialRing(QQ,12,'a');a=P.gens();basis=list(range(8));wed=[];con=[]
for j in range(3):
 W=zero_matrix(P,8);C=zero_matrix(P,8)
 for m in basis:
  sign=(-1)**sum(bool(m&(1<<k))for k in range(j+1,3))
  if not m&(1<<j):W[m|(1<<j),m]=sign
  else:C[m^(1<<j),m]=sign
 wed.append(W);con.append(C)
for i in range(3):
 for j in range(3):assert wed[i]*con[j]+con[j]*wed[i]==(identity_matrix(P,8)if i==j else zero_matrix(P,8))
# Derivatives in separate coordinate pairs: df_i=(a4i,a4i+1), dg_i=(a4i+2,a4i+3).
partials=[]
for i in range(3):partials += [a[4*i]*wed[i]+a[4*i+2]*con[i],a[4*i+1]*wed[i]+a[4*i+3]*con[i]]
U=prod(partials);st=sum((-1)**m.bit_count()*U[m,m]for m in basis);detjac=prod(a[4*i]*a[4*i+3]-a[4*i+1]*a[4*i+2]for i in range(3));assert st==-detjac
# Parity shift reverses the supertrace, precisely as a syzygy inK0 reverses primitive character.
assert sum((-1)**(m.bit_count()+1)*U[m,m]for m in basis)==-st
out=dict(schema='Theory432KoszulSupertraceConventionControl-v1',status='PASS-CONTROL-ONLY',operators='Right wedge and right contraction as source3.3, even-minus-odd supertrace, coordinate order(f0,g0,f1,g1,f2,g2)',supertrace=str(st),paired_jacobian=str(detjac),supertrace_over_paired_jacobian=-1,parity_shift_reverses_sign=True,source_windows=['2609.12759v1 PDF2 equation1.3 syzygy sign','PDF14 Theorem3.6 displayedprefactor and following parity sentence','PDF18 proof finalprefactor','PDF20 Theorem3.11 determinantproof'],conclusion='The actual operator convention has a verified parity sign. Any use on the surface must retain the syzygy parity and calibrate the residue normalization against a genuine smooth completeintersection control. This computation alone does not adjudicate the apparent source prefactor mismatch.',source_error_claim=False,original_octic_coefficients_computed=False,automatic_promotions=0);(D/'koszul-supertrace-control-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS Koszulsupertrace sign andshiftcontrol')
