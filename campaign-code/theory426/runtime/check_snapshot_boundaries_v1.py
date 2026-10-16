"""Isolated copies test local before/after boundaries; never touch author evidence."""
from pathlib import Path
import importlib.util,json,tempfile,hashlib,subprocess,shutil
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('candidate426',D/'checked_candidates_v1.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
lock=json.loads((D/'dependency-lock-v1.json').read_text());s=lock['services']['boundary-density'];checks=[]
original_run=subprocess.run
for case in ['manifest-drift','dependency-before','dependency-after','caller-after']:
 with tempfile.TemporaryDirectory(prefix='t426-boundary-')as tmp:
  root=Path(tmp);md=root/'campaign-code/theory426/runtime';md.mkdir(parents=True)
  shutil.copy2(D/'dependency-lock-v1.json',md/'dependency-lock-v1.json')
  for p in s['dependencies']:
   path=root/p['path'];path.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(R/p['path'],path)
  request=root/'input.json';shutil.copy2(R/s['positive']['path'],request);child=root/s['child'];m.R=root;m.D=md
  if case=='manifest-drift':(md/'dependency-lock-v1.json').write_bytes((md/'dependency-lock-v1.json').read_bytes()+b' ')
  if case=='dependency-before':child.write_bytes(child.read_bytes()+b'\n')
  def run(*args,**kwargs):
   result=original_run(*args,**kwargs)
   if case=='dependency-after':child.write_bytes(child.read_bytes()+b'\n')
   if case=='caller-after':request.write_bytes(request.read_bytes()+b' ')
   return result
  m.subprocess.run=run
  try:m.execute('boundary-density',request)
  except ValueError as e:checks.append(dict(case=case,status='REFUSED',reason=str(e)))
  else:raise AssertionError('Changed boundary admitted: '+case)
  finally:m.subprocess.run=original_run
out=dict(schema='Theory426SnapshotBoundaryChecks-v1',status='PASS',checks=checks,limit='Only declared local before/after bytes; not atomic package capture, concurrent A-B-A history, interpreter or OS attestation.',automatic_promotions=0)
(D/'snapshot-boundary-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status='PASS',checks=len(checks))))
