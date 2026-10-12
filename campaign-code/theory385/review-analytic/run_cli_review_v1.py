"""Independent changed/hostile public invocations; never writes primary evidence."""
from pathlib import Path
import json,subprocess,copy,concurrent.futures,time
P=Path(__file__).resolve().parent;ROOT=P.parents[2];A=ROOT/'campaign-code/theory385/analytic'
def dump(n,d): (P/n).write_text(json.dumps(d,indent=2)+'\n')
services={'gamma':'rational_gamma','angular':'angular_sharp','dirac':'dirac_refinement','cir':'cir_clock','contact':'contact_mass','thorin':'thorin_above_one','stein':'stein_native_draft','history':'history_initialized','sector':'weakstar_sector','entropy':'entropy_boundary'}
jobs=[]
def add(family,label,updates,expected='checked'):
 name='dirac-4-input-v1.json' if family=='dirac' else family+'-positive-input-v1.json'
 d=json.loads((A/name).read_text());updates(d);n=family+'-'+label
 dump(n+'-input-v1.json',d);jobs.append((family,n,expected))
add('gamma','changed',lambda d:d.update(shapes=['1/5','4/5'],rates=['3/2','3/2']),'accepted')
add('gamma','endpoint',lambda d:d.update(shapes=['1/8','1']),'accepted')
add('gamma','stop',lambda d:d.update(prefixes=[[0]*len(x) for x in d['prefixes']]),'attempt-budget-stop')
add('gamma','hostile',lambda d:d.update(shapes=['1/9','8/9']),'guard-rejected')
for q,label in [('49/10','positive-hessian'),('5','negative-hessian'),('99/20','unresolved-hessian')]:add('angular',label,lambda d,q=q:d.update(q=q,amplitude='1/10000',ancilla_weight='1/3'))
add('angular','hostile',lambda d:d.update(ancilla_weight='1'),'guard-rejected')
add('dirac','changed',lambda d:d.update(mesh=3,matrix_amplification=3,heat_displacement_bound='1/25'))
add('dirac','hostile',lambda d:d.update(heat_displacement_bound='0'),'guard-rejected')
add('cir','changed',lambda d:d.update(A='2/5',b='3/2',height='3',epsilon='1/7',degree=3))
add('cir','hostile',lambda d:d.update(A='1'),'guard-rejected')
add('contact','changed',lambda d:d.update(h='400000000',delta='1/20000',label_threshold='1/2',energy_threshold='3'))
add('contact','hostile',lambda d:d.update(delta='0'),'guard-rejected')
add('thorin','changed',lambda d:d.update(density_x='3/2',subdivisions=24,convolution_cells=24))
add('thorin','hostile',lambda d:d.update(u='6'),'guard-rejected')
add('stein','changed',lambda d:d['source'].update(feature_count=5),'constructed')
add('stein','hostile',lambda d:d['source'].update(right_family=d['source']['left_family']),'no-certificate')
add('history','changed',lambda d:d.update(eta='2/5',u='1/10',prefix_step=9))
add('history','hostile',lambda d:d.update(u=d['eta']),'guard-rejected')
add('sector','changed',lambda d:d.update(q='7/2',time_real='3/2',time_imag='1/3',resolvent_real='-2',resolvent_imag='3'))
add('sector','hostile',lambda d:d.update(receiver='original-full-algebra'),'guard-rejected')
add('entropy','changed',lambda d:d.update(q='7/2',n=257,time='1/5'))
add('entropy','hostile',lambda d:d.update(energy_convention='4-times-local-sqrt-energy'),'guard-rejected')
def execute(job):
 f,n,want=job;cmd=[str(ROOT/'campaign-code/theory361/run-python.sh'),str(A/(services[f]+'_v1.py')),'--input',str(P/(n+'-input-v1.json'))]
 t=time.monotonic();r=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,timeout=180)
 (P/(n+'-output-v1.json')).write_text(r.stdout);(P/(n+'-stderr-v1.txt')).write_text(r.stderr)
 try:o=json.loads(r.stdout);status=o.get('status')
 except Exception:status='invalid-output'
 ok=(status.startswith('checked') if want=='checked' else status==want)
 if f=='angular' and want=='checked':ok=ok and o['actual_Hessian_sign']=={'positive-hessian':'positive','negative-hessian':'negative','unresolved-hessian':'unresolved'}[n[len(f)+1:]]
 return dict(test=n,command=cmd,exit_code=r.returncode,status=status,expected=want,passed=ok,elapsed_seconds=round(time.monotonic()-t,3),input=str((P/(n+'-input-v1.json')).relative_to(ROOT)),output=str((P/(n+'-output-v1.json')).relative_to(ROOT)))
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
 rows=list(ex.map(execute,jobs))
dump('service-checks-v1.json',dict(checks=rows,all_passed=all(x['passed'] for x in rows),automatic_promotions=0))
print(json.dumps({'tests':len(rows),'failed':[x for x in rows if not x['passed']]}))
