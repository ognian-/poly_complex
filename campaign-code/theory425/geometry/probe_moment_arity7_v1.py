from pathlib import Path
import ast,hashlib,json,time
old=Path('campaign-code/theory424/geometry/probe_moment_arity6_v2.py');tree=ast.parse(old.read_text());nodes=[]
for node in tree.body:
 if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name)and t.id=='n'for t in node.targets):break
 nodes.append(node)
exec(compile(ast.Module(body=nodes,type_ignores=[]),str(old),'exec'))
D=Path(__file__).parent;start=time.time()
l6={}
for row in json.load(open('campaign-code/theory424/geometry/moment-arity6-output-v2.json'))['arity6_canonical_values']:
 xx=tuple(zip(row['degrees'],row['basis_indices']));v=vector(K,list(map(K,row['value'])))
 for yy in set(permutations(xx)):l6[yy]=canonical(yy)[1]*v
n=7;alln=list(product(basis,repeat=n));keys=sorted({canonical(xx)[0]for xx in alln}-{None});ops={2:l2,3:l3,4:l4,5:l5,6:l6};obs={}
for xx in keys:
 vv=sum((inner_outer(xx,i,ops[i],ops[n+1-i])for i in range(2,n)),Z)
 if vv:obs[xx]=vv
class SkewTable:
 def __init__(self,canon):self.canon=canon
 def get(self,xx,default):
  key,sg=canonical(tuple(xx));return sg*self.canon.get(key,default)if key is not None else default
obs=SkewTable(obs);assert all(dt(obs,xx,3-n)==0 for xx in keys)
print('obstruction canonical',len(keys),len(obs.canon),time.time()-start,flush=True)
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
ln={}
for j,xx in enumerate(keys):
 pp=set(permutations(xx));vv=sum((canonical(yy)[1]*raw(yy)for yy in pp),Z)/len(pp)
 if vv:ln[xx]=vv
 if j%20==0:print('constructed',j,time.time()-start,flush=True)
tab=SkewTable(ln);fails=[xx for xx in keys if dt(tab,xx,2-n)+obs.get(xx,Z)!=0];assert not fails,fails[:1]
rows=[dict(degrees=[a[0]for a in xx],basis_indices=[a[1]for a in xx],value=list(map(str,v)))for xx,v in sorted(ln.items())]
out=dict(schema='Theory425MomentArity7-v1',status='PASS',receiver='Original tracefree cellular sl2 over Q(g), unchanged l1..l6',canonical_identities=len(keys),ordered_identity_count=len(alln),proof_of_ordered_coverage='Both obstruction and constructed l7 are graded skew by definition. Every tuple with duplicate even input vanishes; all remaining tuples are signed permutations of checked canonical tuples.',nonzero_obstruction_canonical=len(obs.canon),arity7_canonical_values=rows,denominators=sorted({str(c.denominator())for v in ln.values()for c in v}),g1_denominators=sorted({str(c(g=1).denominator())for v in ln.values()for c in v}),hostile_zero_l7_canonical_failures=len(obs.canon),source='2609.23527v1 unsuspended shuffle identity and rational Hom contraction; local construction is checked on the original receiver',input_code_sha256=hashlib.sha256(Path("campaign-code/theory424/geometry/probe_moment_arity6_v2.py").read_bytes()).hexdigest(),AST_boundary='Only imports/setup/functions/retained l1..l5 before assignment n=6; no old implementation or writes run',remaining='Arity8+, integral or divided compatible operations, g0 alternative, actual ambient Floer/brane/quilt/Novikov adapters and physical insertions',seconds=time.time()-start,root_adjudicated=False,automatic_promotions=0)
(D/'moment-arity7-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS arity7',time.time()-start,flush=True)
