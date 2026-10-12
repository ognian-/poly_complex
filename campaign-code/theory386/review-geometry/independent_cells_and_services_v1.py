"""Independent lifted-edge reconstruction and fresh public CLI transport tests."""
from pathlib import Path
from itertools import product,combinations
from collections import defaultdict
import json,subprocess,hashlib
P=Path(__file__).resolve().parent;G=P.parent/'geometry'
def write(n,x):(P/n).write_text(json.dumps(x,indent=2)+'\n')
def pin(p):
 b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def weight(ch,x):return (-1)**sum(x[i]//3 for i in range(4)if ch[i]<0)
def cell(x,axis=None):return (tuple(t%3 for t in x),axis)
def add(d,k,v):
 d[k]+=v
 if not d[k]:del d[k]
def endpoint(x,axis):
 y=list(x);y[axis]+=1;return tuple(y)
def db(c,ch):
 v,a=c
 if a is None:return []
 w=endpoint(v,a);return [(cell(w),weight(ch,w)),(cell(v),-1)]
def diag(c,left,right):
 v,a=c
 if a is None:return [((c,c),1)]
 w=endpoint(v,a);return [((cell(v),c),1),((c,cell(w)),weight(right,w))]
def tensorbd(d,chars):
 out=defaultdict(int)
 for cs,z in d.items():
  degree=0
  for i,c in enumerate(cs):
   for b,v in db(c,chars[i]):add(out,cs[:i]+(b,)+cs[i+1:],(-1)**degree*z*v)
   degree+=c[1]is not None
 return dict(out)
def F(c,m,ch):
 v,a=c;x=tuple(m*t for t in v)
 if a is None:return [(cell(x),weight(ch,x))]
 return [(cell(tuple(x[j]+(r if j==a else 0)for j in range(4)),a),weight(ch,tuple(x[j]+(r if j==a else 0)for j in range(4))))for r in range(m)]
def prism(c,m,chars):
 v,a=c;d=defaultdict(int)
 if a is None:return d
 for indices in combinations(range(m),len(chars)):
  lifted=[tuple(m*v[j]+(r if j==a else 0)for j in range(4))for r in indices]
  z=1
  for ch,x in zip(chars,lifted):z*=weight(ch,x)
  add(d,tuple(cell(x,a)for x in lifted),z)
 return d
unit=(1,)*4;chars=[(-1,1,1,1),(-1,-1,1,1),(1,-1,1,1),(-1,-1,-1,-1),unit]
bilinear=0;third=0
for v in product(range(3),repeat=4):
 for a in range(4):
  c=(v,a)
  for m in (2,3,4,5):
   for chi,psi in [(chars[0],chars[0]),(chars[1],chars[2]),(unit,unit),(chars[3],chars[2]),(unit,chars[0])]:
    merged=tuple(x*y for x,y in zip(chi,psi));rhs=defaultdict(int)
    for d,z in F(c,m,merged):
     for ds,w in diag(d,chi,psi):add(rhs,ds,z*w)
    for (d,e),z in diag(c,tuple(x**m for x in chi),tuple(x**m for x in psi)):
     for dd,w in F(d,m,chi):
      for ee,t in F(e,m,psi):add(rhs,(dd,ee),-z*w*t)
    assert tensorbd(prism(c,m,[chi,psi]),[chi,psi])==dict(rhs)
    bilinear+=1
   rhs=defaultdict(int)
   for (d,e),z in prism(c,m,[unit]*2).items():
    for ds,w in diag(d,unit,unit):add(rhs,ds+(e,),z*w)
    for es,w in diag(e,unit,unit):add(rhs,(d,)+es,-z*w)
   for (d,e),z in diag(c,unit,unit):
    for ds,w in prism(d,m,[unit]*2).items():
     for ee,t in F(e,m,unit):add(rhs,ds+(ee,),z*w*t)
    for dd,w in F(d,m,unit):
     for es,t in prism(e,m,[unit]*2).items():add(rhs,(dd,)+es,-z*w*t)
   assert tensorbd(prism(c,m,[unit]*3),[unit]*3)==dict(rhs);third+=1
write('independent-cells-v1.json',dict(signed_bilinear_equations=bilinear,ordinary_third_equations=third,actual_vertices=81,actual_edges=324,powers=[2,3,4,5],extra_character_pairs=2,integer_carry_retained=True,full_higher_attaching_or_bar_equation=False,automatic_promotions=0));print('CELLS PASS',bilinear,third,flush=True)
# Algebra independently predicts every entry, and homotopy distinguishes marked maps.
base=dict(p=7,n=12,k=11,a=6,receiver='marked-two-term-parallel-automorphism')
qs=[('fresh-boundary',base,True),('fresh-k1',dict(base,p=3,n=8,k=1,a=2),True),('fresh-identity',dict(base,p=5,n=9,k=8,a=0),True),('wrong-receiver',dict(base,receiver='kernel-cokernel'),False),('negative',dict(base,a=-1),False),('bool',dict(base,n=True),False),('float',dict(base,k=11.0),False),('composite',dict(base,p=9),False),('null',None,False),('unknown',dict(base,unknown=0),False),('duplicate','{"p":3,"p":7,"n":12,"k":11,"a":6,"receiver":"marked-two-term-parallel-automorphism"}',False),('oversize',' '*4097+json.dumps(base),False),('invalid-json','{',False)]
rows=[]
for name,q,ok in qs:
 raw=q if isinstance(q,str)else json.dumps(q);ip=P/f'service-{name}-input-v1.json';ip.write_text(raw)
 run=subprocess.run(['python3',str(G/'marked_ghost_v1.py'),str(ip)],capture_output=True,text=True,timeout=10)
 op=P/f'service-{name}-output-v1.json';op.write_text(run.stdout);r=json.loads(run.stdout)
 assert run.returncode==(0 if ok else 2)and (r['status']=='accepted')==ok
 if ok:
  n,k,p,a=(q[x]for x in ['n','k','p','a']);I=[[int(i==j)for j in range(n)]for i in range(n)];D=[[int(i==j+k)for j in range(n)]for i in range(n)];M=[row[:]for row in I];M[-1][0]=a
  s=r['result'];assert s['differential']==D and s['term_minus1_map']==M and s['term0_map']==I
  assert s['kernel_basis_exponents']==list(range(n-k,n))and s['cokernel_basis_exponents']==list(range(k))and s['homotopic_to_identity']==(a==0)
 rows.append(dict(name=name,input=pin(ip),output=pin(op),passed=True,returncode=run.returncode))
write('service-review-v1.json',dict(service_id='t386-geometry-marked-derived-ghost-v1',verdict='accept-direct-CLI-contract-with-scope-qualification',tests=rows,positive_full_matrices_independently_reconstructed=True,timeout_seconds=10,bytes_enforced=4096,internal_wallclock_limit=False,qualification='The stated five seconds is a test budget, not an internal alarm. External harness timeout10 is required; bounded admitted inputs are tiny. Direct CLI only; root dispatcher admission still separate.',written_homotopy_lemma='R-linear homotopies have equal endpoint changes; bounded free complex computes derived maps, so unequal endpoints remain distinct in D(R).',source_comparison='Not the Cartier opposite-left ring or full original native fibre.',automatic_promotions=0));print('SERVICE PASS',len(rows),flush=True)
