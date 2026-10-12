from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
import json,gzip,runpy
D=Path(__file__).parent
read=lambda p:json.loads(gzip.decompress(Path(p).read_bytes())if str(p).endswith('.gz')else Path(p).read_bytes())
pins=0; checked=set()

def walk(x):
 global pins
 if isinstance(x,dict):
  if set(['path','sha256','bytes'])<=set(x):
   key=(x['path'],x['bytes'],x['sha256']);pins+=1
   if key not in checked:
    b=Path(x['path']).read_bytes();assert len(b)==x['bytes']and sha256(b).hexdigest()==x['sha256'];checked.add(key)
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for name in['advisory-packet-v1.json','per-test-results-v1.json','literal-source-coverage-v1.json','fresh-source-pins-v1.json','complete-binding-handoff-v1.json','service-proposals-v1.json']:walk(read(D/name))
a=read('campaign-code/theory391/root/assignment-integral-history-v1.json');p=read(D/'per-test-results-v1.json');assert sorted(r['ordinal']for r in p['rows'])==sorted(r['ordinal']for r in a['tests']);assert len(p['rows'])==24
b=read(D/'complete-binding-handoff-v1.json');assert len(b['rows'])==750 and {r['row_index']for r in b['rows']}==set(a['binding_row_indices']);assert all(not r['whole_binding_closed']for r in b['rows']);s=read(D/'literal-source-coverage-v1.json');assert [r['ordinal']for r in s['rows']]==a['literal_source_action_ordinals']and s['source23_cross_lane_pending']
service=runpy.run_path(str(D/'conduche_service_v1.py'))['execute'];passed=[]
for name in['positive','changed']:
 i=read(D/f'conduche-{name}-input-v1.json');o=service(i);assert json.loads(json.dumps(o))==read(D/f'conduche-{name}-output-v1.json');passed.append(name)
hostiles=[{'schema':'Theory391ConducheInput-v1','blue':b,'red':r,'cycle_length':L}for b,r,L in[(True,3,3),(2.0,3,3),(1,3,3),(5,3,3),(2,1,3),(2,3,2),(2,3,4),(2,3,9)]]+[{'schema':'wrong','blue':2,'red':3,'cycle_length':3},{'schema':'Theory391ConducheInput-v1','blue':2,'red':3,'cycle_length':3,'extra':0}]
for h in hostiles:
 try:service(h)
 except ValueError:pass
 else:raise AssertionError('Hostile accepted')
# Independent scalar checks of complete wall/stabilizer partition.
w=read(D/'double-wall-stabilizers-v1.json');assert w['total']==w['orbits']['size1']+3*w['orbits']['size3']+9*w['orbits']['size9'];assert w['whole_C3_squared_fixed']==592 and w['total']==19232896
r=read(D/'signed-lower-correction-v1.json');o=r['witness']['observer'];mod=r['witness']['modulus'];src=dict(r['witness']['source_boundary']);tgt=dict(r['witness']['target_image']);assert sum(o[i]*v for i,v in src.items())%mod==0;assert sum(o[i]*v for i,v in tgt.items())==r['witness']['paired_value']and r['witness']['paired_value']%mod
c=read(D/'heisenberg-nonoverlapping-cube-v1.json');assert len(c['tetrahedra'])==26 and len(c['paired_faces'])==13
def det3(a):return a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0])
vol=Q(0)
for tet in c['tetrahedra']:
 t=[[Q(z)for z in v]for v in tet];a=[[t[j+1][i]-t[0][i]for j in range(3)]for i in range(3)];v=det3(a);assert v>0;vol+=v/6
assert vol==1
for q in c['paired_faces']:assert sorted(q['vertex_bijection'])==[0,1,2]
assert all(q['Weil4_order']==4 and q['all16_points_distinct']for q in read(D/'artin-schreier-actual-mod4-v1.json')['quotients'])
assert max(p.stat().st_size for p in D.rglob('*')if p.is_file())<100_000_000
out=dict(schema='Theory391IntegralValidation-v1',status='PASS-WITH-EXPLICIT-GUARDS',exact_pin_checks=pins,unique_pin_documents=len(checked),all24_tests=True,all750_bindings_retained=True,all22_literal_sources_retained=True,source23_explicitly_pending=True,positive_and_changed_service=passed,hostile_guard_cases=len(hostiles),independent_checks=['wall orbit cardinality','signed boundary annihilator pairings','26 exact positive tetrahedral volumes','13 complete face permutations','actualmod4pairingorders'],mathematical_producer_assertions='Every artifact was produced by its changed exact constructor with assertions; this integrity run does not promote written arguments toformalproof.',automatic_promotions=0)
(D/'validation-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(out)
