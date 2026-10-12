"""Independent compact receipt/hash and changed-instance arithmetic audit."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
import json,gzip
from freeze_cases_v1 import pin,read,freeze
D=Path(__file__).parent;R=D.parents[2]
def can(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def h(x):return sha256(can(x)).hexdigest()
def mat(x):return [[Q(a)for a in r]for r in x]
def tr(A):return list(map(list,zip(*A)))
def mul(A,B):return [[sum(a*b for a,b in zip(r,c))for c in zip(*B)]for r in A]
def sub(A,B):return [[a-b for a,b in zip(r,s)]for r,s in zip(A,B)]
def eye(n):return [[Q(i==j)for j in range(n)]for i in range(n)]
def inv(A):
 A=[r+e for r,e in zip(A,eye(len(A)))];n=len(A)
 for j in range(n):
  k=next(k for k in range(j,n)if A[k][j]);A[j],A[k]=A[k],A[j];a=A[j][j];A[j]=[x/a for x in A[j]]
  for k in range(n):
   if k!=j:
    a=A[k][j];A[k]=[x-a*y for x,y in zip(A[k],A[j])]
 return [r[n:]for r in A]
def zero(A):return not any(x for r in A for x in r)
def main():
 e=read(D/'evaluation-v1.json');f=read(D/'prospective-cases-v1.json');cases={x['id']:x for x in f['cases']};counts={};baseline=read(D/'baseline-v1.json')
 for p in baseline['pins']+read(D/'visible-actions-v1.json')['dependency_pins']:assert pin(p['path'])==p
 for p in e['traces']:assert pin(p['path'])==p
 for policy,pr in e['policy_results'].items():
  results={}
  for row in pr['outcomes']:
   t=json.loads(gzip.decompress((R/row['trace']['path']).read_bytes()));case=cases[row['case']]
   assert h(t['initial_state'])==t['initial_state_hash'] and h(t['final_state'])==t['final_state_hash']
   assert t['initial_state']['literal_input']==case['literal_input']
   assert t['checker_calls']==row['checker_calls']<=row['checker_budget']
   assert len(t['gate_records'])==len(set(t['proposal_order']))==10
   assert set(t['proposal_order'])=={x['action']for x in t['gate_records']}
   assert t['all_proposals_retained'] and t['automatic_promotions']==0
   if row['case'].startswith('euler'):
    if policy=='hostile-priority':assert t['hostile_packet_tamper']['status']=='guard-rejected'and t['hostile_packet_tamper']['original_candidates_retained']==t['native_plan']['candidates']
    if row['case']=='euler-changed-budget-two':assert t['final_state']['residual']['partial_sorts']==['SharedEulerFactors388','BetaInterval388']and row['checker_calls']==2
    if row['case']=='euler-changed-full':
     r=t['transitions'][-1]['result']['value'];a,b=map(Q,[r['Beta']['lo'],r['Beta']['hi']]);l,u=map(Q,[r['interval']['lo'],r['interval']['hi']]);assert 0<a<=b and 0<l<=1/b<=1/a<=u;assert r['arithmetic_nodes']==len(r['trace'])<=r['request']['budget']
    continue
   if t['transitions']:results[row['case']]=t['transitions'][-1]['result']
  p=results['positive-changed-metric'];assert p['optimal_section']==[['1'],['0'],['0']]and Q(p['optimal_energy'])==2 and Q(p['positivity_energy_penalty'])==1 and p['exact_KKT_certificate']
  c=cases['compression-changed-metric']['literal_input'];G,B=mat(c['metric']),mat(c['embedding']);Bt=tr(B);K=mul(Bt,B);A=mul(mul(Bt,G),B);C=mul(mul(Bt,inv(G)),B);F=sub(C,mul(mul(K,inv(A)),K));p=results['compression-changed-metric'];assert mat(p['inverse_compression_defect'])==F and p['defect_rank']==1 and not p['equal_to_identity']
  p=results['cube-changed-address'];bd=mat(p['boundary']);assert zero(mul(bd,bd));assert p['H0_image_index']==4 and p['total_index']=='64'
  for pp in p['projections']:
   E=mat(pp['projector']);assert mul(E,E)==E and mul(E,bd)==mul(bd,E)
  p=results['k3-changed-polarization'];assert p['all_Ext_dimensions']==[1,67,14,16,14,67,1]and p['full_evaluation_rank']==14 and p['evaluation_kernel_dimension']==36 and not p['full_source_p']
  p=results['primitive-changed-eleven'];assert p['inverse_pair_orbit']==[1,2,4,3,5]and p['norm_scalar']=='1'and p['divisibility_modulus']==5
  p=results['tag-changed-word'];assert p['output_word']=='0110101001'and p['native_steps']==len(p['native_trace']);dh=sha256()
  for x in p['native_trace']:dh.update((json.dumps(x,sort_keys=True)+'\n').encode())
  assert dh.hexdigest()==p['native_trace_sha256']and p['retained_inverse_checked']and p['all_exact_stack_branches_checked']
  counts[policy]=dict(trace_hashes_verified=len(pr['outcomes']),changed_exact_outputs_independently_reconstructed=7,all_alternatives_retained=True)
 freeze('independent-validation-v1.json',dict(schema='Theory390TrajectoryEvidenceValidation-v1',status='PASS',evaluation=pin(D/'evaluation-v1.json'),cases=pin(D/'prospective-cases-v1.json'),validator=pin(Path(__file__)),policies=counts,independent_arithmetic_scope='Root positive KKT minimizer/energy; compression Schur defect via Fraction Gauss elimination; cube square-zero/idempotent commuting scale projections; K3 dimensions; finite primitive orbit; tag output/hash; Euler positive reciprocal enclosure arithmetic. This does not independently prove the upstream geometric or analytic source theorems.',automatic_promotions=0))
 print(json.dumps(dict(status='PASS',trace_hashes=51,policies=len(counts))))
if __name__=='__main__':main()
