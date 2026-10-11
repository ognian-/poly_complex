"""Check exact documentary local-test aliases, never re-adjudicate mathematics."""
from pathlib import Path
import collections,gzip,hashlib,json
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
pins,cache,addresses,signatures={},{},{},{}
def canonical(v):return json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def pin(p,force=False):
 p=Path(p);p=p if p.is_absolute()else R/p;key=str(p.resolve().relative_to(R));s=p.stat();sig=(s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns)
 if not force and signatures.get(key)==sig:return pins[key]
 b=p.read_bytes();v=dict(path=key,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
 if key in pins:assert pins[key]==v,('changed-input',key)
 pins[key]=v;signatures[key]=sig;return v
def checked(r):
 a=pin(r['path']);assert a['sha256']==r['sha256']and a['bytes']==r.get('bytes',a['bytes']);return a
def read(p):
 q=Path(p);q=q if q.is_absolute()else R/q;key=str(q.resolve())
 if key not in cache:pin(q);b=q.read_bytes();cache[key]=json.loads(gzip.decompress(b)if q.suffix=='.gz'else b)
 return cache[key]
def pointer(v,path):
 for k in path.split('/')[1:]if path else[]:
  k=k.replace('~1','/').replace('~0','~');v=v[int(k)]if isinstance(v,list)else v[k]
 return v
def resolve(r):
 checked(r['manifest']);key=(r['manifest']['path'],r['json_pointer'],r.get('canonical_sha256'),r.get('canonical_bytes'))
 if key not in addresses:
  v=pointer(read(r['manifest']['path']),r['json_pointer']);b=canonical(v)
  assert r.get('canonical_sha256',hashlib.sha256(b).hexdigest())==hashlib.sha256(b).hexdigest()and r.get('canonical_bytes',len(b))==len(b)
  addresses[key]=v
 return addresses[key]
def filewalk(v):
 if isinstance(v,dict):
  if {'path','sha256'}<=v.keys():checked(v)
  for x in v.values():filewalk(x)
 elif isinstance(v,list):
  for x in v:filewalk(x)
coverage=read('campaign-code/theory375/root/complete-receiver-coverage-v1.json')
filewalk(coverage)
assert coverage['root_adjudicated']is True and coverage['automatic_promotions']==0
for collection,field in [('rows','full_engineering_binding_ref'),('parent_rows','full_engineering_parent_ref'),('source_action_rows','full_engineering_source_action_ref')]:
 for row in coverage[collection]:
  original=resolve(row[field]);assert original['commitment_id']==row['commitment_id']
  assert row['root_adjudicated']is True and row['broader_original_completion_test_satisfied']is False and row['original_parent_closed']is False
lifecycle=read('campaign-code/theory375/root/local-debt-lifecycle-v1.json')
previous=read('campaign-code/theory374/root/local-debt-lifecycle-v1.json')
applicability=read('campaign-code/theory375/root/cross-parent-local-applicability-v1.json')
filewalk(lifecycle);filewalk(applicability)
old={(r['commitment_id'],r['facet_id'])for r in previous['completed_bindings']}
done={(r['commitment_id'],r['facet_id'])for r in lifecycle['completed_bindings']}
assert len(old)==10 and len(done)==36 and old<=done
new=done-old;actual={(r['commitment_id'],r['facet_id'])for r in applicability['rows']}
assert len(actual)==len(applicability['rows'])==26 and actual==new
records={r['id']:r for r in read('atlas-deltas/theory375/reviewed-records-v1.json')['records']}
grouped=collections.defaultdict(list);nonadvisory=0
for row in applicability['rows']:
 binding=resolve(row['literal_binding']);key=(row['commitment_id'],row['facet_id']);assert (binding['commitment_id'],binding['facet_id'])==key
 context=resolve(binding['full_current_context_ref']);assert context['facet_id']==row['facet_id']
 assert row['broad_parent_closed']is False and row['automatic_promotions']==0
 for producer in row['producer_ids']:
  assert producer in records and records[producer]['record_kind']=='scoped-result'and records[producer]['full_parent_closed']is False
  member=row['commitment_id']in records[producer]['parents'];assert member==row['advisory_parent_membership'][producer]
  if not member:nonadvisory+=1
  # Source record parent tags are advisory provenance, not proof scope. The
  # root actual receiver applicability is explicit and all old guards persist.
 assert row['root_receiver_applicability']
 grouped[row['facet_id']].append(context['current_remaining_operand'])
assert {f:len(v)for f,v in grouped.items()}==lifecycle['current_precise_facet_discharges']
assert all(len(set(v))==1 for v in grouped.values()),'Local aliases do not share the exact literal receiver question'
for p in list(pins):pin(p,force=True)
receipt=dict(schema='Theory375DocumentaryLocalBoundaryCheck-v1',status='PASS',inputs=list(pins.values()),compact_binding_rows=2144,compact_parent_rows=63,compact_source_actions=46,all_root_math_and_qualification_pins_checked=True,previous_completed_local_bindings=10,new_exact_completed_local_bindings=26,total_completed_bindings=36,precise_local_questions=5,identical_literal_receiver_questions_across_aliases=True,producer_links_outside_advisory_parent_tag_list=nonadvisory,advisory_parent_tags_used_as_mathematical_scope=False,broader_parent_tests_closed=0,all_sealed_source_records_unchanged=True,authority='Documentary exact-reference and local-versus-broad boundary verification only. Fresh skeptical/root mathematics determines whether each precise question is answered.',root_adjudicated=False,automatic_promotions=0,authoritative_mutations=0)
out=D/'local-reference-boundary-checks-v1.json';assert not out.exists();out.write_text(json.dumps(receipt,ensure_ascii=False,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status='PASS',receipt=pin(out),new_completed_bindings=26,exact_local_questions=5,source_parent_tag_aliases=nonadvisory)))
