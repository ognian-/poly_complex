"""Checked rational graph projectors on the actual C49; no native atlas mutation."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
from itertools import product
import json,sys
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
RECEIVER='actual-compact-C49-literal144-pullback-v1'
def checked(ref):
 p=(ROOT/ref['path']).resolve()
 if not p.is_relative_to(ROOT):raise ValueError('escaped evidence')
 b=p.read_bytes()
 if len(b)!=ref['bytes']or sha256(b).hexdigest()!=ref['sha256']:raise ValueError('changed evidence '+ref['path'])
 return b
def qmul(a,b):
 s,i=a;t,j=b
 if i==-1:return(s*t,j)
 if j==-1:return(s*t,i)
 if i==j:return(-s*t,-1)
 return((-1 if j==(i+1)%3 else 1)*s*t,3-i-j)
def mul(a,b):
 r=(b[0],(b[1]+a[2])%3 if b[1]>=0 else -1);s,j=qmul(a[:2],r);f=a[4]+b[4]
 return(s*(-1 if f>=2 else 1),j,(a[2]+b[2])%3,(a[3]+b[3])%3,f%2)
G=[(s,j,e,c,f)for(s,j),e,c,f in product(product((1,-1),range(-1,3)),range(3),range(3),range(2))];gi={g:i for i,g in enumerate(G)}
def execute(request):
 if type(request)is not dict or set(request)!={'receiver','factors','goal','coefficient_ring'}:raise ValueError('exact request fields required')
 if request['receiver']!=RECEIVER or request['coefficient_ring']!='Q':raise ValueError('actual C49 rational pullback receiver required')
 ids=request['factors'];goal=request['goal']
 if type(ids)is not list or not 1<=len(ids)<=12 or any(type(x)is not str for x in ids)or len(set(ids))!=len(ids):raise ValueError('one to12 distinct active factor IDs required')
 if goal not in('actual-C49-projector','primitive-CM15-H1'):raise ValueError('unprovided receiver or construction goal')
 pins=json.loads((D/'projector-service-inputs-v1.json').read_text())['inputs'];raws={n:checked(p)for n,p in pins.items()}
 data=json.loads(raws['cover-rational-factors-output-v1.json']);available={r['id']:r for r in data['factors']if r['H1_multiplicity']}
 if any(x not in available for x in ids):raise ValueError('unknown or inactive exact factor')
 selected=[available[x]for x in sorted(ids)];coeff=[sum((Q(r['central_projector'][i])for r in selected),Q(0))for i in range(144)]
 conv=[Q(0)]*144
 for i,x in enumerate(coeff):
  if x:
   for j,y in enumerate(coeff):
    if y:conv[gi[mul(G[i],G[j])]]+=x*y
 if conv!=coeff:raise ValueError('projector idempotence failed')
 if any(coeff[gi[mul(g,h)]]!=coeff[gi[mul(h,g)]]for g in G for h in G):raise ValueError('projector centrality failed')
 char={tuple(r['representative']):r['H1_trace']for r in json.loads(raws['cover-hodge-character-output-v1.json'])['character_classes']}
 # Obtain traces on every element via exact conjugacy, no character approximation.
 one=(1,-1,0,0,0);inverses={g:next(h for h in G if mul(g,h)==one)for g in G};trace={}
 for g,t in char.items():
  for x in G:trace[mul(mul(x,g),inverses[x])]=t
 rank=sum(c*trace[g]for c,g in zip(coeff,G));expected=2*sum(r['isotypic_abelian_dimension']for r in selected)
 if rank!=expected:raise ValueError('actual H1 rank failed')
 for p in pins.values():checked(p)
 return dict(schema='Theory433CheckedC49GraphProjector-v1',status='PASS'if goal=='actual-C49-projector'else'PARTIAL',receiver=RECEIVER,coefficient_ring='Q',selected_factors=sorted(ids),graph_terms=[dict(coefficient=str(c),normal_form=list(g),graph='Transpose graph {(g(P),P)} for literal coordinate map g=q eta^e z^c phi^f; acts by pullback')for c,g in zip(coeff,G)if c],normal_form_convention='q=sign*g_axis, axis−1 identity; g_jg_(j+1)=−g_(j+2); z=eta*kappa; phi²=−1',checked_idempotence=True,checked_centrality=True,H1_image_rank=int(rank),geometric_output='Rational sum of actual algebraic deck graphs; saturated coordinate ideals not expanded',target_H1_rank=0 if goal=='primitive-CM15-H1'else int(rank),remaining_operand='Higher tensor/cycle producer required: full actual Jacobian has zero Hom to primitiveCM15'if goal=='primitive-CM15-H1'else'Original98 integral/polarized marking and explicit factor quotient equations remain',independent_checker_calls=1,native_ports=0,native_composable=False,automatic_promotions=0,source_scope='Root-admitted written geometric proof must accompany exact finite checks',evidence=list(pins.values()))
def main():
 try:
  p=sys.argv[1];raw=sys.stdin.read()if p=='-'else Path(p).read_text()
  if len(raw)>100000:raise ValueError('request cap')
  out=execute(json.loads(raw));print(json.dumps(out,indent=2,allow_nan=False));return 0
 except (ValueError,TypeError,KeyError,IndexError,OSError)as e:
  print(json.dumps(dict(status='REJECT',reason=str(e),automatic_promotions=0)));return 2
if __name__=='__main__':raise SystemExit(main())
