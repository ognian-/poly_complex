"""Execute only after root publication. Writes review receipts to an explicit directory."""
from pathlib import Path
from hashlib import sha256
import argparse,json,gzip,subprocess,time
ROOT=Path(__file__).resolve().parents[3];D=ROOT/'campaign-code/theory410/runtime'

def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--config',required=True);ap.add_argument('--output-dir',required=True);a=ap.parse_args();out=Path(a.output_dir);out.mkdir(exist_ok=True,parents=True)
 contracts=json.loads((D/'candidate-service-contract-proposals-v3.json').read_bytes())['services'];configuration=json.loads((ROOT/a.config).read_bytes());reg=json.loads((ROOT/configuration['checked_source_services']['manifest']['path']).read_bytes());oldconfig=json.loads((ROOT/'theory409-search-current-v1.json').read_bytes());old=json.loads((ROOT/oldconfig['checked_source_services']['manifest']['path']).read_bytes());assert reg['services'][:241]==old['services'] and len(reg['services'])==244
 assert (ROOT/'search-current.json').read_bytes()==(ROOT/a.config).read_bytes(), 'Current alias differs from explicit snapshot'
 rows=[]
 for family,contract in zip(['chow','density','uniform'],contracts):
  actual=next(r for r in reg['services']if r['id']==contract['id']);assert all(actual[k]==v for k,v in contract.items())
  for kind in ['positive','changed','hostile']:
   cmd=['python3','-B','apoly/checked_source_service_qualified.py']+([]if kind=='positive'else['--config',a.config])+['execute',contract['id'],'--input',str((D/'inputs'/(family+'-'+kind+'.json')).relative_to(ROOT))];start=time.monotonic();p=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=contract['timeout_seconds']+60);result=json.loads(p.stdout);expected=2 if kind=='hostile'else 0;assert p.returncode==expected and result['status']==('guard-rejected'if expected else'checked') and result['automatic_promotions']==0
   path=out/(family+'-'+kind+'.json.gz');path.write_bytes(gzip.compress(p.stdout,mtime=0));rows.append(dict(family=family,kind=kind,command=cmd,exit_code=p.returncode,status=result['status'],output=pin(path),wall_seconds=time.monotonic()-start))
 assert (ROOT/'search-current.json').read_bytes()==(ROOT/a.config).read_bytes(), 'Current alias changed during probes'
 for name,cmd in [('service-list',['python3','-B','apoly/checked_source_service_qualified.py','--config',a.config,'list','--query','t410']),('runtime-current-address',['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','--config',a.config,'query','t410-discussion-source-execution-and-retrieval','--reviewed-only','--limit','1'])]:
  p=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=60);assert p.returncode==0;json.loads(p.stdout);path=out/(name+'.json.gz');path.write_bytes(gzip.compress(p.stdout,mtime=0));rows.append(dict(command=cmd,exit_code=p.returncode,output=pin(path)))
 result=dict(schema='Theory410PublicRuntimeValidation-v1',status='PASS',automatic_promotions=0,configuration=pin(a.config),existing241_services_preserved=True,public_invocations=rows,source_of_request_contracts=pin(D/'candidate-service-contract-proposals-v3.json'),native_ports=0);(out/'review-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print('PASS9public service probes and2search recipes')
if __name__=='__main__':main()
