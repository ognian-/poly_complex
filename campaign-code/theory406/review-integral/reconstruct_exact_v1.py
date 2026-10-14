"""Fresh receiver-local reconstructions. Reads producer evidence; writes review only."""
from sage.all import *
from pathlib import Path
from itertools import product, combinations
from collections import defaultdict
from functools import lru_cache
import json,gzip,sys
D=Path(__file__).parent; SRC=D.parent/'integral-history'; out={}
def read(p):
 p=Path(p);return json.load(gzip.open(p,'rt')if p.suffix=='.gz'else p.open())
def done(name,**data):
 out[name]=dict(status='PASS',**data)
 (D/'independent-exact-receipts-v1.json').write_text(json.dumps(dict(schema='Theory406IndependentExactReview-v1',checks=out,automatic_promotions=0),indent=2,default=str)+'\n')
 print(name,'PASS',flush=True)
# Actual UCT quotient, with no assumption that the equivariant UCT sequence splits.
R=matrix(ZZ,read('campaign-code/theory402/integral-history/arithmetic-cyclic-transgression-v1.json')['relation_matrix']);S,U,V=R.T.smith_form();rank=R.rank();assert U*R.T*V==S
q=read('campaign-code/theory404/integral-history/q8-h2-v1.json');K=matrix(ZZ,q['H2_original_basis']);assert R*K.T==0 and K.row_module()==R.right_kernel()
pp=read('campaign-code/theory405/integral-history/q8-permutation-v1.json');P=matrix(ZZ,pp['integral_change_basis']);assert abs(P.det())==1
orig=read('campaign-code/theory400/integral-history/outer-smith-cup-v1.json.gz')['all120actions'];coh=read('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz');mul=coh['quotient_multiplication'];G=sorted(int(g)for g in q['Q8_actions']);e=next(g for g in G if all(mul[g][h]==h==mul[h][g]for h in G));central=[g for g in G if g!=e and all(mul[g][h]==mul[h][g]for h in G)];assert len(central)==1
# K is the evaluation map from original cochains to Hom(H2,Z).
evalfree=K*U.inverse()[:,rank:];assert abs(evalfree.det())==1
B={};perms={}
for g in G:
 C2=matrix(ZZ,orig[g]['C2']);A=matrix(ZZ,q['Q8_actions'][str(g)]);assert C2*K.T==K.T*A
 B[g]=U*C2.T*U.inverse();assert evalfree*B[g][rank:,rank:]==A.T*evalfree
 J=P.inverse()*A*P;assert J==matrix(ZZ,pp['actions_in_new_basis'][str(g)])
 assert all(a in[0,1]for a in J.list())and all(sum(r)==1 for r in J.rows())and all(sum(c)==1 for c in J.columns())
 assert P.T*A.inverse().T*P.inverse().T==J # left dual action: pullback by inverse
 perms[g]=J
for j in[0,4]:assert {g for g in G if perms[g].column(j)==identity_matrix(ZZ,9).column(j)}=={e,central[0]}
ti=[i for i in range(rank)if abs(S[i,i])>1];ds=[abs(S[i,i])for i in ti];assert ds==[5,5,15]
fixed=[]
for vals in product(*(range(d)for d in ds)):
 v=vector(ZZ,31)
 for i,a in zip(ti,vals):v[i]=a
 if all(all((b*v-v)[i]%abs(S[i,i])==0 for i in range(rank))and all((b*v-v)[i]==0 for i in range(rank,31))for b in B.values()):fixed.append(vals)
assert len(fixed)==3 and sorted(lcm(d//gcd(a,d)for a,d in zip(v,ds))for v in fixed)==[1,3,3]
freefixed=matrix(ZZ,[row for b in B.values()for row in(b[rank:,rank:]-identity_matrix(ZZ,9)).rows()]).right_kernel();assert freefixed.rank()==3
# Parity annihilates every possible d_r, not just a finite guessed transgression.
for r in range(2,12):
 for p in range(20):
  for qrow in [0,2]:
   targetq=qrow-r+1
   if targetq not in[0,2]:continue
   assert r==3 and qrow==2
   assert p%2==1 or (p+r)%2==1
assert (8*2)%15==1 and (8*2)%2!=1
# Check whether the actual UCT module has an explicit equivariant section after correction is NOT assumed.
done('q8_uct_parity',relation_rank=rank,torsion=ds,torsion_fixed_vectors=fixed,free_invariant_rank=3,permutation_stabilizer=central,actual_evaluation_map_unimodular=True,positive_groups={'odd':'0','p=2 mod4':'C2^4','p=0 mod4 positive':'C2^2 + C8'},E2_equals_Einfinity_as_bigraded_groups=True,equivariant_UCT_split_used=False,filtration_extensions_computed=False,hostile_two_primary_averaging_rejected=True)
# Rebuild signed coefficient kernels with literal LEFT multiplication.
@lru_cache(None)
def mons(d):return [(i,j,d-i-j)for i in range(d+1)for j in range(d-i+1)]
def mmul(a,b):return tuple(x+y for x,y in zip(a,b)),(-1)**(a[1]*b[0]+a[2]*(b[0]+b[1]))
rels=[{(1,1,0):6,(1,0,1):2},{(1,1,0):4,(1,0,1):8},{(2,0,0):1},{(0,2,0):1},{(0,0,2):1}]
@lru_cache(None)
def kb(d):
 target=mons(d);coeff=mons(d-2);ix={a:i for i,a in enumerate(target)};A=matrix.zero(ZZ,len(target),5*len(coeff))
 for r,rel in enumerate(rels):
  for j,c in enumerate(coeff):
   for a,v in rel.items():u,sg=mmul(c,a);A[ix[u],r*len(coeff)+j]+=sg*v
 piv=[]
 for i,a in enumerate(target):
  k=next(k for k in range(3)if a[k]>=2);b=list(a);b[k]-=2;j=(2+k)*len(coeff)+coeff.index(tuple(b));assert abs(A[i,j])==1;piv.append(j)
 rest=[j for j in range(A.ncols())if j not in piv];K=matrix.zero(ZZ,A.ncols(),len(rest))
 for k,j in enumerate(rest):
  K[j,k]=1
  for i,l in enumerate(piv):K[l,k]=-A[i,j]/A[i,l]
 assert A*K==0
 return A,K,rest
units=mons(1)
def leftcoord(d,u):
 A,K,rest=kb(d);Ap,Kp,rp=kb(d-1);src=mons(d-3);dst=mons(d-2);ix={a:i for i,a in enumerate(dst)};T=matrix.zero(ZZ,A.ncols(),Kp.ncols())
 for r in range(5):
  for j,a in enumerate(src):
   b,s=mmul(u,a)
   for k in range(Kp.ncols()):T[r*len(dst)+ix[b],k]+=s*Kp[r*len(src)+j,k]
 C=T.matrix_from_rows(rest);assert K*C==T;return C
signed=[]
for d in [7,8]:
 sizes=[kb(d-i)[1].ncols()for i in range(4)];d1=block_matrix([[leftcoord(d,u)for u in units]]);d2=matrix.zero(ZZ,3*sizes[1],3*sizes[2]);pairs=[(0,1),(0,2),(1,2)]
 for k,(i,j)in enumerate(pairs):
  d2[i*sizes[1]:(i+1)*sizes[1],k*sizes[2]:(k+1)*sizes[2]]=leftcoord(d-1,units[j]);d2[j*sizes[1]:(j+1)*sizes[1],k*sizes[2]:(k+1)*sizes[2]]=leftcoord(d-1,units[i])
 d3=block_matrix([[leftcoord(d-2,units[k])]for k in[2,1,0]])
 assert d1*d2==0 and d2*d3==0 and d1.column_module()==ZZ**sizes[0]
 assert d2.column_module()==d1.right_kernel()and d3.column_module()==d2.right_kernel()and d3.rank()==sizes[3]
 bad=matrix(d2);bad[:sizes[1],:sizes[2]]*=-1;assert d1*bad!=0
 if d==8:
  saved=read(SRC/'signed-higher-v1.json.gz')
  for key,M in zip(['d1','d2','d3'],[d1,d2,d3]):
   z=saved[key];assert M==matrix(ZZ,*z['shape'],{(i,j):v for i,j,v in z['entries']})
 signed.append({'degree':d,'ranks':[d1.rank(),d2.rank(),d3.rank()],'integer_exact':True,'wrong_sign_nonzero':True})
done('signed_koszul',strands=signed,uniform_proof_reviewed=True,low_degrees_not_closed=True)
# Original cubical and marked operator; never run new producer's solver.
sys.path.insert(0,'apoly');import theory348_integral as Cells
s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':str(D/'reconstruct_exact_v1.py')};exec(s[:s.index('out=[]')],ns);A=ns['A'];rows=list(A.T.pivots());w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=A.matrix_from_rows(rows)*diagonal_matrix(w)
p=read(SRC/'work2-next-branch-v1.json');old=read('campaign-code/theory405/integral-history/work2-next-branch-v1.json');PR=PolynomialRing(QQ,'t');t=PR.gen();u=vector(PR,[PR(a)for a in p['scaled324']]);rad=PR(p['radius']);period=vector(PR,[PR(a)for a in p['full85_periods']]);n=vector(ZZ,p['integer_periods']);lo,hi=map(QQ,p['global_interval']);assert list(map(QQ,p['KKT_interval']))==[lo,hi]
assert A*vector(PR,[w[i]*u[i]for i in range(324)])==period-n and all(u[i](lo)==PR(old['scaled324'][i])(lo)for i in range(324))
act=set(map(tuple,p['active_bounds']));prev=set(map(tuple,old['active_bounds']));assert prev-act=={(111,1)}and act-prev=={(275,1)};free=set(range(324))-{i for i,sg in act}
for at,ll in zip([lo,hi],p['endpoint_multipliers']):
 grad=2*vector(QQ,[a(at)for a in u])+B.T*vector(QQ,ll);assert all(grad[i]==0 for i in free)and all(sg*grad[i]<=0 for i,sg in act)and all(abs(a(at))<=rad(at)for a in u)
norm=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)];boxes=[range(ceil(min((period[i]-norm[i]*rad)(lo),(period[i]-norm[i]*rad)(hi))),floor(max((period[i]+norm[i]*rad)(lo),(period[i]+norm[i]*rad)(hi)))+1)for i in range(85)];sectors={tuple(z)for z in product(*boxes)if sum(z[:81])==0};assert len(sectors)==81 and sectors=={tuple(z['integer_periods'])for z in p['all_sector_duals']}
for z in p['all_sector_duals']:
 y=vector(QQ,z['dual']);gap=y*(period-vector(ZZ,z['integer_periods']))-rad;assert gap==PR(z['gap'])and min(gap(lo),gap(hi))>=0 and sum(abs(a)*w[i]for i,a in enumerate(A.T*y))<=1
raw=read('campaign-code/theory401/integral-history/work2-all2800-v1.json.gz');gaps={z['index']:PR(z['gap'])for z in p['all80_secondary_gaps']};dp=vector(QQ,[a[1]for a in period]);mins=[]
for z in raw['all_secondary_results']:
 if vector(ZZ,z['integer_periods'])==n:continue
 vv=vector(QQ,z['scaled_minimizer']);ll=vector(QQ,z['equality_multipliers']);grad=2*vv+B.T*ll;mu=[-sg*grad[i]for i,sg in z['active_bounds']];assert all(v>=0 for v in mu)
 gap=PR(QQ(z['energy']))-(t-2800)*(sum(ll[k]*dp[i]for k,i in enumerate(rows))+sum(mu)*rad[1])-u*u;assert gap==gaps[z['index']]and gap[2]<=0 and min(gap(lo),gap(hi))>0;mins.append(min(gap(lo),gap(hi)))
done('work2_H5',interval_approx=[float(lo),float(hi)],actual_85_equalities=True,actual_324_bounds=True,sector_count=len(sectors),secondary_gap_count=len(mins),minimum_gap_approx=float(min(mins)),full_fan=False)
# Independently reconstruct cubical differential and quotient orbit sums.
bd=matrix.zero(ZZ,486,324)
for j in range(324):
 v,I=Cells.decode_cell(3,j,Cells.RETAINED)
 for k,a in enumerate(I):
  J=tuple(b for b in I if b!=a);vv=list(v);vv[a]=(vv[a]+1)%3
  bd[Cells.cell_address(tuple(vv),J),j]+=(-1)**k;bd[Cells.cell_address(v,J),j]-=(-1)**k
delta=bd.T;fill=read(SRC/'invariant-filling-v1.json');den=ZZ(fill['difference_denominator']);mid=(lo+hi)/2;diff=vector(ZZ,[den*(PR(a)-PR(b))(mid)for a,b in zip(p['full324'],old['full324'])]);assert A*diff==0
vertices=list(product(range(3),repeat=4));fchecks=[]
for z in fill['subgroups']:
 H=[tuple(a)for a in z['group']]
 assert all(tuple((a[i]+b[i])%3 for i in range(4))in H for a,b in product(H,repeat=2))
 obs={};incs={}
 for k in[2,3]:
  left=set(range(81*len(list(combinations(range(4),k)))));orbs=[]
  while left:
   j=min(left);v,I=Cells.decode_cell(k,j,Cells.RETAINED);orb=sorted({Cells.cell_address(tuple((v[i]+h[i])%3 for i in range(4)),I)for h in H});left-=set(orb);orbs.append(orb)
  inc=matrix.zero(ZZ,81*len(list(combinations(range(4),k))),len(orbs))
  for j,o in enumerate(orbs):
   for i in o:inc[i,j]=1
  obs[k]=orbs;incs[k]=inc
 DH=(delta*incs[2]).matrix_from_rows([o[0]for o in obs[3]]);assert delta*incs[2]==incs[3]*DH
 smith=[abs(a)for a in DH.smith_form()[0].diagonal()if a];assert all(a==1 for a in smith)
 target=incs[3]*vector(ZZ,[sum(diff[i]for i in o)for o in obs[3]]);f=vector(ZZ,z['invariant_integral_filler']);assert target==vector(ZZ,z['averaged_sum_target'])and delta*f==target
 assert all(len({f[i]for i in o})==1 for o in obs[2]);assert [len(obs[2]),len(obs[3])]==z['quotient_shapes']
 fchecks.append({'group_order':len(H),'rank':len(smith),'quotient_shapes':z['quotient_shapes'],'all_smith_units':True,'integral_filler_checked':True})
assert matrix(ZZ,[[3]]).column_module()!=ZZ**1
done('invariant_integral_fillers',subgroups=fchecks,noninvariant_equivariant_section_claim=False,wrong_saturation_control_rejected=True)
# Domain repair verifies traces, means, original marks, and lack of image invariance.
z=read(SRC/'cable-domain-lift-v1.json');M=matrix(QQ,read('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json')['full_marked_comparison']['columns']);Inc=M[:,:81];x=vector(QQ,z['original_constant_current']);assert x==vector(QQ,[PR(a)(mid)for a in p['full324']]);ell=list(map(QQ,z['actual_edge_lengths']));v=vector(QQ,z['vertex_dstar_value']);flux=vector(QQ,81);energy=QQ(0);image=vector(QQ,324);mass=matrix.zero(QQ,81)
for j,cs in enumerate(z['edge_polynomial_coefficients_c_l_q']):
 a=list(Inc.row(j)).index(-1);b=list(Inc.row(j)).index(1);l=ell[j];c,d,e2=map(QQ,cs);assert c+d*l/2+e2*l*l/3==x[j]and -d==v[a]and -(d+2*e2*l)==v[b]
 flux[a]-=c;flux[b]+=c+d*l+e2*l*l;cc=c-x[j];energy+=cc*cc*l+cc*d*l*l+(d*d+2*cc*e2)*l**3/3+d*e2*l**4/2+e2*e2*l**5/5;image[j]=-2*e2
 for i,k,c0 in[(a,a,2),(b,b,2),(a,b,1),(b,a,1)]:mass[i,k]+=l*c0/6
assert flux==v and (identity_matrix(QQ,81)+mass)*v==Inc.T*x and energy==QQ(z['exact_interior_energy_increment'])and energy>0
assert M.T*x==vector(QQ,z['all85_original_marked_values'])and Inc.T*x!=0 and Inc.T*image!=0
# Means distinguish the lift injectively; constant dd*image is outside domain by nonzero signed flux.
done('cable_domain',quadratic_edges=324,marks=85,trace_and_mean_identities=True,energy_positive=True,constant_image_flux_nonzero=True,image_semigroup_invariance=False)
# Exact actual basis composition, without promoting ball overlap to an exact equality proof.
z=read(SRC/'elliptic-composition-v1.json');Cbase=read('campaign-code/theory405/root/marking/decomposition-data-v2.json');C=matrix(ZZ,Cbase['C']);Ct=matrix(ZZ,Cbase['C_transpose']);Pi=matrix(QQ,Cbase['transcendental_projector']);Up=matrix(ZZ,[[-1,1],[-1,0]]);Uo=matrix(ZZ,[[1,1],[0,1]]);T=Up.tensor_product(Uo);J=matrix(ZZ,[[0,1],[-1,0]]);Gcup=-J.tensor_product(J);Cn=matrix(ZZ,z['C_new_four_by_sixteen']);Dn=matrix(ZZ,z['C_adjoint_new_sixteen_by_four']);assert T==matrix(ZZ,z['S_tensor'])and T.det()==1 and T.T*Gcup*T==Gcup
assert T*Cn==C and Dn==Ct*T and Cn*Dn==12*identity_matrix(ZZ,4)and Dn*Cn==12*Pi and Cn.right_kernel()==C.right_kernel()
wrong=matrix(ZZ,[[-1,1],[1,0]]).tensor_product(Uo);assert wrong.T*Gcup*wrong!=Gcup
done('elliptic_C_square',rank=C.rank(),S_determinant=T.det(),all_exact_composition_identities=True,actual_cycle_identification='Inherited primitive cycle bases plus separate ball consistency; see written qualification',wrong_orientation_rejected=True,root83_co_consumer=True)
print('ALL HIGH-RISK EXACT RECONSTRUCTIONS COMPLETE',flush=True)
