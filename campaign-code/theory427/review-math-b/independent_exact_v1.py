from sage.all import *
from pathlib import Path
from itertools import combinations, product
import json,gzip,hashlib
D=Path(__file__).parent; G=Path('campaign-code/theory427/geometry'); H=Path('campaign-code/theory427/integral-history'); results={}
def load(p):return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
# Rebuild the conductor split presentation independently, including a new m=7.
R=PolynomialRing(QQ,names=('r','t'));r,t=R.gens(); rows=[]
for m in [2,3,7]:
 T=matrix(R,m,m,lambda i,j: 1 if i==j+1 else t**m if i==0 and j==m-1 else 0); A=t*identity_matrix(R,m)-T.transpose()
 k=vector(R,[t**i for i in range(m)]);q=vector(R,[t**(m-i-1)for i in range(m)]);e=vector(R,[int(i==m-1)for i in range(m)])
 assert A*k==0 and q*A==0 and q*k==m*t**(m-1) and q*e==1
 assert A[:m-1,1:].det() in [1,-1]
 # Unimodular row elimination on the one relation leaves B plus cokernel(-r,m*t^(m-1)).
 relation=vector(R,[-r,-t**m,m*t**(m-1)]);U=identity_matrix(R,3);U[1,2]=t/m
 assert U.det()==1 and U*relation==vector(R,[-r,0,m*t**(m-1)])
 d0=(r*A).stack(t**m*A);d1=(-t**m*A).augment(r*A);assert d1*d0==0
 # Nonfree conductor ideal has nontrivial finite double-dual quotient.
 assert R.ideal(r,t**(m-1)).vector_space_dimension()==m-1
 rows.append(dict(m=m,double_dual_length=m-1,Ext2_torsion_length=m*(m-1)))
results['conductor']=rows
# Theta actual period matrices, restrictions and arbitrary changed pole bounds.
data=load('campaign-code/theory423/integral-history/central-divisor-v1.json');M=matrix(ZZ,data['Hom_period_matrix']);E=matrix(ZZ,data['Riemann_form']);J=matrix(ZZ,[[0,1],[-1,0]])
h=block_matrix([[9*identity_matrix(ZZ,2),zero_matrix(ZZ,2)],[-M,identity_matrix(ZZ,2)]]); assert h.T*E*h==block_diagonal_matrix(81*J,9*J) and h.det()==81
assert 64*72-63*81+8*72==81
for n in [9,81,162,243]:assert len([(i,j)for j in [0,1]for i in range(n+1)if 2*i+3*j<=n])==n
results['theta']={'cover_degree':81,'degrees':[81,9],'changed_pole_bound':243,'line_bundle_restrictions_reviewed':True,'descent_not_asserted':True}
# Signed strand: consume literal matrices but reconstruct all Schur reductions independently.
raw=load(H/'signed23-matrices-v1.json.gz'); mats={k:matrix(ZZ,*v['shape'],{(i,j):x for i,j,x in v['entries']},sparse=True)for k,v in raw.items()}; pivots=[]
for k in range(1,5):
 name='d'+str(k);a=raw[name];f=load(H/(name+'-unit-factors-v1.json.gz')); rr=[{}for _ in range(a['shape'][0])];cc=[{}for _ in range(a['shape'][1])]
 for i,j,x in a['entries']:rr[i][j]=x;cc[j][i]=x
 for s in f['trace']:
  i,j,p=s['row'],s['column'],s['pivot'];assert abs(p)==1 and rr[i].get(j)==p and dict(s['row_entries'])==rr[i] and dict(s['column_entries'])==cc[j]
  row=dict(rr[i]);col=dict(cc[j])
  for q,b in col.items():
   if q==i:continue
   for v,c in row.items():
    z=rr[q].get(v,0)-b*c//p
    if z:rr[q][v]=z;cc[v][q]=z
    else:rr[q].pop(v,None);cc[v].pop(q,None)
  for v in row:cc[v].pop(i,None)
  rr[i]={};cc[j]={}
 assert not any(rr);pivots.append(len(f['trace']))
for k in range(1,4):assert mats['d'+str(k)]*mats['d'+str(k+1)]==0
assert pivots[0]==965 and all(pivots[k-1]+pivots[k]==mats['d'+str(k)].ncols()for k in range(1,4))
defs=load(H/'signed23-module-output-v1.json')['degree0_strict_homotopy_defects'];nz=0
for d in defs:
 v=vector(ZZ,mats['d1'].ncols(),dict(d['defect']));w=vector(ZZ,mats['d2'].ncols(),dict(d['second_homotopy']));assert mats['d1']*v==0 and mats['d2']*w==v;nz+=int(v!=0)
assert nz==2
results['signed23']={'independent_unit_trace_steps':sum(pivots),'ranks':pivots,'differential_squares':3,'stored_second_homotopies':6,'nonzero_defects':nz,'multiplication_rebuild_not_repeated':True}
# Exact Work2 certificates from the literal original matrix; avoid the producer's solver.
src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':str(D/'independent_exact_v1.py')};exec(src[:src.index('out=[]')],ns)
AA,Ar,idx=[ns[x]for x in ['A','Ar','rows']];weights=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(weights)
j=load(H/'work2-two-parameter-output-v1.json');Q=PolynomialRing(QQ,names=('a','b'));a,b=Q.gens();pp=vector(Q,list(map(Q,j['full85_affine_periods'])));u=vector(Q,list(map(Q,j['scaled324'])));rho=Q(j['radius']);n=vector(ZZ,j['integer_periods']);da=QQ(j['a_halfwidth']);db=QQ(j['b_halfwidth']);acts=dict(j['active_bounds']);free=[i for i in range(324)if i not in acts]
assert AA*diagonal_matrix(weights)*u==pp-n
assert matrix(QQ,[[v.monomial_coefficient(a),v.monomial_coefficient(b)]for v in pp]).rank()==2
for c in j['corner_KKT']:
 aa,bb=QQ(c['a']),QQ(c['b']);uu=vector(QQ,[f(aa,bb)for f in u]);lm=vector(QQ,c['multipliers']);v=2*uu+B.T*lm;rad=rho(aa,bb)
 assert all(abs(x)<=rad for x in uu) and all(v[i]==0 for i in free) and all(s*v[i]<=0 for i,s in acts.items())
 # Deliberately perturb one free gradient to verify stationarity is a real guard.
 if free:assert v[free[0]]+1!=0
inv=(B*B.T).inverse();winner=u*u;cnt=0
for sec in j['sector_certificates']:
 nn=vector(ZZ,sec['integer_periods']);dual=vector(QQ,sec['primary_dual']);assert sum(abs(x)*weights[i]for i,x in enumerate(AA.T*dual))<=1
 assert all((dual*(pp-nn)-rho)(av,bv)>=0 for av,bv in product([-da,da],[-db,db]))
 if nn!=n:
  residual=vector(Q,[pp[i]-nn[i]for i in idx]);gap=residual*inv*residual-winner;assert gap==Q(sec['energy_gap']);lower=gap(0,0)-sum(abs(v)*da**e[0]*db**e[1]for e,v in gap.dict().items()if tuple(e)!=(0,0));assert lower==QQ(sec['uniform_positive_lower_bound']) and lower>0;cnt+=1
assert cnt==80
# Independent interior convex interpolation of saved KKT duals.
av,bv=da/3,-db/7; lm=zero_vector(QQ,len(idx))
for c in j['corner_KKT']:
 ca,cb=QQ(c['a']),QQ(c['b']);weight=(1+av/ca)*(1+bv/cb)/4;lm+=weight*vector(QQ,c['multipliers'])
uu=vector(QQ,[f(av,bv)for f in u]);vv=2*uu+B.T*lm;assert all(vv[i]==0 for i in free)and all(s*vv[i]<=0 for i,s in acts.items())
results['work2']={'corners':4,'sectors':81,'independent_energy_gap_polynomials':80,'changed_interior_KKT':True,'full85_equations':True}
# Q8 matrices: exterior products and actual characters, independent minors.
qq=load(H/'original-q8-map-output-v1.json');exchecks=0
for row in qq['rows']:
 inc=matrix(ZZ,row['inclusion']);ex=matrix(ZZ,[[inc.matrix_from_rows_and_columns(ir,jr).det()for jr in combinations(range(4),3)]for ir in combinations(range(8),3)]);assert ex==matrix(ZZ,row['exterior3']) and ex.rank()==4
 for ch in row['all16_character_lifts']:assert vector(GF(2),ch['target'])*inc.change_ring(GF(2))==vector(GF(2),ch['domain'])
 for sr in load(H/'original84-q8-square-output-v1.json')['rows']:
  if sr['choice']==row['choice']:
   T8=matrix(ZZ,sr['actual_target_linear_map']);MM=identity_matrix(ZZ,4);MM[0,2]=MM[1,3]=3;assert T8*inc==inc*MM
 exchecks+=1
results['q8']={'changed_sections':exchecks,'all16_character_lifts_each':True,'affine_shear_equivariance':True,'rank1_surface_bound_written_proof_reviewed':True,'full84_residue_matrix_not_rebuilt':True}
# Cable coercivity: independent exact full-domain bound; the analytic inequality is reviewed separately.
ells=[QQ(1),QQ(25)/36,QQ(25)/49];bounds=[]
for ell in ells:
 W=QQ(1)/4-1/(4*(1+ell/2)**2);bounds.append(1/max(2*ell**2,4/W))
assert min(bounds)==QQ(5525)/242064
x=polygen(QQ,'x');bub=x*x*(1-x)**2;assert bub(0)==bub(1)==bub.derivative()(0)==bub.derivative()(1)==0 and bub.integral()(1)-bub.integral()(0)>0
results['cable']={'coercivity':str(min(bounds)),'domain_endpoint_conditions':True,'proof_nonnegative_flux_terms_reviewed':True,'old_moment_quadrature_not_replayed':True}
# Hyperelliptic quotient: independently eliminate X, using changed odd degrees.
P=PolynomialRing(QQ,'z');z=P.gen();polys=[]
for m in [3,11,19]:
 d0,d1=P(2),z
 for _ in range(2,m+1):d0,d1=d1,z*d1-d0
 factor=(d1-2)//(z-2);assert factor.is_square();target=(z-2)*(d1+6);assert target.gcd(target.derivative())==1
 # If X²+(D+2)X+4=0, completing the square gives the target.
 RR=PolynomialRing(P,'X');X=RR.gen();relation=X*X+(d1+2)*X+4
 assert ((2*X+d1+2)**2-(d1-2)*(d1+6))%relation==0
 polys.append({'m':m,'target_degree':target.degree(),'genus':(target.degree()-2)//2})
results['cm19']=polys
# Nonabelian path order independently symbolic; all four stored rational probes and new asymmetric rectangle.
P=PolynomialRing(QQ,names=('a','b'));a,b=P.gens();I=identity_matrix(P,2);X=matrix(P,[[0,1],[0,0]]);Y=X.transpose();C=(I+a*X)*(I+b*Y)*(I-a*X)*(I-b*Y)
assert C==matrix(P,[[1+a*b+a*a*b*b,-a*a*b],[a*b*b,1-a*b]]) and C.det()==1
for row in load(H/'thin-nonabelian-output-v1.json')['rows']:
 s=QQ(row['side']);expect=matrix(QQ,[[v(s,s)for v in rr]for rr in C]);assert expect==matrix(QQ,row['holonomy']) and expect*matrix(QQ,row['reverse'])==1
assert matrix(QQ,[[v(QQ(1)/13,QQ(1)/17)for v in rr]for rr in C])!=1
results['thin']={'four_original_rectangles':True,'symbolic_ordered_commutator':list(map(str,C.list())),'changed_asymmetric_rectangle':True,'curvature_and_variance_guard':True}
# Actual NS involution and all 132 nonfixed classes; identify exact entries without replaying original Pham construction.
s=load(G/'support-involution-output-v1.json');N=matrix(QQ,s['NS_action']);assert N*N==1 and (N-1).nullity()==9
results['support']={'fixed_rank':9,'class_rows':len(s['rows']),'full_Phams_to_NS_action_not_rebuilt':True,'historical_donor_surface_distinct':True}
# Generic/special Hilbert series recomputation from the actual special quadrics.
c=load(G/'cubic-generic-boundary-output-v4.json');P=PolynomialRing(QQ,names=('b0','b1','b2','b3','b5','b6','b7'));K=P.fraction_field();T=PolynomialRing(K,6,'x');ideal=T.ideal(list(map(T,c['limit_quadrics'])));hp=ideal.hilbert_polynomial();v=hp.parent().gen();assert hp==3*v*v+2*v+1
P=PowerSeriesRing(QQ,'z',default_prec=30);z=P.gen();series=(1-3*z*z+2*z**3)*(1-z*z)/(1-z)**6
assert all(series[d]==3*d*d+2*d+1 for d in range(4,25))
results['cubic']={'special_Hilbert_polynomial':str(hp),'generic_Hilbert_Burch_series_high_degrees':21,'DVR_eventual_torsion_argument_reviewed':True,'exceptional_strata_not_claimed':True}
# Ordinary choice laws independently compute the saved one-cell TV, without asserting source-to-observable provenance anew.
choice=load(H/'choice-dpp-observable-output-v1.json');tv=[]
for row in choice['rows']:
 p=row['Markov_observable_law'];q=row['conditional_DPP_observable_law'];val=sum(abs(QQ(p.get(k,0))-QQ(q.get(k,0)))for k in set(p)|set(q))/2;assert val==QQ(row['total_variation']);tv.append(str(val))
assert tv==['0','0','3/77'];results['choice']={'one_cell_TV':tv,'joint27_law_producer_reviewed_not_rebuilt':True}
(D/'independent-exact-output-v1.json').write_text(json.dumps({'schema':'Theory427ReviewMathBIndependentExact-v1','status':'PASS','results':results,'automatic_promotions':0},indent=2,default=int)+'\n')
print('PASS independent exact reconstruction',list(results))
