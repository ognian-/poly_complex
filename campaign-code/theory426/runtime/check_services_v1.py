"""Actual candidate dispatches; no root registry admission is synthesized."""
from pathlib import Path
import json,subprocess,sys,hashlib,concurrent.futures,copy
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
rows=json.loads((D/'candidate-service-contract-proposals-v1.json').read_text())['services']
Q=D/'requests';O=D/'responses';Q.mkdir(exist_ok=True);O.mkdir(exist_ok=True)
cases=[]
for row in rows:
 key=row['family'];base=json.loads((R/row['positive']['path']).read_text())
 for kind,value,accept in [('positive',base,True),('changed',json.loads((R/row['changed']['path']).read_text()),True),('wrong-receiver',dict(base,receiver='wrong-original-receiver'),False),('extra',dict(base,unadmitted=True),False)]:
  cases.append((key,kind,json.dumps(value),accept))
 cases.append((key,'duplicate',json.dumps(base)[:-1]+',"receiver":"wrong"}',False))
 cases.append((key,'nonfinite',json.dumps(base)[:-1]+',"extra":NaN}',False))
 if key=='c49-period-coordinates':b=copy.deepcopy(base);b['coefficients'][0][0]=True
 elif key=='signed22-source':b=copy.deepcopy(base);b['coefficients'][0][0]=True
 elif key=='q8-metric':b=dict(base,from_choice=True)
 elif key=='cable-full-potential':b=dict(base,edge=True)
 elif key=='boundary-density':b=dict(base,n=True)
 else:b=json.loads((R/('campaign-code/theory426/analytic/'+key+'-public-boolean-request-v1.json')).read_text())
 cases.append((key,'boolean',json.dumps(b),False))
def one(case):
 key,name,raw,accept=case;request=Q/(key+'-'+name+'.json');response=O/(key+'-'+name+'.json');request.write_text(raw+'\n')
 p=subprocess.run([sys.executable,str(D/'checked_candidates_v1.py'),key,str(request)],cwd=R,capture_output=True,text=True,timeout=125)
 response.write_text(p.stdout);v=json.loads(p.stdout);good=(p.returncode==0 and v['status']in ['CHECKED-INSTANCE','CHECKED-CONDITIONAL-CANDIDATE'])if accept else(p.returncode==2 and v['status']=='guard-rejected')
 return dict(service=key,case=name,expected_accept=accept,pass_check=good,returncode=p.returncode,status=v.get('status'),request=str(request.relative_to(R)),response=str(response.relative_to(R)),stderr=p.stderr)
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as ex:results=list(ex.map(one,cases))
out=dict(schema='Theory426CandidateServiceDispatchChecks-v1',status='PASS'if all(r['pass_check']for r in results)else'FAIL',checks=results,actual_dispatches=len(results),scope='Real strict wrapper and child executions; root-admitted public registry path remains separately pending.',automatic_promotions=0)
(D/'candidate-service-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status=out['status'],checks=len(results),failed=[r for r in results if not r['pass_check']])))
