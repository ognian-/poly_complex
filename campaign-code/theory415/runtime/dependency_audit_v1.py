"""Changed copied manifests; no primary file or source seal is mutated."""
from runtime_suite_v1 import D,ROOT,pin,put,read
from hashlib import sha256
import json,subprocess
def main():
 rows=[]
 for s in read(str((D/'candidate-service-contract-proposals-v1.json').relative_to(ROOT)))['services']:
  for kind in ['manifest','source']:
   m=read(s['dependency_manifest']['path'])
   if kind=='source':next(p for p in m['dependencies']if p['path']==s['entrypoint'])['sha256']='0'*64
   p=D/'dependency-fixtures'/(s['family']+'-'+kind+'-v1.json');p.parent.mkdir(exist_ok=True);p.write_text(json.dumps(m,sort_keys=True)+'\n');digest='0'*64 if kind=='manifest'else sha256(p.read_bytes()).hexdigest()
   wrapper=p.with_suffix('.py');wrapper.write_text('import sys\nfrom pathlib import Path\nsys.path.insert(0,str(Path(__file__).resolve().parents[1]))\nfrom strict_adapter_v1 import main\nraise SystemExit(main('+repr(str(p.relative_to(ROOT)))+','+repr(digest)+'))\n')
   out=subprocess.run(['python3','-B',str(wrapper),'--input',s['runtime_changed']['path']],cwd=ROOT,capture_output=True);z=json.loads(out.stdout);assert out.returncode==2 and z['status']=='GUARD_REJECTED' and'changed dependency'in z['reason']
   rows.append(dict(family=s['family'],case=kind,fixture=pin(p),wrapper=pin(wrapper),response=z,exit_code=out.returncode))
 put('dependency-audit-v1.json',dict(schema='Theory415DetachedChangedDependencyAudit-v1',status='PASS',automatic_promotions=0,controls=len(rows),rows=rows,primary_source_bytes_mutated=False))
if __name__=='__main__':main()
