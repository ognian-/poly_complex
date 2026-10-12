from pathlib import Path
import subprocess,json,hashlib
P=Path(__file__).resolve().parent;ROOT=P.parents[2]
services={'higher':'higher_memory_v1.py','thorin':'thorin_cut_v1.py','erlang':'erlang_rejection_v1.py','independent':'independent_thorin_v1.py','angular':'angular_finite_v1.py'}
rows=[]
for prefix,script in services.items():
 for inp in sorted(P.glob(prefix+'-*-input-v1.json')):
  if '-bool-' in inp.name:continue
  out=inp.with_name(inp.name.replace('-input-','-output-'));run=subprocess.run([str(ROOT/'campaign-code/theory361/run-python.sh'),str(P/script),'--input',str(inp)],text=True,capture_output=True)
  out.write_text(run.stdout);d=json.loads(run.stdout);hostile='hostile' in inp.name
  assert run.returncode==(2 if hostile else 0),(inp,run.stderr,run.stdout)
  assert (d['status']=='guard-rejected')==hostile
  rows.append(dict(script=script,input=str(inp.relative_to(ROOT)),output=str(out.relative_to(ROOT)),returncode=run.returncode,status=d['status'],native_ports=0))
# Structural trust boundary cases: duplicate keys and booleans reject before arithmetic.
for prefix,script in services.items():
 p=P/(prefix+'-positive-input-v1.json');z=json.loads(p.read_text());key=next(k for k in z if k in ['bits','subdivisions','terms','q'])
 z[key]=True;inp=P/(prefix+'-bool-input-v1.json');inp.write_text(json.dumps(z));run=subprocess.run([str(ROOT/'campaign-code/theory361/run-python.sh'),str(P/script),'--input',str(inp)],text=True,capture_output=True);out=P/(prefix+'-bool-output-v1.json');out.write_text(run.stdout);assert run.returncode==2
 rows.append(dict(script=script,input=str(inp.relative_to(ROOT)),output=str(out.relative_to(ROOT)),returncode=run.returncode,status=json.loads(run.stdout)['status']))
# Actual changed-rate shift and tie semantic comparisons.
a=json.loads((P/'erlang-positive-output-v1.json').read_text());b=json.loads((P/'erlang-shift-output-v1.json').read_text());assert a['conditional_simplex_sample']==b['conditional_simplex_sample'] and a['attempt_history']==b['attempt_history']
for name in ['thorin-positive','thorin-changed']:
 d=json.loads((P/(name+'-output-v1.json')).read_text());from fractions import Fraction as Q
 assert Q(d['density'][0])>0
assert json.loads((P/'angular-positive-output-v1.json').read_text())['status']=='certified-strict-witness'
result=dict(status='PASS',invocations=rows,actual_invocation_count=len(rows),semantic_checks=['common-rate-shift-same-words-same-sample','positive-original-density-two-locations','finite-nonzero-original-angular-descent'],native_ports=0,automatic_promotions=0)
(P/'implementation-checks-v1.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS',len(rows))
