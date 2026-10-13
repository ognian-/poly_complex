from common_v1 import *
from fractions import Fraction as F
from concurrent.futures import ThreadPoolExecutor
import subprocess
import sys
import time
import os
sys.path.insert(0,str(R/'apoly'))
import checked_source_service as dispatch
import checked_source_service_qualified as qualified
os.environ['OPENBLAS_NUM_THREADS']='1'
fixture='campaign-code/theory395/root/experiments/concurrent-attachment-transfer-v1.json'
contract=dict(id='t395-concurrent-square-integral-transfer',name='Actual recorder square integral word-power transfer and mod2 cup detector',capability='checked-instance',
 input_schema='Theory395ConcurrentAttachmentInput-v1',output_schema='Theory395ConcurrentAttachmentWitness-v1',
 implementation=pin(D/'concurrent_attachment_file_v1.py'),environment='sage',arguments=['--input','{input}'],max_input_bytes=4096,timeout_seconds=60,
 dependencies=[pin('campaign-code/theory395/root/concurrent_attachment_service_v1.py'),pin(fixture)],
 evidence=[pin('campaign-code/theory395/root/concurrent_attachment_transfer_v1.py'),pin('campaign-code/theory392/integral-history/native-three-connector-v1.json.gz')],
 guards=['Exact named concurrent product square at(0,0); m=1 is its original attachment, all other word powers declare changed CW attachments.',
 'Coefficients Z, integer winding -64..64; no bool, float, silent rationalization or arbitrary new attachment.',
 'Loop and face are retained integrally; the homology and even-winding F2 cup detector refer to the actual signed word.',
 'No original single-recorder2cell, all85/95 diagram, physical state, normal-faceG4 or cyclicG5 realization is inferred.'],native_source_port=False,automatic_promotions=0)
save('square-service-contract-v1.json',contract)
base=dict(schema=contract['input_schema'],receiver='actual-recorder-square-0-0-with-declared-word-power',winding=2,coefficients='Z')
cases=[]
for m in [0,1,2,-2,3,4,64]:
 p=dict(base,winding=m);c='square-'+str(m).replace('-','minus-');cases.append(dict(case=c,input=save('inputs/'+c+'-v1.json',p),expected='checked'))
for name,patch in [('rational',dict(coefficients='Q')),('other',dict(receiver='all85-original-attachment')),('float',dict(winding=2.0)),('bool',dict(winding=True)),('overflow',dict(winding=65)),('extra',dict(original_physical_map=True))]:
 p=dict(base,**patch);c='square-'+name;cases.append(dict(case=c,input=save('inputs/'+c+'-v1.json',p),expected='guard-rejected'))
save('square-question-freeze-v1.json',dict(schema='Theory395SquareRuntimeQuestionFreeze-v1',contract=pin(D/'square-service-contract-v1.json'),cases=cases,freeze_before_calls=True,context_informed=True,automatic_promotions=0))

def mm(a,b):return [[sum((F(x)*F(y)for x,y in zip(row,col)),F(0))for col in zip(*b)]for row in a]
def add(a,b):return [[x+y for x,y in zip(ar,br)]for ar,br in zip(a,b)]
def eye(n):return [[F(i==j)for j in range(n)]for i in range(n)]
def run(c):
 start=time.monotonic();out,code=dispatch.execute(contract,qualified.strict_input((R/c['input']['path']).read_bytes()))
 assert out['status']==c['expected'],(c,out)
 if code==0:
  z=out['output'];d,i,q,h,eff=[[[F(v)for v in row]for row in z[k]]for k in ['differential','inclusion','projection','homotopy','effective_differential']]
  assert mm(d,d)==[[0]*9 for _ in range(9)] and mm(q,i)==eye(3)
  assert mm(d,i)==mm(i,eff) and mm(q,d)==mm(eff,q)
  assert add(add(mm(d,h),mm(h,d)),mm(i,q))==eye(9)
  assert mm(h,h)==[[0]*9 for _ in range(9)] and mm(q,h)==[[0]*9 for _ in range(3)] and mm(h,i)==[[0]*3 for _ in range(9)]
  m=z['winding'];assert eff==[[0,0,0],[0,0,m],[0,0,0]]
  assert all(v.denominator==1 for matrix in [d,i,q,h,eff]for row in matrix for v in row)
  assert z['original_square_attachment']==(m==1)
  # Integer lift of the mod2 generator has coboundary m; Bockstein is m/2 mod2.
  assert z['F2_loop_square']==((m//2)%2 if m%2==0 else None)
  assert z['H1']==('Z'if m==0 else '0'if abs(m)==1 else 'Z/'+str(abs(m)))
 result=dict(case=c['case'],input=c['input'],output=save('outputs/'+c['case']+'-v1.json',out),status=out['status'],exit=code,seconds=time.monotonic()-start)
 print(c['case'],out['status'],flush=True);return result
with ThreadPoolExecutor(max_workers=2)as pool:rows=list(pool.map(run,cases))
rawrows=[]
for name,data in [('duplicate',json.dumps(base)[:-1]+',"winding":2}'),('deep','['*1500+'0'+']'*1500),('nan','{"winding":NaN}'),('oversize',' '*4097)]:
 fp=D/'inputs'/('square-'+name+'-raw-v1.json');fp.write_text(data)
 p=subprocess.run(['./campaign-code/theory361/run-python.sh',str(D/'concurrent_attachment_file_v1.py'),'--input',str(fp)],cwd=R,text=True,capture_output=True,timeout=60)
 out=json.loads(p.stdout);assert p.returncode==2 and out['status']=='guard-rejected'
 rawrows.append(dict(case=name,input=pin(fp),output=save('outputs/square-'+name+'-raw-v1.json',out),exit=p.returncode))
save('square-service-audit-v1.json',dict(schema='Theory395SquareIndependentRuntimeAudit-v1',status='PASS',contract=pin(D/'square-service-contract-v1.json'),freeze=pin(D/'square-question-freeze-v1.json'),common_dispatch_calls=len(rows),direct_file_calls=len(rawrows),rows=rows,raw_controls=rawrows,independent_arithmetic='Fraction-only reconstruction of chain/retract identities, side conditions and integral effective differential; independent Bockstein parity for the retained word power.',current_public_admission_pending=True,native_composition=False,automatic_promotions=0))
print('PASS square: 13 dispatcher cases, 4 strict file controls, independent exact retract and cup parity')
