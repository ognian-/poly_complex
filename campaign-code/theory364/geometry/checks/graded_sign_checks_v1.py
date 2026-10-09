from pathlib import Path
import itertools,json
O=Path(__file__).resolve().parents[1];rows=[]
def sign(t):return (-1)**sum(t[i]>t[j]for i in range(len(t))for j in range(i+1,len(t)))
for t in itertools.permutations(range(4)):
 swapped=t[2:]+t[:2];assert sign(t)==sign(swapped);rows.append(dict(name='graded-four-slot.'+'.'.join(map(str,t)),status='PASS',koszul_sign=sign(t),whole_pair_swap_sign=1))
assert sign((0,2,1,3))==-1 and sign((0,1,2,3))==1 and sign((0,3,1,2))==1;rows.append(dict(name='crossing-negative-control',status='PASS',crossing_pair_sign=-1))
(O/'checks/graded-sign-receipt-v1.json').write_text(json.dumps(dict(schema='Theory364GeometryGradedSignReceipt-v1',status='PASS',checks=rows,check_count=len(rows),native_checker_calls=0,automatic_promotions=0,oldchecks_replayed=False),sort_keys=True,indent=2)+'\n');print('PASS',len(rows),'gradedtensor signcontrols')
