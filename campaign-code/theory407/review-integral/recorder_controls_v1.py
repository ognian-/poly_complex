from pathlib import Path
from fractions import Fraction
import json,subprocess,hashlib,importlib.util,tempfile
D=Path(__file__).resolve().parent;ROOT=D.parents[2];entry=D/'rational_recorder_reviewed_v1.py'
base=json.loads((D/'recorder-review-positive-input-v1.json').read_text());cases={
 'wrong-schema':dict(base,schema='wrong'),
 'boolean-count':dict(base,counts=[True]+base['counts'][1:]),
 'boolean-partition':dict(base,partition=[[True]+base['partition'][0][1:],base['partition'][1]]),
 'zero-mass':dict(base,counts=[0]*81),
 'unknown-field':dict(base,other=1),
 'invalid-history':dict(base,history=[2]),
 'too-large-count':dict(base,counts=[1000001]+base['counts'][1:]),
 'fractional-count':dict(base,counts=[0.5]+base['counts'][1:]),
}
rows=[]
for name,z in cases.items():
 p=D/('recorder-hostile-'+name+'-v1.json');p.write_text(json.dumps(z)+'\n');r=subprocess.run(['python3','-B',str(entry),'--input',str(p)],cwd='/tmp',capture_output=True,text=True);o=json.loads(r.stdout);assert r.returncode==2 and o['status']=='GUARD_REJECTED';rows.append({'name':name,'exit_code':r.returncode,'output':o})
for name,raw in [('duplicate','{"schema":"x","schema":"y"}'),('nonfinite','{"schema":NaN}')]:
 p=D/('recorder-hostile-'+name+'-v1.json');p.write_text(raw+'\n');r=subprocess.run(['python3','-B',str(entry),'--input',str(p)],cwd='/tmp',capture_output=True,text=True);o=json.loads(r.stdout);assert r.returncode==2 and o['status']=='GUARD_REJECTED';rows.append({'name':name,'exit_code':r.returncode,'output':o})
# Verify displayed rational pairs independently by decoding the actual output tape.
positives=[]
for kind in ['positive','changed']:
 o=json.loads((D/('recorder-review-'+kind+'-output-v1.json')).read_text());z=o['original_result'];t=z['output_tape'];cols=t['nonblank_columns']
 def bank(track):return sum(2**pos for pos,bits in cols if bits[track]=='1')
 tr=t['tracks'];post=[[str(bank(i)),str(bank(tr['posterior_denominator']))]for i in tr['posterior_numerators']];coarse=[[str(bank(i)),str(bank(tr['next_coarse_denominator']))]for i in tr['next_coarse_numerators']];hist=[str(bank(tr['history_numerator'])),str(bank(tr['history_denominator']))]
 assert post==z['rational_pairs']['posterior'] and coarse==z['rational_pairs']['next_coarse_law'] and hist==z['rational_pairs']['history_probability'];assert sum(Fraction(*map(int,p))for p in post)==1 and sum(Fraction(*map(int,p))for p in coarse)==1
 assert all(p['closed_rectangle_image_checked'] for p in o['radix_geometry']['first_occurrence_each_rule'].values())
 positives.append({'kind':kind,'source_steps':o['recorder']['original_steps'],'recorder_steps':o['recorder']['local_steps'],'decoded_posterior_pairs':len(post),'all_seven_rules':all(o['recorder']['all_seven_rule_counts']),'positive_denominators':all(int(p[1])>0 for p in post+coarse+[hist])})
# Injection test of every transitive pinned dependency, without changing producer files.
from unittest.mock import patch
spec=importlib.util.spec_from_file_location('rr',entry);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);manifest=m.checked_dependencies();old=Path.read_bytes;tamper=[]
for item in manifest['files']:
 target=(m.ROOT/item['path']).resolve()
 def read(p,_target=target):
  b=old(p);return b+b'\n' if p.resolve()==_target else b
 with patch.object(Path,'read_bytes',read):
  try:m.checked_dependencies();raise AssertionError('tamper accepted')
  except ValueError as e:assert 'digest mismatch' in str(e);tamper.append(item['path'])
out={'schema':'Theory407ReviewedRecorderControls-v1','public_positive_changed':positives,'public_hostiles':rows,'dependency_tamper_injection_rejections':tamper,'tamper_test_scope':'In-process read injection exercises exact validation without mutating any producer; public malformed requests use actual subprocess CLI from /tmp.','automatic_promotions':0}
(D/'recorder-controls-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(rows),'public hostiles, 2 independent tape decodings,',len(tamper),'transitive dependency rejects')
