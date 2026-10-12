from pathlib import Path
import json,gzip,subprocess
ROOT=Path(__file__).resolve().parents[3];P=Path(__file__).resolve().parent;E=P/'runtime-examples';rows=[]
for key,changes in [('cir',{'A':'2/5','x':'4/3','duration':'1/10000','clock':'1/20000'}),('entropy',{'exponent':'5/8','cutoff':'1/16384','amplitude':'1/320'})]:
 d=json.loads((E/f'{key}-valid-input.json').read_text());d.update(changes);ip=E/f'{key}-changed-input-v2.json';ip.write_text(json.dumps(d,indent=2)+'\n')
 cmd=['./campaign-code/theory361/run-python.sh',str(P.relative_to(ROOT)/'checked_analytic_service_v1.py'),'--service',f't387-separately-callable-{key}','--input',str(ip.relative_to(ROOT))];r=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,timeout=60);out=json.loads(r.stdout);op=E/f'{key}-changed-output-v2.json.gz'
 with gzip.GzipFile(filename=str(op),mode='wb',mtime=0)as f:f.write(json.dumps(out,indent=2).encode())
 assert r.returncode==0 and out['status']!='rejected';rows.append({'service':f't387-separately-callable-{key}','case':'changed','input':str(ip.relative_to(ROOT)),'output':str(op.relative_to(ROOT)),'status':out['status'],'returncode':r.returncode,'expected_outcome_met':True})
(P/'runtime-corrections-v2.json').write_text(json.dumps({'rows':rows,'rejected_v1_fixture_errors':'CIR changed x was outside its fixed interval; power checker field was mistyped. Original rejection evidence remains and both corrected actual changed inputs pass.'},indent=2)+'\n')
