"""Root engineering fix for independently found v2 bool/zero review ambiguity."""
from pathlib import Path
from hashlib import sha256
import json,re
ROOT=Path(__file__).resolve().parents[3]
BASE='campaign-code/theory438/policy-migration/'
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,x):
 assert not (ROOT/p).exists(),p
 (ROOT/p).write_text(x)
validator=(ROOT/BASE/'migration_contract_v2.py').read_text()
validator=validator.replace('policy_bound_search_438_v2.py','policy_bound_search_438_v3.py').replace('migration_contract_v2.py','migration_contract_v3.py')
old="need(review.get('automatic_promotions') == 0 and review.get('current_policy') == POLICY"
new="need(type(review.get('automatic_promotions')) is int and review['automatic_promotions'] == 0 and review.get('current_policy') == POLICY"
assert validator.count(old)==1
validator=validator.replace(old,new)
put(BASE+'migration_contract_v3.py',validator)
wrapper=(ROOT/BASE/'policy_bound_search_438_v2.py').read_text().replace('policy_bound_search_438_v2.py','policy_bound_search_438_v3.py').replace('migration_contract_v2.py','migration_contract_v3.py')
wrapper,n=re.subn(r'MIGRATION_VALIDATOR_SHA256 = "[a-f0-9]{64}"','MIGRATION_VALIDATOR_SHA256 = "'+pin(BASE+'migration_contract_v3.py')['sha256']+'"',wrapper)
assert n==1
put(BASE+'policy_bound_search_438_v3.py',wrapper)
paths={BASE+'migration_contract_v2.py':BASE+'migration_contract_v3.py',BASE+'policy_bound_search_438_v2.py':BASE+'policy_bound_search_438_v3.py'}
def update(x):
 if isinstance(x,dict):
  if set(x)=={'path','bytes','sha256'} and x['path'] in paths:return pin(paths[x['path']])
  return {k:update(v) for k,v in x.items()}
 if isinstance(x,list):return [update(v) for v in x]
 if isinstance(x,str):return paths.get(x,x)
 return x
for n in (415,416,417):
 old=BASE+f'candidate-admission-{n}-v2.json';new=BASE+f'candidate-admission-{n}-v3.json'
 put(new,json.dumps(update(json.loads((ROOT/old).read_bytes())),indent=2)+'\n')
 paths[old]=new
old=BASE+'candidate-config-v2.json';new=BASE+'candidate-config-v3.json'
put(new,json.dumps(update(json.loads((ROOT/old).read_bytes())),indent=2)+'\n')
print('Separate v3 candidates written; no admission or alias changed.')
