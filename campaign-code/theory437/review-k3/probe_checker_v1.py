#!/usr/bin/env python3
"""Independent changed/hostile CLI review; all outputs stay in review directory."""
from pathlib import Path
import hashlib,json,subprocess
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
SERVICE='campaign-code/theory437/k3/integral_quotient_checker_v1.py'
base={'schema':'Theory437K3IntegralQuotientRequest-v1','a':'7/5','mode':'nonisogenous-lattice','generator_power':1,'automatic_promotions':0}
cases=[('changed_7_5',{},True),('changed_minus_7_4_inverse_generator',{'a':'-7/4','generator_power':3},True),
 ('changed_11_6',{'a':'11/6'},True),('cm_coordinate_3',{'a':'3','mode':'fixed-resolution'},True),
 ('cm_lattice_3',{'a':'3'},False),('cm_lattice_1_3',{'a':'1/3'},False),
 ('zero',{'a':'0'},False),('minus_one',{'a':'-1'},False),('bad_generator',{'generator_power':0},False),
 ('boolean_generator',{'generator_power':True},False),('float_a',{'a':1.4},False),
 ('no_ambient_gluing',{'include_ambient_gluing':False},False),('numeric_gluing_switch',{'include_ambient_gluing':1},False),
 ('extra_authority',{'authority':'proved'},False),('boolean_promotion',{'automatic_promotions':False},False),
 ('nonzero_promotion',{'automatic_promotions':1},False),
 ('wrong_scale',{'expected_source_gram':[[0,2,0,0],[2,0,0,0],[0,0,0,6],[0,0,6,0]]},False),
 ('coordinate_gram',{'mode':'fixed-resolution','expected_source_gram':[[0]*4 for _ in range(4)]},False),
 ('too_large_a',{'a':'10000000000001'},False)]
(HERE/'requests-v1').mkdir(exist_ok=True);(HERE/'outputs-v1').mkdir(exist_ok=True)
rows=[]
for name,changes,expected in cases:
 req=base|changes;p=HERE/'requests-v1'/f'{name}.json';p.write_text(json.dumps(req)+'\n')
 z=subprocess.run(['bash','campaign-code/theory361/run-python.sh',SERVICE,'--request',str(p)],cwd=ROOT,capture_output=True,text=True)
 out=json.loads(z.stdout);assert out['accepted'] is expected,(name,z.stdout,z.stderr)
 assert z.returncode==(0 if expected else 2),(name,z.returncode)
 (HERE/'outputs-v1'/f'{name}.json').write_text(z.stdout)
 rows.append({'name':name,'expected_accept':expected,'status':out['status'],'exit_code':z.returncode,'reason':out.get('reason')})
for name,raw in [('duplicate_key','{"schema":"Theory437K3IntegralQuotientRequest-v1","a":"7/5","a":"3","mode":"nonisogenous-lattice","automatic_promotions":0}'),('null_root','null'),('array_root','[]')]:
 p=HERE/'requests-v1'/f'{name}.json';p.write_text(raw+'\n')
 z=subprocess.run(['bash','campaign-code/theory361/run-python.sh',SERVICE,'--request',str(p)],cwd=ROOT,capture_output=True,text=True)
 out=json.loads(z.stdout);assert out['accepted'] is False and z.returncode==2
 (HERE/'outputs-v1'/f'{name}.json').write_text(z.stdout)
 rows.append({'name':name,'expected_accept':False,'status':out['status'],'exit_code':z.returncode,'reason':out['reason']})
manifest_path=ROOT/'campaign-code/theory437/k3/manifest-v2.json'
manifest=json.loads(manifest_path.read_text());pins=[]
for item in manifest['records']:
 b=(ROOT/item['path']).read_bytes();assert len(b)==item['bytes'] and hashlib.sha256(b).hexdigest()==item['sha256'],item['path']
 pins.append(item)
out={'schema':'Theory437IndependentK3CheckerReview-v1','status':'PASS','automatic_promotions':0,
 'changed_valid':sum(x['expected_accept'] for x in rows),'hostile_rejected':sum(not x['expected_accept'] for x in rows),
 'cases':rows,'reviewed_manifest_sha256':hashlib.sha256(manifest_path.read_bytes()).hexdigest(),'all_manifest_records_verified':True,
 'limits':'CLI behavior and finite receipts only; written proof separately reviewed.'}
(HERE/'checker-probes-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','changed_valid':out['changed_valid'],'hostile_rejected':out['hostile_rejected'],'manifest_verified':True}))
