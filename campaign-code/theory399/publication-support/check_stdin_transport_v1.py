"""Changed file/stdin transport equivalence for the exact selected service rows."""
from runtime_support_v1 import *
def main():
 contracts='campaign-code/theory399/root/candidate-service-contracts-v1.json';cp,rows,cap,cfg,old=load(contracts);checks=[]
 for r in rows:
  prefix=['./campaign-code/theory361/run-python.sh']if r['environment']=='sage'else[sys.executable,'-B']
  # Geometry's sealed API requires a file; the four other APIs declare stdin.
  if r['id']=='t399-frobenius-curve-pairing':
   checks.append(dict(service=r['id'],status='FILE-ONLY-API',input_transport='Required --input file; no stdin capability proposed',actual_file_validation=pin(D/('runtime/outputs/'+r['id']+'-positive.json'))));continue
  command=[*prefix,r['implementation']['path']]
  p=subprocess.run(command,input=core.read_pin(r['positive_example']),cwd=R,capture_output=True,timeout=r['timeout_seconds'])
  expected=read('runtime/outputs/'+r['id']+'-positive.json')['result']['output']
  need(p.returncode==0 and not p.stderr and json.loads(p.stdout)==expected,'Actual stdin/file transport differs '+r['id'])
  checks.append(dict(service=r['id'],command=command,status='PASS',same_as_exact_file_invocation=pin(D/('runtime/outputs/'+r['id']+'-positive.json'))))
 save('stdin-transport-validation-v1.json',dict(schema='Theory399CheckedStdinTransport-v1',status='PASS',automatic_promotions=0,implementation=pin(__file__),contracts=cp,checks=checks,mathematical_rerun_authority_added=False));print('PASS',sum(c['status']=='PASS'for c in checks),'exact file/stdin equivalences; geometry file-only API preserved')
if __name__=='__main__':main()
