from pathlib import Path
import json,subprocess,hashlib
P=Path(__file__).parent
script=P/'marked_ghost_v1.py'
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):(P/n).write_text(json.dumps(x,indent=2))
base=dict(p=3,n=3,k=2,a=1,receiver='marked-two-term-parallel-automorphism')
cases=[('positive',json.dumps(base),True),('changed',json.dumps(dict(base,p=5,n=6,k=3,a=4)),True),('identity',json.dumps(dict(base,a=0)),True),('hostile-bool',json.dumps(dict(base,p=True)),False),('hostile-ring',json.dumps(dict(base,p=4)),False),('hostile-cohomology',json.dumps(dict(base,receiver='cohomology-only')),False),('hostile-range',json.dumps(dict(base,n=13)),False),('hostile-unknown',json.dumps(dict(base,extra=1)),False),('hostile-float',json.dumps(dict(base,k=2.0)),False),('hostile-duplicate','{"p":3,"p":5,"n":3,"k":2,"a":1,"receiver":"marked-two-term-parallel-automorphism"}',False),('hostile-oversize',' '*4097+json.dumps(base),False)]
rows=[]
for name,raw,ok in cases:
 ip=P/f'ghost-{name}-input-v1.json';ip.write_text(raw);run=subprocess.run(['python3',str(script),str(ip)],capture_output=True,text=True,timeout=5)
 op=P/f'ghost-{name}-output-v1.json';op.write_text(run.stdout);d=json.loads(run.stdout)
 assert (d['status']=='accepted')==ok and run.returncode==(0 if ok else 2),(name,run.stdout)
 rows.append(dict(name=name,input=pin(ip),output=pin(op),returncode=run.returncode,expected_accepted=ok,passed=True))
save('ghost-public-tests-v1.json',dict(rows=rows,all_passed=True,automatic_promotions=0))
save('public-services-v1.json',dict(services=[dict(service_id='t386-geometry-marked-derived-ghost-v1',status='separately callable advisory; root admission pending',command=['python3',str(script),'INPUT.json'],input=dict(exact_keys=['p','n','k','a','receiver'],p='integer 3,5,7',n='integer2..12',k='integer1..n-1',a='integer0..p-1',receiver='literal marked-two-term-parallel-automorphism',duplicate_keys='reject in direct CLI parser',unknown_keys='reject',bool_float='reject',max_bytes=4096,max_seconds=5,external_harness_timeout_seconds=10),output=dict(accepted='full differential and term matrices, kernel/cokernel bases, endpoint identity and exact ring-linear homotopy obstruction',rejected='JSON reason and exit2'),authority=dict(computed='Finite matrices over Fp; all term data returned.',written='Commutativity forces equal endpointchanges in every R-linear homotopy.',not_claimed=['formal-Lie Cartier comparison','original full native retained-fibre map','new Hodge correspondence','native port']),dependencies=[pin(script)],tests=pin(P/'ghost-public-tests-v1.json'),transitive_dependencies='Python standard library only; no research module imported',automatic_promotions=0)],native_ports=0,automatic_promotions=0))
print('PUBLIC',len(rows),'PASS')
