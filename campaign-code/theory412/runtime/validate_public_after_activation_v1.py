"""Read-only postactivation commands; writes only specified runtime output directory."""
from pathlib import Path
from hashlib import sha256
import argparse,json,subprocess,time
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--config',required=True);ap.add_argument('--output-dir',required=True);a=ap.parse_args();out=Path(a.output_dir);out.mkdir(parents=True,exist_ok=True);rows=[]
 cs=json.loads((D/'candidate-service-contract-proposals-v1.json').read_text())['services']
 for s in cs:
  for kind in ['positive','changed','hostile']:
   cmd=['python3','-B','apoly/checked_source_service_qualified.py','--config',a.config,'execute',s['id'],'--input',s[kind]['path']];t=time.monotonic();p=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=s['timeout_seconds']+30)
   (out/(s['family']+'-'+kind+'-stdout.json')).write_bytes(p.stdout);(out/(s['family']+'-'+kind+'-stderr.txt')).write_bytes(p.stderr);assert p.returncode==(2 if kind=='hostile' else 0),(cmd,p.returncode,p.stderr[:2000])
   rows.append(dict(service_id=s['id'],kind=kind,command=cmd,exit_code=p.returncode,elapsed_seconds=time.monotonic()-t,stdout_sha256=sha256(p.stdout).hexdigest(),stderr_sha256=sha256(p.stderr).hexdigest()))
 (out/'public-validation-v1.json').write_text(json.dumps(dict(schema='Theory412PostactivationServiceValidation-v1',status='PASS',automatic_promotions=0,rows=rows),indent=2)+'\n')
if __name__=='__main__':main()
