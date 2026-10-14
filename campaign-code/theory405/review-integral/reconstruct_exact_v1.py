"""Independent checks of changed Theory405 integral operands; no producer writes."""
from sage.all import *
from pathlib import Path
from itertools import product,combinations
from collections import defaultdict
import json,gzip,hashlib,sys
D=Path(__file__).parent;SRC=Path('campaign-code/theory405/integral-history');out={}
def read(p):
 p=Path(p);return json.load(gzip.open(p,'rt') if p.suffix=='.gz' else p.open())
def sparse(z,ring=ZZ):return matrix(ring,*z['shape'],{(int(i),int(j)):ring(a)for i,j,a in z['entries']})
def save():
 (D/'independent-exact-receipts-v1.json').write_text(json.dumps({'schema':'Theory405IndependentIntegralReviewReceipts-v1','checks':out,'automatic_promotions':0},indent=2,default=str)+'\n')
def done(name,data):
 out[name]=dict(status='PASS',**data);save();print(name,'PASS',flush=True)
# Q8: reconstruct normalized coefficient-one bar matrices from original actions/table.
p=read('campaign-code/theory404/integral-history/q8-h2-v1.json');q=read(SRC/'q8-permutation-v1.json');actions={int(k):matrix(ZZ,v)for k,v in p['Q8_actions'].items()};P=matrix(ZZ,q['integral_change_basis']);assert abs(P.det())==1
m=read('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz')['quotient_multiplication'];G=sorted(actions);e=next(g for g in G if all(m[g][h]==h==m[h][g]for h in G));non=[g for g in G if g!=e];Id=identity_matrix(ZZ,9);new={g:P.inverse()*a*P for g,a in actions.items()};assert all(a in MatrixSpace(ZZ,9)for a in new.values());assert all(a==matrix(ZZ,q['actions_in_new_basis'][str(g)])for g,a in new.items())
for g,a in new.items():
 assert a[:4,4:]==0 and a[4:8,:4]==0 and a[4:8,8:]==0 and a[8,:8]==0 and a[8,8]==1
 assert all(sum(r)==1 and set(r).issubset({0,1})for r in a.rows())
central=[g for g in G if g!=e and all(m[g][h]==m[h][g]for h in G)];assert len(central)==1 and m[central[0]][central[0]]==e
for j in[0,4]:
 stabilizer=[g for g,a in new.items()if a.column(j)==Id.column(j)];assert set(stabilizer)=={e,central[0]}
D0=matrix(ZZ,63,9,lambda i,j:(actions[non[i//9]]-Id)[i%9,j]);D1=matrix.zero(ZZ,441,63)
for n,(g,h)in enumerate(product(non,repeat=2)):
 for i,j in product(range(9),repeat=2):
  D1[9*n+i,9*non.index(h)+j]+=actions[g][i,j]
 for i in range(9):
  if m[g][h]!=e:D1[9*n+i,9*non.index(m[g][h])+i]-=1
  D1[9*n+i,9*non.index(g)+i]+=1
assert D1*D0==0
K=D1.right_kernel_matrix();coords=K.T.solve_right(D0);assert coords.base_ring()==QQ or coords.base_ring()==ZZ;assert all(a in ZZ for a in coords.list());invariants=[abs(a)for a in matrix(ZZ,coords).smith_form()[0].diagonal()];assert K.nrows()==6 and invariants==[1]*6
bar=read(SRC/'q8-bar-v1.json.gz');assert D0==matrix(ZZ,bar['d0'])and D1==matrix(ZZ,bar['d1'])
done('q8',{'basis_det':P.det(),'central_C2':central,'bar_shapes':[D0.dimensions(),D1.dimensions()],'cocycle_rank':6,'H1_cohomology_smith':invariants,'cohomology_only':True,'LHS_differentials_computed':False})
# Signed module from literal relations, independently rebuilt multiplication signs.
def mons(d):return [(i,j,d-i-j)for i in range(d+1)for j in range(d-i+1)]
def multiply(a,b):return tuple(x+y for x,y in zip(a,b)),(-1)**(a[1]*b[0]+a[2]*(b[0]+b[1]))
rels=[{(1,1,0):6,(1,0,1):2},{(1,1,0):4,(1,0,1):8},{(2,0,0):1},{(0,2,0):1},{(0,0,2):1}]
def relation_matrix(d):
 mm=mons(d);bs=mons(d-2);ix={a:i for i,a in enumerate(mm)};A=matrix.zero(ZZ,len(mm),5*len(bs))
 for r,rel in enumerate(rels):
  for j,b in enumerate(bs):
   for m,c in rel.items():v,s=multiply(b,m);A[ix[v],r*len(bs)+j]+=s*c
 return A
sy=read(SRC/'signed-uniform-lifting-v1.json.gz')['degree16'];A=relation_matrix(16);K=sparse(sy['primitive_kernel']);U=sparse(sy['first_map']);C=sparse(sy['right_inverse_in_kernel_coordinates']);assert A*K==0 and U*C==K and A*U==0
def unit_pivot_kernel(A):
 piv=[]
 for row in range(A.nrows()):
  choices=[j for j in range(A.ncols())if abs(A[row,j])==1 and sum(abs(v)for v in A.column(j))==1]
  assert choices;piv.append(choices[0])
 rest=[j for j in range(A.ncols())if j not in piv];K=matrix.zero(ZZ,A.ncols(),len(rest))
 for col,j in enumerate(rest):
  K[j,col]=1
  for row,p in enumerate(piv):K[p,col]=-A[row,j]/A[row,p]
 assert A*K==0 and K.matrix_from_rows(rest)==identity_matrix(ZZ,len(rest))
 return K,rest
Ki,rest=unit_pivot_kernel(A);assert K==Ki and K.ncols()==A.ncols()-A.nrows()==447
# Independently identify every first-map column with a genuine degree15 kernel lift.
B=relation_matrix(15);Bp,_=unit_pivot_kernel(B);bas=mons(13);dst=mons(14);ix={m:i for i,m in enumerate(dst)};Ucols=[]
for u in mons(1):
 for v in Bp.columns():
  w=vector(ZZ,5*len(dst))
  for r in range(5):
   for j,m in enumerate(bas):
    e,s=multiply(u,m);w[r*len(dst)+ix[e]]+=s*v[r*len(bas)+j]
  Ucols.append(w)
Ui=matrix(ZZ,Ucols).T
assert Ui==U
# Lower-bound independent test d6 (first uniform degree) rather than another high-degree replay.
A6=relation_matrix(6);K6,rest6=unit_pivot_kernel(A6);B5=relation_matrix(5);K5,_=unit_pivot_kernel(B5);bs=mons(3);target=mons(4);ix={m:i for i,m in enumerate(target)};cols=[]
for u in mons(1):
 for v in K5.columns():
  w=vector(ZZ,5*len(target))
  for r in range(5):
   for j,m in enumerate(bs):e,s=multiply(u,m);w[r*len(target)+ix[e]]+=s*v[r*len(bs)+j]
  cols.append(w)
U6=matrix(ZZ,cols).T;assert K6*U6.matrix_from_rows(rest6)==U6
assert U6.matrix_from_rows(rest6).column_module()==ZZ**K6.ncols()
done('signed_syzygy',{'degree16_kernel_rank':447,'degree16_first_map':U.dimensions(),'degree16_integral_lift_verified':True,'independent_degree15_basis_same_image':True,'first_uniform_degree6_saturated':True,'uniform_proof_uses_only_unit_square_pivots':True})
# Work2: old original marked operator is necessary changed-proof input; no LP replay.
s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':str(D/'reconstruct_exact_v1.py')};exec(s[:s.index('out=[]')],ns);A=ns['A'];rows=list(A.T.pivots());w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=A.matrix_from_rows(rows)*diagonal_matrix(w)
p=read(SRC/'work2-next-branch-v1.json');old=read('campaign-code/theory404/integral-history/work2-next-branch-v1.json');Rng=PolynomialRing(QQ,'t');t=Rng.gen();u=vector(Rng,[Rng(v)for v in p['scaled324']]);r=Rng(p['radius']);period=vector(Rng,[Rng(v)for v in p['full85_periods']]);n=vector(ZZ,p['integer_periods']);lo,hi=map(QQ,p['global_interval']);assert list(map(QQ,p['KKT_interval']))==[lo,hi]
assert A*vector(Rng,[w[i]*u[i]for i in range(324)])==period-n
assert all(u[i](lo)==Rng(old['scaled324'][i])(lo)for i in range(324));act=[tuple(z)for z in p['active_bounds']];free=set(range(324))-set(i for i,_ in act)
for at,ll in zip([lo,hi],p['endpoint_multipliers']):
 grad=2*vector(QQ,[f(at)for f in u])+B.T*vector(QQ,ll)
 assert all(grad[i]==0 for i in free)and all(sg*grad[i]<=0 for i,sg in act)
 assert all(abs(f(at))<=r(at)for f in u)
assert set(act)-set(map(tuple,old['active_bounds']))=={(111,1),(166,1)}
norm=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)];boxes=[range(ceil(min((period[i]-norm[i]*r)(lo),(period[i]-norm[i]*r)(hi))),floor(max((period[i]+norm[i]*r)(lo),(period[i]+norm[i]*r)(hi)))+1)for i in range(85)];sectors={tuple(z)for z in product(*boxes)if sum(z[:81])==0};assert len(sectors)==81 and sectors=={tuple(z['integer_periods'])for z in p['all_sector_duals']}
for z in p['all_sector_duals']:
 y=vector(QQ,z['dual']);gap=y*(period-vector(ZZ,z['integer_periods']))-r
 assert gap==Rng(z['gap'])and all(gap(at)>=0 for at in[lo,hi])and sum(abs(v)*w[i]for i,v in enumerate(A.T*y))<=1
raw=read('campaign-code/theory401/integral-history/work2-all2800-v1.json.gz');gaps={z['index']:Rng(z['gap'])for z in p['all80_secondary_gaps']};dp=vector(QQ,[f[1]for f in period]);mins=[]
for z in raw['all_secondary_results']:
 if vector(ZZ,z['integer_periods'])==n:continue
 vv=vector(QQ,z['scaled_minimizer']);ll=vector(QQ,z['equality_multipliers']);grad=2*vv+B.T*ll;mus=[-sg*grad[i]for i,sg in z['active_bounds']];assert all(mu>=0 for mu in mus)
 gap=Rng(QQ(z['energy']))-(t-2800)*(sum(ll[k]*dp[i]for k,i in enumerate(rows))+sum(mus)*r[1])-u*u
 assert gap==gaps[z['index']]and gap.degree()<=2 and gap[2]<=0
 assert min(gap(lo),gap(hi))>0;mins.append(min(gap(lo),gap(hi)))
# Build actual cubical boundary independently from cell addresses.
sys.path.insert(0,'apoly');import theory348_integral as Cells
bd=matrix.zero(ZZ,486,324)
for j in range(324):
 v,axes=Cells.decode_cell(3,j,Cells.RETAINED)
 for k,a in enumerate(axes):
  lower=tuple(b for b in axes if b!=a);vv=list(v);vv[a]=(vv[a]+1)%3
  bd[Cells.cell_address(tuple(vv),lower),j]+=(-1)**k;bd[Cells.cell_address(v,lower),j]-=(-1)**k
fill=read(SRC/'work2-fill-v1.json');z=vector(ZZ,fill['integral_zero_period_difference']);f=vector(ZZ,fill['actual486_integral_filler']);assert bd.T*f==z and A*z==0
mid=(lo+hi)/2;den=ZZ(fill['scaled_new_minus_old_branch_denominator']);assert den*vector(QQ,[(Rng(a)-Rng(b))(mid)for a,b in zip(p['full324'],old['full324'])])==z
vertices=list(product(range(3),repeat=4));axes={k:list(combinations(range(4),k))for k in[2,3]}
def tr(v,k,a):
 out=vector(ZZ,len(v))
 for x in vertices:
  y=tuple((x[i]+a[i])%3 for i in range(4))
  for I in axes[k]:out[Cells.cell_address(y,I)]=v[Cells.cell_address(x,I)]
 return out
G=[]
for a in vertices:
 if all(w[Cells.cell_address(tuple((x[i]+a[i])%3 for i in range(4)),I)]==w[Cells.cell_address(x,I)]for x in vertices for I in axes[3]):G.append(a)
orbit={tuple(tr(z,3,a))for a in G};assert len(G)==len(orbit)==27
for a in G:assert bd.T*tr(f,2,a)==tr(z,3,a)
for a,b in product(G,repeat=2):assert tr(tr(f,2,a),2,b)==tr(f,2,tuple((a[i]+b[i])%3 for i in range(4)))
done('work2',{'H3_float':float(lo),'H4_float':float(hi),'sector_count':81,'secondary_count':len(mins),'smallest_exact_gap':str(min(mins)),'all_324_and_85_verified':True,'filler_denominator_digits':len(str(den)),'group_size':27,'orbit_size':27,'all729_group_compositions':True})
# Independent coalgebra identities from the literal recorded tensor entries.
p=read(SRC/'attachment-diagonal-v1.json');base=read('campaign-code/theory402/integral-history/laurent-completed-comparison-v1.json.gz');L=LaurentPolynomialRing(ZZ,['t0','t1','t2','t3']);subs={x:1 for x in L.gens()};mat=lambda rows:matrix(ZZ,[[ZZ(L(a).subs(subs))for a in row]for row in rows]);Q=list(map(mat,base['literal_cellular_quotient_Q']));I=list(map(mat,base['explicit_inverse_chain_inclusion']));ds=[None]+list(map(mat,base['literal_original_differentials']));delta={(r['degree'],r['cell']):{tuple(a[:4]):a[4]for a in r['terms']}for r in p['all43_cell_diagonals']};clean=lambda x:{k:v for k,v in x.items()if v}
for (deg,cell),terms in delta.items():
 lhs=defaultdict(int);rhs=defaultdict(int);left=defaultdict(int);right=defaultdict(int);counitL=defaultdict(int);counitR=defaultdict(int)
 for(k,j,l,h),c in terms.items():
  if k==0:counitL[(l,h)]+=c
  if l==0:counitR[(k,j)]+=c
  if k:
   for ii,a in enumerate(ds[k].column(j)):lhs[k-1,ii,l,h]+=c*a
  if l:
   for ii,a in enumerate(ds[l].column(h)):lhs[k,j,l-1,ii]+=(-1)**k*c*a
  for(a,b,d,e),v in delta[k,j].items():left[a,b,d,e,l,h]+=c*v
  for(a,b,d,e),v in delta[l,h].items():right[k,j,a,b,d,e]+=c*v
 if deg:
  for ii,a in enumerate(ds[deg].column(cell)):
   for key,v in delta[deg-1,ii].items():rhs[key]+=a*v
 assert clean(lhs)==clean(rhs)and clean(left)==clean(right)
 assert clean(counitL)=={(deg,cell):1}and clean(counitR)=={(deg,cell):1}
for k in range(4):assert Q[k]*I[k]==identity_matrix(ZZ,Q[k].nrows())
done('attachment_diagonal',{'actual_cells':43,'all_chain_counit_coassociativity_checks':True,'whole_original_poly_comparison':False})
# Rational chain projection from the actual metric Laplacian and new saved H.
z=read('campaign-code/theory404/integral-history/graded-work2-v1.json.gz');d0=sparse(z['d0'],QQ);d1=sparse(z['d1'],QQ);W=sparse(z['degree1_metric'],QQ);p=read(SRC/'chain-projection-v1.json.gz');H=sparse(p['shared_H'],QQ);J=matrix(QQ,81,81,lambda i,j:QQ(1)/81);assert H*d0==identity_matrix(QQ,81)-J
for row in p['four_rows']:
 E0=matrix(QQ,row['E0']);E1=d0*E0*H+identity_matrix(QQ,324)-d0*H;K0=(E0-identity_matrix(QQ,81))*H
 assert E1*E1==E1 and E1*d0==d0*E0 and d1*E1==d1
 assert K0*d0==E0-identity_matrix(QQ,81)and d0*K0==E1-identity_matrix(QQ,324)
 assert W*E1!=E1.T*W
 R=identity_matrix(QQ,324)-E1;Wp=E1.T*W*E1+R.T*W*R;assert Wp*E1==E1.T*Wp
 assert lcm(a.denominator()for a in E1.list())==ZZ(row['E1_denominator'])
done('graded_projection',{'four_chain_homotopies':True,'rational_only':True,'original_metric_unchanged_claim_rejected':True,'cup_preservation':'on cohomology via identity map'})
# Actual crystal projector exact CRT and every residue iterate algebraic guard.
P=PolynomialRing(QQ,'T');T=P.gen();m=(T*T+3)*(T*T+3*T+3);e=-(T**3+3*T*T+3*T)/9;assert(e*e-e)%m==0 and e%(T*T+3)==1 and e%(T*T+3*T+3)==0
p=read(SRC/'residue-cable-v1.json');F=matrix(ZZ,p['residue']['original_integral_matrix']);N=F-identity_matrix(ZZ,84);assert N*N==0
for n in[-7,-1,1,3,9]:assert F**n==identity_matrix(ZZ,84)+n*N
assert matrix(GF(3),N).rank()==2 and matrix(GF(3),F**3)==identity_matrix(GF(3),84)
done('crystal_and_residue',{'projector_denominator':9,'idempotence_and_primary_values':True,'residue_N_square_zero':True,'mod3_rank':2,'integral_splitting_not_repaired_by_power':'torsion-free cancellation of every nonzero n'})
print('ALL EXACT REVIEW CHECKS COMPLETE',flush=True)
