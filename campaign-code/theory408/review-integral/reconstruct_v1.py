from sage.all import *
from pathlib import Path
from itertools import product
from collections import defaultdict
import json,gzip,hashlib
D=Path(__file__).parent;P=Path('campaign-code/theory408/integral-history');checks={}
def load(n):return json.load(open(P/n))
def save(): (D/'reconstruction-v1.json').write_text(json.dumps({'schema':'Theory408IntegralIndependentReconstruction-v1','checks':checks,'automatic_promotions':0},indent=2,default=str)+'\n')
def dec(z):return matrix(ZZ,*z['shape'],{(i,j):v for i,j,v in z['entries']})
# Reconstruct each cohomological cube vertex from inherited differentials, no LP producer.
base=json.load(open('campaign-code/theory407/integral-history/invariant-volume-v1.json'))['rows'];fill=[]
for b,r in zip(base,load('lifting-volume-v1.json')['rows']):
 d=matrix(QQ,b['quotient_coboundary1']).matrix_from_columns(r['retained_d1_column_indices']);d2=matrix(QQ,b['quotient_coboundary2']);R=matrix(QQ,b['integral_H2_representatives']);assert d2*d==0 and d2*R==0; seen=set()
 for v in r['cube_vertices']:
  s=tuple(v['signs']);seen.add(s);a=R*vector(QQ,[QQ(x)/2 for x in s]);h=vector(QQ,v['coboundary_coordinates']);z=vector(QQ,v['corrected_cocycle']);assert z==a+d*h and d2*z==0 and max(map(abs,z))==QQ(v['min_supnorm'])<=QQ(r['lifting_volume_upper_bound'])
 assert seen==set(product([-1,1],repeat=6));assert QQ(r['source_filling_bound_plus_epsilon'])==QQ(r['lifting_volume_upper_bound'])+QQ(b['boundary_l1_operator_norm'])/2
 fill.append({'order':r['group_order'],'vertices':len(seen),'bound':r['lifting_volume_upper_bound'],'filling_plus_epsilon':r['source_filling_bound_plus_epsilon']})
checks['lifting']=fill;save();print('filling PASS',flush=True)
# Actual original incidence from current historical carrier, saved polynomials independently checked.
s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w);Pol=PolynomialRing(QQ,'t');t=Pol.gen();r=load('work2-next-branch-v1.json');u=vector(Pol,r['scaled324']);p=vector(Pol,r['full85_periods']);n=vector(QQ,r['integer_periods']);rad=Pol(r['radius']);lo,hi=map(QQ,r['global_interval']);klo,khi=map(QQ,r['KKT_interval']);l0,l1=[vector(QQ,x)for x in r['endpoint_multipliers']];lm=vector(Pol,l0)+(t-klo)/(khi-klo)*vector(Pol,l1-l0);grad=2*u+B.T*lm;active=dict(r['active_bounds']);assert A*vector(Pol,[u[i]*w[i]for i in range(324)])==p-n
for e in [lo,hi]:
 assert all(abs(x(e))<=rad(e)for x in u)
 assert all(grad[i](e)==0 if i not in active else -active[i]*grad[i](e)>=0 for i in range(324))
# Build bounding boxes anew, including sectors that might have been omitted.
norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
boxes=[range(ceil(min((p[i]-norms[i]*rad)(lo),(p[i]-norms[i]*rad)(hi))),floor(max((p[i]+norms[i]*rad)(lo),(p[i]+norms[i]*rad)(hi)))+1)for i in range(85)]
sectors={tuple(z)for z in product(*boxes)if sum(z[:81])==0};assert sectors=={tuple(x['integer_periods'])for x in r['all_sector_duals']};ys=[]
for c in r['all_sector_duals']:
 y=vector(QQ,c['dual']);ys.append(y);gap=y*(p-vector(QQ,c['integer_periods']))-rad;assert gap==Pol(c['gap']);assert sum(abs(x)*w[i]for i,x in enumerate(A.T*y))<=1 and min(gap(lo),gap(hi))>=0
old=json.load(gzip.open('campaign-code/theory401/integral-history/work2-all2800-v1.json.gz','rt'))['all_secondary_results'];lookup={x['index']:x for x in old};dp=vector(QQ,[x[1]for x in p]);energy=u*u
for c in r['all80_secondary_gaps']:
 z=lookup[c['index']];v=vector(QQ,z['scaled_minimizer']);ell=vector(QQ,z['equality_multipliers']);g=2*v+B.T*ell;mu=[-sg*g[i]for i,sg in z['active_bounds']];gap=Pol(QQ(z['energy']))-(t-2800)*(sum(ell[k]*dp[i]for k,i in enumerate(rows))+sum(mu)*rad[1])-energy;assert gap==Pol(c['gap']) and min(gap(lo),gap(hi))==QQ(c['endpoint_min'])>0
assert len(r['all80_secondary_gaps'])==80
lateral=[];mid=(lo+hi)/2
for z in load('work2-lateral-v1.json')['rows']:
 pp=vector(QQ,z['all85_periods']);assert pp==vector(QQ,[x(mid)for x in p])+QQ(z['face_cochain_increment'])*A.column(z['perturbed_face_address']);rr=QQ(z['radius']);v=vector(QQ,z['metric']['scaled_minimizer']);ll=vector(QQ,z['metric']['equality_multipliers']);act=dict(z['metric']['active_bounds']);gg=2*v+B.T*ll;assert A*vector(QQ,[v[i]*w[i]for i in range(324)])==pp-n and all(abs(x)<=rr for x in v);assert all(gg[i]==0 if i not in act else -act[i]*gg[i]>=0 for i in range(324));assert v*v==QQ(z['metric']['energy'])
 bs=[range(ceil(pp[i]-norms[i]*rr),floor(pp[i]+norms[i]*rr)+1)for i in range(85)];ss=[vector(QQ,x)for x in product(*bs)if sum(x[:81])==0];assert len(ss)==81;assert min(max(y*(pp-nn)-rr for y in ys)for nn in ss)==QQ(z['all_sector_min_dual_gap'])>=0;gaps=[]
 for q in old:
  if vector(QQ,q['integer_periods'])==n:continue
  vv=vector(QQ,q['scaled_minimizer']);lll=vector(QQ,q['equality_multipliers']);ggg=2*vv+B.T*lll;mu=sum(-sg*ggg[i]for i,sg in q['active_bounds']);lower=QQ(q['energy'])-lll*vector(QQ,[(pp-vector(QQ,[x(2800)for x in p]))[i]for i in rows])-mu*(rr-rad(2800));gaps.append(lower-v*v)
 assert min(gaps)==QQ(z['all80_secondary_min_gap'])>0;lateral.append({'face':z['perturbed_face_address'],'sectors':81,'gaps':80})
checks['Work2']={'interval':[str(lo),str(hi)],'sectors':len(sectors),'strict_secondary_gaps':80,'offray':lateral,'qualification':'All exact supports checked on actual current incidence. Complete fan and equivariance remain open.'};save();print('Work2 PASS',flush=True)
# Original signed strand and both new matrices, with Smith quotients independent of producer function.
x=json.load(gzip.open('campaign-code/theory407/integral-history/signed-degree-six-v1.json.gz','rt'));oldr=next(v for v in x['rows']if v['internal_degree']==6);d1,d2,d3=map(dec,oldr['maps']);rr=load('signed-relative-v1.json');D2,D3=dec(rr['new_d2']),dec(rr['new_d3']);assert d1*D2==0 and D2*D3==0;hom=[]
for prev,nxt in [(d1,D2),(D2,D3),(D3,matrix.zero(ZZ,D3.ncols(),0))]:
 Z=prev.right_kernel_matrix().T;C=matrix(ZZ,Z.solve_right(nxt));diag=C.smith_form()[0].diagonal();h=(int(Z.ncols()-C.rank()),[int(abs(x))for x in diag if abs(x)>1]);assert h==(0,[]);hom.append(h)
# One-cell hostile leaves a free H2: kernel quotient by old d3.
Z=D2.right_kernel_matrix().T;C=matrix(ZZ,Z.solve_right(d3.stack(matrix.zero(ZZ,1,d3.ncols()))));assert Z.ncols()-C.rank()==1
checks['signed']={'repaired_H1_H2_H3':hom,'one_cell_hostile_H2_free_rank':1};save();print('signed PASS',flush=True)
# Tensor boundary directly from simplex face deletion, independently of contraction.
a=json.load(open('campaign-code/theory407/integral-history/whisker-sphere-v1.json'));simp={int(k):[tuple(x)for x in v]for k,v in a['simplices'].items()};idx={k:{x:i for i,x in enumerate(v)}for k,v in simp.items()}
def tensor_boundary(chain):
 out=defaultdict(int)
 for aa,i,bb,j,c in chain:
  for k in range(aa+1)if aa else []:out[(aa-1,idx[aa-1][simp[aa][i][:k]+simp[aa][i][k+1:]],bb,j)]+=(-1)**k*c
  for k in range(bb+1)if bb else []:out[(aa,i,bb-1,idx[bb-1][simp[bb][j][:k]+simp[bb][j][k+1:]])]+=(-1)**(aa+k)*c
 return {k:v for k,v in out.items()if v}
c=load('cap-coherence-v1.json');assert tensor_boundary(c['assembled_h3'])==tensor_boundary(a['tensor_homotopy_H3']);assert tensor_boundary(c['comparison_h4'])=={tuple(x[:4]):x[4]for x in c['difference_h3']};checks['cap']={'H4_terms':len(c['comparison_h4']),'relative_restriction':False};save();print('cap PASS',flush=True)
# Polarized model, its actual Z3 inference remains conditional only on already reviewed e0L=L0/3.
r=load('polarized-glue-v1.json')['changed_integral_model'];G=matrix(QQ,r['principal_pairing']);FF=matrix(QQ,r['F']);VV=matrix(QQ,r['V']);E=matrix(QQ,r['e0']);assert G.det()==1 and G==-G.T and FF*VV==3 and FF.T*G*FF==3*G and G*E==E.T*G and E*E==E;assert 6-block_matrix([[FF,VV]]).change_ring(GF(3)).rank()==2;assert (3*E).denominator()==1 and E.denominator()==3
checks['AS3']={'model_F_V_principal_pairing_exact':True,'a_number':2,'actual_types':['3','1,3'],'actual_embedding_supplied':False};save();print('AS3 PASS',flush=True)
# Positive metric and rank-one Schur controls, independent matrix extraction.
r=load('polarized-receiver-v1.json');geo=json.load(open('campaign-code/theory408/root/marking/polarized-product-output-v1.json'));G=matrix(QQ,geo['full40_positive_metric']);Q=matrix(QQ,geo['primitive_integral_Hodge40_Gram']);J=matrix(QQ,geo['full40_integral_Hodge_star']);assert G==Q*J and J*J==1 and G.is_positive_definite();c=Ar.column(0)*((B*B.T).inverse())*Ar.column(0);g=G.inverse()[0,0];probe=r['changed_rank_one_probe'];assert 1-QQ(probe['t'])**2*c*g==QQ(probe['exact_positive_margin'])>0;assert 1-QQ(probe['hostile_scale'])**2*c*g==QQ(probe['exact_negative_margin'])<0
checks['metric']={'positive_dimension':40,'actual_Work2_kernel_dimension':324-B.rank(),'actual_geometric_P_supplied':False};save();print('metric PASS',flush=True)
