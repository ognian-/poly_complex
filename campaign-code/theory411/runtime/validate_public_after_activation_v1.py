"""Root runs after admission; no registry mutation. Writes only supplied receipt directory."""
from pathlib import Path
from hashlib import sha256
import argparse,json,gzip,subprocess,time
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--config',required=True);ap.add_argument('--output-dir',required=True);a=ap.parse_args();d=Path(a.output_dir);d.mkdir(exist_ok=True,parents=True)
 cs=json.loads((D/'candidate-service-contract-proposals-v1.json').read_bytes())['services'];cfg=json.loads((ROOT/a.config).read_bytes());reg=json.loads((ROOT/cfg['checked_source_services']['manifest']['path']).read_bytes());beforecfg=json.loads((ROOT/'theory410-search-current-v3.json').read_bytes());old=json.loads((ROOT/beforecfg['checked_source_services']['manifest']['path']).read_bytes());assert reg['services'][:len(old['services'])]==old['services'] and len(reg['services'])==len(old['services'])+len(cs);rows=[]
 for c in cs:
  actual=next(r for r in reg['services']if r['id']==c['id']);assert all(actual[k]==v for k,v in c.items())
  for kind in ['positive','changed','hostile']:
   cmd=['python3','-B','apoly/checked_source_service_qualified.py','--config',a.config,'execute',c['id'],'--input',str((D/'requests'/(c['family']+'-'+kind+'-v1.json')).relative_to(ROOT))];t=time.monotonic();p=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=c['timeout_seconds']+60);r=json.loads(p.stdout);expected=2 if kind=='hostile'else 0;assert p.returncode==expected and r['status']==('guard-rejected'if expected else'checked') and r['automatic_promotions']==0,(c['id'],kind,p.returncode,r);f=d/(c['family']+'-'+kind+'-v1.json.gz');f.write_bytes(gzip.compress(p.stdout,mtime=0));rows.append(dict(family=c['family'],kind=kind,command=cmd,exit_code=p.returncode,status=r['status'],output=pin(f),wall_seconds=time.monotonic()-t))
 result=dict(schema='Theory411PublicRuntimeValidation-v1',status='PASS',automatic_promotions=0,configuration=pin(a.config),inherited_service_count=len(old['services']),all_inherited_services_preserved=True,total_service_count=len(reg['services']),public_invocations=rows,native_ports=0);(d/'review-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print('PASS12public service probes')
if __name__=='__main__':main()
