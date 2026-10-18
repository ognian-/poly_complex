"""Complete marked Pham signature -> actual bounded plane cycle equations."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json,re,sys
MARK='DS-Pham-z=(x1,x0,x4,x3,eta*x5,eta*x2)-eta=exp(pi*i/8)-a1..a5=0..6-lex'
RECEIVER='actual-central-octic-DS-Pham-fixed512'
SMALL=list(product(range(7),repeat=3)); BIG=list(product(range(7),repeat=5))
BI={x:i for i,x in enumerate(BIG)}
def rational(x):
 if type(x)is not str or not re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',x):raise ValueError('Canonical rational string required')
 q=F(x)
 if str(q)!=x or q.numerator.bit_length()>128 or q.denominator.bit_length()>128:raise ValueError('Canonical rational or bit bound')
 return q
def predicted(c,a):
 d=(a[0],(a[2]-a[1])%8,(a[4]-a[3])%8)
 return sum(((-1)**sum(e)*c.get(tuple((d[j]-e[j])%8 for j in range(3)),F(0)) for e in product(range(2),repeat=3)),F(0))
def execute(o):
 if type(o)is not dict or set(o)!={'schema','receiver','mark','mode','degree','signature'}:raise ValueError('Exact input fields required')
 if o['schema']!='Theory432PhamCycleInput-v1' or o['mark']!=MARK or o['receiver']!=RECEIVER:raise ValueError('Exact transported geometric Pham mark required; original24 is not this mark')
 if o['mode'] not in ['integral','rational']:raise ValueError('Explicit coefficient mode required')
 if type(o['signature'])is not list or len(o['signature'])!=16807:raise ValueError('Full16807 entries required')
 sig=list(map(rational,o['signature']));degree=rational(o['degree'])
 if o['mode']=='integral' and any(v.denominator!=1 for v in sig+[degree]):raise ValueError('Integral input requested')
 c={b:sig[BI[(b[0],0,b[1],0,b[2])]]for b in SMALL}
 for axis in range(3):
  for b in SMALL:
   if b[axis]>0:
    prev=list(b);prev[axis]-=1;c[b]+=c[tuple(prev)]
 if any(predicted(c,a)!=s for a,s in zip(BIG,sig)):raise ValueError('Full signature outside fixed512plane span')
 m=(degree-sum(c.values(),F(0)))/8
 if o['mode']=='integral' and m.denominator!=1:raise ValueError('Integral degree congruence modulo8 fails')
 weights=dict(c)
 for b in range(8):weights[(b,0,0)]=weights.get((b,0,0),F(0))+m
 terms=[dict(root_labels=list(b),coefficient=str(v),ideal=[f'x0-eta*zeta^{b[0]}*x1',f'x3-eta*zeta^{b[1]}*x4',f'x2-eta*zeta^{b[2]}*x5'],dimension=2,degree=1,reduced_multiplicity=1)for b,v in sorted(weights.items())if v]
 assert sum(weights.values(),F(0))==degree
 return dict(schema='Theory432PhamCycleOutput-v1',status='PASS',mode=o['mode'],mark=MARK,coefficient_field='Q(eta), eta=exp(pi*i/8), zeta=eta²',hypersurface='x0^8+x1^8−x2^8+x3^8+x4^8−x5^8',
  degree=str(degree),hyperplane_square_coefficient=str(m),cycle_terms=terms,full_signature_entries_verified=16807,
  primitive_embedding_source='Degtyarev–Shimada Corollary1.6: rank344 fixed-plane image primitive in actual H4(Z)',
  class_equality='The output has exactly the supplied complete Pham signature and degree. For an actual class in this specified geometric mark, nondegeneracy identifies its rational cohomology class uniquely.',
  guards=['Caller supplied integer lists alone do not certify an arbitrary external cochain or period mark.','No original24 comparison, effectivity, Chow rational equivalence, general Hodge algorithm, or all-pairing saturation is inferred.','The explicit signature formula is for the central fiber; primitive embedding also holds for the smooth separated-binary family.'],automatic_promotions=0,native_composable=False,formally_verified=False)
def main():
 if len(sys.argv)!=2:raise ValueError('Usage: pham_cycle_constructor_v1.py REQUEST.json')
 b=Path(sys.argv[1]).read_bytes()
 if len(b)>1048576:raise ValueError('Input byte bound')
 def pairs(xs):
  d={}
  for k,v in xs:
   if k in d:raise ValueError('Duplicate field')
   d[k]=v
  return d
 o=json.loads(b,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in()).throw(ValueError('Nonfinite input')))
 print(json.dumps(execute(o),sort_keys=True))
if __name__=='__main__':
 try:main()
 except(ValueError,TypeError,KeyError,ZeroDivisionError)as e:
  print(json.dumps(dict(status='REJECT',reason=str(e),automatic_promotions=0)));sys.exit(2)
