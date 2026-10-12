import json,hashlib,subprocess
from pathlib import Path
from fractions import Fraction
P=Path(__file__).parent
samples={'critical-output-v1.json':['trace_without_zero_mode','residue'],'physical-output-v1.json':['covariance_bits01','event_mass','normalizer'],'quartic-output-v1.json':['actual_finite_D','actual_finite_reverse_D','actual_finite_matrix_ratio'],'pinching-output-v1.json':['ratio','entropy','production']}
rows=[]
for name,keys in samples.items():
 d=json.loads((P/name).read_text())
 for key in keys:
  xs=list(map(Fraction,d[key]));assert xs[0]<=xs[1];assert all(x.denominator&(x.denominator-1)==0 for x in xs);rows.append({'file':str(P/name),'field':key,'exact_dyadic_endpoints':True})
for name in ['checks_v1.py','physical_v1.py','secondary_v1.py','additional_v1.py','pinching_v1.py','thorin_stein_v1.py']:
 s=(P/name).read_text();assert 'QQ(x.lower())'not in s and 'QQ(x.upper())'not in s
native=[]
for label,status,calls in [('','constructed',3),('partial-','budget-stop',2),('hostile-','no-certificate',1)]:
 p=P/f'native-{label}output-v1.json';d=json.loads(p.read_text())['result']['result'];assert d['status']==status and d['checker_calls']==calls;native.append({'file':str(p),'status':status,'checker_calls':calls})
guards=[]
for mode,changes in [('physical',{'cut':'5/9'}),('thorin',{'cut':'2'})]:
 d=json.loads((P/f'{mode}-input-v1.json').read_text());d.update(changes);ip=P/f'{mode}-boundary-hostile-input-v1.json';ip.write_text(json.dumps(d)+'\n');cmd=['./campaign-code/theory361/run-python.sh',str(P/('checks_v1.py'if mode=='thorin'else 'physical_v1.py'))]+(['thorin']if mode=='thorin'else[])+[str(ip)];r=subprocess.run(cmd,capture_output=True,text=True);assert r.returncode==2;op=P/f'{mode}-boundary-hostile-output-v1.json';op.write_text(r.stdout);guards.append({'input':str(ip),'output':str(op),'rejected':True})
(P/'outward-serialization-v1.json').write_text(json.dumps({'schema':'Theory390OutwardEndpointAudit-v1','method':'All interval serializers now use MPFR lower().exact_rational() and upper().exact_rational(); no QQ approximate conversion. Affected computations and 12 changed-valid/hostile validations were rerun. The final physical coordinate label clarifies theta versus s without changing arithmetic.','precision_bits':192,'sample_endpoint_checks':rows,'native_checks':native,'portable_boundary_checks':guards,'all_pass':True,'automatic_promotions':0},indent=2)+'\n')
print(json.dumps({'all_pass':True,'endpoint_fields':len(rows),'native':len(native),'extra_boundary_hostiles':len(guards)}))
