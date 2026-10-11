"""Execute installed closure/successor coverage commands after root finalization."""
from pathlib import Path
import hashlib,json,os,subprocess,time
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;O=D/'runtime-v1'
def pin(p):
    b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
before=[pin(R/p)for p in ['campaign-code/theory375/executed-scope-v1.json','planning/after-theory375/scope-v1.json','discovery-frontier/commitments-v1.jsonl','apoly/research_commitments.py','campaign-code/theory361/run-python.sh']]
checks=[];O.mkdir(exist_ok=True)
for name,argv in [
    ('independent-official-closure',['./campaign-code/theory361/run-python.sh','apoly/research_commitments.py','closure','--scope','campaign-code/theory375/executed-scope-v1.json']),
    ('independent-official-successor',['./campaign-code/theory361/run-python.sh','apoly/research_commitments.py','validate','--scope','planning/after-theory375/scope-v1.json'])]:
    out=O/(name+'.json');err=O/(name+'.stderr');assert not out.exists()and not err.exists()
    t=time.monotonic();p=subprocess.run(argv,cwd=R,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    out.write_bytes(p.stdout);err.write_bytes(p.stderr)
    result=json.loads(p.stdout)if p.returncode==0 else None
    assert p.returncode==0 and result['status']=='PASS' and result['automatic_promotions']==0,(name,p.returncode,p.stderr)
    if name.endswith('closure'):
        assert result['attempted']==63 and len(result['pending'])==63
    else:assert result['all_pending_in_scope']is True and result['pending']==63 and result['campaign_executed']is False
    checks.append(dict(name=name,argv=argv,exit_code=p.returncode,result=result,elapsed_seconds=time.monotonic()-t,stdout=pin(out),stderr=pin(err)))
assert [pin(R/p['path'])for p in before]==before
receipt=dict(schema='Theory375IndependentOfficialRuntime-v1',status='PASS',authority='Scheduling and coverage consistency only; root receiver-local mathematics decides conclusions.',inputs=before,checks=checks,automatic_promotions=0,authoritative_writes=0)
out=D/'independent-official-runtime-receipt-v1.json';assert not out.exists();out.write_text(json.dumps(receipt,ensure_ascii=False,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status='PASS',receipt=pin(out))))
