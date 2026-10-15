from pathlib import Path
import json,gzip,hashlib,ast,re,os
D=Path(__file__).parent;ROOT=Path.cwd();seen={};checked=0;errors=[]
def load(p):return json.loads(gzip.decompress(p.read_bytes())if p.name.endswith('.gz')else p.read_bytes())
def pin(p):
 b=p.read_bytes();return {'path':os.path.relpath(p.resolve(),ROOT),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def walk(z):
 global checked
 if isinstance(z,dict):
  if isinstance(z.get('path'),str)and isinstance(z.get('sha256'),str):
   p=Path(z['path'])
   if p.exists():
    key=str(p.resolve())
    if key not in seen:seen[key]=pin(p)
    actual=seen[key];checked+=1
    if z['sha256']!=actual['sha256']or('bytes'in z and z['bytes']!=actual['bytes']):errors.append([z,actual])
   else:errors.append({'missing_pin':z})
  for v in z.values():walk(v)
 elif isinstance(z,list):
  for x in z:walk(x)
files=[p for p in D.iterdir()if p.is_file()and p.name not in ['packet-validation-v1.json','advisory-packet-v1.json','handoff-manifest-v1.json']]
for p in files:
 if p.name.endswith('.py'):ast.parse(p.read_text())
 if (p.name.endswith('.json')or p.name.endswith('.json.gz'))and not p.name.startswith('search-'):walk(load(p))
 assert p.stat().st_size<100_000_000,p
op=load(Path('campaign-code/theory415/root/opening/integral-history-portfolio-v1.json'));rr=load(D/'proposed-records-v1.json')['records'];assert sorted(r['ordinal']for r in rr)==op['ordinal_list'];assert all(r['automatic_promotions']==0 and not r['root_adjudicated']and not r['full_parent_closed']for r in rr)
cov=load(D/'coverage-validation-v1.json');assert cov['status']=='PASS'and not cov['pending_peer_pins'];assert cov['mandatory_literal_rows']==len(op['literal_binding_obligations']['mandatory_literal_binding_indices'])
lit=load(D/'literal-facet-handoff-v1.json.gz')['rows'];assert {r['current_array_index']for r in lit}==set(op['literal_binding_obligations']['mandatory_literal_binding_indices']);assert sum(r['inherited_literal_completed']for r in lit)==3;assert all(r['full_literal_predicate_closed']for r in lit if r['inherited_literal_completed'])
disc=load(D/'discovery-consumer-probes-v1.json.gz')['rows'];expected={(x['discovery_id'],x['consumer_test_ordinal'])for x in op['complete_current_discovery_consumers']};assert expected<={(x['discovery_id'],x['consumer_test_ordinal'])for x in disc}
qs=load(D/'new-question-proposals-v1.json')['questions'];assert len(qs)==15 and all(not q['full_parent_closed']for q in qs)
eff=load(D/'effort-v1.json');assert eff['actual_estimated_paper_implementation_units']<=eff['actual_estimated_substantive_units'];assert eff['source_implementation_fraction']>=.25
v=load(D/'public-cli-validation-v1.json');assert len(v['actual_cli_cases'])==15 and sum(x['independent_256bit_endpoint_corner_checks']for x in v['independent_GEM_checks'])==40
signed=load(D/'signed-execution-status-v1.json');assert signed['status']=='BOUNDED-PENDING'and signed['theorem_credit']==0 and not signed['completed_new_homology_claims']
for r in load(D/'exact-source-reads-v1.json')['rows']:
 p=Path(r['source_path']);b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==r['sha256'];ls=b.decode().splitlines()
 for w in r['windows']:assert '\n'.join(ls[w['first_line']-1:w['last_line']])==w['text']
assert not errors,str(errors)[:5000]
# Exact ancestor files referenced by local scripts are pinned as recovery inputs.
deps={}
for p in D.glob('*.py'):
 for x in re.findall(r"(?:campaign-code|apoly)/[A-Za-z0-9_./-]+",p.read_text()):
  q=Path(x)
  if q.is_file()and not str(q).startswith(str(D)):deps[str(q)]=pin(q)
for x in ['apoly/theory345_overlap.py','campaign-code/theory361/run-python.sh']:
 q=Path(x)
 if q.exists():deps[x]=pin(q)
(D/'dependency-pins-v1.json').write_text(json.dumps({'schema':'Theory415IntegralHistoryDependencyPins-v1','baseline_commit':'2b853d8aef25d522f9d224df51fee018d18729b2','direct_literal_script_dependencies':list(deps.values()),'qualification':'All historical repository inputs additionally fixed by the baseline commit. CandidateCLIs use only their pinned standard-library entrypoints; their separately identified interfaces have no runtime data dependencies.','automatic_promotions':0},indent=2)+'\n')
out={'schema':'Theory415IntegralHistoryPacketValidation-v1','status':'PASS','files_parsed_or_checked':len(files),'pins_checked_including_repetitions':checked,'distinct_pinned_files':len(seen),'all_artifacts_under100MB':True,'frozen_search_transcripts':'Preserved as exact captured artifacts. Their nested archive-member text digests and historically pinned mutable backend files are not reinterpreted as present raw-file pins; authoritative current evidence pins are checked separately.','largest_artifact_bytes':max(p.stat().st_size for p in files),'record_count':len(rr),'coverage':cov,'new_questions':len(qs),'source_windows':6,'candidate_services':2,'public_cli_cases':15,'independent_GEM_Arb_endpoint_checks':40,'source_effort':{'estimated_substantive':eff['actual_estimated_substantive_units'],'estimated_implementation':eff['actual_estimated_paper_implementation_units'],'fraction':eff['source_implementation_fraction']},'bounded_pending_signed':True,'root_adoption_required':True,'automatic_promotions':0}
(D/'packet-validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS packet',len(files),'files',checked,'pins',len(seen),'distinct')
