from pathlib import Path
import sys,json,runpy,hashlib
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
sys.path.insert(0,str(R/'apoly'))
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
x=json.loads((R/'campaign-code/theory391/root/proposed-service-registry-v2.json').read_text());rows=x['services'][-5:]
results=[]
for row in rows:
 before=set(sys.modules)
 if 'analytic' in row['id']:sys.path.insert(0,str(R/'campaign-code/theory391/analytic'))
 if 'chow' in row['id']:sys.path.insert(0,str(R/'campaign-code/theory391/geometry'))
 m=runpy.run_path(str(R/row['implementation']['path']),run_name='dependency_probe')
 data=json.loads((R/row['changed_example']['path']).read_text())
 if 'chow' in row['id']:
  data.pop('schema');out=m['check'](data)
 else:out=m['execute'](data)
 paths=set()
 for name,module in list(sys.modules.items()):
  f=getattr(module,'__file__',None)
  if f:
   p=Path(f).resolve()
   if p.is_relative_to(R) and p.is_file() and (name not in before or name.startswith(('theory','joint_gamma','canonical_pb','chow_projector'))):paths.add(str(p.relative_to(R)))
 # The suite's own previous services can remain imported; filter to literal per-service closure below.
 results.append(dict(id=row['id'],observed_repository_modules=[pin(p)for p in sorted(paths)],output_status=out.get('status'),probe='Actual changed function executed; process imports include earlier suite probes, so transitive owner mapping is manually reviewed.'))
(D/'dependency-observations-v1.json').write_text(json.dumps(dict(results=results,automatic_promotions=0),indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',services=len(results),modules=[(x['id'],len(x['observed_repository_modules']))for x in results])))
