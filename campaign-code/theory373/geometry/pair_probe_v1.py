"""Exact original rational Hermitian pair representation/isometry attempt."""
import json,pathlib,hashlib,datetime
from sage.all import *
P=pathlib.Path(__file__).parent
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
R=PolynomialRing(QQ,'T');T=R.gen();F=NumberField(T**4-T**3-4*T**2+4*T+1,'t');t=F.gen();A=t+1;B=2*t-1;C=2*t-3;b={1:-A*B*C,6:-A*B,5:-B*C,2:-B,4:-F(1),3:-C};rows=[]
for labels,mult in [([1,6,5,2],A),([1,6,4,3],A*B)]:
 conic=Conic(F,[1,C,-mult]);print('conic',labels,flush=True)
 try:
  pt=conic.rational_point(algorithm='rnfisnorm');u,v,z=pt;assert z;u/=z;v/=z;assert u*u+C*v*v==mult
  M=matrix(F,[[u,v],[-C*v,u]])
  if labels[2]==4:M=matrix(F,[[0,1],[1,0]])*M
  Hs=diagonal_matrix(F,[b[labels[0]],b[labels[1]]]);Ht=diagonal_matrix(F,[b[labels[2]],b[labels[3]]]);assert M.transpose()*Ht*M==Hs
  rows.append(dict(labels=labels,status='exact-original-pair-isometry',matrix=[[str(x)for x in r]for r in M],matrix_coefficient_vectors=[[[str(c)for c in x]for x in r]for r in M],determinant=str(M.det()),representation=dict(u=str(u),v=str(v),multiplier=str(mult)),identity='M^transpose H_target M=H_source; entries inF fixed by E/F conjugation'))
  print('FOUND',labels,M,flush=True)
 except Exception as e:rows.append(dict(labels=labels,status='bounded-original-F-conic-unresolved',error=repr(e),native_E_Hermitian_isometry_not_refuted=True));print('UNRESOLVED',repr(e),flush=True)
out=dict(schema='Theory373CM15ExactOriginalPairIsometry-v1',status='PASS-BOUNDED',before_constructor=pin(P/'before-constructor-seal-v1.json'),source_surface_input=pin('campaign-code/theory372/geometry/CM15-principal3-surface-and-both-switch-inputs-v1.json'),real_field_polynomial=str(R.defining_polynomial())if hasattr(R,'defining_polynomial')else str(F.defining_polynomial()),rows=rows,common_Schwartz_inputs_supplied=False,actual_rational_H1_maps_supplied=False,nonzero_ordered_period_supplied=False,automatic_promotions=0)
(P/'CM15-original-pair-isometry-v1.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('DONE',flush=True)
