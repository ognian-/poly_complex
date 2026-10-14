from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def dump(p,x):p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
specs=json.loads((D/'candidate-service-contract-proposals-v1.json').read_bytes())['services'];cases=[];mal=[]
for s in specs:
 for kind in ['positive','changed','hostile','partial','temporal','whole-lineage','zero-budget']:
  p=D/'requests'/(s['family']+'-'+('changed'if kind in['partial','temporal','whole-lineage','zero-budget']else kind)+'-v1.json')
  cases.append(dict(id=s['family']+'-'+kind,family=s['family'],service_id=s['id'],kind=kind,input=pin(p),input_schema=s['input_schema']))
 for kind,raw in [('duplicate',('{"schema": "'+s['input_schema']+'", "schema": "'+s['input_schema']+'"}').encode()),('nonfinite',b'{"x":NaN}'),('array',b'[]'),('depth',b'['*40+b'0'+b']'*40),('oversize',b' '* (s['max_input_bytes']+1))]:
  p=D/'requests'/(s['family']+'-malformed-'+kind+'-v1.json');p.write_bytes(raw);mal.append(dict(id=s['family']+'-malformed-'+kind,family=s['family'],kind=kind,input=pin(p)))
for name in ['hodge','discrete-lie','categorical-kahler','condensed-perfectoid']:
 cases.append(dict(id='benchmark-'+name,family=name,kind='benchmark',service_id=None,input=None,input_schema='unsupplied-native-benchmark-receiver'))
config=json.loads((ROOT/'theory410-search-current-v3.json').read_bytes())
dump(D/'frozen-suite-v1.json',dict(schema='Theory411RuntimeFrozenSuite-v1',automatic_promotions=0,contracts=pin(D/'candidate-service-contract-proposals-v1.json'),configuration=pin('theory410-search-current-v3.json'),grammar=pin(config['native_engine']['manifest']['path'])if 'native_engine'in config else pin('theory410-search-current-v3.json'),policies=['typed-forward-full-scan','typed-reverse-full-scan'],cases=cases,malformed_cases=mal,leakage='Conditioned implementation suite frozen before execution. Both symbolic baselines see exact supplied ID/schema only, never outputs or labels. Holdouts remove current actions; no fitted policy or learned generalization claim.'))
print('frozen',len(cases),'typed states',len(mal),'malformed controls')
