from common_v1 import *
import subprocess,copy,concurrent.futures,time
base={
 'moment5':dict(receiver='original-moment-cellular',coefficient_ring='Q',g='13/17',arity=5),
 'gamma-quantile':dict(schema='Theory423GammaQuantileRequest-v1',receiver='positive-Gamma-selection-external-iid',shape='5/4',probability='3/7',width='1/1099511627776'),
 'gem-rational':dict(read('campaign-code/theory423/analytic/gem-rational-request-v1.json'),selection_shape='2/3'),
 'central-divisor':dict(schema='Theory423CentralDivisorRequest-v1',receiver='actual-central-122-GxF',map='phi-2mu-dualeta-degree72',a=11,b=9)}
put('base-requests-v1.json',base)
specs=[]
for family,b in base.items():
 scalar={'moment5':'g','gamma-quantile':'shape','gem-rational':'alpha','central-divisor':'a'}[family]
 variants={'changed-valid':b,'receiver':dict(b,receiver='unprovided-original-receiver'),'extra':dict(b,claim_full_original=True),'boolean':dict(b,**{scalar:True})}
 if family!='central-divisor':variants['noncanonical']=dict(b,**{scalar:'2/2'})
 variants['mathematical-boundary']=dict(b,**({'g':'0'}if family=='moment5'else{'probability':'1'}if family=='gamma-quantile'else{'prefixes':[]}if family=='gem-rational'else{'a':8,'b':9}))
 for kind,req in variants.items():specs.append((family,kind,json.dumps(req)))
 raw=json.dumps(b);specs.append((family,'duplicate',raw[:-1]+',"receiver":"'+b['receiver']+'"}'));specs.append((family,'nonfinite',raw[:-1]+',"unexpected":NaN}'))
def execute(spec):
 family,kind,raw=spec;p=D/'requests'/f'{family}-{kind}-v1.json';p.parent.mkdir(exist_ok=True);p.write_text(raw+'\n');cmd=['python','-B',str((D/'checked_candidates_v1.py').relative_to(ROOT)),family,str(p.relative_to(ROOT))];start=time.monotonic();r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=150);rp=D/'responses'/p.name;rp.parent.mkdir(exist_ok=True);rp.write_text(r.stdout);(rp.with_suffix('.stderr.txt')).write_text(r.stderr);out=json.loads(r.stdout);good=out['status']=='CHECKED-INSTANCE';assert good==(kind=='changed-valid'),(family,kind,out)
 return dict(service=family,case=kind,command=cmd,request=pin(p),response=pin(rp),exit_code=r.returncode,status=out['status'],seconds=time.monotonic()-start,expected_boundary_observed=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:rows=list(pool.map(execute,specs))
put('service-tests-v1.json',dict(schema='Theory423CurrentServiceTests-v1',protocol=pin(D/'prospective-protocol-v1.json'),wrapper=pin(D/'checked_candidates_v1.py'),tests=rows,total=len(rows),accepted=sum(x['status']=='CHECKED-INSTANCE'for x in rows),rejected=sum(x['status']!='CHECKED-INSTANCE'for x in rows),all_expected=True,automatic_promotions=0))
print('PASS',len(rows),'calls',sum(x['status']=='CHECKED-INSTANCE'for x in rows),'changed computations')
