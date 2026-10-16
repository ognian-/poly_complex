from sage.all import *
from pathlib import Path
from itertools import product,combinations
from collections import defaultdict
import json,gzip,time,os
os.chdir(Path(__file__).resolve().parents[3]);D=Path(__file__).resolve().parent;start=time.time();out={}
def load(p):return json.loads(Path(p).read_text())
def save():(D/'independent-auxiliary-output-v1.json').write_text(json.dumps(dict(schema='Theory425IndependentAuxiliaryReview-v1',results=out,seconds=time.time()-start,automatic_promotions=0),indent=2,default=str)+'\n')
# Actual cable length weighted variances reconstructed for every saved port and two new bubbles p4,p5.
labels=load('campaign-code/theory414/analytic/cable-labels-output-v1.json');fib=labels['outgoing_fibers'];ells=list(map(QQ,labels['lengths']));ports=load('campaign-code/theory423/analytic/positive-port-output-v1.json')['rows'];R=PolynomialRing(QQ,'x');x=R.gen();rows=[]
for po in ports:
 Q=matrix(QQ,po['ucp_observable_rows']);assert all(sum(row)==1 and min(row)>=0 for row in Q)
 for power in [2,3,4,5]:
  bubble=x**power*(1-x)**power;integ=lambda f:f.integral()(1)-f.integral()(0);mass=integ(bubble*bubble);alpha=integ(bubble.derivative()**2)/mass;beta=integ(bubble.derivative(2)**2)/mass;assert beta>alpha**2
  assert all(bubble.derivative(k)(v)==0 for k in [0,1]for v in [0,1])
  for a,k in product(range(Q.nrows()),range(4)):
   ds=vector(QQ,[ells[fib[j][k]]**-2 for j in range(81)]);mean=Q[a]*ds;second=Q[a]*vector(QQ,[v*v for v in ds]);assert second>=mean**2 and beta*second-alpha**2*mean**2==(beta-alpha**2)*second+alpha**2*(second-mean**2)>0
  rows.append({'rank':Q.nrows(),'bubble_power':power,'alpha':alpha,'beta':beta})
out['cable']={'bubble_cases':rows,'all_slots_checked':True,'operator_scope':'Finite-dimensional bubble isometry inside exact dynamic domain, finite orthogonal sum of original cable; full intertwiner remains false.','memory_signs':'a_prime=-Aa-C*b; b(t)=e^-tD b0 - integral e^-(t-s)D C a(s); substitution yields positive convolution and negative initial-detail term.'};save();print('cable PASS',flush=True)
# New finite projective depth6 normality controls, independent canonical reps by last unit coordinate.
m=6;N=2**m;reps=[(a,b,1)for a,b in product(range(N),repeat=2)]+[(a,1,b)for a in range(N)for b in range(0,N,2)]+[(1,a,b)for a,b in product(range(0,N,2),repeat=2)];assert len(reps)==7*4**(m-1)
val=lambda a:ZZ(a).valuation(2)if a else m
checks=[]
for n,k in [(0,3),(1,4),(4,2),(2,4)]:
 num=sum(min(val(x),val(y))+n>=val(z)+k for x,y,z in reps);got=QQ(num)/len(reps);expected=QQ(4)**(1-k+n)/7 if n<k else 1-QQ(3)/(7*2**(n-k));assert got==expected;checks.append([n,k,str(got)])
out['building']={'changed_depth':6,'last_unit_representatives':len(reps),'cylinder_checks':checks,'proof_scope':'Unique invariant Borel probability under literal three generators; no invariant normal L-infinity state; compact tightness allows weak singular limit.'};save();print('building PASS',flush=True)
# Q8 verify every tailored metric, averaged metric and retained section; second exterior computed by compound matrices.
p=load('campaign-code/theory424/integral-history/q8-integral-projection-v1.json');cp=load('campaign-code/theory424/integral-history/q8-complementary-source-v1.json');q=load('campaign-code/theory425/integral-history/q8-exterior-metric-v1.json');P=matrix(ZZ,p['projection_numerator']);rho={int(k):matrix(ZZ,v).inverse().T for k,v in load('campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json')['right_representation'].items()}
vol=vector(ZZ,[P.matrix_from_columns(cols).det()for cols in combinations(range(8),4)]);assert list(vol)==q['orientation_cochain'] and gcd(vol)==1
for choice,rec in zip(cp['changed_retained_splitting'],q['choices']):
 E=matrix(ZZ,choice['inclusion']);G=matrix(ZZ,rec['ambient_integral_metric']);H=matrix(ZZ,rec['Q8_averaged_metric']);proj=E*P;assert P*E==1 and G.det()==1 and G.is_positive_definite() and E.T*G*E==1 and proj.T*G==G*proj;assert H==sum((r.T*G*r for r in rho.values()),zero_matrix(QQ,8)) and H.is_positive_definite() and proj.T*H==H*proj and all(r.T*H*r==H for r in rho.values())
 assert sum(vol[i]*E.matrix_from_rows(rows).det()for i,rows in enumerate(combinations(range(8),4)))==1
out['Q8']={'retained_choices':3,'primitive_exterior_orientation':True,'unimodular_and_averaged_metrics':True,'authority':'Exact lattice torus cohomology realization; original 4-cell/classifying map absent.'};save();print('Q8 PASS',flush=True)
# Different method for new mixed degree6 independence: single good prime specialization.
prime=next(p for p in prime_range(101,2000)if p%3==1 and power_mod(3,(p-1)//3,p)==1);F=GF(prime);z=next(a for a in F if a!=1 and a*a+a+1==0);c=next(a for a in F if a**3==3);R=PolynomialRing(QQ,names=('z','c'));zz,cc=R.gens();evalcoef=lambda s:sum(F(v.numerator())/F(v.denominator())*z**e[0]*c**e[1] for e,v in R(s).dict().items())
with gzip.open('campaign-code/theory423/geometry/mixed-degree5-exact-kernel-v2.jsonl.gz','rt')as handle:data=[a for line in handle if (a:=json.loads(line))['block']in [0,1,2,3,64,65]]
cols=[];parents=[];key_seen={}
def find(i):
 while parents[i]!=i:parents[i]=parents[parents[i]];i=parents[i]
 return i
def join(i,j):
 i,j=find(i),find(j)
 if i!=j:parents[j]=i
for block in data:
 for relation in block['kernel_basis']:
  for var in range(16):
   terms={}
   for term in relation:
    key=(term['relation_index'],tuple(sorted([var,term['multiplier_variable']])));terms[key]=terms.get(key,F(0))+evalcoef(term['coefficient'])
   terms={key:v for key,v in terms.items()if v};i=len(cols);cols.append(terms);parents.append(i)
   for key in terms:
    if key in key_seen:join(i,key_seen[key])
    else:key_seen[key]=i
components=defaultdict(list)
for i in range(len(cols)):components[find(i)].append(i)
ranks=[]
for members in components.values():
 keys={key for j in members for key in cols[j]};index={k:i for i,k in enumerate(sorted(keys))};M=matrix(F,len(members),len(keys),{(i,index[key]):v for i,j in enumerate(members)for key,v in cols[j].items()});rank=M.rank();assert rank==len(members);ranks.append(rank)
assert len(cols)==7072
out['mixed']={'prime':prime,'specialized_zeta':int(z),'specialized_cuberoot3':int(c),'columns':len(cols),'full_independent_modular_rank':sum(ranks),'components':len(components),'guard':'Independence of these 7072 multiples over characteristic0 follows; no remaining9030-generator/full Betti conclusion.'};save();print('mixed PASS',flush=True)
# Boundary output: exact Hilbert polynomial independently recomputed from the displayed equations and compare saturation.
R=PolynomialRing(QQ,6,'x');checks=[]
for row in load('campaign-code/theory425/geometry/cubic-boundary-output-v1.json')['rows']:
 I=R.ideal(list(map(R,row['limit_quadrics'])));sat=I.saturation(R.ideal(R.gens()))[0];hp=sat.hilbert_polynomial();assert str(hp)==row['Hilbert_polynomial'] and sat.dimension()-1==2;checks.append({'Hilbert_polynomial':str(hp),'projective_dimension':2})
out['cubic']={'three_boundary_schemes':checks,'proof_inspection':'Row normalization and division by e after primitive constant-kernel row operations preserves generic row span, increases saturation, and full rank reduction proves DVR saturation. No full-family ideal flatness inferred.'};save();print('cubic PASS',flush=True)

# New supports: verify square and degree directly, then compare the complete retained line census.
g=load('campaign-code/theory408/root/marking/integral-gluing-output-v1.json');short=load('campaign-code/theory408/root/marking/short-divisor-output-v1.json');orb=load('campaign-code/theory422/geometry/catalog-orbit-class-producers-v1.json')
N=matrix(QQ,g['primitive_NS_original22']);G=matrix(QQ,g['primitive_NS_Gram']);h=vector(QQ,[0]*20+[1,1]);hh=N.solve_left(h);lines=list(matrix(QQ,g['branch_lines_original22']).rows())+[vector(QQ,[0]*20+[1,0])];lines += [h-a for a in list(lines)];ln=[N.solve_left(a)for a in lines];reducible={tuple(a+b)for a,b in combinations(ln,2)if a*G*b==1};vectors=[vector(QQ,a['class_vector'])for a in orb['new_class_rows']]
assert len(reducible)==30 and len(vectors)==132 and all(v*G*v==-2 and v*G*hh==2 and tuple(v)not in reducible for v in vectors)
out['supports']={'rows':132,'distinct_classes':len({tuple(v)for v in vectors}),'direct_square_and_degree':[-2,2],'excluded_line_pairs':30,'proof':'RR + ample positive degree gives effectivity. Degree2 reducible effective divisor is a pair of degree1 lines or double line; double line has square-8. Irreducible negative-square support is unique, because distinct effective linearly equivalent divisors have nonnegative intersection.','guards':'Complete12-line enumeration is retained input. No explicit equations/places, moving products or full144 action.'};save();print('supports PASS',flush=True)
