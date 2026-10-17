from pathlib import Path
import json,subprocess,hashlib,copy,concurrent.futures
D=Path(__file__).resolve().parent;ROOT=D.parents[2];Q=D/'requests';Q.mkdir(exist_ok=True)
base=json.loads((Q/'dgr-flex-positive-v1.json').read_text());cases=[]
for profile in ['oneone','twofive','exceptional','zeroone']:
 a=copy.deepcopy(base);a['profile']=profile;cases.append((profile,a,'PASS'))
for name,key,value in [('wrong-receiver','receiver','original-H1'),('unknown-profile','profile','all-smooth'),('bool-index','map_pair',[False,1]),('duplicate-index','map_pair',[1,1]),('descending','map_pair',[2,1]),('extra-mark','original_marking',True),('missing-map','map_pair',None),('out-of-range','map_pair',[0,4])]:
 a=copy.deepcopy(base);a[key]=value;cases.append((name,a,'REFUSED'))
raw=json.dumps(base);cases.append(('duplicate-json',raw[:-1]+',"profile":"oneone"}','REFUSED'));cases.append(('nonfinite',raw.replace('[0, 1]','[NaN, 1]'),'REFUSED'))
def run(c):
 name,a,expected=c;p=Q/('dgr-flex-'+name+'-validation-v1.json');p.write_text(a if isinstance(a,str)else json.dumps(a,indent=2)+'\n')
 cmd=['bash','campaign-code/theory361/run-python.sh',str((D/'dgr_flex_service_v1.py').relative_to(ROOT)),str(p.relative_to(ROOT))]
 r=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,timeout=120);assert r.returncode==0,(name,r.stderr)
 out=json.loads(r.stdout);assert out['status']==expected,(name,out)
 target=D/('dgr-flex-'+name+'-validation-output-v1.json');target.write_text(r.stdout)
 return dict(name=name,expected=expected,status=out['status'],request=str(p.relative_to(ROOT)),output=str(target.relative_to(ROOT)))
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:rows=list(pool.map(run,cases))
src=D/'dgr_flex_service_v1.py';b=src.read_bytes()
(D/'dgr-flex-service-validation-v1.json').write_text(json.dumps(dict(schema='Theory431DGRFlexServiceValidation-v1',status='PASS',implementation=dict(path=str(src.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest()),positive_count=4,hostile_count=10,rows=rows,automatic_promotions=0),indent=2)+'\n')
print('PASS',len(rows))
