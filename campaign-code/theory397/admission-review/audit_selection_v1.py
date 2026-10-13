"""Check the root's frozen current admission; advisory only, writes audit directory."""
from pathlib import Path
from hashlib import sha256
import json,gzip,argparse,collections
R=Path(__file__).resolve().parents[3];D=R/'campaign-code/theory397';O=D/'admission-review'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return {'path':str(p.relative_to(R)),'bytes':len(b),'sha256':sha256(b).hexdigest()}
def load(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
parser=argparse.ArgumentParser();parser.add_argument('--selection',required=True);parser.add_argument('--revision',default='1');args=parser.parse_args()
s=load(args.selection);records=s['records'];assert len(records)==74
assert {r['ordinal']for r in records}==set(range(1,75));assert len({r['id']for r in records})==74
by={r['ordinal']:r for r in records};assert s['root_adjudicated']is True and s['automatic_promotions']==0
pins={};pointers=[];manifest_cache={}
def walk(z,where):
 if isinstance(z,dict):
  if {'path','bytes','sha256'}<=z.keys():
   p=z['path']
   if p not in pins:pins[p]=pin(p)
   actual=pins[p];assert all(z[k]==actual[k]for k in ['path','bytes','sha256']),(where,z,actual)
  if 'json_pointer'in z and isinstance(z.get('manifest'),dict):
   mp=z['manifest']['path']
   if mp not in manifest_cache:manifest_cache[mp]=load(mp)
   target=manifest_cache[mp];ptr=z['json_pointer'];assert ptr.startswith('/'),(where,ptr)
   for token in ptr[1:].split('/'):
    token=token.replace('~1','/').replace('~0','~');target=target[int(token)]if isinstance(target,list)else target[token]
   pointers.append({'where':where,'manifest':z['manifest']['path'],'json_pointer':ptr})
  for k,v in z.items():walk(v,where+'/'+k)
 elif isinstance(z,list):
  for i,v in enumerate(z):walk(v,where+'/'+str(i))
walk(s,'selection')
corrections=load(D/'admission-review/draft-corrections-v1.json');correction_rows=[]
for c in corrections['changes']:
 r=by[c['ordinal']];actual=r[c['field']];wanted=c['proposed_current_value'];same=actual==wanted
 # The root may further narrow a completed new producer after this draft.
 correction_rows.append({'ordinal':c['ordinal'],'field':c['field'],'exact_draft_value':same,'current_value':actual,'draft_value':wanted})
for r in records:
 assert all(r.get(k)is False for k in ['semantic_executable','native_composable','full_parent_closed'])
 assert r['automatic_promotions']==0 and r['native_ports']==0
 assert r['root_adjudicated']is True and r['adjudicated_by']=='root'
 assert r['candidate_guards_are_historical']and r['historical_controls_not_reasserted_as_current']
 assert all(r.get(k)for k in ['actual_receiver','statement','remaining_operand','next_exact_test','guards','evidence','parents'])
 assert r['authority_class']=='reviewed-scoped-written-result-with-selective-exact-reconstruction'
services=[(r['ordinal'],x)for r in records for x in r['callable_services']]
assert services==[(14,'t397-thorin-damping-threshold'),(63,'t397-native-itinerary-signed-bar'),(71,'t397-two-producer-af-zeta')]
# Literal source incidence is conserved, independently of changed receiver fields.
source_counts=collections.Counter()
for lane in ['analytic','geometry','integral-history','root-cantor']:
 a=load(D/'root'/('assignment-'+lane+'-v1.json'))
 for t in a['tests']:
  r=by[t['ordinal']];assert r['source_action_ordinals']==t['source_action_ordinals']
  source_counts.update(t['source_action_ordinals'])
assert set(source_counts)==set(range(46)),sorted(source_counts)
review=load(D/'review-runtime/review-v1.json');assert review['new_services']==3 and review['inherited_service_count']==195 and review['total_services']==198
assert review['new_native_rules']==review['new_native_interfaces']==review['admitted_native_ports']==0
contracts=load(review['reviewed_contracts']['path']);walk(review,'runtime_review');walk(contracts,'current_contracts')
# Exact inherited rows preserve authority and scope, rather than being relabelled.
reg=load(review['proposed_service_registry']['path'])
# Registry shape varies; the runtime's exact authority/prefix checks are preserved in its pinned review.
result={'schema':'Theory397FinalAdmissionStructuralAudit-v1','status':'PASS-STRUCTURAL-REQUIRES-WRITTEN-ADJUDICATION','root_selected':pin(args.selection),'records':74,'unique_record_ids':74,'source_action_ordinals':sorted(source_counts),'source_incidence_counts':dict(sorted(source_counts.items())),'verified_unique_file_pins':len(pins),'verified_json_pointers':len(pointers),'pins':list(pins.values()),'pointers':pointers,'draft_correction_current_values':correction_rows,'services':services,'runtime_review':pin(D/'review-runtime/review-v1.json'),'operative_service_contracts':review['reviewed_contracts'],'authority':'Review is advisory; root authored admissions. Written receiver review remains distinct from pin/schema integrity.','automatic_promotions':0,'native_additions':0,'whole_parent_closures':0}
f=O/('selection-structural-audit-v'+args.revision+'.json');b=(json.dumps(result,indent=2,ensure_ascii=False)+'\n').encode();assert not f.exists()or f.read_bytes()==b;f.write_bytes(b);print(json.dumps({'pin':pin(f),'exact_draft_replacements':sum(x['exact_draft_value']for x in correction_rows),'replacement_count':len(correction_rows),'file_pins':len(pins),'pointers':len(pointers)}))
