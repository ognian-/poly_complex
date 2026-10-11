from pathlib import Path
import json,subprocess,shlex,hashlib,concurrent.futures
R=Path(__file__).resolve().parents[3];D=R/'campaign-code/theory378/root/manual-validation';D.mkdir(exist_ok=True)
text=(R/'theory378-search-manual-v1.md').read_text(); commands=[]
for line in text.splitlines():
 if line.startswith(('./campaign-code/theory361/run-python.sh ','python3 apoly/')) and 'policy_bound_search' not in line:commands.append(shlex.split(line))
def run(item):
 i,args=item;p=subprocess.run(args,cwd=R,capture_output=True,timeout=100);name=f'command-{i:02}';(D/(name+'-stdout.txt')).write_bytes(p.stdout);(D/(name+'-stderr.txt')).write_bytes(p.stderr)
 try:d=json.loads(p.stdout)
 except ValueError:d={}
 return dict(argv=args,returncode=p.returncode,stdout='campaign-code/theory378/root/manual-validation/'+name+'-stdout.txt',stderr='campaign-code/theory378/root/manual-validation/'+name+'-stderr.txt',status=d.get('status'),command=d.get('command'))
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:rows=list(pool.map(run,enumerate(commands)))
(D/'recipe-results-v1.json').write_text(json.dumps(dict(status='PASS' if all(x['returncode']==0 for x in rows) else 'REVIEW',rows=rows,automatic_promotions=0),indent=2)+'\n')
print(json.dumps(rows,indent=2))
