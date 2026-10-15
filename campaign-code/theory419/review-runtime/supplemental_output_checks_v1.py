from pathlib import Path
import json,gzip,copy,re,hashlib
from fractions import Fraction as Q
D=Path(__file__).resolve().parent;ROOT=D.parents[2];R=ROOT/'campaign-code/theory419/runtime'
def read(p):return json.loads(Path(p).read_text())
def out(f):return read(D/'responses'/f'{f}-independent-changed-v1.json')['output']
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
checks={}
z=out('signed-cycle-fill');req=read(D/'requests/signed-cycle-fill-independent-changed-v1.json');m=json.loads(gzip.decompress((ROOT/'campaign-code/theory418/integral/signed-degree21-matrix-checkpoint-v1.json.gz').read_bytes()))['maps'][str(z['homological_degree']+1)];p=z['primitive'];v=[0]*m['shape'][0]
for i,j,a in m['entries']:v[i]+=a*p[j]
assert v==req['cycle'];checks['signed_original_sparse_boundary_independently_multiplied']=True
z=out('general-complex-mellin');err=Q(z['request']['absolute_error']);assert all(Q(hi)-Q(lo)<2*err for lo,hi in [z['real_interval'],z['imag_interval']]);checks['mellin_reported_rectangle_width_matches_request']=True
z=out('quota-recorder');req=read(D/'requests/quota-recorder-independent-changed-v1.json');assert [len(z['allocated'][x])for x in ['A','B']]==req['quota'];entries=sum((z['allocated'][x]for x in ['A','B']),[]);assert sorted(entries)==[list(x) for x in enumerate(req['bits'])];assert z['checkpoint']['state']=='halt' and all(z['rule_counts']);checks['recorder_quotas_chronological_partition_and_seven_rules']=True
z=out('cm11-kummer-boundary');base=[1,1,-2,-2,-2,-1,-1,0,0];assert [x['order']for x in z['divisors']]==[-x for x in base];assert [x['horizontal_exceptional_function']for x in z['chains']]==['-2*r','2*r'];assert z['compact_H1_lift_rejected'];checks['CM11_oriented_orders_and_unoriented_f_horizontal_functions']=True
# Compare paired mathematical outputs without rewriting frozen raw evidence.
t=json.loads(gzip.decompress((R/'trajectory/canonical-trajectories-v1.json.gz').read_bytes()))['trajectories'];groups={}
for a in t:groups.setdefault(a['case_id'],[]).append(a)
projection=[]
for cid,pair in groups.items():
 assert len(pair)==2 and pair[0]['terminal']==pair[1]['terminal'] and len(pair[0]['steps'])==len(pair[1]['steps'])
 for left,right in zip(pair[0]['steps'],pair[1]['steps']):
  aa=read(ROOT/left['response']['path']);bb=read(ROOT/right['response']['path']);a=copy.deepcopy(aa['output']);b=copy.deepcopy(bb['output'])
  if a!=b:
   assert cid=='signed-cycle-fill-literal'
   expected='campaign-code/theory419/integral-history/signed-contraction-matrices-v1.json.gz'
   for o in [a,b]:
    dep=o['dependencies'][0];assert re.fullmatch(r'/tmp/poly-t419-source-snapshot-[^/]+/repository/'+re.escape(expected),dep['path']);actual=pin(ROOT/expected);assert dep['sha256']==actual['sha256'];assert any(f['path']==expected and f['sha256']==dep['sha256']for f in o['runtime_snapshot']['selected_files']);dep['path']='SNAPSHOT_ROOT/repository/'+expected
   projection.append(dict(case_id=cid,projected_pointer='/output/dependencies/0/path',retained_sha256=actual['sha256'],raw_responses=[left['response'],right['response']]))
  assert a==b,(cid,'unexpected output difference')
checks['paired_trajectory_outputs_equal_after_only_validated_ephemeral_signed_dependency_path_projection']=True
put=dict(schema='Theory419IndependentSupplementalOutputChecks-v1',status='PASS',automatic_promotions=0,checks=checks,ephemeral_projection=projection,CM11_qualification='chains and global_divisor describe the retained source function f; orientation multiplies the separately reported divisor orders. No oriented open Kummer cochain is produced.',source_to_execution_credit=0)
(D/'supplemental-output-checks-v1.json').write_text(json.dumps(put,indent=2,sort_keys=True)+'\n');print(json.dumps(checks,indent=2))
