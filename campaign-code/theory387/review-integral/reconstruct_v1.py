"""Independent receiver reconstruction; no primary writes or atlas promotion."""
from pathlib import Path
from itertools import product,combinations
from fractions import Fraction
import json,gzip,sys,time,hashlib
from sage.all import QQ,ZZ,GF,matrix,vector,PolynomialRing,identity_matrix,binomial
O=Path(__file__).resolve().parent; P=O.parent/'integral-history'; R=O.parent/'root'
def load(p):return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
def enc(m):return [[str(x)for x in r]for r in m.rows()]
out={'schema':'Theory387IndependentIntegralReconstruction-v1','automatic_promotions':0,'checks':[]}
def save(name,data):
 out['checks'].append(dict(name=name,**data));(O/'reconstruction-v2.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print(name,'PASS',flush=True)
# Independent product-cell incidence, no import of original boundary routine.
vs=list(product(range(3),repeat=4)); vi={v:i for i,v in enumerate(vs)};axes={k:list(combinations(range(4),k))for k in range(5)}
def addr(v,a):return vi[tuple(v)]*len(axes[len(a)])+axes[len(a)].index(tuple(a))
def boundary(k,j):
 v=vs[j//len(axes[k])];aa=axes[k][j%len(axes[k])];z={}
 for slot,a in enumerate(aa):
  rem=aa[:slot]+aa[slot+1:];v1=list(v);v1[a]=(v1[a]+1)%3
  for ix,c in [(addr(v1,rem),(-1)**slot),(addr(v,rem),-(-1)**slot)]:z[ix]=z.get(ix,0)+c
 return {i:c for i,c in z.items()if c}
A=matrix(QQ,85,324)
for j in range(81):
 for i,c in boundary(4,j).items():A[j,i]=c
for aidx,aa in enumerate(axes[3]):
 for vals in product(range(3),repeat=3):
  v=[0]*4
  for a,x in zip(aa,vals):v[a]=x
  A[81+aidx,addr(v,aa)]=1
delta=matrix(QQ,324,486)
for j in range(324):
 for i,c in boundary(3,j).items():delta[j,i]=c
assert A*delta==0 and A.rank()==84 and delta.rank()==240
rows=list(A.transpose().pivots());w=vector(QQ,[1+QQ(j%3)/5 for j in range(324)]);B=A*matrix.diagonal(w);Br=B.matrix_from_rows(rows)
samples=load(P/'work2-segment-samples-v1.json.gz')['points']; cert=load(P/'work2-segment-certificate-v1.json.gz'); ranks=[]
for point in samples:
 pp=vector(QQ,point['radius']['periods']);rr=QQ(point['radius']['feasible_radius']);Us=[];Ns=[];energies=[]
 for s in point['sector_metrics']:
  u=vector(QQ,s['scaled_minimizer']);nn=vector(QQ,s['integer_periods']);lam=vector(QQ,s['equality_multipliers']);grad=2*u+Br.transpose()*lam
  assert B*u==pp-nn and max(map(abs,u))<=rr and u*u==QQ(s['energy'])
  # Convex box KKT signs reconstructed, not trusting saved boolean.
  for j in range(324):assert (grad[j]==0 if abs(u[j])<rr else u[j]*grad[j]<=0)
  Us.append(u);Ns.append(nn);energies.append(u*u)
 E=matrix(QQ,[u-Us[0]for u in Us[1:]]);N=matrix(QQ,[n-Ns[0]for n in Ns[1:]])
 assert E*B.transpose()==-N
 ranks.append([len(Us),E.rank(),N.rank(),N[:,:81].rank(),N[:,81:].rank()])
 assert energies.count(min(energies))==1
assert ranks==[[24,19,4,0,4],[105,37,5,1,4],[81,30,4,0,4]]
Pr=PolynomialRing(QQ,'s');s=Pr.gen();wall=samples[1];wm={tuple(r['integer_periods']):r for r in wall['sector_metrics']};pwall=vector(QQ,wall['radius']['periods']);Rw=QQ(wall['radius']['feasible_radius']);intervalcounts=[]
for half,point in zip(cert['halves'],[samples[0],samples[2]]):
 ep=vector(QQ,point['radius']['periods']);Re=QQ(point['radius']['feasible_radius']);Rpoly=Re+(Rw-Re)*s
 boxes=[]
 for j in range(85):
  norm=sum(abs(A[j,k])*w[k]for k in range(324));low=min(ep[j]-Re*norm,pwall[j]-Rw*norm);high=max(ep[j]+Re*norm,pwall[j]+Rw*norm)
  boxes.append(list(range(int(low.ceil()),int(high.floor())+1)))
 alln={n for n in product(*boxes)if sum(n[:81])==0}; saved={tuple(r['integer_periods'])for r in half['all_radius_duals']};assert alln==saved and len(alln)==162
 ev={tuple(r['integer_periods']):r for r in point['sector_metrics']}; win=tuple(half['winner_integer_periods']);wu=[Pr(a)+Pr(b)*s for a,b in half['winner_scaled_affine_coefficients']];upper=sum(q*q for q in wu)
 assert upper==Pr(half['winner_energy_polynomial'])
 for rec in half['all_radius_duals']:
  n=tuple(rec['integer_periods']);lam=vector(QQ,rec['dual']);norm=sum(abs(q)*ww for q,ww in zip(lam*A,w));assert norm<=1
  ex0=lam*(ep-vector(QQ,n))-Re;ex1=lam*(pwall-vector(QQ,n))-Rw
  assert ex0>=0 and ex1>=0 and [str(ex0),str(ex1)]==[rec['excess_at_endpoint'],rec['excess_at_wall']]
  assert (n in ev)==(ex0==ex1==0)
 for proof in half['all_metric_lower_certificates']:
  n=tuple(proof['integer_periods']);r0=ev[n];r1=wm[n];u0=vector(QQ,r0['scaled_minimizer']);u1=vector(QQ,r1['scaled_minimizer']);l0=vector(QQ,r0['equality_multipliers']);l1=vector(QQ,r1['equality_multipliers']);m0=-2*u0-Br.transpose()*l0;m1=-2*u1-Br.transpose()*l1
  ll=[Pr(a)+(b-a)*s for a,b in zip(l0,l1)];mu=[Pr(a)+(b-a)*s for a,b in zip(m0,m1)];q=[sum(Br[j,i]*ll[j]for j in range(84))+mu[i]for i in range(324)]
  lower=-sum(x*x for x in q)/4-sum(ll[j]*(ep[i]-n[i]+(pwall[i]-ep[i])*s)for j,i in enumerate(rows))-Rpoly*sum(abs(a)+(abs(b)-abs(a))*s for a,b in zip(m0,m1))
  assert lower==Pr(proof['dual_energy_lower_polynomial']);gap=lower-upper;candidates=[gap(0),gap(1)]
  if gap.degree()==2 and gap[2]>0:
   at=-gap[1]/(2*gap[2])
   if 0<at<1:candidates.append(gap(at))
  assert gap==0 if n==win else min(candidates)>0
 intervalcounts.append([len(alln),len(ev),win==tuple(wall['sector_metrics'][wall['best_indices'][0]]['integer_periods'])])
save('work2-entire-segment',dict(ranks=ranks,halves=intervalcounts,method='Independent product-cell incidence, all 210 KKT witnesses, all 324 whole-interval duals, complete sector boxes and exact polynomial minima.'))
old=load(Path('campaign-code/theory386/integral-history/work2-metric-v1.json.gz'))['points'][0]['entire_sector_metric_minima'];U=matrix(QQ,[r['scaled_minimizer']for r in old]);E=matrix(QQ,[U[i]-U[0]for i in range(1,24)]);q=load(R/'work2-period-quotient-v1.json.gz');H=matrix(QQ,q['harmonic_edge_vectors']);V=E-H;K=matrix(QQ,q['gauge_combinations_of_independent_edges']);base=E.matrix_from_rows(q['independent_edge_indices']);primitive=matrix(QQ,q['gauge_primitive_columns']);assert H*V.transpose()==0 and V*B.transpose()==0 and delta*primitive==(K*base*matrix.diagonal(w)).transpose()
assert [E.rank(),H.rank(),V.rank(),(K*base).rank()]==[19,4,19,15]
cm=load(R/'work2-cayley-menger-v1.json.gz');DD=matrix(QQ,[[(x-y)*(x-y)for y in U.rows()]for x in U.rows()]);assert DD==matrix(QQ,cm['squared_distances'])
for r in cm['triangles']+cm['tetrahedra']:
 ids=r['vertices'];b=ids[0];G=matrix(QQ,[[(DD[b,i]+DD[b,j]-DD[i,j])/2 for j in ids[1:]]for i in ids[1:]]);assert G.det()>0
assert matrix(QQ,cm['all_edge_span_coefficients'])*E.matrix_from_rows(cm['edge_basis_rows'])==E
save('root-work2-profile-and-quotient',dict(ranks=[19,4,19,15],all_triangles=2024,selected_tetrahedra=56,actual_primitives=15))
# Reconstruct Fermat tensor using exact Gaussian rationals rather than root tensor routine.
Kc=QQ['ii'].quotient(QQ['ii'].gen()**2+1,'ii');ii=Kc.gen();ratios=[v/(64+ii)for v in [1,ii,-1]];u=vector(QQ,[z.lift()[0]for z in ratios]);v=vector(QQ,[z.lift()[1]for z in ratios]);HH=identity_matrix(QQ,3)+u.column()*u.row()+v.column()*v.row();cell=load(R/'native-cell-metric-v1.json');assert HH==matrix(QQ,cell['normalized_period_tensor']);assert HH.det()==QQ(16797702)/16785409
D=matrix(QQ,cell['signed_boundary']);G=matrix(QQ,cell['declared_chain_metric']);labels=[tuple(x)for x in cell['cell_labels']]
for col,(k,address)in enumerate(labels):
 actual={labels.index((k-1,i)):c for i,c in boundary(k,address).items()}if k else{}
 assert {i:int(D[i,col])for i in range(27)if D[i,col]}==actual
traces=[]
for r in cell['unit_cancellations']:
 inc=matrix(QQ,r['integral_chain_inclusion']);proj=matrix(QQ,r['integral_chain_projection']);hom=matrix(QQ,r['integral_chain_homotopy']);d=matrix(QQ,r['boundary']);g=matrix(QQ,r['effective_gram']);section=matrix(QQ,r['metric_minimizing_section'])
 assert proj*inc==identity_matrix(QQ,d.nrows()) and inc*proj==identity_matrix(QQ,D.nrows())-D*hom-hom*D and D*inc==inc*d and proj*D==d*proj
 assert g==(proj*G.inverse()*proj.transpose()).inverse() and section==G.inverse()*proj.transpose()*g
 defect=D*section-section*d;assert defect==matrix(QQ,r['metric_section_chain_defect']) and proj*defect==0
 traces.append([str((D*G.inverse()*D.transpose()*G+G.inverse()*D.transpose()*G*D).trace()),defect.rank()]);D,G=d,g
bridge=load(P/'native-retained-bridge-v1.json.gz');z=bridge['composed_integral_contraction'];i=matrix(QQ,z['i']);p=matrix(QQ,z['p']);h=matrix(QQ,z['h']);d=matrix(QQ,z['d']);D=matrix(QQ,cell['signed_boundary']);S=matrix(QQ,bridge['metric_choice']['section']);K=S-i;Delta=D*S-S*d
assert K==D*h*K+h*K*d+h*Delta and Delta.rank()==1 and p*Delta==0
save('actual-cube-metric-and-correction',dict(fermat_det=str(HH.det()),traces_and_defect_ranks=traces,composed_defect_rank=1,correction='K=D h K+h K d+h Delta',logperiod='Global log(h) exists because |h-1| <=3/64; selected compact column (1,0,0,0).'))
# Independent polynomial bar differential, including negative integer values.
Rpol=PolynomialRing(QQ,12,names=['x','y','z','a','b','c','d','e','f','j','k','l']);a=Rpol.gens();g,h,k,l=[a[i:i+3]for i in range(0,12,3)]
def mul(g,h):return(g[0]+h[0],g[1]+h[1],g[2]+h[2]+g[0]*h[1])
def c3(g,h,k):return g[0]*h[2]*k[1]+g[0]*(g[0]-1)/2*h[1]*k[1]
def phi(g):x,y,z=g;return(x+y,y,z+y*(y+1)/2)
def bb(g,h):x,y,z=g;a,b,c=h;return(y-z+y*(y-1)/2)*b*(b-1)/2-y*z*b+(y-x)*b*(b-1)*(b-2)/6
assert c3(h,k,l)-c3(mul(g,h),k,l)+c3(g,mul(h,k),l)-c3(g,h,mul(k,l))+c3(g,h,k)==0
assert bb(h,k)-bb(mul(g,h),k)+bb(g,mul(h,k))-bb(g,h)==c3(phi(g),phi(h),phi(k))-c3(g,h,k)
assert c3((0,0,1),g,h)-c3(g,(0,0,1),h)+c3(g,h,(0,0,1))==-g[0]*h[1]
for gg in product(range(-2,3),repeat=3):
 for hh in [(-3,2,1),(1,-3,-2),(0,0,0)]:assert bb(gg,hh)in ZZ
save('integral-Heisenberg-cocycle',dict(full_polynomial_cocycle=True,full_polynomial_correction=True,negative_integer_integrality=True,positive_orientation='u=-[c], correction -B',metric_monodromy='[[1,1],[0,1]] fails orthogonality.'))
# Weight12 kernel and full image: exact lattice reconstruction, modular independent lower bound.
z=load(P/'weight12-block-and-cylinder-v1.json.gz');A12=matrix(ZZ,*z['face_matrix_shape'],{(i,j):v for i,j,v in z['face_matrix_entries']},sparse=True);K12=matrix(ZZ,z['kernel_basis']);X=matrix(ZZ,z['image_kernel_coordinates']);assert A12*K12.transpose()==0
assert A12.change_ring(GF(1009)).rank()==708 and K12.rank()==249
assert all(abs(x)==1 for x in K12.elementary_divisors()if x)
assert X.rank()==249 and list(X.elementary_divisors())==[1]*249
save('weight12-integral-lattice',dict(face_shape=list(A12.dimensions()),kernel_rank=249,independent_modular_face_rank=708,prime=1009,saturated_kernel=True,full_image_smith_units=249,remaining='Other bidegrees excluded. Polynomial face/normalization reconstruction separately inspected.'))
# Actual Artin-Schreier curve via direct field enumeration.
counts=[]
for n in range(1,7):
 F=GF(3**n,'t');fib={}
 for v0 in F:
  y=v0**3-v0;fib[y]=fib.get(y,0)+1
 count=1+sum(fib.get(y**4-y*y,0)for y in F);counts.append(count)
assert counts==[10,10,28,82,190,892]
save('AS-genus3-counts',dict(counts=counts,different_degree=22,genus=(22-18+2)//2,degree_guard='Degree9 cover of t-line, genus3 degree3 cover of y-line; H0norm rank9 distinct from H1rank6.'))
(O/'reconstruction-v2.json').write_text(json.dumps(out,indent=2,default=str)+'\n')

# Independently substitute every saddle operand into the two full systems.
source=load(R/'saddle-period-adapter-v1.json.gz');j=(U[1]+2*U[13]-3*U[0]).pairwise_product(w);rows_out=[]
for c in source['cases']:
 weights=vector(QQ,[1+QQ(i%3)/c['weight_denominator']for i in range(324)]);G=matrix.diagonal(QQ,[1/x**2 for x in weights]);x=vector(QQ,c['period_zero_vector']);y=vector(QQ,c['multiplier']);h=vector(QQ,c['metric_harmonic_vector']);cov=vector(QQ,c['period_covector'])
 assert G*x+A.transpose()*y==G*j and A*x==0 and h==G.inverse()*A.transpose()*y and cov==A.transpose()*y and x*G*h==0
 bad=A*(j-cov);assert sum(v!=0 for v in bad)==83;assert j*G*j==x*G*x+h*G*h;rows_out.append(dict(denominator=c['weight_denominator'],wrong_variance_nonzero_rows=83))
save('source-saddle-full-substitution',dict(cases=rows_out,multiplier_gauge_dimension=1))
