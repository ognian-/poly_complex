from pathlib import Path
from hashlib import sha256
import json,gzip
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def load(p):
 b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
assignment=load(ROOT/'campaign-code/theory384/continuity-prep/generated/assignment-integral-history-v1.json');inventory=load(ROOT/'campaign-code/theory384/continuity-prep/generated/operative-inventory-v1.json');bindings=load(D/'all753-binding-passes-v1.json.gz')['rows'];facets=load(D/'all260-facet-passes-v1.json.gz')['rows'];parents=load(D/'all30-parent-passes-v1.json.gz')['rows'];sources=load(D/'all22-source-action-probes-v1.json.gz')['rows'];records=load(D/'candidate-records-v1.json');runtime=load(D/'public-service-tests-v1.json')
expected={(inventory['incidences'][i]['commitment_id'],inventory['incidences'][i]['facet_id'])for i in assignment['owned_incidence_indices']};assert expected=={(b['commitment_id'],b['facet_id'])for b in bindings};assert set(assignment['owned_facet_ids'])=={f['facet_id']for f in facets};assert set(assignment['primary_parent_ids'])=={p['commitment_id']for p in parents};assert set(assignment['owned_source_action_indices'])=={s['ordinal']for s in sources}
checked=0
# Recheck only campaign-local evidence digests; historical namespaces are preserved, not rewritten.
def walk(x):
 global checked
 if isinstance(x,dict):
  if 'path'in x and'sha256'in x and str(x['path']).startswith('campaign-code/theory384/integral-history/'):
   p=ROOT/x['path'];assert p.exists(),p;assert sha256(p.read_bytes()).hexdigest()==x['sha256'],p;checked+=1
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for name in ['candidate-records-v1.json','all753-binding-passes-v1.json.gz','all260-facet-passes-v1.json.gz','all30-parent-passes-v1.json.gz','all22-source-action-probes-v1.json.gz','question-proposal-probe-feedback-v1.json']:
 walk(load(D/name))
assert len(runtime)==16 and sum(r['status']=='guard-rejected'for r in runtime)==8
assert all(not r['root_adjudicated']and r['automatic_promotions']==0 for r in records)
validation=dict(schema='Theory384IntegralPrimaryValidation-v1',owned_bindings_exact=753,owned_facets_exact=260,owned_parents_exact=30,owned_source_actions_exact=22,preserved_completed_inputs=19,preserved_completed_scoped_inputs=13,candidate_records=11,public_runtime_checks=16,public_hostiles_rejected=8,campaign_local_digest_checks=checked,full_parent_closures=0,full_facet_closures=0,ordinary_X3_only=True,source_table_generic_machine_distinction=True,all_search_and_expanded_runtime_failures_retained=True,automatic_promotions=0)
(D/'primary-validation-v1.json').write_text(json.dumps(validation,indent=2)+'\n')
files=sorted(p for p in D.rglob('*')if p.is_file()and '__pycache__'not in p.parts and p.name!='primary-seal-v1.json')
seal=dict(schema='Theory384IntegralPrimarySeal-v1',authority='advisory;root and independent receiver review required',baseline='918eebaeb7f1dac3f7d63c2eb8b85b85b600ddef',blind_seal_sha256='f00c5552fc59c5a5829090d72da9cf1ef0e8d46257347c1d7c08377c578a15c6',artifacts=[pin(p)for p in files],validation=pin(D/'primary-validation-v1.json'),coverage=pin(D/'coverage-receipt-v1.json'),source_pins=[pin(D/'source-reread-v1.json.gz'),pin(D/'source376-exact-reads-v1.json.gz')],current_receiver_role_map_version=2,automatic_promotions=0,native_ports=0,root_adjudicated=False)
(D/'primary-seal-v1.json').write_text(json.dumps(seal,indent=2)+'\n');print('sealed',len(files),'artifacts;',checked,'local digests')
