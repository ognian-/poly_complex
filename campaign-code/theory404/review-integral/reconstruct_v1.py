import os
os.chdir("/home/ogi-agent/github/poly_complex")
from sage.all import *
from pathlib import Path
from itertools import combinations,product
import json,gzip,hashlib,time,sys
D=Path('campaign-code/theory404/review-integral');P=Path('campaign-code/theory404/integral-history'); results=[]
def read(name):
 p=P/name
 return json.load(gzip.open(p,'rt') if p.suffix=='.gz' else open(p))
def note(name,detail):
 results.append({'name':name,'status':'PASS','detail':detail}); print(name,detail,flush=True)
def dec(a):return matrix(QQ,*a['shape'],{(i,j):QQ(v)for i,j,v in a['entries']},sparse=True)
seal=read('seal-v1.json')
for r in seal['files']:
 b=Path(r['path']).read_bytes();assert len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256']
note('seal',{'files':len(seal['files'])})
M=matrix(QQ,json.load(open('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'))['full_marked_comparison']['columns']);A=M.T;B=M[:,:81];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);W=diagonal_matrix(w.apply_map(lambda x:x*x));L=B.T*W*B
z=read('work2-next-branch-v1.json');Pol=PolynomialRing(QQ,'t');t=Pol.gen();lo,hi=map(QQ,z['global_interval']);u=vector(Pol,z['scaled324']);v=vector(Pol,z['full324']);period=vector(Pol,z['full85_periods']);n=vector(ZZ,z['integer_periods']);rad=Pol(z['radius']);assert A*v==period-n and v==vector(Pol,[w[i]*u[i]for i in range(324)])
rows=list(A.T.pivots());C=A.matrix_from_rows(rows)*diagonal_matrix(w);act=dict(z['active_bounds']);free=[i for i in range(324)if i not in act]
for e,lv in zip(map(QQ,z['KKT_interval']),z['endpoint_multipliers']):
 ue=vector(QQ,[p(e)for p in u]);g=2*ue+C.T*vector(QQ,lv)
 assert all(g[i]==0 for i in free) and all(s*g[i]<=0 for i,s in act.items())
 assert all(abs(x)<=rad(e)for x in ue)
 assert all(ue[i]==s*rad(e)for i,s in act.items())
norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)];boxes=[range(ceil(min((period[i]-norms[i]*rad)(lo),(period[i]-norms[i]*rad)(hi))),floor(max((period[i]+norms[i]*rad)(lo),(period[i]+norms[i]*rad)(hi)))+1)for i in range(85)];sectors={tuple(s)for s in product(*boxes)if sum(s[:81])==0};assert len(sectors)==81 and sectors=={tuple(c['integer_periods'])for c in z['all_sector_duals']}
for c in z['all_sector_duals']:
 y=vector(QQ,c['dual']);gap=y*(period-vector(ZZ,c['integer_periods']))-rad;assert gap==Pol(c['gap']) and sum(abs(x)*w[j]for j,x in enumerate(A.T*y))<=1 and all(gap(e)>=0 for e in[lo,hi])
raw=json.load(gzip.open('campaign-code/theory401/integral-history/work2-all2800-v1.json.gz','rt'));E=u*u;assert E==Pol(z['energy']);dp=vector(QQ,[p[1]for p in period]);gapby={r['index']:Pol(r['gap'])for r in z['all80_secondary_gaps']};assert len(gapby)==80
for r in raw['all_secondary_results']:
 if tuple(r['integer_periods'])==tuple(n):continue
 vv=vector(QQ,r['scaled_minimizer']);lv=vector(QQ,r['equality_multipliers']);g=2*vv+C.T*lv;ac=dict(r['active_bounds']);mu=[-s*g[i]for i,s in ac.items()];assert all(a>=0 for a in mu) and all(g[i]==0 for i in range(324)if i not in ac);assert C*vv==vector(QQ,[(period[i]-r['integer_periods'][i])(2800)for i in rows]);assert all(abs(x)<=rad(2800)for x in vv)
 lower=Pol(QQ(r['energy']))-(t-2800)*(sum(lv[k]*dp[i]for k,i in enumerate(rows))+sum(mu)*rad[1]);gap=lower-E;assert gap==gapby[r['index']] and gap[2]<=0 and all(gap(e)>0 for e in[lo,hi])
note('work2_all_sectors_and_KKT',{'coordinates':324,'marks':85,'sectors':81,'strict_secondary_gaps':80,'interval':[str(lo),str(hi)]})
# Original cell addressing and differentials are needed inputs, not replayed campaigns.
sys.path.insert(0,'apoly');import theory348_integral as C0
cells={k:[C0.decode_cell(k,a,C0.RETAINED)for a in range(81*len(C0.AXIS_SETS[k]))]for k in[0,1,2,3]};ix={k:{(tuple(v),tuple(I)):a for a,(v,I)in enumerate(cs)}for k,cs in cells.items()}
def boundary(k):
 b=matrix.zero(ZZ,len(cells[k-1]),len(cells[k]),sparse=True)
 for a,(v,I)in enumerate(cells[k]):
  for q,i in enumerate(I):
   J=tuple(j for j in I if j!=i);ww=list(v);ww[i]=(ww[i]+1)%3;b[ix[k-1][tuple(ww),J],a]+=(-1)**q;b[ix[k-1][tuple(v),J],a]-=(-1)**q
 return b
b={k:boundary(k)for k in[1,2,3]};delta=b[3].T;f=read('work2-fill-v1.json');zp=vector(ZZ,f['integral_zero_period_difference']);fp=vector(ZZ,f['actual486_integral_filler']);assert delta*fp==zp and A*zp==0
old=json.load(open('campaign-code/theory403/integral-history/work2-next-branch-v1.json'));mid=(lo+hi)/2;dv=vector(QQ,[(v[i]-Pol(old['full324'][i]))(mid)for i in range(324)]);den=ZZ(f['scaled_new_minus_old_branch_denominator']);assert den==lcm(x.denominator()for x in dv) and den*dv==zp and len(str(den))==345
s=read('filling-source-v1.json');sf=vector(QQ,s['input_f']);sg=vector(QQ,s['bounded_g']);sh=vector(QQ,s['half_unit_h']);assert sf-sg+b[2].T*sh==fp and delta*sf==zp and delta*sg==0;actual=max(abs(x)for x in fp-sf);assert actual==QQ(9)/7 and max(abs(x)for x in sg)+4*max(abs(x)for x in sh)==QQ(15)/7 and max(abs(x)for x in sh)<=QQ(1)/2
note('original_filling_and_source',{'denominator_digits':345,'correction':'9/7','triangle':'15/7','uniform_bound':'5/2','integral_filler_coordinates':486})
g=read('graded-work2-v1.json.gz');d0,d1,d2=[dec(g[k])for k in['d0','d1','d2']];Perm=dec(g['dual_edge_signed_permutation']);assert Perm*Perm.T==identity_matrix(QQ,324);assert d0==B and Perm*b[1].T==B and d1==b[2].T*Perm.T and d2==b[3].T;assert d1*d0==0 and d2*d1==0
L1=B*B.T*W+W.inverse()*d1.T*d1;L2=d1*W.inverse()*d1.T+d2.T*d2;assert L1*d0==d0*L and L2*d1==d1*L1
rks=[b[k].rank()for k in[1,2,3]];betti=[81-rks[0],324-rks[0]-rks[1],486-rks[1]-rks[2],324-rks[2]];assert betti==[1,4,6,84]
cups=matrix(ZZ,g['degree2_cups']);ones=matrix(ZZ,g['primitives']);assert b[2].T*ones.T==0 and b[3].T*cups.T==0
pair=matrix.zero(ZZ,6,6)
for j,I in enumerate(combinations(range(4),2)):
 for a,(v,J)in enumerate(cells[2]):
  if tuple(J)==I and all(v[k]==0 for k in range(4)if k not in I):
   for l in range(6):pair[j,l]+=cups[l,a]
assert pair==identity_matrix(ZZ,6)
note('graded_actual_L81',{'boundary_ranks':rks,'betti':betti,'cup_pairing':'I6','original_84_marking_claimed':False})
for z in read('graded-partition-v1.json')['rows']:
 E0=matrix.zero(QQ,81)
 for part in z['partition']:
  for i in part:
   for j in part:E0[i,j]=QQ(1)/len(part)
 comm=L*E0-E0*L;assert comm!=0 and sum(x*x for x in comm.list())==QQ(z['original_commutator_squared_HS'])
note('DPP_metric_guard',{'partitions':4,'proof':'selfadjoint E1 and E1d0=d0E0 force E0L=LE0'})
q=read('q8-h2-v1.json');R=matrix(ZZ,json.load(open('campaign-code/theory402/integral-history/arithmetic-cyclic-transgression-v1.json'))['relation_matrix']);K=matrix(ZZ,q['H2_original_basis']);assert K.row_module()==R.right_kernel();assert K.nrows()==9
outer=json.load(gzip.open('campaign-code/theory400/integral-history/outer-smith-cup-v1.json.gz','rt'));mult=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'))['quotient_multiplication'];acts={int(k):matrix(ZZ,v)for k,v in q['Q8_actions'].items()}
for k,T in acts.items():
 A1=matrix(ZZ,outer['all120actions'][k]['C1']);A2=matrix(ZZ,outer['all120actions'][k]['C2']);assert R*A2==A1*R and A2*K.T==K.T*T and abs(T.det())==1
for a in acts:
 for bb in acts:assert acts[a]*acts[bb]==acts[mult[a][bb]]
Id=identity_matrix(ZZ,9);rel=block_matrix([[T-Id for T in acts.values()]]);diag=[abs(int(x))for x in rel.smith_form()[0].diagonal()];assert diag==[1]*6+[0]*3
inv=matrix(ZZ,q['invariant_basis']);constraints=matrix(ZZ,[row for T in acts.values()for row in(T-Id).rows()]);assert inv.row_module()==constraints.right_kernel();Nm=sum(acts.values(),matrix.zero(ZZ,9));nc=matrix(ZZ,q['norm_in_invariants']);assert inv.T*nc==Nm;assert [abs(int(x))for x in nc.smith_form()[0].diagonal()]==[2,2,8]
note('Q8_original_H2',{'rank':9,'actions':64,'coinvariants':'Z^3','Tate_H0':['Z/2','Z/2','Z/8']})
z=read('signed-degree15-firstmap-v2.json.gz');A15=matrix(ZZ,z['coefficient_matrix']);K15=matrix(ZZ,z['explicit_primitive_kernel_basis']);U=matrix(ZZ,z['first_map']);co=matrix(ZZ,z['first_map_coordinates_in_kernel']);assert A15*K15==0 and K15*co==U and U.dimensions()==(525,1005) and co.column_module()==ZZ**389
# Independently rebuild signed monomial columns and unit-square pivot kernel.
def mons(d):return [(i,j,d-i-j)for i in range(d+1)for j in range(d-i+1)]
def times(a,b):return tuple(a[i]+b[i]for i in range(3)),(-1)**sum(a[j]*b[i]for i in range(3)for j in range(i+1,3))
rels=[{(1,1,0):6,(1,0,1):2},{(1,1,0):4,(1,0,1):8},{(2,0,0):1},{(0,2,0):1},{(0,0,2):1}]
def kernel(d):
 mm=mons(d);basis=mons(d-2);AI=matrix.zero(ZZ,len(mm),5*len(basis));lookup={m:i for i,m in enumerate(mm)}
 for k,r in enumerate(rels):
  for i,m in enumerate(basis):
   for a,c in r.items():v,sgn=times(m,a);AI[lookup[v],k*len(basis)+i]+=sgn*c
 piv=[]
 for row,m in enumerate(mm):
  k=next(i for i in range(3)if m[i]>=2);v=list(m);v[k]-=2;j=(2+k)*len(basis)+basis.index(tuple(v));assert sum(abs(x)for x in AI.column(j))==1;piv.append(j)
 rest=[j for j in range(AI.ncols())if j not in piv];KI=matrix.zero(ZZ,AI.ncols(),len(rest))
 for col,j in enumerate(rest):
  KI[j,col]=1
  for i,p in enumerate(piv):KI[p,col]=-AI[i,j]/AI[i,p]
 return AI,KI
AA,KK=kernel(15);_,K14=kernel(14);assert AA==A15 and KK==K15
V=matrix.zero(ZZ,525,1005);mm12,mm13=mons(12),mons(13);ix13={m:i for i,m in enumerate(mm13)}
for i,u0 in enumerate(mons(1)):
 for j in range(335):
  for a in range(5):
   for k,m in enumerate(mm12):
    val=K14[a*91+k,j]
    if val:e,sgn=times(u0,m);V[a*105+ix13[e],i*335+j]+=sgn*val
assert V==U
note('signed_LEFT_degree15',{'first_map':[525,1005],'integer_image_kernel_rank':389,'relation_rank':616,'dense_second_map_run':False})
# GKSL reconstruction acts entrywise; no use of producer gen function.
h=matrix.zero(QQ,6);h[0,1]=h[1,0]=1;X=h.tensor_product(identity_matrix(QQ,27));Y=matrix.zero(QQ,162)
for a in range(162):
 for bb in range(162):
  i,j=a//2,bb//2;v0=-(L[i,i]+L[j,j])*X[a,bb]/2
  if i==j:v0+=sum(-L[i,k]*X[2*k+a%2,2*k+bb%2]for k in range(81)if k!=i)
  Y[a,bb]=v0
Z=matrix(QQ,6,6,lambda i,j:sum(Y[27*i+k,27*j+k]for k in range(27))/27);defect=Y-Z.tensor_product(identity_matrix(QQ,27));sq=sum(x*x for x in defect.list());assert sq==QQ(1299)/625;assert all(L[i,j]<=0 for i in range(81)for j in range(81)if i!=j) and L*vector(QQ,[1]*81)==0
note('GKSL_actual_clock',{'M6_defect_squared_HS':str(sq),'diagonal_clock':'-L81 by coefficient identity'})
# Curve counts through degree six reconstruct via trace-zero criterion.
counts=[]
for nn in range(1,7):
 F=GF(3**nn,'w');counts.append(int(1+3*sum((y**4-y**2).trace()==0 for y in F)))
assert counts==[10,10,28,82,190,892];T=PolynomialRing(ZZ,'T').gen();poly=(T*T+3)*(T*T+3*T+3)**2;cs=[ZZ(1)];ps=[3**(i+1)+1-counts[i]for i in range(6)]
for k in range(1,7):cs.append(-sum(cs[k-j]*ps[j-1]for j in range(1,k+1))/k)
assert poly==sum(cs[k]*T**(6-k)for k in range(7))
note('AS_curve_actual_counts',{'counts':counts,'Weil_polynomial':str(poly)})
(D/'exact-checks-v1.json').write_text(json.dumps({'schema':'Theory404IntegralIndependentChecks-v1','results':results,'automatic_promotions':0},default=lambda x:int(x)if x in ZZ else str(x),indent=2)+'\n')
