"""Independent receiver checks; reads sealed input and writes only this review."""
from pathlib import Path
from itertools import product,combinations
from collections import Counter
import json,gzip,hashlib,sys
from sage.all import matrix,vector,ZZ,QQ,PolynomialRing
sys.path.insert(0,'apoly')
import theory348_integral as C
D=Path(__file__).parent; S=Path('campaign-code/theory395/integral-history')
def read(p):
 p=Path(p);return json.load(gzip.open(p,'rt')) if p.suffix=='.gz' else json.loads(p.read_text())
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
results={}
def save():
 (D/'independent-results-v1.json').write_text(json.dumps(dict(schema='Theory395IndependentIntegralChecks-v1',results=results,automatic_promotions=0),indent=2,default=str)+'\n')
def done(k,v):results[k]=v;save();print(k,'PASS',flush=True)
# Exact matrix reconstructed directly from the original cell library, no optimizer imported.
cycles=[C.boundary(4,{i:1},C.COMPLETED) for i in range(81)]+[C.coordinate_inclusion(3,{a:1}) for a in C.AXIS_SETS[3]]
A=matrix(QQ,[[c.get(j,0) for j in range(324)] for c in cycles]); rows=list(A.transpose().pivots()); weights=vector(QQ,[1+QQ(j%3)/5 for j in range(324)]); B=A.matrix_from_rows(rows)*matrix.diagonal(weights)
sec=read(S/'work2-all1170-v1.json.gz');pr=read('campaign-code/theory394/integral-history/work2-primary-1170-v1.json.gz');ch=read(S/'work2-new-chamber-v1.json');old=read('campaign-code/theory393/integral-history/work2-global-interval-v1.json.gz')
R=QQ(pr['feasible_radius']);period=vector(QQ,pr['periods']);energies=[]
for rec in sec['all_secondary_results']:
 u=vector(QQ,rec['scaled_minimizer']);n=vector(QQ,rec['integer_periods']);lam=vector(QQ,rec['equality_multipliers']);g=2*u+B.transpose()*lam;act=dict(rec['active_bounds']);
 assert A*vector(QQ,[u[i]*weights[i] for i in range(324)])==period-n
 assert max(map(abs,u))<=R and u*u==QQ(rec['energy'])
 for j in range(324):
  if j in act: assert u[j]==act[j]*R and act[j]*g[j]<=0
  else: assert g[j]==0
 energies.append(u*u)
assert len(energies)==81 and [j for j,e in enumerate(energies) if e==min(energies)]==[40]
P=PolynomialRing(QQ,'t');t=P.gen();rad=P(ch['new_radius']);uv=vector(P,[P(x)/weights[i] for i,x in enumerate(ch['winner_full324'])]);n=vector(QQ,sec['all_secondary_results'][40]['integer_periods']);p355=vector(QQ,read('campaign-code/theory393/integral-history/work2-primary-wall-355-v1.json.gz')['periods']);p356=vector(QQ,read('campaign-code/theory393/integral-history/work2-primary-wall-356-v1.json.gz')['periods']);dp=p356-p355;pp=vector(P,period)+(t-1170)*vector(P,dp)
assert A*vector(P,ch['winner_full324'])==pp-vector(P,n)
start,end=map(QQ,ch['global_unique_secondary_certified_interval']);assert start==QQ(209200)/179 and end==1171
act=dict(ch['active_bounds']); l0,l1=[vector(QQ,x) for x in ch['endpoint_equality_multipliers']]
for q,lam in [(start,l0),(end,l1)]:
 u=vector(QQ,[x(q) for x in uv]);g=2*u+B.transpose()*lam
 assert max(map(abs,u))<=rad(q)
 for j in range(324):
  if j in act:assert u[j]==act[j]*rad(q) and act[j]*g[j]<=0
  else:assert g[j]==0
# All inequalities affine; endpoint feasibility extends over the full interval.
assert rad==3*t/8023750+QQ(8712)/160475
assert rad(start)==((54800-t)/980000)(start)
E=uv*uv;assert E==P(ch['winner_energy']) and E[2]>0
lowers={}
for rec in sec['all_secondary_results']:
 if rec['index']==40:continue
 u=vector(QQ,rec['scaled_minimizer']);lam=vector(QQ,rec['equality_multipliers']);g=2*u+B.transpose()*lam;mu=sum(-sg*g[i] for i,sg in rec['active_bounds']);lower=P(rec['energy'])-(t-1170)*(sum(lam[k]*dp[i] for k,i in enumerate(rows))+mu*rad[1]);gap=lower-E
 assert gap[2]<0 and gap(start)>0 and gap(end)>0
 lowers[rec['index']]=lower
assert all(lowers[r['index']]==P(r['lower']) for r in ch['all80_energy_gaps'])
ys={tuple(QQ(z) for z in r['dual']) for r in pr['solved_sectors']}|{tuple(QQ(z) for z in y) for y in old['dual_vectors']}
ys=[vector(QQ,y) for y in ys]
for y in ys:assert sum(abs(x)*w for x,w in zip(y*A,weights))<=1
sectors=set()
for r in sec['all_secondary_results']:
 nn=tuple(r['integer_periods']);sectors.add(nn)
 assert any(sum((pp[i]-nn[i])*y[i] for i in range(85))==rad for y in ys), 'Missing global primary lower bound in minimizing sector'
for r in ch['all162_primary_exclusions']:
 nn=tuple(r['integer_periods']);sectors.add(nn);gap=P(r['strict_dual_gap'])
 assert gap(start)>0 and gap(end)>0 and any(sum((pp[i]-nn[i])*y[i] for i in range(85))-rad==gap for y in ys)
assert len(sectors)==243
assert sectors=={tuple(r['integer_periods']) for r in old['all_sector_lower_bound_cover']}
from math import ceil,floor
for i,box in enumerate(old['integer_boxes']):
 norm=sum(abs(A[i,j])*weights[j] for j in range(324));assert list(range(ceil(min(pp[i](355),pp[i](end))-norm/18),floor(max(pp[i](355),pp[i](end))+norm/18)+1))==box
assert rad(start)<QQ(1)/18 and rad(end)<QQ(1)/18
# Enumerate boxes independently; star sum zero is the sole relation.
var=[i for i,b in enumerate(old['integer_boxes']) if len(b)>1];en=set()
for vals in product(*(old['integer_boxes'][i] for i in var)):
 nn=[b[0] for b in old['integer_boxes']]
 for i,v in zip(var,vals):nn[i]=v
 if sum(nn[:81])==0:en.add(tuple(nn))
assert en==sectors
winnerprimary=next(r for r in pr['solved_sectors'] if tuple(r['integer_periods'])==tuple(n));yw=vector(QQ,winnerprimary['dual']);assert sum((pp[i]-n[i])*yw[i] for i in range(85))==rad
done('work2',dict(sectors=243,secondary_KKT=81,winner=40,all_equations=85,coordinates=324,interval=list(map(str,[start,end])),primary_law=str(rad),endpoint_interpolated_KKT=True,energy_gaps=80,primary_exclusions=162,independent_integer_box_enumeration=True))
# Build finite quotient orbit graph independently from literal SL2(F5) multiplication.
G=[x for x in product(range(5),repeat=4) if (x[0]*x[3]-x[1]*x[2])%5==1];one=(1,0,0,1)
def mul(a,b):return ((a[0]*b[0]+a[1]*b[2])%5,(a[0]*b[1]+a[1]*b[3])%5,(a[2]*b[0]+a[3]*b[2])%5,(a[2]*b[1]+a[3]*b[3])%5)
def cyclic(a):
 out={one};x=a
 while x!=one:out.add(x);x=mul(x,a)
 return out
def cosets(H):return sorted({tuple(sorted(mul(g,h) for h in H)) for g in G})
C4=cyclic((0,4,1,0));C6=cyclic((0,4,1,1));C2=cyclic((4,0,0,4));Bor=[g for g in G if g[2]==0]
def orbit(cs):
 todo=set(cs);out=[]
 while todo:
  c=min(todo);o={tuple(sorted(mul(g,h) for h in c)) for g in Bor};todo-=o;out.append((o,sum(tuple(sorted(mul(g,h) for h in c))==c for g in Bor)))
 return out
vs=orbit(cosets(C4))+orbit(cosets(C6));es=orbit(cosets(C2));ordr=[q for _,q in vs];v4=len(orbit(cosets(C4)));ends=[]
for o,q in es:
 c=min(o);g=c[0];u=next(i for i,(os,_) in enumerate(vs[:v4]) if any(g in x for x in os));v=next(i for i,(os,_) in enumerate(vs[v4:],v4) if any(g in x for x in os));ends.append((u,v));assert q==2
kern=[]
for bits in product([0,1],repeat=len(ends)):
 a=[0]*len(vs)
 for b,(u,v) in zip(bits,ends):a[u]-=b*ordr[u]//2;a[v]+=b*ordr[v]//2
 if all(a[i]%ordr[i]==0 for i in range(len(vs))):kern.append(bits)
assert len(kern)==2
M=matrix(ZZ,len(vs),len(es)+len(vs))
for j,(u,v) in enumerate(ends):M[u,j]=-ordr[u]//2;M[v,j]=ordr[v]//2
for i,q in enumerate(ordr):M[i,len(es)+i]=q
assert [abs(x) for x in M.elementary_divisors() if abs(x)>1]==[2,4]
done('incoming_d2',dict(independent_group_size=len(G),B_size=len(Bor),vertices=len(vs),edges=len(es),H2_kernel=list(map(list,kern)),H2_B='Z/2',H3_B='Z/2 + Z/4',images_in_Z10=['2Z/10','Z/10'],bar_generator_not_constructed=True))
# Saved building boundaries checked on all actual lattice intersections and integral reductions.
b=read(S/'adjacent-valued-stars-v1.json');verts=[matrix(ZZ,x) for x in b['lattice_vertices']];cells=[[(i,) for i in range(len(verts))],list(map(tuple,b['edges'])),list(map(tuple,b['chambers']))];basis=[]
for cs in cells:
 bb=[]
 for c in cs:
  mod=verts[c[0]].column_module()
  for j in c[1:]:mod=mod.intersection(verts[j].column_module())
  bb.append(mod.basis_matrix().transpose())
 basis.append(bb)
def decode(o):return matrix(ZZ,*o['shape'],{(i,j):x for i,j,x in o['entries']})
bound=[]
for k in [1,2]:
 A0=matrix(ZZ,3*len(cells[k-1]),3*len(cells[k]));ix={c:i for i,c in enumerate(cells[k-1])}
 for j,c in enumerate(cells[k]):
  for r in range(k+1):
   i=ix[c[:r]+c[r+1:]];block=basis[k-1][i].inverse()*basis[k][j];assert block.base_ring()==QQ or block.base_ring()==ZZ
   A0[3*i:3*i+3,3*j:3*j+3]=(-1)**r*block
 assert A0==decode(b['d'+str(k)]);bound.append(A0)
assert bound[0]*bound[1]==0
# Different pivot choice from primary: last available unit, not first.
def cancel(A,B=None):
 n=0
 while True:
  choices=[(i,j) for (i,j),v in A.dict().items() if abs(v)==1]
  if not choices:break
  i,j=choices[-1];p=A[i,j];rr=[q for q in range(A.nrows()) if q!=i];cc=[q for q in range(A.ncols()) if q!=j]
  if B is not None:
   assert A*B==0;B=B.matrix_from_rows(cc)
  col=A.column(j);row=A.row(i);A=matrix(ZZ,len(rr),len(cc),lambda q,r:A[rr[q],cc[r]]-col[rr[q]]*row[cc[r]]/p);n+=1
 return A,B,n
A0,B0,n1=cancel(bound[0],bound[1]);assert not A0
A1,_,n2=cancel(B0);assert not A1 and (A0.nrows(),A1.nrows(),A1.ncols())==(3,0,0)
actions=[[decode(M) for M in a] for a in b['generator_chain_actions']]
for k in range(3):
 a,h,c=[x[k] for x in actions];assert a*h==c*h*a and a*c==c*a and h*c==c*h
for act in actions:
 for k in range(2):assert act[k]*bound[k]==bound[k]*act[k+1]
done('building',dict(counts=b['counts'],all_intersection_boundaries_rebuilt=True,independent_unit_pivot_order=[n1,n2],H=[3,0,0],all_generator_chain_relations=True,ordinary_connected_components=1))
