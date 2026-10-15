from pathlib import Path
import importlib.util,json,hashlib
D=Path(__file__).parent
s=importlib.util.spec_from_file_location('service',D/'ns_one_long_service_v1.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
base=dict(schema=m.SCHEMA,receiver=m.RECEIVER,branch='one-long',order=6,minus_phase=0,plus_phase=0,r_sign=-1)
results=[]
for sign in [-1,1]:
 for phase in range(3):
  r=m.run(dict(base,r_sign=sign,plus_phase=phase));results.append(r)
  assert all(x=='infinity' or x>=6 for x in r['residual_orders'].values())
for bad in [dict(base,r_sign=True),dict(base,r_sign=0),dict(base,minus_phase=1),dict(base,branch='one-short'),dict(base,order=100),dict(base,extra=1)]:
 try:m.run(bad)
 except (ValueError,TypeError,KeyError):pass
 else:raise AssertionError('hostile accepted')
p=D/'ns_one_long_service_v1.py';b=p.read_bytes()
out=dict(schema='Theory419OneLongSignExtensionTests-v1',status='PASS',automatic_promotions=0,actual_sign_phase_cases=6,hostile_rejections=6,
         input=dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest()),results=results,
         guards=['Six retained sign/phase combinations, with the two k embeddings retaining h sign.','Formal series only; no analytic embedding or global scalar gluing.'])
(D/'ns-one-long-tests-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS six sign-phase charts and six hostile controls')
