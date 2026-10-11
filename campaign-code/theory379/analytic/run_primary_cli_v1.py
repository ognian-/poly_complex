from pathlib import Path
import json,subprocess,time,hashlib
P=Path(__file__).resolve().parent;ROOT=P.parents[2]
rows=[]
for script,stem in [('gamma_simplex_v1.py','simplex'),('gamma_marginal_v1.py','marginal')]:
 for suffix in ['','-changed','-hostile']:
  inp=P/(stem+suffix+'-input-v1.json');out=P/(stem+suffix+'-output-v1.json');cmd=(['python3'] if stem=='simplex' else [str(ROOT/'campaign-code/theory361/run-python.sh')])+[str(P/script),'--input',str(inp)]
  t=time.perf_counter();r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True);out.write_text(r.stdout);o=json.loads(r.stdout);rows.append({'command':cmd,'exit':r.returncode,'status':o['status'],'elapsed':time.perf_counter()-t,'input':str(inp.relative_to(ROOT)),'output':str(out.relative_to(ROOT))});assert (r.returncode==2 and o['status']=='guard-rejected') if suffix=='-hostile' else r.returncode==0 and o['status'].startswith('checked')
for suffix in ['','-changed']:
 inp=P/('cusp-marginal'+suffix+'-input-v1.json');out=P/('cusp-marginal'+suffix+'-output-v1.json');cmd=[str(ROOT/'campaign-code/theory361/run-python.sh'),str(P/'gamma_marginal_v1.py'),'--input',str(inp)];r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True);out.write_text(r.stdout);o=json.loads(r.stdout);assert o['status']=='checked-enclosed-sample';rows.append({'command':cmd,'exit':r.returncode,'status':o['status'],'cost':o['cost'],'width':o['width_decimal'],'seconds':o['elapsed_seconds'],'output':str(out.relative_to(ROOT))})
# Actual bounded unsuccessful execution, retained separately.
d=json.loads((P/'marginal-input-v1.json').read_text());d['max_attempts']=1;inp=P/'marginal-budget-input-v1.json';inp.write_text(json.dumps(d,indent=2));cmd=[str(ROOT/'campaign-code/theory361/run-python.sh'),str(P/'gamma_marginal_v1.py'),'--input',str(inp)];r=subprocess.run(cmd,capture_output=True,text=True,cwd=ROOT);(P/'marginal-budget-output-v1.json').write_text(r.stdout);o=json.loads(r.stdout);assert o['status']=='budget-stop';rows.append({'command':cmd,'status':o['status'],'reason':o['reason'],'exit':r.returncode})
(P/'implementation-checks-v1.json').write_text(json.dumps({'schema':'Theory379AnalyticCLIChecks-v1','rows':rows,'passed':True,'automatic_promotions':0},indent=2)+'\n')
print('PASS',len(rows),'actual CLI calls')
