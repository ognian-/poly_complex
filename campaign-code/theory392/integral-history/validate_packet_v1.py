"""Bounded packaging/guard and independent small certificate verification."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
from itertools import combinations
import json,gzip,importlib.util,copy
D=Path(__file__).parent
read=lambda p:json.loads(gzip.decompress(Path(p).read_bytes())if str(p).endswith('.gz')else Path(p).read_bytes())
cache={};digests={};seen=set();checks=[]
def pincheck(x):
 if isinstance(x,dict):
  if {'path','sha256','bytes'}<=x.keys():
   p=x['path'];b=cache.setdefault(p,Path(p).read_bytes());digest=digests.setdefault(p,sha256(b).hexdigest()) if p not in digests else digests[p];assert len(b)==x['bytes']and digest==x['sha256'],p;seen.add(p)
  for v in x.values():pincheck(v)
 elif isinstance(x,list):
  for v in x:pincheck(v)
for name in ['advisory-packet-v1.json','per-test-results-v1.json','literal-source-coverage-v1.json','complete-binding-handoff-v1.json','fresh-source-pins-v1.json','service-proposals-v1.json','cross-line-gauge-addendum-v1.json']:
 pincheck(read(D/name))
checks.append('all transitive manifest pins verified against bytes')
a=read('campaign-code/theory392/root/assignment-integral-history-v1.json');p=read(a['inputs']['portfolio']['path']);rows=read(D/'per-test-results-v1.json')['rows'];assert sorted(r['ordinal']for r in rows)==sorted(t['ordinal']for t in a['tests'])
for r in rows:
 n=r['ordinal'];ref=r['full_test_ref'];assert ref['manifest']['path']==a['inputs']['portfolio']['path']and ref['json_pointer']=='/tests/'+str(n-1);assert p['tests'][n-1]['ordinal']==n;assert not r['broader_parent_closed']and not r['whole_binding_coverage_from_this_test_alone']
b=read(D/'complete-binding-handoff-v1.json');old=read(a['inputs']['current_coverage']['path']);assert len(b['rows'])==750;assert sorted(r['row_index']for r in b['rows'])==sorted(a['binding_row_indices'])
for r in b['rows']:
 o=old['rows'][r['row_index']];assert r['original_completion_test']==o['original_completion_test']and r['original_parent_completion_test']==o['original_parent_completion_test'];assert not r['original_literal_guard_executed']and not r['whole_binding_closed']
s=read(D/'literal-source-coverage-v1.json');assert sorted(r['ordinal']for r in s['rows'])==a['literal_source_action_ordinals'];assert sorted(r['id']for r in s['supplemental_sources'])==sorted(a['supplemental_source_ids']);assert all(not r['literal_source_action_closed']for r in s['rows'])
checks.append('24 current portfolio references,22 literal sources,3 supplements,750 full original completion predicates preserved')
sp=read(D/'actual-spherical-prisms-v2.json.gz');ts=sp['sphere3_tetrahedra'];cs=sp['oriented_coefficients'];faces=Counter()
for tet,c in zip(ts,cs):
 for j in range(4):faces[tuple(tet[:j]+tet[j+1:])]+=c*((-1)**j)
assert not any(faces.values());assert len(set(tuple(t)for t in ts))==3816
assert sp['sphere3_fvector']==[958,4774,7632,3816]
checks.append('independent oriented sphere facet cancellation and tetrahedron uniqueness')
h=read(D/'heisenberg-full-face-verification-v1.json.gz');assert h['all_internal_faces_exactly_twice']and h['all_source_and_target_tetrahedron_volume_weights256'];assert(h['interior_polygon_faces'],h['boundary_polygon_faces'],h['paired_boundary_faces'])==(22122,1928,964)
d=read(D/'normalized-degree4-comparison-v1.json.gz');assert d['integral']and d['rank']==6 and d['augmented_rank']==6 and d['coefficients']==['0','0','0','1','0','0']and len(d['filler'])==6
w=read(D/'four-colour-phase-wavelets-v2.json');assert w['all_cubical_face_checks']==5184
for row in w['all35_phase_wavelets']:
 for t in row['tensor_levels']:
  m,n=t['levels'];assert t['cylinder_count']==2**m*3**n and t['tensor_detail_dimension']==2*2**m*3**n
checks.append('retained full-face Heisenberg, integral degree4 and corrected wavelet certificate consistency')
o=read(D/'off-double-wall-fibres-v1.json');assert [r['fixed_counts']['all']for r in o['rows']]==[4,4,4,4,2048,2816]
for r in o['rows']:
 assert sum(r['exact_stabilizer_counts']['order3'].values())+r['exact_stabilizer_counts']['full']+r['exact_stabilizer_counts']['trivial']==r['fixed_counts']['all']
g=read(D/'phase-prefix-relative-gauge-v1.json');assert g['prefix_count']==307 and g['exact_PF_total_one']and g['all_PF_weights_strictly_positive'];assert g['matrixunit_checks']==2901
checks.append('complete adjacent fibre arithmetic and actual prefix state certificate consistency')
spec=importlib.util.spec_from_file_location('svc',D/'four_colour_service_v1.py');svc=importlib.util.module_from_spec(spec);spec.loader.exec_module(svc)
pos=read(D/'four-colour-positive-input-v1.json');out=svc.execute(pos)
# JSON roundtrip normalizes addressed tuples to arrays.
assert json.loads(json.dumps(out))==read(D/'four-colour-positive-output-v1.json')
host=[]
for field,value in [('schema','bad'),('branching',[True,3,2,2]),('branching',[1,3,2,2]),('branching',[5,3,2,2]),('branching',[2,3,2]),('branching',[2.,3,2,2]),('cycle_length',6),('cycle_length',True)]:
 x=copy.deepcopy(pos);x[field]=value;host.append(x)
x=copy.deepcopy(pos);x['extra']=0;host.append(x);host.append([])
for x in host:
 try:svc.execute(x)
 except(ValueError,TypeError,KeyError):pass
 else:raise AssertionError('hostile accepted')
assert read(D/'four-colour-hostile-output-v1.json')['status']=='guard-rejected'
checks.append('callable constructor positive/changed receipts and10 independent malformed guard inputs')
e=read(D/'effort-accounting-v1.json');assert e['paper_execution_fraction']>=.4 and e['reading_and_administration_credit']==0
out=dict(schema='Theory392IntegralValidation-v1',status='pass',checks=checks,checked_unique_pins=len(seen),owned_test_count=24,source_count=22,supplement_count=3,binding_count=750,hostile_guard_cases=len(host),broader_parent_closures=0,automatic_promotions=0)
(D/'validation-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps(out,indent=2))
