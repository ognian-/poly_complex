from pathlib import Path
import json,subprocess,hashlib,datetime
D=Path(__file__).parent
rows=[]
def run(label,script,request,expected):
 p=D/(label+'-request-v1.json');p.write_text(json.dumps(request,indent=2)+'\n');cmd=['bash','campaign-code/theory361/run-python.sh',str(D/script),str(p)];r=subprocess.run(cmd,text=True,capture_output=True,timeout=120)
 out=D/(label+'-cli-output-v1.json');out.write_text(r.stdout);(D/(label+'-stderr-v1.txt')).write_text(r.stderr);obj=json.loads(r.stdout);assert r.returncode==expected,(label,r.stdout,r.stderr)
 rows.append(dict(label=label,command=cmd,exit_code=r.returncode,output=str(out),sha256=hashlib.sha256(out.read_bytes()).hexdigest(),status=obj.get('status'),decision=obj.get('decision')))
q=json.load(open(D/'gamma-quantile-request-v1.json'));run('gamma-quantile','gamma_quantile_v1.py',q,0);run('gamma-quantile-changed','gamma_quantile_v1.py',dict(q,shape='7/3',probability='3/8'),0);run('gamma-quantile-hostile','gamma_quantile_v1.py',dict(q,probability='0'),2)
g=json.load(open(D/'gem-rational-request-v1.json'));run('gem-rational','gem_rational_v1.py',g,0);run('gem-rational-hostile','gem_rational_v1.py',dict(g,receiver='deterministic-physical-tape'),2)
(D/'public-checks-v1.json').write_text(json.dumps(dict(schema='Theory423AnalyticPublicChecks-v1',observed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),rows=rows,automatic_promotions=0),indent=2)+'\n');print('PASS',[(r['label'],r['exit_code'])for r in rows])
