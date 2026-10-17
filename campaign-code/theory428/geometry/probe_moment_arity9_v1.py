from pathlib import Path
import ast,json,time,itertools
old=Path('campaign-code/theory424/geometry/probe_moment_arity6_v2.py');tree=ast.parse(old.read_text());nodes=[]
for node in tree.body:
 if isinstance(node,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='n'for t in node.targets):break
 nodes.append(node)
exec(compile(ast.Module(body=nodes,type_ignores=[]),str(old),'exec'))
D=Path(__file__).parent;start=time.time()
class SkewTable:
 def __init__(self,canon):self.canon=canon
 def get(self,xx,default):
  key,sg=canonical(tuple(xx));return sg*self.canon.get(key,default)if key is not None else default
ops={2:l2,3:l3,4:l4,5:l5}
for ar,path in [(6,'campaign-code/theory424/geometry/moment-arity6-output-v2.json'),(7,'campaign-code/theory425/geometry/moment-arity7-output-v1.json'),(8,'campaign-code/theory427/geometry/moment-arity8-output-v1.json')]:
 dd={tuple(zip(r['degrees'],r['basis_indices'])):vector(K,list(map(K,r['value'])))for r in json.load(open(path))[f'arity{ar}_canonical_values']};ops[ar]=SkewTable(dd)
n=9;keys=[]
for e in range(4):
 for ev in combinations(range(3),e):
  for ov in itertools.combinations_with_replacement(range(3),n-e):keys.append(tuple([(0,j)for j in ev]+[(1,j)for j in ov]))
obs={}
for xx in keys:
 vv=sum((inner_outer(xx,i,ops[i],ops[n+1-i])for i in range(2,n)),Z)
 if vv:obs[xx]=vv
obs=SkewTable(obs);assert all(dt(obs,xx,3-n)==0 for xx in keys)
print('obstruction',len(keys),len(obs.canon),time.time()-start,flush=True)
def hom(v,deg):return vector(K,[-(v[1]+g*v[0])/(2*g),0,v[0]/g])if deg==1 else Z
def proj(v,deg):return vector(K,[0,v[1],0])if deg==0 else vector(K,[0,0,v[2]])if deg==1 else Z
def eval_mult(table,vs,degs):
 if any(a not in [0,1]for a in degs):return Z
 out=Z;nz=[[(i,c)for i,c in enumerate(v)if c]for v in vs]
 for vals in product(*nz):out+=prod(v[1]for v in vals)*table.get(tuple(zip(degs,[v[0]for v in vals])),Z)
 return out
def raw(xx):
 degs=[a[0]for a in xx];vv=[B[a[1]]for a in xx];ans=hom(obs.get(xx,Z),sum(degs)+3-n)
 for i in range(n):
  if degs[i]==1:
   aa=[proj(vv[j],degs[j])if j<i else hom(vv[j],degs[j])if j==i else vv[j]for j in range(n)];dd=list(degs);dd[i]-=1
   ans+=(1 if (3-n+sum(degs[:i]))%2==0 else -1)*proj(eval_mult(obs,aa,dd),sum(dd)+3-n)
 return -ans
def unique_perms(xs):
 if not xs:yield ();return
 for a in dict.fromkeys(xs):
  yy=list(xs);yy.remove(a)
  for p in unique_perms(tuple(yy)):yield(a,)+p
ln={}
for j,xx in enumerate(keys):
 if sum(a[0]for a in xx)+2-n not in [0,1]:continue
 total=Z;count=0
 for yy in unique_perms(xx):total+=canonical(yy)[1]*raw(yy);count+=1
 vv=total/count
 if vv:ln[xx]=vv
 if j%20==0:print('constructed',j,time.time()-start,flush=True)
tab=SkewTable(ln);fails=[xx for xx in keys if dt(tab,xx,2-n)+obs.get(xx,Z)!=0];assert not fails,fails[:1]
# Minimal-model input classes are E in degree0 and F in degree1, with transferred unary=0.
minimal=[]
for ev in [0,1]:
 xx=tuple([(0,1)]*ev+[(1,2)]*(n-ev));vv=proj(tab.get(xx,Z),sum(a[0]for a in xx)+2-n);minimal.append(dict(inputs=xx,value=list(map(str,vv))))
rows=[dict(degrees=[a[0]for a in xx],basis_indices=[a[1]for a in xx],value=list(map(str,v)))for xx,v in sorted(ln.items())]
out=dict(schema='Theory428MomentArity9-v1',status='PASS',canonical_identities=len(keys),ordered_identity_count=6**n,nonzero_obstruction_canonical=len(obs.canon),arity9_canonical_values=rows,denominators=sorted({str(c.denominator())for v in ln.values()for c in v}),minimal_restriction= minimal,hostile_zero_l9_failures=len(obs.canon),source='2609.23527v1 0966.tex lines640-715 exact unsuspended unshuffle signs; original contraction checked locally',guard='Arity9 over Q(g) only, no all-arity or original g0/characteristicp repair, no homotopy-cyclic/Floer realization from an operation table',seconds=time.time()-start,automatic_promotions=0,root_adjudicated=False)
(D/'moment-arity9-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS arity9',time.time()-start,flush=True)
