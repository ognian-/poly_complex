"""Root versioned migration admission; mathematical engines remain unchanged."""
from pathlib import Path
from hashlib import sha256
import json,importlib.util
ROOT=Path(__file__).resolve().parents[3];P='campaign-code/theory438/';B=P+'policy-migration/'
def pin(p):
 raw=(ROOT/p).read_bytes();return dict(path=p,bytes=len(raw),sha256=sha256(raw).hexdigest())
def put(p,x):
 assert not(ROOT/p).exists(),p
 (ROOT/p).write_text(json.dumps(x,indent=2)+'\n');return pin(p)
review=P+'review-runtime/independent-review-v3.json';r=json.loads((ROOT/review).read_bytes())
assert r['status']=='PASS-ADVISORY' and r['automatic_promotions']==0
adm=put(P+'root/native-policy-migration-admission-v1.json',dict(schema='Theory438NativePolicyMigrationRootAdmission-v1',status='ADMITTED-POLICY-MIGRATION',root_adjudicated=True,adjudicated_by='root',current_policy=pin('AGENTS.md'),wrapper=pin(B+'policy_bound_search_438_v3.py'),validator=pin(B+'migration_contract_v3.py'),independent_review=pin(review),evidence=r['evidence'],decision='Admit versioned live-policy bindings of unchanged415/416/417 contracts. Historical Source and Euler remain isolated. Only exact integer-zero review authority is accepted. Public final recipes remain separately tested before usability/closure claims.',native_rule_additions=0,native_interface_additions=0,automatic_promotions=0))
replacements={}
for n in (415,416,417):
 old=B+f'candidate-admission-{n}-v3.json';d=json.loads((ROOT/old).read_bytes())
 d.update(status='ADMITTED-NATIVE-COMPOSITION',root_adjudicated=True,adjudicated_by='root')
 d['policy_migration'].update(independent_review=pin(review),root_admission=adm)
 d['evidence'].extend([pin(review),adm])
 new=P+f'root/native-composition-{n}-admission-v1.json';replacements[old]=put(new,d)
spec=importlib.util.spec_from_file_location('migration',ROOT/B/'migration_contract_v3.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
for n in (415,416,417):m.validate(json.loads((ROOT/P/f'root/native-composition-{n}-admission-v1.json').read_bytes()),n)
def patch(x):
 if isinstance(x,dict):
  if set(x)=={'path','bytes','sha256'} and x['path'] in replacements:return replacements[x['path']]
  return {k:patch(v) for k,v in x.items()}
 if isinstance(x,list):return [patch(v) for v in x]
 if isinstance(x,str):return x.replace('policy_bound_search_438_v2.py','policy_bound_search_438_v3.py')
 return x
c=patch(json.loads((ROOT/B/'candidate-config-v3.json').read_bytes()));c.pop('policy_migration_candidate_only',None)
b=c['policy_bound_native_search'];b['previous_policy_route_review']=b.pop('review');b['review']=pin(review)
b.update(native_rules=436,native_interfaces=443,inherited_Source_native_rules=427,inherited_Source_native_interfaces=439,live_root_native_policy_rejection_preserved=False,live_root_native_live_policy_required=True,
 preparation_helper=pin(B+'prepare_indexed_view_v1.py'),readonly_intake_caches=pin(P+'review-runtime/readonly-intake-cache-pins-v1.json'),root_migration_admission=adm,
 prepare='python3 '+B+'prepare_indexed_view_v1.py --config theory438-search-policy-v1.json --directory /home/ogi-agent/github/poly_complex-theory438-policy-live-v1',
 run='python3 '+B+'policy_bound_search_438_v3.py run --directory /home/ogi-agent/github/poly_complex-theory438-policy-live-v1 -- COMMAND')
c['theory438_policy_migration']=dict(root_admission=adm,independent_review=pin(review),mathematical_contracts_unchanged=True,public_final_verification_pending=True,automatic_promotions=0)
put('theory438-search-policy-v1.json',c)
print('Root admissions and isolated policy configuration written; current aliases unchanged.')
