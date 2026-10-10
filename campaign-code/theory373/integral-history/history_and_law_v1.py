"""Fresh initialized-history and actual radial-law hostile controls."""
from pathlib import Path
from fractions import Fraction as Q
import json,random,hashlib
O=Path(__file__).resolve().parent;R=O.parents[2]
old=R/'campaign-code/theory372/integral-history/recorder-normal-corner-receipt-v1.json';receipt=json.loads(old.read_bytes())
M=24;tests=[]
for N in [1,2,3,8,16,32,64]:
 probability=Q(1,M**N);density=1/probability
 tests.append(dict(initialized_untouched_sites=N,cylinder_probability=str(probability),normal_density_on_cylinder=str(density),relative_entropy_to_uniform_corner=f'{N}*log(24)',transported_probability=str(probability),old_mark_guard='Use actual inverse-row transported marks, including recoveredread atsite0; targetworkbit cannot substitute'))
def mod1(x):return x-floor(x)
from math import floor
def retract(x):
 x=tuple(mod1(a)for a in x)
 if any((3*a).denominator==1 for a in x):return x
 v=tuple(floor(3*a)for a in x);c=tuple((Q(n)+Q(1,2))/3 for n in v);u=tuple(a-b for a,b in zip(x,c));norm=max(map(abs,u))
 if not norm:raise ValueError('Puncture')
 return tuple(mod1(a+b/(6*norm))for a,b in zip(c,u))
def sum4(x,y):return tuple(mod1(a+b)for a,b in zip(x,y))
def multiply(x,y):return retract(sum4(x,y))
rng=random.Random(37313);grid=[Q(k,12)for k in range(12)];witness=None
for attempt in range(10000):
 points=[]
 for j in range(3):
  p=[rng.choice(grid)for i in range(4)];p[rng.randrange(4)]=Q(rng.randrange(3),3);points.append(tuple(p))
 x,y,z=points
 try:left=multiply(multiply(x,y),z);right=multiply(x,multiply(y,z))
 except ValueError:continue
 if left!=right:witness=dict(x=[str(q)for q in x],y=[str(q)for q in y],z=[str(q)for q in z],radial_left=[str(q)for q in left],radial_right=[str(q)for q in right],all_bracket_operations_defined=True,strict_associativity=False);break
assert witness
out=dict(schema='Theory373InitializedHistoryAndRadialLawHostiles-v1',status='PASS',automatic_promotions=0,old_corner_input=dict(path=str(old.relative_to(R)),bytes=old.stat().st_size,sha256=hashlib.sha256(old.read_bytes()).hexdigest()),finite_initialized_cylinder_states=tests,whole_blank_tail=dict(probability=0,proof='ForN prescribed untouchedsites, uniform product measure is24^-N; decreasingcylinders have intersectionmeasure0. Awholefixedinfinite initialization is thus singular to the uniform Bernoulli cornertrace.',normal_whole_tail_state=False,limit_of_finite_normal_states='Weak*limit onthe cylindercontinuous algebra may exist, but is not a normal density onthe given L∞ measurequotient; a Dirac evaluation is not well-defined on μ-null equivalenceclasses.'),force_observer_obligation='A physical initialized-history/force detector requires either a genuinelynormal diffuse initialization with supplied channel, or a separatelydeclared atomic representation and a new comparison to the originalreceiver. Finitecorner trace transport does not supply it.',actual_punctured_partial_law='Addition onD={(x,y)inU²:x+y∈U}; inversepreservesU because2c0inA[3]; unit0inU; associativityoncommon domain x+y,y+z,total∈U.',radial_strict_law_hostile=witness,full_parent_closed=False)
(O/'history-initialization-and-radial-law-receipt-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print(json.dumps({'status':'PASS','radial_assoc_hostile':witness,'wholeblanktailnormal':False}))
