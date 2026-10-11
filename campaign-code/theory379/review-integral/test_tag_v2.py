"""Public CLI classification and reversible-prefix checks for the appended v2."""
import json,subprocess,sys,hashlib,copy
from pathlib import Path
D=Path(__file__).resolve().parent;P=D.parent/'integral-history'
def pin(p):
 b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
cases=[]
for name in ['positive','changed']:
 data=json.loads((P/('tag-'+name+'-input-v1.json')).read_text());cases.append((name,data,'budget-stop-step-limit',0))
base=dict(schema='InitializedRetainedTagInput-v1',alphabet_size=2,deletion=2,productions=[[0]*256,[0]*256],initial_word=[0]*256,step_budget=128)
cases.append(('wordcap',base,'budget-stop-word-limit',0))
halt=copy.deepcopy(base);halt.update(productions=[[],[]],initial_word=[0,0],step_budget=7);cases.append(('halting',halt,'checked',0))
zero=copy.deepcopy(halt);zero['step_budget']=0;cases.append(('zero-budget',zero,'budget-stop-step-limit',0))
hostile=copy.deepcopy(halt);hostile['schema']='not-the-schema';cases.append(('schema-hostile',hostile,'guard-rejected',2))
initialstop=copy.deepcopy(halt);initialstop['initial_word']=[];initialstop['step_budget']=0;cases.append(('initially-halted',initialstop,'checked',0))
rows=[]
for name,data,status,code in cases:
 inp=D/('tag-v2-'+name+'-input.json');outp=D/('tag-v2-'+name+'-output.json');inp.write_text(json.dumps(data,indent=2)+'\n')
 cmd=[sys.executable,str(D/'initialized_tag_v2.py'),'--input',str(inp)];r=subprocess.run(cmd,text=True,capture_output=True);assert r.returncode==code,(name,r.stderr);out=json.loads(r.stdout);assert out['status']==status,(name,out['status']);outp.write_text(r.stdout)
 if code==0:
  assert out['round_trip_to_initialized_state'] and out['whole_finite_run_reconstruction']
  assert out['termination_claim']==out['halted'] and out['prefix_only']==(not out['halted'])
  assert out['budget_exhausted']==(out['stop_reason']=='step-limit')
  if name=='wordcap':assert len(out['steps'])==15 and out['word_limit_exhausted']
  if name in ['positive','changed']:
   old=json.loads((P/('tag-'+name+'-output-v1.json')).read_text())
   for key in ['steps','final_encoding','final_history','initial_encoding']:assert out[key]==old[key]
 rows.append(dict(name=name,command=cmd,returncode=r.returncode,status=out['status'],stop_reason=out.get('stop_reason'),input=pin(inp),output=pin(outp)))
receipt=dict(schema='Theory379InitializedTagV2PublicReview-v1',status='PASS',implementation=pin(D/'initialized_tag_v2.py'),implementation_dependencies=[],runtime='Python3 standard library only; no imported repository implementation',sealed_v1=pin(P/'initialized_tag_v1.py'),input_schema='InitializedRetainedTagInput-v1',output_schema='InitializedRetainedTagResult-v2',cases=rows,automatic_promotions=0,native_ports=0,authority='separately callable checked prefix; root admission pending')
(D/'tag-v2-tests-v1.json').write_text(json.dumps(receipt,indent=2)+'\n');print('PASS',len(rows),'public CLI cases')
