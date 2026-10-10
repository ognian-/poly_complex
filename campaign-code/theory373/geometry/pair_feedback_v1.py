"""Feedback round: missing F-conic point is not E-Hermitian obstruction."""
import pathlib,json,hashlib,itertools
from sage.all import *
P=pathlib.Path(__file__).parent
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
R=PolynomialRing(QQ,'T');T=R.gen();F=NumberField(T**4-T**3-4*T**2+4*T+1,'t');t=F.gen();A=t+1;B=2*t-1;C=2*t-3;D=4-t*t;E=CyclotomicField(15,'zeta');zeta=E.gen();tf=zeta+zeta**-1;emb=F.hom([tf],E);delta=zeta-zeta**-1;bar=E.hom([zeta**-1],E);assert delta*bar(delta)==emb(D)
probes=[];found=None
for y,w in itertools.product(range(4),repeat=2):
 if y==w==0:continue
 rhs=A-D*y*y-C*D*w*w;co=Conic(F,[1,C,-rhs])
 try:
  pt=co.rational_point(algorithm='rnfisnorm');x,v,zz=pt;assert zz;x/=zz;v/=zz
  uE=emb(x)+y*delta;vE=emb(v)+w*delta;assert uE*bar(uE)+emb(C)*vE*bar(vE)==emb(A)
  M=matrix(E,[[uE,vE],[-emb(C)*bar(vE),bar(uE)]])
  Ht=diagonal_matrix(E,[emb(-B*C),emb(-B)]);Hs=diagonal_matrix(E,[emb(-A*B*C),emb(-A*B)]);Mstar=M.apply_map(bar).transpose();assert Mstar*Ht*M==Hs
  found=dict(y=y,w=w,x=str(x),v=str(v),u_E=str(uE),v_E=str(vE),matrix=[[str(a)for a in r]for r in M],E_power_basis_matrix=[[[str(c)for c in a]for a in r]for r in M],determinant=str(M.det()),identity='bar(M)^transpose diag(b5,b2)M=diag(b1,b6)');probes.append(dict(y=y,w=w,status='exact-found'));print('FOUND',found,flush=True);break
 except ValueError:probes.append(dict(y=y,w=w,status='no-F-conic-point-for-fixed-yw'));print('miss',y,w,flush=True)
out=dict(schema='Theory373CM15OriginalPairFeedback-v1',status='PASS-EXACT-ORIGINAL-E-HERMITIAN'if found else'BOUNDED-MISSING-E-WITNESS',first_probe=pin(P/'CM15-original-pair-isometry-v1.json'),question_change='ActualfirstoriginalFconicno-point invites full E/F conjugate norm representation; no obstruction to originalHermitianpair inferred.',E='Q(zeta15)',F_embedding='t->zeta15+zeta15^-1',delta='zeta15-zeta15^-1',norm_delta='4-t^2',fixed_parameter_probes=probes,first_switch_isometry=found,second_switch_isometry_input='CM15-original-pair-isometry-v1.json /rows/1',actual_common_Schwartz_inputs=False,actual_common_level_rational_H1_maps=False,nonzero_ordered_period=False,automatic_promotions=0)
(P/'CM15-original-pair-isometry-feedback-v1.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
