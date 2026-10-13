"""Verify advertised stdin transport matches exact file-dispatched outputs."""
from runtime_support_v2 import *
def main():
 cp,rows,cap,cfg,old=load('campaign-code/theory400/root/candidate-service-contracts-v2.json');results=[]
 for row in rows:
  raw=core.read_pin(row['positive_example']);expected=read('runtime-v2/outputs/'+row['id']+'-positive.json')['result']['output']
  prefix=['./campaign-code/theory361/run-python.sh']if row['environment']=='sage'else[sys.executable,'-B'];command=[*prefix,row['implementation']['path'],'--service',row['arguments'][1]]
  p=subprocess.run(command,cwd=R,input=raw,capture_output=True,timeout=row['timeout_seconds']);out=json.loads(p.stdout)
  need(p.returncode==0 and not p.stderr and out==expected,'stdin/file semantic mismatch')
  results.append(dict(service=row['id'],input=row['positive_example'],command=command,exit_code=p.returncode,output=out,stderr=p.stderr.decode(),same_as_file_runtime_output=True))
 save('stdin-transport-v1.json',dict(schema='Theory400StdinTransportAudit-v1',status='PASS',contracts=cp,cases=results,automatic_promotions=0,implementation=pin(__file__)))
 print('PASS5 stdin/file output equivalences')
if __name__=='__main__':main()
