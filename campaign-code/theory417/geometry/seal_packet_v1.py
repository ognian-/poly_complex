from pathlib import Path
from functools import lru_cache
import json,gzip,hashlib,datetime
D=Path('campaign-code/theory417/geometry')
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
@lru_cache(None)
def read(p):return json.load(gzip.open(p,'rt')if p.endswith('.gz')else open(p))
F=read(str(D/'family-results-v1.json'));M=F['test_families']
# Validate all new packet references exactly, including preserved inherited JSON pointers.
refs={};pointers=set();zero=True
newnames=['source-read-pins-v1.json','node-Abel-source-read-freeze-v1.json','source-constructor-freeze-v1.json','effort-ledger-v1.json','question-proposal-probe-feedback-v1.json','orthogonal-surprise-comparison-v1.json','service-candidates-v1.json','family-results-v1.json','proposed-records-v1.json','per-test-passes-v1.json','source-consumer-passes-v1.json','discovery-consumer-passes-v1.json','complete-literal-passes-v1.json','new-discoveries-v1.json','successor-tests-v1.json','source-mechanism-bindings-v1.json','new-source-followups-v1.json','execution-v1.json','trajectory-candidates-v1.json']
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
roles={'records':'proposed-records-v1.json','family_results':'family-results-v1.json','derivations':'geometry-derivations-v1.md','same_W_full_derivation':'geometry-derivations-v1.md','per_test_passes':'per-test-passes-v1.json','complete_literal_passes':'complete-literal-passes-v1.json','literal_owned':'literal-binding-handoff-v1.json','source_consumers':'source-consumer-passes-v1.json','discovery_consumers':'discovery-consumer-passes-v1.json','new_discoveries':'new-discoveries-v1.json','new_source_followups':'new-source-followups-v1.json','source_mechanisms':'source-mechanism-bindings-v1.json','successor':'successor-tests-v1.json','effort':'effort-ledger-v1.json','source_reads':'source-read-pins-v1.json','question_proposal_probe_feedback':'question-proposal-probe-feedback-v1.json','orthogonal_surprise':'orthogonal-surprise-comparison-v1.json','execution':'execution-v1.json','services':'service-candidates-v1.json','validation':'validation-v1.json','trajectory':'trajectory-candidates-v1.json'}
save('advisory-packet-v1.json',dict(schema='Theory417GeometryAdvisory-v1',status='SEALED-CANDIDATE-HANDOFF-FOR-INDEPENDENT-ROOT-REVIEW',baseline_commit=read('campaign-code/theory417/root/opening/inventory-v1.json')['baseline_commit'],opening=pin('campaign-code/theory417/root/opening/geometry-portfolio-v1.json'),role='geometry + exact-source/atlas-adapter/cross-paper comparison',ordinals=[int(o)for o in M],created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),records=pin(D/'proposed-records-v1.json'),derivations=pin(D/'geometry-derivations-v1.md'),artifact_roles={k:pin(D/n)for k,n in roles.items()},full_parent_closed=False,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,native_ports=0,native_composable=False,semantic_executable_classification='Written proofs and nine bounded separately callable exact checkers; no native services or execution promotion.',authority='Advisory pending fresh independent review and root adjudication',current_peer_boundary='25 historical-owned peer-only literal rows preserve their exact questions and current peer inputs; final integral/root/runtime comparison and adoption remain root-owned.',current_qualified_baseline=pin('campaign-code/theory417/root/opening/inventory-v1.json'),recurrent_lanes=dict(fresh_blind='Root frozen Theory417 blind packet preceded authorized source phase.',exact_source='Six exact primary-source mechanism applications with pinned bodies and chronology; inverse and Keller hypotheses are guarded reads with no execution credit.',atlas_adapter='Eight fresh corpus/atlas queries and exact current receiver feedback; source-surprise literal retrieval retains Theory294/296 and current K3/Ext rows.',orthogonal_reopening='Full J7 BT1 identifies an embedded source kernel; actual CM19 quotients are 19-isogenous but generic E-stability still fails; moment fixed determinant requires its quadratic correction even modulo 2.',trajectory='Seven typed construction families supplied; root owns policy evaluation, holdouts and leakage checks.',formal='No new Lean theorem; exact Sage computations and full written derivations.'),effort=read(str(D/'effort-ledger-v1.json')),strongest_successor='Global same-W cross-summand gluing and d2/Atiyah; actual J7 target matrix and dual embedded kernel; saturated mixed projective ideal and original polarization; CM15 source-to-X15 cycle; exceptional CM19 E-action; full node/cusp moduli comparison; actual 55 Gysin values; cubic fourth order and outside-span support; original marking/compactification and composition after root 312 adoption.'))
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and p.name!='seal-v1.json'and '__pycache__'not in p.parts]
save('seal-v1.json',dict(schema='Theory417GeometrySeal-v1',status='SEALED',created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),advisory=pin(D/'advisory-packet-v1.json'),files=files,aggregate_sha256=hashlib.sha256(json.dumps(files,sort_keys=True).encode()).hexdigest(),automatic_promotions=0,root_adoption_required=True))
print(json.dumps(dict(validation=v,sealed_files=len(files),total_bytes=sum(p['bytes']for p in files),max_file_bytes=max(p['bytes']for p in files),advisory=str(D/'advisory-packet-v1.json')),indent=2))
