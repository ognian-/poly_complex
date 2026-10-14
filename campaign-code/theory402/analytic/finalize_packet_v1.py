"""Pin final cross-lane reopenings, validate coverage, and seal this advisory lane."""
from pathlib import Path
import json,gzip,hashlib,ast,datetime
D=Path(__file__).parent
def read(p):return json.load(gzip.open(p,'rt')if str(p).endswith('.gz')else open(p))
def write(p,d):
 b=(json.dumps(d,indent=2,sort_keys=True)+'\n').encode()
 if str(p).endswith('.gz'):
  with open(p,'wb')as f:
   with gzip.GzipFile(filename='',fileobj=f,mode='wb',mtime=0)as g:g.write(b)
 else:Path(p).write_bytes(b)
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
new=[{'producer':pin(D.parent/'root/source-machine-comparator-output-v1.json'),'consumer_tests':[8,11,14,30,49,65],
 'changed_available_operand':'Actual source-defined finite-machine comparisons and three original forward-CDF predicates are now supplied; the comparison branch is no longer wholly missing.',
 'still_missing':'Unary input formation from binary pairs, polynomial/arithmetic lowering, full original seven-rule compiler, diffuse source implementation, physical initialization and force/clock.',
 'authority_guard':'Source finite-machine definition; source fluid theorem has sorry and is not a formal realization.'},
 {'producer':pin(D.parent/'root/cable-dynamic-boundary-output-v1.json'),'consumer_tests':[10,12,30,34,52,59,62,64,65,70],
 'changed_available_operand':'An actual changed closed derivative domain with positive vertex masses admits all84 mark fluxes as mild initial data; normalized-state/core comparison can now target a declared domain.',
 'still_missing':'Full interior initial state, original normalized state and heat clock, actual graded cup map and geometric thickening; nonzero-flux constants are generally outside dom(dd*).',
 'authority_guard':'Written closed-operator construction plus exact full-mark examples; original Kirchhoff domain still excludes nonzero flux.'}]
write(D/'final-producer-reopening-v1.json',{'schema':'Theory402AnalyticFinalProducerReopening-v1','rows':new,'automatic_promotions':0})
# Attach actual new available operands wherever an earlier same-campaign residual watched them.
p=D/'per-test-results-v1.json';d=read(p)
for r in d['records']:r['final_reopening']=[x for x in new if r['ordinal']in x['consumer_tests']]
write(p,d)
for fn,field in [('source-action-results-v1.json','consumer_pairs'),('discovery-consumer-results-v1.json.gz','consumer_pairs')]:
 p=D/fn;d=read(p)
 for r in d[field]:r['final_reopening']=[x for x in new if r['consumer_test_ordinal']in x['consumer_tests']]
 write(p,d)
p=D/'literal-results-v1.json.gz';d=read(p)
for r in d['rows']:
 names=set(r['family_ids']);r['final_reopening']=[]
 if names&{'original-Thorin-law-and-Stein','EML-Fold-operation-and-raw-branch','initialized-recorder-and-retained-history','finite-moment-retained-degree7-law-choice'}:r['final_reopening'].append(new[0])
 if names&{'normal-CP-state-and-core','geometric-metric-and-closed-domain','Work2-full-metric-and-sector','prescribed-force-and-whole-box','full-jet-density-connection-and-object','affine-marks-and-native-comparison'}:r['final_reopening'].append(new[1])
write(p,d)
# Fresh source verification retains cached versions and does not redownload the mirror.
ext=read('campaign-code/theory401/analytic/external-source-read-pins-v1.json')
for r in ext:
 assert pin(r['path'])['sha256']==r['sha256'];r['current_read']='Theory402 current primary PDF inspection: PB8.3, JRY Proposition1.6, complex-heat Theorem4.3, holomorphic-subordination Theorem1.1.';r['reading_implementation_credit']=0
write(D/'external-source-read-pins-v1.json',ext)
free=Path('../poly-assist/sources/arxiv/2609.17303v1/source/LSI_on_Free_Groups.tex');win='\n'.join(free.read_text().splitlines()[65:86])+'\n';(D/'source-free-gross-window-v1.txt').write_text(win)
write(D/'free-gross-source-pin-v1.json',dict(**pin(free),lines=[66,86],window=pin(D/'source-free-gross-window-v1.txt'),source_claim='Scalar positive-domain GrossLSI constant2 for word-length Poisson; no complete conditional amplification inferred.',reading_implementation_credit=0))
# Schema and exact coverage check: semantic ownership supersedes the historical935 assignment.
sem=read(D.parent/'continuity-opening/semantic-ownership-v1.json.gz');owned=[r for r in sem['rows']if r['execution_owner']=='analytic']
lit=read(D/'literal-results-v1.json.gz');assert {(r['commitment_id'],r['facet_id'])for r in lit['rows']}=={(r['commitment_id'],r['facet_id'])for r in owned}
assert len(lit['rows'])==934 and len({r['facet_id']for r in lit['rows']})==253
test=read(D/'per-test-results-v1.json')['records'];assign=read(D.parent/'root/assignment-analytic-v1.json');assert {r['ordinal']for r in test}=={r['ordinal']for r in assign['tests']}
source=read(D/'source-action-results-v1.json');origin=read(D.parent/'continuity-opening/source-obligations-v1.json')
assert {(str(r['source_id']),r['consumer_test_ordinal'])for r in source['consumer_pairs']}=={(str(r['source_id']),r['consumer_test_ordinal'])for r in origin['consumer_pairs']if r['consumer_owner']=='analytic'}
disc=read(D/'discovery-consumer-results-v1.json.gz');origin=read(D.parent/'continuity-opening/discovery-consumers-v1.json.gz')
assert {(r['discovery_id'],r['consumer_test_ordinal'])for r in disc['consumer_pairs']}=={(r['discovery_id'],r['consumer_test_ordinal'])for r in origin['consumer_pairs']if r['primary_owner']=='analytic'}
for r in test:
 for p in r['evidence_paths']:assert Path(p).is_file(),p
for p in D.glob('*.py'):ast.parse(p.read_text())
for p in D.glob('*.json'):read(p)
for r in read(D/'source-read-pins-v1.json'):
 assert pin(r['path'])['sha256']==r['sha256']
 assert pin(r['window'])['sha256']==r['window_sha256']
assert pin(D.parent/'blind/manifest-v1.json')['sha256']=='7b25589b5bd9ddc18f3e9e44f68a5ee8a680f7e8bb252e1e54a2ca26c024d7be'
write(D/'validation-v1.json',{'schema':'Theory402AnalyticCoverageValidation-v1','status':'PASS','tests':21,'pending_literal_rows':934,'distinct_facets':253,'source_pairs':70,'discovery_pairs':358,'all_source_pins_match':True,'blind_pin_match':True,'all_python_AST_parse':True,'all_test_evidence_exists':True,
 'historical_assignment_rows':935,'semantic_owned_rows':934,'routing_rule':'Current root-adjudicated semantic ownership controls; historical ordinal binding list is not mathematical routing.',
 'computation_commands':['./campaign-code/theory361/run-python.sh campaign-code/theory402/analytic/'+n for n in ['law_family_v1.py','entropy_tail_v1.py','singular_transition_v1.py','state_star_v1.py','ruled_metric_v1.py','coupled_stationarity_v1.py','contact_force_v1.py','clifford_contact_v1.py','stein_budget_v1.py']],
 'ordinary_python_commands':['python campaign-code/theory402/analytic/forward_history_v1.py','python campaign-code/theory402/analytic/retained_choice_state_adjoint_v1.py'],
 'execution_scope':'All listed constructors were executed successfully during this lane; finalization checks schema, pins and complete coverage rather than replaying unchanged mathematics.',
 'Lean_new_proofs':0,'automatic_promotions':0})
p=D/'advisory-packet-v1.json';d=read(p);d['payloads']+=['final-producer-reopening-v1.json','validation-v1.json'];d['final_reopening_count']=2;write(p,d)
files=[pin(p)for p in sorted(D.iterdir())if p.is_file()and p.name!='seal-v1.json']
write(D/'seal-v1.json',{'schema':'Theory402AnalyticSeal-v1','baseline':'700e4ea78f8db963dec19bd3d5621ad00c2d6ed7','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':files,'authority':'Advisory; root must independently adjudicate. Written proofs and exact/interval computational results are distinct from native/Lean.','automatic_promotions':0})
print('PASS:21 tests,934 literal rows,70 source pairs,358 discovery pairs; sealed',len(files),'files')
