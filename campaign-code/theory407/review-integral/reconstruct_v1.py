from sage.all import *
from pathlib import Path
from itertools import product, combinations
from collections import defaultdict
import json,gzip,hashlib
D=Path(__file__).parent;P=Path('campaign-code/theory407/integral-history');out={'schema':'Theory407IntegralIndependentReconstruction-v1','automatic_promotions':0,'checks':{}}
def save(): (D/'reconstruction-v1.json').write_text(json.dumps(out,indent=2,default=lambda x:int(x) if x in ZZ else str(x))+'\n')
def dec(x):
 if isinstance(x,list):return matrix(ZZ,x)
 return matrix(ZZ,*x['shape'],{(i,j):v for i,j,v in x['entries']})
# Reconstruct signed strand kernels from the original defining relations, without the producer's functions.
def mons(d):return [(i,j,d-i-j)for i in range(d+1)for j in range(d-i+1)]
def leftmon(a,b):return tuple(x+y for x,y in zip(a,b)),(-1)**(a[1]*b[0]+a[2]*(b[0]+b[1]))
rels=[{(1,1,0):6,(1,0,1):2},{(1,1,0):4,(1,0,1):8},{(2,0,0):1},{(0,2,0):1},{(0,0,2):1}];K={}
for d in range(2,7):
 ms=mons(d);cs=[]
 for rel in rels:
  for a in mons(d-2):
   c=defaultdict(int)
   for b,v in rel.items():e,sg=leftmon(a,b);c[e]+=v*sg
   cs.append(vector(ZZ,[c[m]for m in ms]))
 M=matrix(ZZ,cs).T;K[d]=M.right_kernel_matrix().T
rows=json.load(gzip.open(P/'signed-degree-six-v1.json.gz','rt'))['rows'];signed=[]
for row in rows:
 d=row['internal_degree'];ds=[dec(x)for x in row['maps']];dim=row['kernel_ranks'];assert dim==[K[d-j].ncols() if d-j>=2 else 0 for j in range(4)]
 # Independent left-multiplication reconstruction in the canonical Sage integer kernel basis.
 for c,u in enumerate(mons(1)):
  old,new=K[d-1],K[d];mult=matrix.zero(ZZ,new.nrows(),old.ncols())
  for j in range(old.ncols()):
   for r in range(5):
    for i,a in enumerate(mons(d-3)):
     e,sg=leftmon(u,a);mult[r*len(mons(d-2))+mons(d-2).index(e),j]+=sg*old[r*len(mons(d-3))+i,j]
  assert new*ds[0][:,c*old.ncols():(c+1)*old.ncols()]==mult
 assert ds[0]*ds[1]==0 and ds[1]*ds[2]==0
 prev=[matrix.zero(ZZ,0,dim[0])]+ds; nxt=ds+[matrix.zero(ZZ,dim[3],0)]
 for i,h in enumerate(row['homology']):
  Z=dec(h['cycle_basis']);C=dec(h['boundary_coordinates']);assert prev[i]*Z==0 and Z*C==nxt[i]
  # Primitive cycle inclusion is independently verified by maximal Smith invariants.
  assert Z.rank()==prev[i].right_kernel().rank() and all(abs(x)==1 for x in Z.smith_form()[0].diagonal())
  diag=C.smith_form()[0].diagonal();assert sorted(abs(x)for x in diag if abs(x)>1)==h['torsion'];assert Z.ncols()-C.rank()==h['free_rank']
  for w in h['torsion_witnesses']:
   z=vector(ZZ,w['cycle']);v=vector(ZZ,w['multiple_boundary_filler']);ell=vector(ZZ,w['cycle_coordinate_separating_functional_mod_order']);n=w['order'];assert prev[i]*z==0 and nxt[i]*v in [n*z,-n*z];c=Z.solve_right(z);assert ell*c %n==1 and all(x%n==0 for x in ell*C)
 signed.append({'degree':d,'homology':[(h['free_rank'],h['torsion'])for h in row['homology']]})
out['checks']['signed_koszul']=signed;save();print('signed PASS',flush=True)
# Sphere AW boundary reconstructed directly from simplices, independently of its contraction.
r=json.load(open(P/'whisker-sphere-v1.json'));simp={int(k):[tuple(x)for x in v]for k,v in r['simplices'].items()};s=r['fundamental_cycle'];idx={k:{v:i for i,v in enumerate(vs)}for k,vs in simp.items()};H={tuple(x[:4]):x[4]for x in r['tensor_homotopy_H3']};dh=defaultdict(int);aw=defaultdict(int)
for (a,i,b,j),v in H.items():
 for c in range(a+1) if a else []: dh[(a-1,idx[a-1][simp[a][i][:c]+simp[a][i][c+1:]],b,j)]+=(-1)**c*v
 for c in range(b+1) if b else []: dh[(a,i,b-1,idx[b-1][simp[b][j][:c]+simp[b][j][c+1:]])]+=(-1)**(a+c)*v
for j,tri in enumerate(simp[2]):
 for a in range(3):aw[(a,idx[a][tri[:a+1]],2-a,idx[2-a][tri[a:]])]+=s[j]
 aw[(0,0,2,j)]-=s[j];aw[(2,j,0,0)]-=s[j]
assert {k:v for k,v in dh.items()if v}=={k:v for k,v in aw.items()if v};assert len(simp[0])-len(simp[1])+len(simp[2])==2
out['checks']['sphere']={'simplices':list(map(lambda k:len(simp[k]),range(3))),'H3_terms':len(H),'naturality_scope':'Written singular pushforward through 160 existing characteristic maps; not an explicit native cellular diagonal or a comparison with the old chosen cap homotopies.'};save();print('sphere PASS',flush=True)
# Independent AS3 point counts recover the actual characteristic polynomial by Newton sums.
counts=[]
for n in range(1,7):
 F=GF(3**n,'a');N=1+sum(3 for y in F if (y**4-y**2).trace()==0);counts.append(int(N))
R=PolynomialRing(ZZ,'T');T=R.gen();p=(T*T+3)*(T*T+3*T+3)**2;comp=companion_matrix(p);assert [int(comp**n).trace() if False else int((comp**n).trace()) for n in range(1,7)]==[3**n+1-counts[n-1]for n in range(1,7)]
cr=json.load(open(P/'crystal-lattice-probe-v1.json'))
for e in cr['examples']:
 F=matrix(ZZ,e['F']);V=matrix(ZZ,e['V']);assert F*V==3*identity_matrix(ZZ,6);assert 6-block_matrix([[F,V]]).change_ring(GF(3)).rank()==e['a_number'];TT=F+V+3*identity_matrix(ZZ,6);assert TT*TT==3*TT
out['checks']['AS3']={'point_counts_F3_through_F729':counts,'frobenius_polynomial':str(p),'Cartier_rank':1,'a_number':2,'actual_gluing_index':9,'qualification':'Z_3 crystalline lattice at the F_3 receiver. Embedded geometric bases and polarization are not reconstructed.'};save();print('AS3 PASS',flush=True)
# Quotient H2 integral bases, saturation and actual norms.
rs=json.load(open(P/'invariant-volume-v1.json'))['rows'];qrows=[]
for r in rs:
 d1=matrix(ZZ,r['quotient_coboundary1']);d2=matrix(ZZ,r['quotient_coboundary2']);rep=matrix(ZZ,r['integral_H2_representatives']);Z=d2.right_kernel_matrix().T;C=matrix(ZZ,Z.solve_right(d1));B=matrix(ZZ,Z.solve_right(rep));comb=C.augment(B);assert d2*rep==0 and comb.rank()==Z.ncols() and all(abs(x)==1 for x in comb.smith_form()[0].diagonal());assert rep.ncols()==6 and max(abs(x)for x in rep.list())==1;norm=max(sum(abs(x)for x in row)for row in d1.rows());assert QQ(r['source_filling_sup_error_bound_plus_epsilon'])==norm/2+3
 qrows.append({'order':r['group_order'],'H2_rank':6,'boundary_norm':norm,'bound_plus_epsilon':norm/2+3})
out['checks']['fillers']=qrows;save();print('fillers PASS',flush=True)
# Work2 primary and secondary certificates on saved exact interval.
src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns);A,Ar,rows0=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*matrix.diagonal(w)
r=json.load(open(P/'work2-next-branch-v1.json'));Pol=PolynomialRing(QQ,'t');tt=Pol.gen();u=vector(Pol,r['scaled324']);period=vector(Pol,r['full85_periods']);n=vector(QQ,r['integer_periods']);rad=Pol(r['radius']);lo,hi=map(QQ,r['global_interval']);l0,l1=[vector(QQ,x)for x in r['endpoint_multipliers']];lm=vector(Pol,l0)+(tt-lo)/(hi-lo)*vector(Pol,l1-l0);grad=2*u+B.T*lm;active=dict(r['active_bounds']);assert A*vector(Pol,[u[i]*w[i]for i in range(324)])==period-n
for e in [lo,hi]:
 assert all(abs(x(e))<=rad(e)for x in u)
 assert all(grad[i](e)==0 if i not in active else -active[i]*grad[i](e)>=0 for i in range(324))
for c in r['all_sector_duals']:
 y=vector(QQ,c['dual']);gap=y*(period-vector(QQ,c['integer_periods']))-rad;assert gap==Pol(c['gap']);assert sum(abs(x)*w[i]for i,x in enumerate(A.T*y))<=1 and min(gap(lo),gap(hi))>=0
assert len(r['all_sector_duals'])==81
for c in r['all80_secondary_gaps']: assert min(Pol(c['gap'])(lo),Pol(c['gap'])(hi))==QQ(c['endpoint_min'])>0
# Rebuild each supporting polynomial from old exact multipliers and current ray.
old=json.load(gzip.open('campaign-code/theory401/integral-history/work2-all2800-v1.json.gz','rt'))['all_secondary_results'];lookup={c['index']:c for c in old};dp=vector(QQ,[x[1]for x in period]);E=u*u
for c in r['all80_secondary_gaps']:
 z=lookup[c['index']];v=vector(QQ,z['scaled_minimizer']);ell=vector(QQ,z['equality_multipliers']);gg=2*v+B.T*ell;mu=[-sg*gg[i]for i,sg in z['active_bounds']];lower=Pol(QQ(z['energy']))-(tt-2800)*(sum(ell[k]*dp[i]for k,i in enumerate(rows0))+sum(mu)*rad[1]);assert lower-E==Pol(c['gap'])
out['checks']['work2']={'interval':[str(lo),str(hi)],'primary_sectors':81,'secondary_strict_gaps':80,'new_primal_events':r['new_primal_events'],'released':r['zero_active_multipliers']};save();print('Work2 PASS',flush=True)
# Actual Q8 bar coefficient change, direct ranks.
r=json.load(gzip.open('campaign-code/theory405/integral-history/q8-bar-v1.json.gz','rt'));d0,d1=dec(r['d0']),dec(r['d1']);assert d1*d0==0;h=d1.ncols()-d1.change_ring(GF(2)).rank()-d0.change_ring(GF(2)).rank();assert h==4
out['checks']['Q8']={'changed_F2_H1_dimension':4,'H2_additive_extension':'Ext1_Z(C3,C2^2)=0; noncanonical Z^3+C3+C2^2','higher_products':'C3 times any positive integral class is zero under the inherited exact collapsed filtration; higher 2-primary extension classes remain uncomputed.'};save();print('Q8 PASS',flush=True)
