from pathlib import Path
import ast,json,gzip,hashlib
D=Path(__file__).parent
read=lambda p:json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
A=read('campaign-code/theory398/root/assignment-integral-history-v1.json')
P=read(D/'proposed-records-v1.json')['records']; B=read(D/'complete-binding-handoff-v1.json.gz')['rows']
assert len(P)==24 and len(B)==750
assert {r['ordinal']for r in P}=={r['ordinal']for r in A['tests']}
assert {(r['commitment_id'],r['facet_id'])for r in B}==set(map(tuple,A['binding_pairs']))
C=read(A['inputs']['current_coverage']['path']); lookup={(r['commitment_id'],r['facet_id']):r for r in C['rows']}
for r in B:
 s=lookup[r['commitment_id'],r['facet_id']]
 for f in ['original_parent_question','original_parent_completion_test','original_question','all_context_indices']:assert r[f]==s[f],f
 assert r['literal_completion_test']==s['original_completion_test']
 assert not r['original_predicate_satisfied'] and not r['original_parent_closed']
 assert r['independent_experiment_count']==0
assert len({r['facet_id']for r in B})==259
S=read(D/'literal-source-coverage-v1.json')['source_actions'];assert len(S)==22 and {r['source_action_ordinal']for r in S}==set(A['literal_source_action_ordinals'])
SS=read(D/'supplemental-source-coverage-v1.json')['sources'];assert len(SS)==3 and {r['id']for r in SS}==set(A['supplemental_source_ids'])
DC=read(D/'discovery-consumer-results-v1.json')['rows'];assert len(DC)==54
assert {(r['consumer_test_ordinal'],r['discovery_id'])for r in DC}=={(r['consumer_test_ordinal'],r['discovery_id'])for r in A['additional_accepted_scope']['mandatory_current_discovery_pairs']}
assert all(r['original_question_refs']for r in DC)
assert read(D/'cross-lane-source-consumers-v1.json')['count']==5
seen=set();cache={};fail=[]
def walk(o):
 if isinstance(o,dict):
  if {'path','sha256','bytes'}<=o.keys():
   k=(o['path'],o['sha256'],o['bytes'])
   if k not in seen:
    seen.add(k);p=Path(o['path'])
    if not p.exists():fail.append(['missing',k])
    else:
     if str(p)not in cache:cache[str(p)]=pin(p)
     a=cache[str(p)]
     if a['bytes']!=o['bytes'] or a['sha256']!=o['sha256']:fail.append(['mismatch',k,a])
  for v in o.values():walk(v)
 elif isinstance(o,list):
  for v in o:walk(v)
jsons=list(D.glob('*.json'))+list(D.glob('*.json.gz'))
for p in jsons:
 if p.name in ['seal-v1.json','manifest-v1.json','validation-v1.json']:continue
 walk(read(p))
for p in D.glob('*.py'):ast.parse(p.read_text(),filename=str(p))
assert not fail,str(fail[:5])
files=[p for p in D.iterdir()if p.is_file()];assert all(p.stat().st_size<100_000_000 for p in files)
e=read(D/'effort-accounting-v1.json');assert e['paper_to_execution_units']*4>=e['substantive_work_units']
o=dict(schema='Theory398IntegralValidation-v1',passed=True,scope='Exact binding/context conservation, complete test/source/discovery coverage, all embedded file pins, Python syntax and file size. This is not independent mathematical proof.',counts=dict(tests=24,bindings=750,facets=259,literal_sources=22,supplements=3,mandatory_discovery_consumers=54,new_discovery_groups=16,cross_lane_source_consumers=5,backend_followups=4),distinct_embedded_pins_checked=len(seen),json_files_parsed=len(jsons),python_files_parsed=len(list(D.glob('*.py'))),all_files_below_100MB=True,largest_file=max((dict(path=str(p),bytes=p.stat().st_size)for p in files),key=lambda x:x['bytes']),paper_execution_units=e['paper_to_execution_units'],substantive_units=e['substantive_work_units'],automatic_promotions=0)
(D/'validation-v1.json').write_text(json.dumps(o,indent=2)+'\n');print(json.dumps(o))
