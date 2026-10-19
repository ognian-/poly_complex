"""Independent subprocess tests of the public orbit-cycle service."""
from pathlib import Path
import json,subprocess,copy,hashlib,time
P=Path(__file__).resolve().parent;ROOT=P.parents[2];start=time.time();(P/'requests').mkdir(exist_ok=True)
base=json.loads((ROOT/'campaign-code/theory439/octic/requests/positive.json').read_text())
cases=[]
def add(name,changes,accepted,predicate=None):
 q=copy.deepcopy(base);q.update(changes);cases.append((name,q,accepted,predicate))
add('changed-negative-multiple',{'seed':[7,3,1],'multiplicity':-3,'target_fixed_coordinates':[1,-2,3,-4,5,-6]},True)
add('changed-quadratic-field',{'subgroup':['1:+1','1:-1','3:+1','3:-1'],'seed':[4,6,1],'target_fixed_coordinates':[0]*10},True)
add('zero-cycle',{'multiplicity':0,'target_fixed_coordinates':[0]*6},True)
add('reject-arithmetic-division',{'stabilizer_divisor':8},False)
add('reject-diagonal-division',{'stabilizer_divisor':256},False)
add('reject-boolean-target',{'target_fixed_coordinates':[True,0,0,0,0,0]},False)
add('reject-nongroup',{'subgroup':['1:+1','5:+1']},False)
add('reject-foreign-receiver',{'receiver':base['receiver']+'-deformed'},False)
add('reject-semantic-promotion',{'automatic_promotions':1},False)
add('reject-coefficient-action',{'action':'coefficient-eigenspace-action'},False)
records=[]
for name,q,accepted,pred in cases:
 path=P/'requests'/f'{name}.json';path.write_text(json.dumps(q,indent=2)+'\n')
 run=subprocess.run(['bash','campaign-code/theory361/run-python.sh','campaign-code/theory439/octic/orbit_cycle_checker_v1.py','--input',str(path)],cwd=ROOT,text=True,capture_output=True)
 (P/f'{name}-stdout.json').write_text(run.stdout);(P/f'{name}-stderr.json').write_text(run.stderr)
 assert run.returncode==(0 if accepted else 2),(name,run.stdout,run.stderr)
 out=json.loads(run.stdout if accepted else run.stderr);assert out['automatic_promotions']==0 and out['native_ports']==0
 if accepted:
  assert out['full_Chow_descent_image_determined'] is False
  assert out['multiplicity']==q['multiplicity']
  if name=='zero-cycle':assert not any(out['primitive_coordinates']) and out['minimal_positive_multiplier_in_explicit_orbit_image']==1
 records.append({'name':name,'returncode':run.returncode,'status':out['status'],'accepted':accepted})
receipt={'status':'PASS','automatic_promotions':0,'tests':records,'service_sha256':hashlib.sha256((ROOT/'campaign-code/theory439/octic/orbit_cycle_checker_v1.py').read_bytes()).hexdigest(),'elapsed_seconds':time.time()-start}
(P/'public-runtime-review-v1.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt))
