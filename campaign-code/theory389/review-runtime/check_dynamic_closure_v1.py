"""Trace changed actual script execution for dynamic runpy and imported services."""
from pathlib import Path
import sys,json,gzip,io,runpy,contextlib,os
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(Path(__file__).parent))
from prepare_review_v1 import read,pin,freeze,D
rows={r['id']:r for r in read(D/'proposed-registry-v1.json')['services'][155:]}
results=[]
for sid in ['t389-nonproduct-scale-probe','t389-analytic-cantor']:
 row=rows[sid]
 trace=json.loads(gzip.decompress((R/D/'service-traces'/f'{sid}-changed.json.gz').read_bytes()))
 inp=freeze('dynamic-inputs/'+sid+'.json',trace['input']);seen=set()
 def profile(frame,event,arg):
  if event=='call':
   p=Path(frame.f_code.co_filename)
   if p.is_absolute() and p.is_relative_to(R) and p.is_file() and not p.is_relative_to(R/D):seen.add(str(p.relative_to(R)))
 oldargv=sys.argv[:];out=io.StringIO();code=0
 sys.argv=[row['implementation']['path'],*[str(R/inp['path'])if x=='{input}'else x for x in row['arguments']]]
 sys.setprofile(profile)
 try:
  with contextlib.redirect_stdout(out):
   try:runpy.run_path(str(R/row['implementation']['path']),run_name='__main__')
   except SystemExit as e:code=e.code
 finally:sys.setprofile(None);sys.argv=oldargv
 payload=json.loads(out.getvalue());assert code==0 and payload['schema']==row['output_schema']
 declared={row['implementation']['path'],*[p['path']for p in row['dependencies']]}
 missing=sorted(seen-declared);assert not missing,(sid,missing)
 results.append(dict(service=sid,changed_input=inp,actual_executed_repository_dependencies=[pin(p)for p in sorted(seen)],missing_pins=missing,output_sha256=__import__('hashlib').sha256(json.dumps(payload,sort_keys=True).encode()).hexdigest(),exit_status=code))
freeze('dynamic-dependency-validation-v1.json',dict(schema='Theory389DynamicDependencyValidation-v1',status='PASS',cases=results,scope='Changed execution traces supplement conservative AST import/literal-runpy closure; no assertion that dormant historical paths execute.',automatic_promotions=0))
print(json.dumps(dict(status='PASS',cases=len(results))))
