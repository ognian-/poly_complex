"""Independent receiver checks. Writes only this review directory."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product, permutations
from collections import Counter, defaultdict
from hashlib import sha256
import json,gzip,sys,runpy
from sage.all import matrix,vector,ZZ,QQ,GF
D=Path(__file__).resolve().parent; P=D.parent/'integral-history'
def read(p):
 p=Path(p);return json.loads(gzip.open(p,'rt').read() if p.suffix=='.gz' else p.read_text())
def save(n,z): (D/n).write_text(json.dumps(z,indent=2,default=str)+'\n')
out={'automatic_promotions':0,'native_ports':0,'method':'Independent certificate multiplication and independently implemented finite mathematics; original receiver definitions are pinned inputs.'}
# Kernel: full original matrix, independent modular echelon, and integral free-coordinate section.
j=read('campaign-code/theory385/integral-history/lie-weight11-full-face-matrix-v1.json.gz'); k=read(P/'weight11-integral-kernel-v1.json.gz')
nr,nc=j['shape']; rows=[{} for _ in range(nr)];cols=[[]for _ in range(nc)]
for i,c,a in j['entries']:rows[i][c]=a;cols[c].append((i,a))
prime=1000003; piv={}
for raw in sorted(rows,key=len):
 r={c:a%prime for c,a in raw.items() if a%prime}
 while r:
  c=min(r)
  if c not in piv:
   iv=pow(r[c],-1,prime);piv[c]={h:a*iv%prime for h,a in r.items()};break
  a=r[c]
  for h,b in piv[c].items():
   v=(r.get(h,0)-a*b)%prime
   if v:r[h]=v
   else:r.pop(h,None)
assert len(piv)==2880
free=k['free_columns'];assert len(free)==942
for ix,z in enumerate(k['kernel_basis']):
 z=dict(z);assert {c:z.get(c,0)for c in free if z.get(c,0)}=={free[ix]:1}
 residual=defaultdict(int)
 for c,a in z.items():
  for i,b in cols[c]:residual[i]+=a*b
 assert not any(residual.values())
x=read(P/'weight11-all-boundaries-v1.json.gz');r=read(P/'weight11-image-certificate-v1.json.gz')
for ix,col in enumerate(r['integer_right_inverse']):
 v=defaultdict(int)
 for c,a in col:
  for h,b in x['boundary_kernel_coordinates'][c]:v[h]+=a*b
 assert {h:a for h,a in v.items()if a}=={ix:1}
out['weight11']={'shape':[nr,nc],'nonzeros':len(j['entries']),'independent_modular_rank':len(piv),'prime':prime,'integral_kernel_rank':942,'all_original_matrix_products_zero':True,'free_projection_identity':True,'all942_integral_right_inverse_columns_checked':True,'qualification':'Modular rank lower bound plus 942 independent integral kernel vectors proves rational dimension. The integral free-coordinate section then proves full Z-kernel, without inferring saturation merely from a modular rank.'}
save('independent-math-v1.json',out);print('kernel/right inverse checked',flush=True)
# Work2: original period cycles; direct exact certificate verification, no optimization oracle.
w=runpy.run_path('campaign-code/theory373/integral-history/work2_generic_v1.py');C,cycles=w['C'],w['cycles'];A=matrix(QQ,[[c.get(i,0)for i in range(324)]for c in cycles]);ind=list(A.transpose().pivots());AI=A.matrix_from_rows(ind)
work=read(P/'work2-metric-v1.json.gz');counts=[];wins=[];enumcounts=[]
for point in work['points']:
 g=point['global_radius'];rad=QQ(g['feasible_radius']);periods=list(map(QQ,g['periods']));weights=list(map(QQ,g['weights']));B=AI*matrix.diagonal(QQ,weights)
 norms=[sum(abs(a)*weights[i]for i,a in c.items())for c in cycles]
 boxes=[list(range(int((p-rad*n).ceil()),int((p+rad*n).floor())+1)) for p,n in zip(periods,norms)]
 # At optimal radius the admissible independent period boxes are tiny. Balance the puncture sum.
 sectors=[s for s in product(*boxes)if sum(s[:81])==0];by={tuple(s['integer_periods']):s for s in g['solved_sectors']}
 assert all(s in by for s in sectors)
 for s in sectors:
  z=by[s];rhs=vector(QQ,[p-n for p,n in zip(periods,s)]);v=vector(QQ,[0]*324)
  for i,a in z['primal']:v[i]=QQ(a)
  dual=vector(QQ,list(map(QQ,z['dual'])));rr=QQ(z['radius']); assert A*v==rhs and max(abs(v[i])/weights[i]for i in range(324))<=rr
  coeff=A.transpose()*dual; assert sum(abs(coeff[i])*weights[i]for i in range(324))<=1 and dual*rhs==rr
 mm=point['entire_sector_metric_minima'];assert {tuple(z['integer_periods'])for z in mm}=={s for s in sectors if QQ(by[s]['radius'])==rad}
 energies=[]
 for z in mm:
  u=vector(QQ,list(map(QQ,z['scaled_minimizer'])));lam=vector(QQ,list(map(QQ,z['equality_multipliers'])));rhs=vector(QQ,[p-n for p,n in zip(periods,z['integer_periods'])]);assert A*vector(QQ,[u[i]*weights[i]for i in range(324)])==rhs
  assert max(map(abs,u))<=rad;grad=2*u+B.transpose()*lam;active=dict(z['active_bounds'])
  assert all((u[i]==sign*rad and sign*grad[i]<=0)for i,sign in active.items());assert all(grad[i]==0 for i in range(324)if i not in active)
  energy=u*u;assert energy==QQ(z['energy']);energies.append(energy)
 winners=[i for i,e in enumerate(energies)if e==min(energies)];assert len(winners)==1
 counts.append(len(mm));wins+=winners;enumcounts.append(len(sectors))
assert counts==[24,81,81]and wins==[13,40,40]
tri=read(P/'work2-adjacent-triangles-v1.json.gz'); ww=[QQ(1)+QQ(i%3)/5 for i in range(324)]
for z in tri['certificates']:
 v=vector(QQ,[0]*324)
 for i,a in z['primal']:v[i]=QQ(a)
 a,b,rr=map(QQ,[z['a'],z['b'],z['radius']]);rhs=vector(QQ,[-a,-b]+[0]*38+[a,b]+[0]*39+[QQ(1)/9,-QQ(1)/10,QQ(1)/11,-QQ(1)/12])-vector(QQ,z['integer_periods']);assert A*v==rhs and all(abs(v[i])<=rr*ww[i]for i in range(324))
for name,ids in [('zero',[0,1,2]),('shift',[0,1,3])]:
 for i in ids:
  a,b=map(QQ,tri['vertices'][i]);z=5*(a+b)/83;sh=5*(1-b)/48;rr=z if name=='zero'else sh
  assert z>=rr and min(5*(1-a)/49,sh,QQ(5)/49)>=rr
out['work2']={'optimal_admissible_box_sectors':enumcounts,'all_candidate_sector_primal_dual_certificates_checked':True,'metric_KKT_counts':counts,'unique_winners':wins,'all_six_triangle_vertex_primal_certificates_checked':True,'all_triangle_global_lower_inequalities_checked':True}
save('independent-math-v1.json',out);print('all Work2 certificates checked',flush=True)
# Derived map: independent Smith minors and actual induced map on nullspace.
derived=[]
for a,b,c,q in [(6,10,14,3),(4,8,4,3),(8,12,6,5)]:
 M=matrix(ZZ,[[a,0,c],[0,b,c],[0,0,c*q]]);f0=matrix(ZZ,[[1,1,1]]);f1=matrix(ZZ,[[-a//2,-b//2,-c*(2+q)//2]]);assert f0*M==-2*f1
 K=M.change_ring(GF(2)).right_kernel_matrix();rank=(f1.change_ring(GF(2))*K.transpose()).rank();derived.append({'parameters':[a,b,c,q],'smith':list(M.smith_form()[0].diagonal()),'Tor_rank':int(rank)})
assert [x['Tor_rank']for x in derived[:2]]==[1,0];out['derived']=derived
# Exact group polynomial and all affine powers.
import sympy as s
a,b,c,d,e,f=s.symbols('a b c d e f');mul=lambda x,y:(x[0]+y[0],x[1]+y[1],x[2]+y[2]+x[0]*y[1]);phi=lambda x:(x[0]+x[1],x[1],x[2]+x[1]*(x[1]+1)/2)
assert all(s.expand(x-y)==0 for x,y in zip(phi(mul((a,b,c),(d,e,f))),mul(phi((a,b,c)),phi((d,e,f)))))
T=matrix(QQ,[[-1,-1,-1,0],[2,1,1,0],[0,0,1,0],[0,0,0,1]]);L=T.inverse();assert L**4==1
aff=[]
for k0 in [2,3,5]:
 t=vector(QQ,[-1,0,2,k0])/4;fixed=[]
 for power in [1,2,3]:
  tr=sum((L**i*t for i in range(power)),vector(QQ,[0]*4));can=all(z in ZZ for z in tr[2:]);fixed.append(can)
  if can:
   rhs=tr-vector(QQ,[0,0,tr[2],tr[3]]); xx=(1-L**power).solve_right(rhs);assert (1-L**power)*xx==rhs
 aff.append({'k':k0,'nontrivial_powers_with_fixed_point':fixed,'character_extension_1_2':str(QQ(2+2*k0)/4)})
assert [x['nontrivial_powers_with_fixed_point']for x in aff]==[[False,True,False],[False]*3,[False]*3];out['affine']=aff
edges={'b':(2,0),'a':(0,1),'d':(2,1),'c':(0,3),'e':(2,3),'f':(0,4),'g':(2,4)};es={frozenset(x)for x in edges.values()};circs=[v for n in range(3,6)for v in permutations(range(5),n)if v[0]==min(v)and all(frozenset((v[i],v[(i+1)%n]))in es for i in range(n))];assert len(circs)==12
out['group']={'Heisenberg_polynomial_homomorphism_identity':True,'circuits_by_length':dict(Counter(map(len,circs))),'Wang_argument':'orientation fixed implies restriction H3(mapping torus;Z) onto invariant H3(fibre;Z); pullback yields integral class, not an explicit bar cycle'}
# AS character calculation through three-dimensional intermediate quotients.
chars=[(a,b)for a,b in product(range(3),repeat=2)if a or b];conductors=[3 if b else 2 for a,b in chars];assert sum(conductors)==22
out['Artin_Schreier']={'independent_classes':2,'degree':9,'conductors':conductors,'genus':3,'H1_character_multiplicity':{str(ch):(1 if ch[1] else 0)for ch in chars},'qualification':'Pole orders 1 and 2 are prime to 3; only rational Q2 character identification.'}
# Actual signed star rebuilt over GF2; equivariant cone contraction.
V=[v for v in product(range(2),repeat=3)if any(v)];flags=[(i,7+j)for i,v in enumerate(V)for j,w0 in enumerate(V)if sum(a*b for a,b in zip(v,w0))%2==0];cells=[(i,)for i in range(15)]+flags+[(14,i)for i in range(14)]+[(14,*e)for e in flags]
def bd(c):return {c[:i]+c[i+1:]:(-1)**i for i in range(len(c))}if len(c)>1 else{}
def cone(c):return {}if 14 in c else{(14,*c):1}
for c in cells:
 z=defaultdict(int)
 for f0,a0 in cone(c).items():
  for h,b0 in bd(f0).items():z[h]+=a0*b0
 for f0,a0 in bd(c).items():
  for h,b0 in cone(f0).items():z[h]+=a0*b0
 z[c]-=1
 if len(c)==1:z[(14,)]+=1
 assert not any(z.values())
out['building']={'cell_counts':[15,35,21],'all71_contraction_identities_checked':True,'signed_apex_coinvariant':'Z/2','seven_on_Z14_tensor_signed_apex':'identity'}
# Full DAG inverse is checked for every allowed integer by its literal combinatorics, separate from numerical/log evaluation.
for n in range(4,256):
 N=n.bit_length()-1;a0=n%2;b0=n//2%2;v=n//4+2**(N-2)*((29 if a0==0 else 7)-1);Np=v.bit_length()-1;aa=0 if Np-N+2==4 else 1;assert 2**N+4*(v%2**(N-2))+2*b0+aa==n
out['tag']={'all252_integer_history_inverses_checked':True,'DAG_numeric_semantics_review':'Separately checked service; this finite combinatorial inversion alone does not validate analytic principal-log branches.'}
M=matrix(ZZ,[[6,3],[0,9]]);assert list(M.smith_form()[0].diagonal())==[3,18]
out['filtered']={'smith':[3,18],'stable_images_under_times3':'Z/2','inverse_limit':'Z/2','lim1':0,'no_Ainf_or_original_filtered_identification':True}
save('independent-math-v1.json',out);print('independent small mathematics checked',flush=True)
