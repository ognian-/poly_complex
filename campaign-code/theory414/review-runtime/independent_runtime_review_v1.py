"""Fresh changed-receiver checks; never edits or admits a candidate artifact."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
from math import lcm
from collections import Counter
import json, subprocess, sys, gzip

D=Path(__file__).resolve().parent
ROOT=D.parents[2]
R=ROOT/'campaign-code/theory414/runtime'
def read(p): return json.loads(Path(p).read_bytes())
def pin(p):
 p=Path(p); b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def dump(p,x):
 p.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n'); return pin(p)
def check_pin(r):
 assert pin(ROOT/r['path'])=={k:r[k]for k in ['path','bytes','sha256']},r['path']
services={s['family']:s for s in read(R/'candidate-service-contract-proposals-v1.json')['services']}
seal=read(R/'seal-v1.json')
for p in seal['files']: check_pin(p)
for s in services.values():
 for r in [s['implementation'],*s['dependencies'],*s['evidence']]:check_pin(r)
 m=read(ROOT/s['dependency_manifest']['path'])
 assert s['entrypoint'] in {x['path'] for x in m['dependencies']}
 for r in m['dependencies']:check_pin(r)

rows=[]
def invoke(family,label,z,expect=0,backend=False):
 s=services[family]
 rp=D/'requests'/(label+'.json'); dump(rp,z)
 if backend:
  sys.path.insert(0,str(ROOT/'apoly'))
  import checked_source_service as core
  import checked_source_service_qualified as qualified
  out,code=core.execute(s,qualified.strict_input(rp.read_bytes()))
  out=qualified.qualify_result(out,None)
  payload=out['output']
  op=dump(D/'responses'/(label+'.json'),out)
  assert code==expect,(label,code,out)
  row=dict(family=family,label=label,interface='actual-core-execute-and-qualification-without-public-admission',request=pin(rp),response=op,exit_code=code,status=out['status'],output_status=payload.get('status'))
 else:
  cmd=([str(ROOT/'campaign-code/theory361/run-python.sh'),'-B'] if s['environment']=='sage'else[sys.executable,'-B'])+[s['implementation']['path'],'--input',str(rp)]
  p=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=s['timeout_seconds'])
  out=json.loads(p.stdout);payload=out
  assert p.returncode==expect,(label,p.returncode,out,p.stderr.decode())
  op=dump(D/'responses'/(label+'.json'),out)
  row=dict(family=family,label=label,interface='strict-detached-adapter',command=cmd,request=pin(rp),response=op,exit_code=p.returncode,status=out.get('status'),stderr=p.stderr.decode())
 assert payload.get('automatic_promotions')==0
 if expect==0:assert payload['schema']==s['output_schema'] and payload['native_composable'] is False
 else:assert payload['status']=='GUARD_REJECTED'
 rows.append(row);print(label,'PASS',flush=True)
 return payload

def base(f):return read(ROOT/services[f]['positive']['path'])
# Fresh integral combination, independent factor/divisor and weight summation.
data=read(ROOT/'campaign-code/theory414/root/marking/tau-norm-functions-output-v1.json')
cs=[2*data['relation_basis'][0][j]-3*data['relation_basis'][7][j]+data['relation_basis'][29][j] for j in range(48)]
z=base('principal');z['divisor_coefficients']=cs
out=invoke('principal','principal-new-three-direction-combination',z)
exps={f['index']:f['exponent'] for f in out['function']['factors']}
assert [sum(exps.get(i,0)*r[j] for i,r in enumerate(data['function_divisors']))for j in range(48)]==cs
assert sum(exps.get(i,0)*w for i,w in enumerate(data['homogeneous_weights']))==0
z=base('principal');z['divisor_coefficients']=[1]+[0]*47
out=invoke('principal','principal-actual-nonrelation',z)
assert out['status']=='CHECKED-NONRELATION' and out['function'] is None and any(Q(x) for x in out['residual'])
z['divisor_coefficients'][0]=True;invoke('principal','principal-boolean-coefficient',z,2)

z=base('tau-monodromy');z['loops']=['+1','0','infinity','-1','+1']
out=invoke('tau-monodromy','tau-new-ordered-word',z)
td=read(ROOT/'campaign-code/theory414/root/marking/tau-family-monodromy-output-v1.json')
assert out['matrix']==td['positive_loop_plus1'] and out['cover_deck_exponents']==[1,0] and out['retained_ordered_loops']==z['loops']
z['loops']=['+1']*3;out=invoke('tau-monodromy','tau-nonempty-kernel-word',z)
assert out['trivial_on_this_lattice'] is True and len(out['retained_ordered_loops'])==3
z['receiver']='full-NS18';invoke('tau-monodromy','tau-forbidden-full-NS-receiver',z,2)

z=base('geometry-canonical');z.update(m=7,basis_budget=762)
out=invoke('geometry-canonical','geometry-m7-exact-budget',z)
assert out['h0']==762
for key,n,m,sgn in [('untwisted_component',63,7,-1),('L_inverse_component',60,6,1)]:
 component=out[key]
 ds={(a,b) for a in range(n+1) for b in range(3) if 3*a+5*b<=n}
 es={(a,b) for a in range(m+1) for b in range(2) if 2*a+3*b<=m}
 assert set(map(tuple,component['D3_monomials_t_w']))==ds and set(map(tuple,component['Eomega_monomials_X_Y']))==es
 assert component['dimension']==len(ds)*len(es) and component['canonical_deck_eigenvalue']==sgn
z['basis_budget']=761;invoke('geometry-canonical','geometry-one-short-budget',z,2,backend=True)

z=base('entropy');z.update(u='3/8',n=60)
entropy=invoke('entropy','entropy-new-u-and-depth',z)
assert entropy['alpha']=='3/16' and entropy['delta']=='3/38'
z['n']=True;invoke('entropy','entropy-boolean-depth',z,2)

# Construct a differential from R'Q+RQ'/2 and a nonzero cohomology remainder.
def mul(a,b):
 r=[Q(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):r[i+j]+=x*y
 return r
def add(a,b):
 r=[Q(0)]*max(len(a),len(b))
 for v in [a,b]:
  for i,x in enumerate(v):r[i]+=x
 return r
primitive=[Q(5,7),Q(0),Q(-2),Q(0),Q(3)]
curve=[Q(1),Q(-6),Q(9),Q(4,3)]
derivative=add(mul([i*x for i,x in enumerate(primitive)][1:],curve),mul(primitive,[i*x/2 for i,x in enumerate(curve)][1:]))
z=base('elliptic');z['coefficients']=list(map(str,add(derivative,[Q(7,3),Q(-5,2)])))
out=invoke('elliptic','elliptic-new-degree-six-with-remainder',z)
assert out['omega_coefficient']=='7/3' and out['eta_coefficient']=='-5/2' and list(map(Q,out['primitive_polynomial_coefficients']))==primitive and out['meromorphically_exact'] is False
z['coefficients']=list(map(str,derivative));out=invoke('elliptic','elliptic-new-exact-degree-six',z)
assert out['meromorphically_exact'] is True and out['omega_coefficient']==out['eta_coefficient']=='0'
z['coefficients']=['0','00'];invoke('elliptic','elliptic-noncanonical-zero',z,2)

z=base('normalizer');z.update(u='1/128',a='1',absolute_error='1/1000',order=3)
normalizer=invoke('normalizer','normalizer-new-order-three-identity',z,backend=True)
assert normalizer['status']=='PASS' and Q(normalizer['value_interval_rational'][0])>0 and Q(normalizer['value_interval_rational'][1])<1
z['order']=3.0;invoke('normalizer','normalizer-float-order',z,2)

z=base('multiplication');z.update(left=3,right=2)
out=invoke('multiplication','multiplication-new-reversed-operands',z)
assert out['value']==6 and sum(out['rule_counts'])==out['recorder_steps']
assert out['recorder_steps']==sum(2*(2+i-h['next_head'])+4 for i,h in enumerate(out['source_macro_history']))
z['recorder_step_budget']=17
out=invoke('multiplication','multiplication-bounded-prefix-backend',z,backend=True)
assert out['status']=='BUDGET_EXHAUSTED' and 'value' not in out and out['recorder_steps']<=17<out['recorder_steps']+out['next_required_recorder_steps']
z['right']=True;invoke('multiplication','multiplication-boolean-right',z,2)

table=read(ROOT/'campaign-code/theory413/integral-history/dpp-history-couplings-v1.json')['rows'][2]
J=[[Q(x) for x in row] for row in table['coupling']['joint']]
den=lcm(*(x.denominator for row in J for x in row));width=(den-1).bit_length();n=den-1
z=base('fairbit');z.update(receiver=2,fair_bit_prefix='1'*width+format(n,'0%db'%width)+'101')
out=invoke('fairbit','fairbit-last-weight-after-rejection',z)
assert out['accepted_integer']==n and out['retained_trial_integers']==[2**width-1,n] and out['unconsumed_prefix']=='101'
last=[(i,j,x)for i,row in enumerate(J)for j,x in enumerate(row)if x][-1]
assert (out['left_vertex'],out['right_vertex'])==(table['right_vertex_labels'][last[0]],table['right_vertex_labels'][last[1]]) and Q(out['joint_probability'])==last[2]
z['fair_bit_prefix']='1'*width+'10'
out=invoke('fairbit','fairbit-incomplete-rejected-prefix-backend',z,backend=True)
assert out['status']=='NEEDS_MORE_BITS' and out['pending_suffix']=='10' and out['consumed_rejected_bits']==width and 'left_vertex' not in out
z['fair_bit_prefix']='010x';invoke('fairbit','fairbit-nonbinary-symbol',z,2)

# Independent all263 prefix and unique identity check; no fabricated admission.
oldcfg=read(ROOT/'theory413-search-current-v1.json')
old=read(ROOT/oldcfg['checked_source_services']['manifest']['path'])['services']
new=read(R/'proposed-service-registry-v1.json')['services']
assert len(old)==255 and len(new)==263 and new[:255]==old and len({x['id']for x in new})==263
for x in new:
 assert x['native_source_port'] is False and x['automatic_promotions']==0

# Canonical trajectory hashes, budget equality, outcome classes and actual frozen masks.
suite=read(R/'frozen-suite-v1.json');ev=read(R/'trajectory/evaluation-v1.json')
cases={x['id']:x for x in suite['cases']};assert len(cases)==60
canonical=lambda x:json.dumps(x,sort_keys=True,separators=(',',':')).encode()
perpolicy={};state_hashes={};trace_count=0
for policy,v in ev['policy_results'].items():
 cnt=Counter();calls=0
 for row in v['outcomes']:
  tr=read(ROOT/row['trace']['path']);check_pin(row['trace']);trace_count+=1
  c=cases[tr['case']];assert tr['state_before']==c['state_before']
  assert sha256(canonical(tr['state_before'])).hexdigest()==tr['state_before_sha256']
  assert sha256(canonical(tr['state_after'])).hexdigest()==tr['state_after_sha256']
  state_hashes.setdefault(c['id'],set()).add(tr['state_before_sha256'])
  cnt[tr['terminal_class']]+=1;calls+=tr['checker_calls']
  assert tr['automatic_promotions']==0 and tr['manual_mathematical_promotion'] is False and tr['learned_model'] is None
  if c['kind'] in ['temporal','whole-lineage','zero-budget','benchmark-sentinel']:
   assert tr['checker_calls']==0 and tr['terminal_class']=='bounded-no-path'
  if c['kind']=='temporal':assert tr['initially_visible_atlas_slice']==[]
  if c['kind']=='whole-lineage':assert all(suite['service_families'][i]!=c['family'] for i in tr['initially_visible_atlas_slice']) if 'service_families' in suite else True
  if c['kind']=='partial':assert tr['construction_ast']['native_tail']=='missing' and tr['terminal_class']=='useful-partial' and tr['checker_calls']==1
 assert cnt=={'validated':16,'invalid':8,'useful-partial':8,'bounded-no-path':28} and calls==32
 perpolicy[policy]=dict(counts=dict(cnt),actual_checker_calls=calls)
assert trace_count==120 and all(len(x)==1 for x in state_hashes.values()) and ev['training_effective_sample_size']==0
coarse=read(R/'trajectory/coarse-ancestry-evaluation-v1.json')
groups=read(R/'trajectory/coarse-ancestry-plan-v1.json')['groups']; assert len(groups)==5
ids={s['id']:s['family']for s in services.values()}
for row in coarse['rows']:
 p=row['plan'];group=groups[p['coarse_ancestry']]
 assert set(p['hidden_contracts'])=={k for k,v in ids.items()if v in group}
 assert set(p['visible_contracts'])==set(ids)-set(p['hidden_contracts'])
 assert row['actual_checker_calls']==0 and row['terminal_class']=='bounded-no-path' and row['allocated_checker_budget']==1
assert len(coarse['rows'])==16 and coarse['training_ESS']==0 and coarse['full_historical_ancestry_generalization'] is False

for p in seal['files']:check_pin(p)
dump(D/'independent-runtime-checks-v1.json',dict(schema='Theory414IndependentRuntimeChecks-v1',status='PASS',automatic_promotions=0,candidate_seal=pin(R/'seal-v1.json'),verified_sealed_files=len(seal['files']),cases=rows,registry=dict(old=255,new=263,prefix_unchanged=True),trajectory=dict(raw=120,canonical_states=60,operational_receivers=8,coarse_ancestries=5,supplemental_whole_current_ancestry_masks=16,training_ESS=0,policies=perpolicy),normalizer_rational_interval=normalizer['value_interval_rational'],entropy_upper=entropy['entropy_absolute_error_upper'],limits=['Independent exact finite reconstructions and wrapper code review; no new proof of geometric support, analytic entropy theorem or global marking.','Backend calls do not instantiate public root admission.','Current ancestry masks test bounded abstention, not historical whole-lineage learned generalization.']))
print('PASS independent runtime review',len(rows),'new cases',flush=True)
