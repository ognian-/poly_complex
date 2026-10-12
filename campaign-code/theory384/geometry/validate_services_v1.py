"""Actual direct CLI checks, including changed receivers and strict input controls."""
import pathlib,json,subprocess,concurrent.futures,hashlib
P=pathlib.Path(__file__).parent
services=[('proper-rees','proper_rees_v1.py',['python3']),('character-energy','character_energy_v1.py',['python3'])]
def pin(p):
 b=p.read_bytes();return dict(path=str(p),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
def one(args):
 name,code,env=args;rows=[]
 for kind in ['positive','changed','hostile']:
  ip=P/f'{name}-{kind}-input-v1.json';r=subprocess.run(env+[str(P/code),'--input',str(ip)],capture_output=True,text=True,timeout=60);out=json.loads(r.stdout);assert r.returncode==(2 if kind=='hostile'else 0),(name,kind,r.stderr);assert out['status']==('guard-rejected'if kind=='hostile'else'checked');op=P/f'{name}-{kind}-output-v1.json';op.write_text(r.stdout);rows.append(dict(service=name,kind=kind,input=pin(ip),output=pin(op),actual_exit_code=r.returncode))
 positive=json.loads((P/f'{name}-positive-input-v1.json').read_text());extra={**positive,'unknown_field':0};boolean=dict(positive);boolean[{'proper-rees':'a','character-energy':'measure'}[name]]=True
 cases={'extra':json.dumps(extra),'Boolean':json.dumps(boolean),'malformed':'{','duplicate':'{"schema":"wrong",'+json.dumps(positive)[1:],'oversize':' '*100001,'nondict':'[]'}
 for kind,raw in cases.items():
  ip=P/f'{name}-hostile-{kind}-input-v1.json';ip.write_text(raw);r=subprocess.run(env+[str(P/code),'--input',str(ip)],capture_output=True,text=True,timeout=60);out=json.loads(r.stdout);assert r.returncode==2 and out['status']=='guard-rejected',(name,kind,r.stdout,r.stderr);op=P/f'{name}-hostile-{kind}-output-v1.json';op.write_text(r.stdout);rows.append(dict(service=name,kind=kind,input=pin(ip),output=pin(op),actual_exit_code=r.returncode))
 return rows
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as ex:rows=sum(ex.map(one,services),[])
(P/'strict-cli-validation-v1.json').write_text(json.dumps(dict(status='PASS',rows=rows,service_count=2,direct_CLI_invocations=len(rows),automatic_promotions=0),indent=2));print('PASS',len(rows),'direct CLI cases')
