"""New cross-line probe: actual n3 cochain pullback loses the retained orbit."""
from pathlib import Path
from collections import defaultdict
from itertools import product
from fractions import Fraction
import datetime,hashlib,json,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent;sys.path.insert(0,str(ROOT/'apoly'))
import theory348_integral as C
I=C.AXIS_SETS[3][0]
G=list(product(range(3),repeat=4))
def pullback3(cochain):
 result={}
 for a in range(324):
  v,axes=C.decode_cell(3,a);total=0
  for ws in product(range(3),repeat=3):
   w=dict(zip(axes,ws));target=tuple((3*v[i]+w.get(i,0))%3 for i in range(4));total+=cochain.get(C.cell_address(target,axes),0)
  if total:result[a]=total
 return result
J={C.cell_address(v,I):1 for v in C.VERTICES if all(v[i]==2 for i in I)}
orbit={}
for g in G:
 j={C.cell_address(tuple((v[i]+g[i])%3 for i in range(4)),I):1 for v in C.VERTICES if all(v[i]==2 for i in I)};orbit[tuple(sorted(j.items()))]=j
assert len(orbit)==27
target={C.cell_address(v,I):1 for v in C.VERTICES}
for j in orbit.values():assert pullback3(j)==target
f={a:Fraction(1,27)for a in target};assert pullback3(f)==target
cycles=[C.boundary(4,{a:1},C.COMPLETED)for a in range(81)]+[C.coordinate_inclusion(3,{K:1})for K in C.AXIS_SETS[3]]
periods=[C.evaluate(target,c)for c in cycles];assert periods==[0]*81+[27,0,0,0]
out=dict(schema='Theory375NativePowerRetainedOrbitFeedback-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='PASS',actual_pullback='F3^* on ordinary integer/rational324cochains, computed from actual native27targetcell subdivisions',input_distinct_exact_unit_period_atoms=27,output_distinct_atoms=1,all27_images_equal=C.encode(target),input_mean_f=C.encode(f),pullback_mean_equals_output=True,output85periods=periods,output_G81_invariant=True,output_integer=True,input_minimum_Shannon_entropy='log27',output_minimum_Shannon_entropy='0 attained by invariantDirac',unit_period_guard_changed=True,mathematical_boundary='The profile changes compact1->27. This is not an entropy counterexample on the original profile, and is cohomology pullback, opposite to split-injective higher homotopy pushforward.',retained_object_feedback='A compiler/object map retaining all choices must explicitly retain the27-element fibre above the single pulled cochain; ordinary values and periods cannot recover it.',automatic_promotions=0,native_ports=0,full_parent_closed=False)
p=OUT/'native-power-selector-feedback-v1.json';assert not p.exists();p.write_text(json.dumps(out,ensure_ascii=False,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status='PASS',input_atoms=27,output_atoms=1,output_periods=periods[-4:],output_min_entropy=0,sha256=hashlib.sha256(p.read_bytes()).hexdigest())))
