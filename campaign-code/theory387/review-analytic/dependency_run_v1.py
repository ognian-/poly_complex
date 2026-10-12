from pathlib import Path
import json,subprocess,concurrent.futures
ROOT=Path(__file__).resolve().parents[3];P=Path(__file__).resolve().parent
cs=json.load(open(ROOT/'campaign-code/theory387/analytic/callable-contracts-v1.json'))['contracts']
def run(c):
 cmd=['./campaign-code/theory361/run-python.sh',str(P.relative_to(ROOT)/'dependency_probe_v1.py'),c['id'],c['input_example']['path']];p=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,timeout=240)
 if p.returncode:raise RuntimeError(c['id']+p.stderr+p.stdout)
 return json.loads(p.stdout)
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as ex:rows=list(ex.map(run,cs))
(P/'dependency-closure-v1.json').write_text(json.dumps({'schema':'Theory387AnalyticDependencyClosure-v1','services':rows,'static_review':'All19 implementations inspected. Input branches change rational operands, loops, rejection and fixed schema guards, not paths; runpy/import and JSON paths are constant. Interface/model branches use the same retained engine modules. Primary immutable seal and current386-v2 normalizer are explicit inputs.','environment':'Sage10.9 via campaign-code/theory361/run-python.sh; Python and Sage/MPFI/Arb environmental libraries are not mathematical repository artifacts.','automatic_promotions':0},indent=2)+'\n');print('PASS',len(rows))
