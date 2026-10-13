from pathlib import Path
from itertools import product
from fractions import Fraction
import json,subprocess,sys
P=Path(__file__).parent
base={'schema':'Theory400PunctureOneMotiveRequest-v1','receiver':'marked-complex-abelian-surface-period-basis4','points':[[str(x)for x in p]for p in product([Fraction(1,6),Fraction(1,2),Fraction(5,6)],repeat=4)],'invert_primes':[3]}
changed=dict(base,points=[[str(x)for x in p]for p in product([Fraction(1,6),Fraction(1,2),Fraction(5,6),Fraction(1,12)],repeat=4)],invert_primes=[2,3])
trans=dict(base,points=[[str((Fraction(x)+Fraction(1,7))%1)for x in p]for p in base['points']])
cases={'old81':base,'changed256':changed,'translated81':trans,'retain3':dict(changed,invert_primes=[2]),'collision':dict(base,points=[base['points'][0],base['points'][0]]),'wrongcoeff':dict(base,invert_primes=[True]),'wrongfield':dict(base,receiver='characteristic3-abelian-surface')}
rows=[]
for k,q in cases.items():
 f=P/('one-motive-'+k+'-input-v1.json');f.write_text(json.dumps(q)+'\n');r=subprocess.run([sys.executable,str(P/'puncture_one_motive_service_v1.py'),str(f)],capture_output=True,text=True);out=json.loads(r.stdout);(P/('one-motive-'+k+'-output-v1.json')).write_text(json.dumps(out,indent=2)+'\n');rows.append({'case':k,'returncode':r.returncode,'output':out})
assert [r['output']['extension_exponent']for r in rows[:4]]==[3,12,3,12]
assert rows[3]['output']['remaining_exponent_after_localization']==3
assert all(r['output']['status']=='rejected'for r in rows[4:])
for key, raw in {'duplicate':'{\"schema\":1,\"schema\":2}', 'nan':'{\"x\":NaN}', 'oversize':' '*65537, 'zero_denominator':json.dumps(dict(base,points=[['1/0','0','0','0'],['0','0','0','0']]))}.items():
 f=P/('one-motive-'+key+'-input-v1.json');f.write_text(raw);r=subprocess.run([sys.executable,str(P/'puncture_one_motive_service_v1.py'),str(f)],capture_output=True,text=True);out=json.loads(r.stdout);assert out['status']=='rejected';(P/('one-motive-'+key+'-output-v1.json')).write_text(json.dumps(out,indent=2)+'\n');rows.append({'case':key,'returncode':r.returncode,'output':out})
(P/'one-motive-service-validation-v1.json').write_text(json.dumps({'schema':'Theory400OneMotiveServiceValidation-v1','rows':rows,'automatic_promotions':0,'native_ports':0},indent=2)+'\n');print('PASS exact old81/changed256/translated81, retained3 and3hostiles')
