from pathlib import Path
from functools import lru_cache
import json,gzip,hashlib,datetime
D=Path('campaign-code/theory416/geometry')
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
@lru_cache(None)
def read(p):return json.load(gzip.open(p,'rt')if p.endswith('.gz')else open(p))
F=read(str(D/'family-results-v1.json'));M=F['test_families'];S=read(str(D/'source-mechanism-bindings-v1.json'))['rows'];fl=[]
for s in S:
 ks={'2609.21287v1':['w','mixed'],'2609.17139v1':['w'],'2609.23941v1':['mixed'],'2609.29011v1':['conductor'],'2609.21189v1':['w']}[s['source_id']]
 fl.append(dict(source_id=s['source_id'],canonical_source_id=s['canonical_source_id'],aliases=s['aliases'],source_kind='exact-primary-source',read=pin(D/('orthogonal-surprise-output-v1.json'if s['source_id']=='2609.21189v1'else'source-read-pins-v1.json')),canonical_body_sha256=s.get('canonical_body_sha256'),mechanism=s['mechanism'],consumer_test_ordinals=[int(o)for o,fs in M.items()if set(fs)&set(ks)],next_exact_test=' '.join(F['families'][k]['remaining']for k in ks),guards=[F['families'][k]['falsifier']for k in ks],automatic_promotions=0,source_read_alone_has_execution_credit=False,full_original_source_predicate_closed=False,new_body_credit=0,root_canonical_body_dedup_required=True))
save('new-source-followups-v1.json',dict(schema='Theory416GeometrySourceFollowups-v1',followups=fl,automatic_promotions=0))
save('service-candidates-v1.json',dict(schema='Theory416GeometryServiceCandidates-v1',native_ports=0,native_compositions=0,services=[],bounded_reusable_checker_programs=[pin(p)for p in sorted(D.glob('probe_*.py'))],classification='Separately callable bounded exact checkers; not exposed runtime services and no native composition promotion.',automatic_promotions=0))
# Validate all new packet references exactly, including preserved inherited JSON pointers.
refs={};pointers=set();zero=True
newnames=['family-results-v1.json','proposed-records-v1.json','per-test-passes-v1.json','source-consumer-passes-v1.json','discovery-consumer-passes-v1.json','complete-literal-passes-v1.json','new-discoveries-v1.json','successor-tests-v1.json','source-mechanism-bindings-v1.json','new-source-followups-v1.json','execution-v1.json','trajectory-candidates-v1.json']
def walk(x):
 global zero
 if isinstance(x,dict):
  if 'automatic_promotions'in x:zero=zero and x['automatic_promotions']==0
  if set(['path','sha256']).issubset(x):refs[(x['path'],x['sha256'])]=x
  if 'manifest'in x and'json_pointer'in x:pointers.add((x['manifest']['path'],x['json_pointer']))
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for n in newnames:walk(read(str(D/n)))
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
v=read(str(D/'validation-v1.json')).copy();v.update(exact_reference_digests_checked=len(refs),exact_json_pointers_checked=len(pointers),all_references_valid=True,all_automatic_promotions_zero=zero,peer_adjudication_and_whole_campaign_closure_not_claimed=True)
save('validation-v1.json',v)
roles={'records':'proposed-records-v1.json','family_results':'family-results-v1.json','derivations':'geometry-derivations-v1.md','same_W_full_derivation':'same-W-pair-ramification-derivation-v1.md','per_test_passes':'per-test-passes-v1.json','complete_literal_passes':'complete-literal-passes-v1.json','literal_owned':'literal-binding-handoff-v1.json','source_consumers':'source-consumer-passes-v1.json','discovery_consumers':'discovery-consumer-passes-v1.json','new_discoveries':'new-discoveries-v1.json','new_source_followups':'new-source-followups-v1.json','source_mechanisms':'source-mechanism-bindings-v1.json','successor':'successor-tests-v1.json','effort':'effort-ledger-v1.json','source_reads':'source-read-pins-v1.json','question_proposal_probe_feedback':'question-proposal-probe-feedback-v1.json','orthogonal_surprise':'orthogonal-surprise-output-v1.json','execution':'execution-v1.json','services':'service-candidates-v1.json','validation':'validation-v1.json','trajectory':'trajectory-candidates-v1.json'}
save('advisory-packet-v1.json',dict(schema='Theory416GeometryAdvisory-v1',status='SEALED-CANDIDATE-HANDOFF-FOR-INDEPENDENT-ROOT-REVIEW',baseline_commit='9f8c45d7229060f8a5b2d83d32fb60437cc2e61a',opening=pin('campaign-code/theory416/root/opening/geometry-portfolio-v1.json'),role='geometry + exact-source/atlas-adapter/cross-paper-surprise',ordinals=[int(o)for o in M],created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),records=pin(D/'proposed-records-v1.json'),derivations=pin(D/'geometry-derivations-v1.md'),artifact_roles={k:pin(D/n)for k,n in roles.items()},full_parent_closed=False,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,native_ports=0,native_composable=False,semantic_executable_classification='Written proofs and bounded separately callable exact checkers; no native services or execution promotion.',authority='Advisory pending fresh independent review and root adjudication',current_peer_boundary='25 historical-owned peer-only literal rows preserved; current available analytic packets compared, integral/root/runtime completion joins remain root-owned.',recurrent_lanes=dict(fresh_blind='Root frozen416 blind packet preceded authorized source phase.',exact_source='Four pinned mechanism source bodies plus one orthogonal surprise guard; aliases deduplicated, no body credit before root canonical check.',atlas_adapter='Eight fresh corpus/atlas queries and actual receiver feedback.',orthogonal_reopening='Actual D4 pair-cover falsifies omitted double-transitivity guard; CM19 quotient factors fail E-stability; polarized A5 same-return models differ.',trajectory='Five typed candidate construction families provided; root owns policy evaluation.',formal='No new Lean theorem; exact Sage computations and full written derivations used.'),effort=read(str(D/'effort-ledger-v1.json')),strongest_successor='Global same-W ramification/cross-Ext transitions and d2; actual embedded CM11 three-primary kernel after the seven-primary choice; polarized mixed quotient and original markings; actual Kummer-to-X15 cycles; CM19 correct-type exceptional parameters; higher cubic obstructions.'))
files=[pin(p)for p in sorted(D.iterdir())if p.is_file()and p.name!='seal-v1.json']
save('seal-v1.json',dict(schema='Theory416GeometrySeal-v1',status='SEALED',created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),advisory=pin(D/'advisory-packet-v1.json'),files=files,aggregate_sha256=hashlib.sha256(json.dumps(files,sort_keys=True).encode()).hexdigest(),automatic_promotions=0,root_adoption_required=True))
print(json.dumps(dict(validation=v,sealed_files=len(files),total_bytes=sum(p['bytes']for p in files),advisory=str(D/'advisory-packet-v1.json')),indent=2))
