from sage.all import *
from pathlib import Path
from itertools import product
import json,subprocess,hashlib,sys
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
sys.path.insert(0,str(D));from plane_pairing_inverse_v1 import execute
labels=list(product(range(8),repeat=3));n=512
G=matrix(QQ,n,n,lambda i,j:(1-(-7)**sum(a==b for a,b in zip(labels[i],labels[j])))//8)
assert G*G==64*G
H=matrix(ZZ,[[1]*8,[1]*4+[-1]*4,[1,1,-1,-1,0,0,0,0],[0,0,0,0,1,1,-1,-1],[1,-1,0,0,0,0,0,0],[0,0,1,-1,0,0,0,0],[0,0,0,0,1,-1,0,0],[0,0,0,0,0,0,1,-1]])
assert abs(H.det())==128 and H*H.T==diagonal_matrix(ZZ,[8,8,4,4,2,2,2,2])
Hdetail=H[1:,:];T=Hdetail.tensor_product(Hdetail).tensor_product(Hdetail)
assert T*G==64*T
hg=T*G*T.T;assert hg.is_diagonal() and all(x>0 for x in hg.diagonal())
def req(q,s='0',t='0'):
 return dict(schema='Theory430PlanePairingInput-v1',receiver='ordered512-plane-generated-rational-class-module',s=s,t=t,target_pairings=[str(x)for x in q])
requests=D/'requests';requests.mkdir(exist_ok=True)
cases=[('plane-ambient',G.column(0),'0','0'),('plane-changed',G*(T.row(13)+QQ(2)/3*T.row(207)),'1/3','-2/5')]
commands=[]
for name,q,s,t in cases:
 inp=requests/(name+'-v1.json');inp.write_text(json.dumps(req(q,s,t),indent=2)+'\n')
 cp=subprocess.run(['python3',str(D/'plane_pairing_inverse_v1.py'),str(inp)],capture_output=True,text=True,check=True);out=json.loads(cp.stdout)
 (D/(name+'-output-v1.json')).write_text(cp.stdout)
 w=zero_vector(QQ,n)
 for term in out['cycle_terms']:w[labels.index(tuple(term['root_labels']))]=QQ(term['coefficient'])
 assert G*w==q
 commands.append(dict(request=str(inp.relative_to(ROOT)),exit_code=cp.returncode,terms=len(out['cycle_terms']),exact_all512_pairings=True))
hostile=[]
for name,change in [('outside',lambda o:o['target_pairings'].__setitem__(0,'1')),('wrong-receiver',lambda o:o.update(receiver='arbitrary-H4')),('singular',lambda o:o.update(s='2')),('noncanonical',lambda o:o.update(t='2/6')),('bool',lambda o:o.update(s=True))]:
 o=req(zero_vector(QQ,n));change(o);p=requests/('plane-hostile-'+name+'-v1.json');p.write_text(json.dumps(o)+'\n');cp=subprocess.run(['python3',str(D/'plane_pairing_inverse_v1.py'),str(p)],capture_output=True,text=True)
 assert cp.returncode==2 and json.loads(cp.stdout)['status']=='REJECT';hostile.append(dict(name=name,reason=json.loads(cp.stdout)['reason']))
# Consume all36 actual transported cycle operands once as new inverse inputs.
wordpath=ROOT/'campaign-code/theory429/geometry/plane-transport-word-validation-v1.json';words=json.loads(wordpath.read_bytes())
for row in words['rows']:
 w=zero_vector(QQ,n)
 for t in row['plane_weights']:w[labels.index(tuple(t['root_exponents']))]=QQ(t['coefficient'])
 q=G*w;out=execute(req(q));v=zero_vector(QQ,n)
 for t in out['cycle_terms']:v[labels.index(tuple(t['root_labels']))]=QQ(t['coefficient'])
 assert G*(w-v)==0 and sum(w)==sum(v)==0
# Literal containment in symbolic moving family and primeness/dimension.
K=FractionField(PolynomialRing(QQ,names=('r','q','eta','s','t')));r,q,eta,s,t=K.gens()
P=PolynomialRing(K,names=('x0','x1','x2','x3','x4','x5'));x0,x1,x2,x3,x4,x5=P.gens()
F=x0**8+x1**8-x2**8+x3**8+x4**8-x5**8+s*x0**4*x1**4+t*x3**4*x4**4
J=P.ideal([x0-r*x1,x3-q*x4,x2-eta*x5]);rem=J.reduce(F)
assert rem==(r**8+s*r**4+1)*x1**8+(q**8+t*q**4+1)*x4**8-(eta**8+1)*x5**8
# The quotient by this monic linear ideal is K[x1,x4,x5], hence saturated,
# prime, projective dimension2 and degree1. No nonreduced multiplicity hidden.
out=dict(schema='Theory430FullPlaneInverseValidation-v1',status='PASS-PENDING-INDEPENDENT-REVIEW',rank=344,primitive_rank=343,exact_projector_identity=True,actual36_old_cycle_inputs=len(words['rows']),old_cycle_difference_in_cup_kernel=True,changed_public_invocations=commands,hostile_controls=hostile,Haar_matrix=[[int(v)for v in row]for row in H.rows()],Haar_abs_determinant=128,primitive_Haar_diagonal_entries=[str(x)for x in hg.diagonal()],primitive_Haar_diagonal_count=343,containment_remainder=str(rem),plane_coordinate_ring='K[x1,x4,x5]',source_scope='Actual512orderedplanes on smooth two-parameter octic; no arbitrary-H4 or integral-saturation extension',automatic_promotions=0,root_adjudicated=False)
(D/'plane-inverse-validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status=out['status'],old_inputs=len(words['rows']),hostiles=len(hostile),Haar_det=128)))
