from pathlib import Path
from fractions import Fraction as Q
import json,gzip,sys,subprocess,hashlib
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(D))
from unit_elimination_v1 import matvec,transpose,solve
from signed22_source_adapter_v1 import read
low=read('campaign-code/theory425/integral-history/signed22-lower-matrices-v1.json.gz');high=read('campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz');requests=D/'requests';requests.mkdir(exist_ok=True)
rows=[]
def run(name,mode,cs,want='PASS',receiver='original-signed22-PBW-Moore-strand',extra=None):
 req=dict(schema='Theory426Signed22SourceRequest-v1',receiver=receiver,mode=mode,coefficients=cs)
 if extra:req.update(extra)
 p=requests/(name+'.json');p.write_text(json.dumps(req,separators=(',',':'))+'\n');q=subprocess.run(['python3','-B',str(D/'signed22_source_adapter_v1.py'),str(p)],capture_output=True,text=True);a=json.loads(q.stdout);assert a['status']==want,(name,a)
 out=requests/(name+'-result.json');out.write_text(q.stdout);rows.append({'name':name,'status':a['status'],'request':str(p.relative_to(R)),'response':str(out.relative_to(R)),'error':a.get('error'),'bound':a.get('bound'),'reason':a.get('reason')})
for degree in [1,2]:
 a=low['d2']if degree==1 else high['d3']
 for seed in [7,19]:
  x=[((i*seed+4)%17)-8 if i%11==0 else 0 for i in range(a['shape'][1])];b=[int(v)for v in matvec(a,x)];run(f'fill{degree}-{seed}',f'fill-H{degree}',b)
  if seed==7:
   bad=list(b);bad[0]+=1;run(f'fill{degree}-noncycle',f'fill-H{degree}',bad,'REFUSED')
   bad=list(b);bad[0]=True;run(f'fill{degree}-bool',f'fill-H{degree}',bad,'REFUSED')
d3t=transpose(high['d3']);d4t=transpose(high['d4'])
for den,seed in [(7,3),(11,5),(19,13)]:
 h=[Q((i*seed)%den,den) if i%13==0 else Q(0)for i in range(2310)];f=[Q((i%7)-3)+x for i,x in enumerate(matvec(d3t,h))];run(f'correction-{den}','correct-cochain3',[[x.numerator,x.denominator]for x in f])
 if den==7:
  cs=[[x.numerator,x.denominator]for x in f];run('correction-wrong-receiver','correct-cochain3',cs,'REFUSED','unrelated-affine-complex');run('correction-extra','correct-cochain3',cs,'REFUSED',extra={'primitive':[]})
# Select a literal row of d4 with odd entry; its half coordinate has nonintegral coboundary.
i=next(i for i,j,v in high['d4']['entries']if v%2);f=[[0,1]for _ in range(1206)];f[i]=[1,2];run('correction-nonintegral-coboundary','correct-cochain3',f,'REFUSED')
# A finite-strand contraction follows from unit sections recursively, not from grading-naturality.
a={1:low['d1'],2:low['d2'],3:high['d3'],4:high['d4']};fac={k:json.load(gzip.open(D/f'd{k}-unit-factors-v1.json.gz','rt'))for k in range(1,5)}
def hom(k,b):
 if k==0:return solve(fac[1],b)
 p=[x-y for x,y in zip(b,hom(k-1,matvec(a[k],b)))];return solve(fac[k+1],p)
con=[]
for k in range(4):
 for seed in [3,7,17]:
  n=a[1]['shape'][0]if k==0 else a[k]['shape'][1];b=[Q((i*seed)%11-5)if i%19==0 else Q(0)for i in range(n)];v=matvec(a[k+1],hom(k,b));v=[x+y for x,y in zip(v,hom(k-1,matvec(a[k],b)))]if k else v;assert v==b
  con.append({'degree':k,'seed':seed,'identity':True})
(D/'signed22-source-adapter-checks-v1.json').write_text(json.dumps(dict(schema='Theory426Signed22SourceAdapterChecks-v1',status='PASS',actual_cli_calls=rows,changed_homotopy_checks=con,source_scope='Unit cancellation over Z plus integral cohomological correction with lifting volume0 on the literal fixed strand. No all-strand module naturality or geometric attachment comparison.',automatic_promotions=0),indent=2)+'\n');print('PASS',len(rows),'CLI',len(con),'contraction checks')
