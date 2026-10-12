from pathlib import Path
import json,gzip,hashlib,collections,functools
P=Path(__file__).resolve().parent;ROOT=P.parents[2]
@functools.lru_cache(None)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
a=json.load(open(ROOT/'campaign-code/theory387/continuity-prep/assignment-analytic-v1.json'));b=json.load(gzip.open(P/'literal-binding-applications-v1.json.gz','rt'))['rows'];q=json.load(open(P/'binding-source-qualifications-v1.json'))['qualifications'];t=json.load(open(P/'test-results-v1.json'))['tests'];s=json.load(open(P/'source-action-applications-v1.json'))['rows'];pa=json.load(open(P/'parent-applications-v1.json'))
key=lambda r:(r['commitment_id'],r['facet_id']);assert len(b)==950 and {key(r)for r in b}=={key(r)for r in a['original_binding_assignments']};assert all(not r['whole_binding_closed']and r['automatic_promotions']==0 and r['guard_by_guard_application']for r in b);assert len(q)==165 and collections.Counter(r['retained_source_action_ordinal']for r in q)=={6:97,39:68};assert len(t)==16 and {r['original_ordinal']for r in t}==set(a['test_ordinals_one_based']);assert len(s)==12 and {r['inventory_ordinal']for r in s}==set(a['owned_global_source_action_ordinals']);assert len(pa)==17
v=json.load(open(P/'validation-results-v1.json'));w=json.load(open(P/'final-targeted-validation-results-v1.json'));assert v['passed']and w['passed'];problems=[];checked=set()
def walk(x):
 if isinstance(x,dict):
  if isinstance(x.get('path'),str)and x['path'].startswith('campaign-code/theory387/analytic/')and 'sha256'in x:
   p=ROOT/x['path'];checked.add(str(p));
   if sha(str(p))!=x['sha256']:problems.append(x['path'])
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for file in ['test-results-v1.json','source-action-applications-v1.json','proposed-records-v1.json','callable-contracts-v1.json','source-exposure-v1.json','binding-source-qualifications-v1.json']:
 walk(json.load(open(P/file)))
walk(b);assert not problems,problems
out=dict(schema='Theory387AnalyticCoverageCheck-v1',status='PASS',exact_bindings=950,exact_parents=17,exact_owned_tests=16,exact_literal_sources=12,source6_qualifications=97,source39_qualifications=68,all950_have_original_guard_applications=True,distinct_local_pins_verified=len(checked),new_native_operations=0,all_broader_parents_pending=True,global_root_continuity_checker_still_required=True,automatic_promotions=0)
(P/'coverage-check-v1.json').write_text(json.dumps(out,indent=2));files=[]
for f in sorted(P.rglob('*')):
 if not f.is_file()or '__pycache__'in f.parts or f.name=='seal-v1.json':continue
 files.append(dict(path=str(f.relative_to(ROOT)),bytes=f.stat().st_size,sha256=sha(str(f))))
seal=dict(schema='Theory387AnalyticAdvisorySeal-v1',baseline='41e7f581721a6115b1001485f7c8d9141022e03d',authority='advisory; root alone adjudicates/promotes',coverage=out,files=files,automatic_promotions=0);(P/'seal-v1.json').write_text(json.dumps(seal,indent=2));print('PASS',len(files),'sealed files;',len(checked),'local pins')
