"""Post-producer pass: retain residual physical coordinate after actual finite initialization."""
from fractions import Fraction as Q
from pathlib import Path
import json,hashlib,itertools
D=Path(__file__).parent;source=Path('campaign-code/theory395/integral-history/event-native-encoder-v1.json');x=json.loads(source.read_text());assert len(x['rows'])==36 and len(x['rejected_tail_classes'])==15
assert all(r['native']['full_inverse']and r['conditional_mass']=='1/36'for r in x['rows'])
rows=[];weights={0:Q(5,9),1:Q(4,9)}
for ij in range(36):
 lo,hi=Q(ij,36),Q(ij+1,36)
 for bits in itertools.product([0,1],repeat=3):
  a,b=Q(0),Q(1)
  for bit in bits:
   split=a+(b-a)*Q(4,9)
   if bit:a,b=a,split
   else:a,b=split,b
  h0=2*(lo+a/36)-1;h1=2*(lo+b/36)-1
  mass=(h1-h0)/2;prod=Q(1,36)
  for bit in bits:prod*=weights[bit]
  assert mass==prod;rows.append({'graphs':[ij//6,ij%6],'post_initialization_digits':list(bits),'h_interval':[str(h0),str(h1)],'conditional_mass_given_E':str(mass),'exact_factorization':True})
assert sum(Q(r['conditional_mass_given_E'])for r in rows)==1
out={'schema':'Theory395EventResidualPrimitive-v1','tests':[8,49,65],'producer':{'path':str(source),'bytes':source.stat().st_size,'sha256':hashlib.sha256(source.read_bytes()).hexdigest()},'actual_source':'Same registered finite z,u cylinder E with actual cube density45/128(1-z²)²(1-u²), h conditionally uniform[-1,1].','new_map':'H=(h+1)/2, K=floor36H, graphpair=(floorK/6,K mod6), R=36H-K. Retain R as an additional measurable source coordinate.','new_exact_law':'Conditional onE, (graphpair,R) is uniform on36pairs times uniform[0,1]. Weighted radix ofR gives iidBernoulli4/9, independent of the graphpair and hence both verified finite macro profiles.','joint_checks':rows,'checks':len(rows),'Gamma_DAG':'Split unused weighted digits into three disjoint subsequences; their biased product measures are independent. Their weighted CDF coordinates are three independent uniforms; inverse Gamma CDFs give shapes3/5,11/4,13/5, keepingA shared inA/B,A/C.','new_guard':'The existing finite machine initializer records only graphpair and discardsR. No deterministic function of its36 initial states can recover a diffuseR. The joint result requires retainingR explicitly; it is not an admitted native serializer/observer for continuum primitives.','physical_clock':'The event-to-state map and finite cut/inverse square are now supplied by integral-history. Smooth-force time semiconjugacy and timed primitive access remain absent; the wrapped-shear zero-entropy obstruction still applies.','source_effort':'Primary event encoder and36 native pair checks credited solely to integral-history. Analytic credits new residual-coordinate disintegration and288 exact joint-cylinder tests.','next':'Design an actually retained native observer/access port forR or its certified bits, and bind its observation times to the original physical clock without discarding the full-state guards.','automatic_promotions':0,'native_composition':False}
(D/'event-residual-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('actual event residual joint checks',len(rows))
