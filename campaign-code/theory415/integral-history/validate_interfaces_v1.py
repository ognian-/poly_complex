from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from sage.all import RealBallField,QQ
import json,subprocess,hashlib
D=Path(__file__).parent;RB=RealBallField(256);rows=[]
for stem,entry,labels in [('binary-multiply','binary_multiplication_recorder_v1.py',['zero','positive','changed','partial','hostile']),('gem-interval','continuous_gem_interval_v1.py',['positive','changed','short','boundary'])]:
 for label in labels:
  p=D/f'{stem}-request-{label}-v1.json';r=subprocess.run(['python3',str(D/entry),'--input',str(p)],capture_output=True,text=True);z=json.loads(r.stdout)
  expected='GUARD_REJECTED' if label=='hostile'else'BUDGET_EXHAUSTED' if label=='partial'else'NEEDS_MORE_BITS' if label in ['short','boundary']else'PASS';assert z['status']==expected
  rows.append({'entrypoint':entry,'label':label,'status':z['status'],'exit_code':r.returncode})
 # Real duplicate JSON parsing, unknown field and bool guard controls.
 raw=(D/f'{stem}-request-positive-v1.json').read_text();z=json.loads(raw)
 tests=[('duplicate','{"schema":"wrong",'+raw.lstrip()[1:]),('unknown',json.dumps(z|{'unapproved':0})),('bool',json.dumps(z|({'left':True}if stem=='binary-multiply'else{'precision_bits':True})))]
 for label,s in tests:
  p=D/f'{stem}-request-{label}-guard-v1.json';p.write_text(s);r=subprocess.run(['python3',str(D/entry),'--input',str(p)],capture_output=True,text=True);out=json.loads(r.stdout);assert r.returncode==2 and out['status']=='GUARD_REJECTED';(D/f'{stem}-response-{label}-guard-v1.json').write_text(r.stdout);rows.append({'entrypoint':entry,'label':label,'status':out['status'],'exit_code':r.returncode})
checks=[]
for label in ['positive','changed']:
 rq=json.load(open(D/f'gem-interval-request-{label}-v1.json'));out=json.load(open(D/f'gem-interval-response-{label}-v1.json'));m=out['consumed_bits_per_source'];bounds=[(Q(int(s[:m],2),2**m),Q(int(s[:m],2)+1,2**m))for s in rq['uniform_bit_prefixes']];L,U=map(QQ,out['interval']);count=0
 for xs in product(*bounds):
  x=list(map(lambda v:RB(QQ(v.numerator)/v.denominator),xs));G=-(1-x[0]).log();tail=RB(1);val=RB(0)
  for j in range((len(x)-1)//2):
   V=x[1+2*j];X=-x[2+2*j].log();val+=tail*V*RB(3)/(4*X*X);tail*=1-V
  val*=G;assert bool(val>RB(L)) and bool(RB(U)>val);count+=1
 checks.append({'label':label,'independent_256bit_endpoint_corner_checks':count,'exact_rational_interval_encloses_each':True})
out={'schema':'Theory415IntegralHistoryPublicCLIValidation-v1','status':'PASS','automatic_promotions':0,'actual_cli_cases':rows,'independent_GEM_checks':checks,'scope':'Direct candidate CLI and independent numeric corner controls. Root public service registration remains separate. The interval proof supplies whole boxes; finite corners alone are not asserted to prove nonmonotone interior bounds.'}
(D/'public-cli-validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualcandidateCLI',len(rows),'independentGEMcorners',sum(x['independent_256bit_endpoint_corner_checks']for x in checks))
