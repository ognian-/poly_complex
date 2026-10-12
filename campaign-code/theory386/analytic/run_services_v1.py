from pathlib import Path
import json,subprocess,time,concurrent.futures
P=Path(__file__).resolve().parent;ROOT=P.parents[2];plan=json.load(open(P/'service-plan-v1.json'))
def run(job):
 label,script,kind=job;name=f'{label}-{kind}';cmd=[str(ROOT/'campaign-code/theory361/run-python.sh'),str(P/script),'--input',str(P/f'{name}-input-v1.json')];t=time.time()
 try:r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=240);code=r.returncode;out=r.stdout;err=r.stderr
 except subprocess.TimeoutExpired as e:code=124;out=e.stdout.decode() if isinstance(e.stdout,bytes)else(e.stdout or '');err='timeout240'
 (P/f'{name}-output-v1.json').write_text(out);(P/f'{name}-stderr-v1.txt').write_text(err)
 print(name,code,round(time.time()-t,2),flush=True)
 return dict(label=label,case=kind,returncode=code,seconds=time.time()-t,command=cmd)
jobs=[(label,row['script'],kind) for label,row in plan.items() for kind in row['tests']]
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as ex:results=list(ex.map(run,jobs))
(P/'implementation-checks-v1.json').write_text(json.dumps(results,indent=2)+'\n')
