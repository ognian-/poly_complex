from pathlib import Path
import json,subprocess,hashlib,copy
from fractions import Fraction
D=Path(__file__).parent;service=D/'gcd_recorder_reviewed_v1.py';rows=[]
base={'schema':'Theory408BoundedGCDMachineRequest-v1','partition':[list(range(a,81,3))for a in range(3)],'counts':[3+(i*7)%13 for i in range(81)],'history':[2,0],'normalize_pair':0}
changed=dict(base,history=[0,2,1,2],normalize_pair=3)
cases=[('positive',base,True),('changed',changed,True)]
for name,field,value in [('bool-count','counts',[True]+[1]*80),('bool-pair','normalize_pair',True),('wrong-schema','schema','x'),('too-large-count','counts',[1000001]+[1]*80),('bad-pair','normalize_pair',4),('negative-pair','normalize_pair',-1),('fractional-count','counts',[0.5]+[1]*80),('zero-mass','counts',[0]*81),('long-history','history',[0]*9),('bad-partition','partition',[[False]+list(range(1,81))])]:
 q=copy.deepcopy(base);q[field]=value;cases.append((name,q,False))
q=dict(base,unknown=True);cases.append(('unknown-field',q,False))
for name,q,good in cases:
 inp=D/f'gcd-review-{name}-input-v1.json';out=D/f'gcd-review-{name}-output-v1.json';inp.write_text(json.dumps(q)+'\n');run=subprocess.run(['python','-B',str(service),'--input',str(inp)],capture_output=True);out.write_bytes(run.stdout);r=json.loads(run.stdout);assert (run.returncode==0)==good and r['status']==('PASS'if good else'GUARD_REJECTED')
 if good:
  z=r['original_result'];n,d=map(int,z['canonical_selected_pair']);pair=z['rational_pairs']['history_probability']if q['normalize_pair']==0 else z['rational_pairs']['next_coarse_law'][q['normalize_pair']-1];assert Fraction(n,d)==Fraction(*map(int,pair));assert Fraction(n,d).numerator==n and Fraction(n,d).denominator==d;assert r['recorder']['host_mutations_during_recorder']==0 and r['recorder']['complete_state_inverse_checked_every_transition'];assert all(x>0 for x in r['recorder']['all_seven_rule_counts'])
 rows.append({'name':name,'exit':run.returncode,'status':r['status'],'input':str(inp),'output':str(out),'output_sha256':hashlib.sha256(run.stdout).hexdigest()});print(name,r['status'],flush=True)
for name,raw in [('duplicate',json.dumps(base)[:-1]+',"normalize_pair":0}'),('nonfinite',json.dumps(base).replace('"normalize_pair": 0','"normalize_pair": NaN')),('oversize',' '*16385)]:
 inp=D/f'gcd-review-{name}-input-v1.json';out=D/f'gcd-review-{name}-output-v1.json';inp.write_text(raw);run=subprocess.run(['python','-B',str(service),'--input',str(inp)],capture_output=True);out.write_bytes(run.stdout);r=json.loads(run.stdout);assert run.returncode==2 and r['status']=='GUARD_REJECTED';rows.append({'name':name,'exit':2,'status':r['status'],'input':str(inp),'output':str(out),'output_sha256':hashlib.sha256(run.stdout).hexdigest()})
(D/'service-controls-v1.json').write_text(json.dumps({'schema':'Theory408ReviewedGCDPublicControls-v1','rows':rows,'all_pass':True,'automatic_promotions':0},indent=2)+'\n')
