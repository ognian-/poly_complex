"""Integral unit-edge cancellations on the fixed signed22 matrices.
No theorem over a field is imported. Each Schur elimination is unimodular over Z.
"""
from pathlib import Path
from fractions import Fraction as Q
import json,gzip,time,sys,hashlib
D=Path(__file__).resolve().parent;R=D.parents[2]
def load(p):
 p=R/p;b=p.read_bytes();return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
def pin(p):
 p=R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def factor(a,maxsteps=10000):
 nr,nc=a['shape'];rows=[{} for _ in range(nr)];cols=[{} for _ in range(nc)]
 for i,j,v in a['entries']:rows[i][j]=v;cols[j][i]=v
 trace=[];start=time.monotonic();maxbits=1
 while len(trace)<maxsteps:
  best=None
  for i,rr in enumerate(rows):
   for j,x in rr.items():
    if abs(x)==1:
     z=((len(rr)-1)*(len(cols[j])-1),i,j)
     if best is None or z<best:best=z
  if best is None:break
  _,i,j=best;p=rows[i][j];rr=dict(rows[i]);cc=dict(cols[j]);trace.append({'row':i,'column':j,'pivot':p,'row_entries':sorted(rr.items()),'column_entries':sorted(cc.items())})
  for k,b in list(cc.items()):
   if k==i:continue
   rk=rows[k]
   for l,c in rr.items():
    old=rk.get(l,0);v=old-b*p*c
    if v:rk[l]=v;cols[l][k]=v;maxbits=max(maxbits,abs(v).bit_length())
    else:rk.pop(l,None);cols[l].pop(k,None)
  for l in rr:cols[l].pop(i,None)
  rows[i]={};cols[j]={}
  if len(trace)%200==0:print('pivots',len(trace),'remainingnnz',sum(map(len,rows)),'bits',maxbits,'seconds',round(time.monotonic()-start,2),flush=True)
 residual=[[i,j,v]for i,rr in enumerate(rows)for j,v in rr.items()]
 return dict(shape=[nr,nc],trace=trace,residual=residual,rank=len(trace),complete=not residual,max_integer_bits=maxbits)
def solve(f,b,mod_one=False):
 b=list(map(Q,b));nr,nc=f['shape'];assert len(b)==nr;x=[Q(0)]*nc
 for step in f['trace']:
  i,j,p=step['row'],step['column'],step['pivot']
  for k,a in step['column_entries']:
   if k!=i:b[k]-=a*p*b[i]
 pivotrows={z['row']for z in f['trace']}
 residual=[(i,v)for i,v in enumerate(b)if i not in pivotrows and (v.denominator!=1 if mod_one else v!=0)]
 if residual or not f['complete']:raise ValueError('nonzero reduced residue or incomplete unit cancellation')
 for step in reversed(f['trace']):
  i,j,p=step['row'],step['column'],step['pivot'];x[j]=p*(b[i]-sum(a*x[k]for k,a in step['row_entries']if k!=j))
  if mod_one:x[j]-=(x[j]+Q(1,2)).numerator//(x[j]+Q(1,2)).denominator
 return x
def matvec(a,x):
 out=[Q(0)]*a['shape'][0]
 for i,j,v in a['entries']:out[i]+=v*x[j]
 return out
def transpose(a):return {'shape':a['shape'][::-1],'entries':[[j,i,v]for i,j,v in a['entries']]}
if __name__=='__main__':
 m=load('campaign-code/theory425/integral-history/signed22-lower-matrices-v1.json.gz');old=load('campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz');m['d3']=old['d3'];m['d4']=old['d4'];m['d3T']=transpose(old['d3']);label=sys.argv[1] if len(sys.argv)>1 else 'd3T';a=m[label]
 st=time.monotonic();f=factor(a);p=D/(label+'-unit-factors-v1.json.gz');p.write_bytes(gzip.compress(json.dumps(f,separators=(',',':')).encode(),mtime=0));checks=[]
 for seed in [2,5,11]:
  x=[((i*seed+3)%11)-5 if i%7==0 else 0 for i in range(a['shape'][1])];b=matvec(a,x);z=solve(f,b);assert all(v.denominator==1 for v in z) and matvec(a,z)==b;checks.append({'seed':seed,'max_solution':str(max(map(abs,z))),'nonzero_input':sum(v!=0 for v in b)})
 out={'schema':'Theory426Signed22UnitCancellation-v1','label':label,'status':'PASS'if f['complete']else'PARTIAL','rank':f['rank'],'shape':f['shape'],'residual_entries':len(f['residual']),'max_integer_bits':f['max_integer_bits'],'changed_checks':checks,'seconds':time.monotonic()-st,'factor_pin':pin(p.relative_to(R)),'source':'2609.19560v1 lines448-491 invertible-edge cancellation; direct integral Schur proof applies because every pivot is+/-1','automatic_promotions':0}
 (D/(label+'-unit-output-v1.json')).write_text(json.dumps(out,indent=2)+'\n');print(out,flush=True)
