from fractions import Fraction as Q
from itertools import permutations
from collections import Counter
import json
from pathlib import Path

def sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1,len(p)))

def clean(c):
    return Counter({k:v for k,v in c.items() if v})

def boundary(c):
    out=Counter()
    for simplex,a in c.items():
        for i in range(len(simplex)):
            out[simplex[:i]+simplex[i+1:]] += a*(-1)**i
    return clean(out)

def level(c,t):
    return clean(Counter({tuple((t,v) for v in s):a for s,a in c.items()}))

def prism(c):
    out=Counter()
    for s,a in c.items():
        for i in range(len(s)):
            out[tuple((0,v) for v in s[:i+1])+tuple((1,v) for v in s[i:])] += a*(-1)**i
    return clean(out)

def linear_comb(*terms):
    out=Counter()
    for a,c in terms:
        for k,v in c.items(): out[k]+=a*v
    return clean(out)

cube=Counter()
for p in permutations(range(3)):
    vertices=[(0,0,0)]
    for i in p:
        v=list(vertices[-1]); v[i]=1; vertices.append(tuple(v))
    cube[tuple(vertices)]+=sign(p)
cube=clean(cube)
bc=boundary(cube)
pc=prism(cube)
pbc=prism(bc)
residual=linear_comb((1,boundary(pc)),(1,pbc),(-1,level(cube,1)),(1,level(cube,0)))
assert not residual
assert not boundary(bc)

B=23
D=[Q(1,B),Q(B),Q(1)]
assert D[0]*D[1]*D[2]==1
mid_det=Q(1)
for d in D: mid_det*=Q(1,2)*(1+d)
assert mid_det==Q(144,23) and mid_det!=1

# Two source-shaped final stay rows on one nonhalting control q,
# work alphabet {a,b}, blank b, both transitions write b and halt.
# Histories are represented as a finite marked head followed by an opaque
# arbitrary tail token; no initialized-tail assumption is used.
opaque_tails=('arbitrary-L','arbitrary-R','arbitrary-J')
targets=[('ready-h',opaque_tails[0],('work-b',opaque_tails[1]),
          ('record-stay-q-'+a,opaque_tails[2])) for a in ('a','b')]
forgot=[t[:3] for t in targets]
assert targets[0]!=targets[1] and forgot[0]==forgot[1]

report={
  'schema':'Theory356SevenReaderIndependentChecks-v1',
  'authority':'exact-local-computational-reconstruction; no source Lean build',
  'automatic_promotions':0,
  'prism':{'cube_terms':len(cube),'cube_coefficient_l1':sum(abs(v) for v in cube.values()),
           'boundary_terms':len(bc),'prism_terms':len(pc),
           'side_prism_terms':len(pbc),'identity_residual_terms':len(residual),
           'boundary_squared_residual_terms':len(boundary(bc)),
           'guards':'Formal endpoint vertex labels. Geometric realization and form integration are separate.'},
  'linear_interpolation_hostile':{'B':B,'diagonal':list(map(str,D)),
                                  'endpoint_determinant':'1','midpoint_determinant':str(mid_det)},
  'history_forgetting_hostile':{'retained_targets_distinct':True,'visible_outputs_collide':True,
                                'tails':'arbitrary independent opaque streams',
                                'source_component':'RecorderRules final stay rows; requires q nonhalt, move stay'},
  'precision':{'same_prefix_n_code_distance_upper':'B^(-n)',
               'uniform_full_history_positive_margin':False,
               'authority':'algebraic bound on radix cylinders; no floating point robustness claim'}
}
Path(__file__).with_name('exact_checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
