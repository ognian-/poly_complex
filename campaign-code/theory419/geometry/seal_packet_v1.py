from pathlib import Path
from functools import lru_cache
import json,gzip,hashlib,datetime
D=Path('campaign-code/theory419/geometry')
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
@lru_cache(None)
def read(p):return json.load(gzip.open(p,'rt')if p.endswith('.gz')else open(p))
F=read(str(D/'family-results-v1.json'));M=F['test_families'];refs={};pointers=set();zero=True
names=['source-read-pins-v1.json','source-constructor-freeze-v1.json','external-source-freeze-v1.json','effort-ledger-v1.json','question-proposal-probe-feedback-v1.json','orthogonal-surprise-comparison-v1.json','service-candidates-v1.json','family-results-v1.json','proposed-records-v1.json','per-test-passes-v1.json','source-consumer-passes-v1.json','discovery-consumer-passes-v1.json','complete-literal-passes-v1.json','new-discoveries-v1.json','successor-tests-v1.json','source-mechanism-bindings-v1.json','new-source-followups-v1.json','execution-v1.json','trajectory-candidates-v1.json','discussion-consumer-passes-v1.json','public-invocation-validation-v1.json']
def walk(x):
 global zero
 if isinstance(x,dict):
  if 'automatic_promotions'in x:zero=zero and x['automatic_promotions']==0
  if {'path','sha256'}<=set(x):refs[(x['path'],x['sha256'])]=x
  if 'manifest'in x and'json_pointer'in x:pointers.add((x['manifest']['path'],x['json_pointer']))
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for n in names:walk(read(str(D/n)))
fail=[]
for (p,h),r in refs.items():
 if pin(p)['sha256']!=h:fail.append(dict(path=p,reason='digest mismatch'))
for p,ptr in pointers:
 try:
  o=read(p)
  for a in ptr.split('/')[1:]:o=o[int(a)]if isinstance(o,list)else o[a.replace('~1','/').replace('~0','~')]
 except Exception as e:fail.append(dict(path=p,pointer=ptr,reason=str(e)))
assert not fail,fail
assert zero
source_checks=0
for r in read(str(D/'source-read-pins-v1.json'))['rows']:
 b=Path(r['path']).read_bytes();assert hashlib.sha256(b).hexdigest()==r['canonical_body_sha256'];ls=b.splitlines(keepends=True)
 for span in r['spans']:
  a,z=span['lines'];assert hashlib.sha256(b''.join(ls[a-1:z])).hexdigest()==span['sha256']
 source_checks+=1
opening=read('campaign-code/theory419/root/opening/geometry-portfolio-v1.json');discuss=read(str(D/'discussion-consumer-passes-v1.json'))['rows'];orig=read(opening['complete_inputs']['mandatory_discussion_consumer_results']['path'])['rows'];ords=set(opening['ordinal_list'])
assert {(x['persistent_question_id'],x['consumer_test_ordinal'])for x in discuss}=={(x['persistent_question_id'],x['consumer_test_ordinal'])for x in orig if x['consumer_test_ordinal']in ords}
v=read(str(D/'validation-v1.json')).copy();assert v['peer_only_pending_rows']==0
v.update(exact_reference_digests_checked=len(refs),exact_json_pointers_checked=len(pointers),all_references_valid=True,exact_source_bodies_and_spans_checked=source_checks,mandatory_discussion_pairs_checked=len(discuss),all_automatic_promotions_zero=zero,peer_adjudication_and_whole_campaign_closure_not_claimed=True,public_CLI_validation=pin(D/'public-invocation-validation-v1.json'))
save('validation-v1.json',v)
roles={'records':'proposed-records-v1.json','family_results':'family-results-v1.json','derivations':'geometry-derivations-v1.md','same_W_full_derivation':'geometry-derivations-v1.md','per_test_passes':'per-test-passes-v1.json','complete_literal_passes':'complete-literal-passes-v1.json','literal_owned':'literal-binding-handoff-v1.json','source_consumers':'source-consumer-passes-v1.json','discovery_consumers':'discovery-consumer-passes-v1.json','new_discoveries':'new-discoveries-v1.json','new_source_followups':'new-source-followups-v1.json','source_mechanisms':'source-mechanism-bindings-v1.json','successor':'successor-tests-v1.json','effort':'effort-ledger-v1.json','source_reads':'source-read-pins-v1.json','question_proposal_probe_feedback':'question-proposal-probe-feedback-v1.json','orthogonal_surprise':'orthogonal-surprise-comparison-v1.json','execution':'execution-v1.json','services':'service-candidates-v1.json','validation':'validation-v1.json','trajectory':'trajectory-candidates-v1.json','discussion_consumers':'discussion-consumer-passes-v1.json','public_invocations':'public-invocation-validation-v1.json'}
save('advisory-packet-v1.json',dict(schema='Theory419GeometryAdvisory-v1',status='SEALED-CANDIDATE-HANDOFF-FOR-INDEPENDENT-ROOT-REVIEW',baseline_commit='5f4fffb22c02abff9ec1a779f8edad3a183b914f',opening=pin('campaign-code/theory419/root/opening/geometry-portfolio-v1.json'),role='Geometry plus exact-source, atlas-adapter and cross-paper comparison',ordinals=[int(o)for o in M],created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),records=pin(D/'proposed-records-v1.json'),derivations=pin(D/'geometry-derivations-v1.md'),artifact_roles={k:pin(D/n)for k,n in roles.items()},full_parent_closed=False,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,native_ports=0,native_composable=False,semantic_executable_classification='Written derivations, exact bounded checkers and two standalone guarded constructors. No native registration, formal theorem or automatic promotion.',authority='Advisory pending fresh independent review and root adjudication',current_peer_boundary='All28 historical-owned peer-only joins consume actual stable419 integral and analytic v1 records and root v2 records. Full original questions and guards remain, including bounded failed conic attempt. Peer candidate admission is not inferred.',recurrent_lanes=dict(fresh_blind='Root frozen419 blind packet preceded authorized source phase.',exact_source='Seven pinned source/reference bodies, limited read spans, six implementation families. No new full-body execution credit or retrospective credit for initial hyperelliptic code.',atlas_adapter='Five corpus queries and three actual current reviewed-atlas queries with retained outputs and receiver feedback.',orthogonal_reopening='Complete mixed P15 ideal, horizontal Kummer exceptional data, coefficient-length lift obstruction and full CM19 curve-automorphism exhaustion.',trajectory='Twelve own typed construction families supplied; root owns holdouts and policy evaluation. Consumer propagation is not independent data.',formal='No new Lean theorem. Exact Sage checks support explicitly scoped written arguments.'),effort=read(str(D/'effort-ledger-v1.json')),strongest_successor='Select a minimal mixed ideal basis and establish original polarization/cochain markings; global same-W algebraic Cech data, Ext and reduced semiregularity; actual55 CM11 open Kummer/localization chains with horizontal exceptions; nonproduct CM15 cycles; nonautomorphism CM19 E-stable correspondences; original A5/J7 target and physical maps beyond modulo81; full filtered/PD/Nygaard/solid maps; exact2x2 octic equation-cycle marking, bad-fiber and integral guards; higher cubic integration; full conductor moduli and integral categorical/Floer operations.'))
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and p.name!='seal-v1.json'and '__pycache__'not in p.parts]
assert max(p['bytes']for p in files)<100_000_000
save('seal-v1.json',dict(schema='Theory419GeometrySeal-v1',status='SEALED',created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),advisory=pin(D/'advisory-packet-v1.json'),files=files,aggregate_sha256=hashlib.sha256(json.dumps(files,sort_keys=True).encode()).hexdigest(),automatic_promotions=0,root_adoption_required=True))
print(json.dumps(dict(validation=v,sealed_files=len(files),total_bytes=sum(p['bytes']for p in files),max_file_bytes=max(p['bytes']for p in files),advisory=str(D/'advisory-packet-v1.json')),indent=2))
