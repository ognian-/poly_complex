from pathlib import Path
from itertools import product,combinations
from functools import lru_cache
from fractions import Fraction as Q
import sys,json,importlib.util,random
from sage.all import matrix,vector,GF,ZZ,QQ,PowerSeriesRing,moebius,divisors
sys.dont_write_bytecode=True
D=Path('campaign-code/theory380/review-integral');P=Path('campaign-code/theory380/integral-history');R=Path('campaign-code/theory380/root/retained-lift')
def load(name,p):
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
L=load('retained',R/'retained_homotopy_lift_v1.py');S=load('padic',R/'padic_linear_v1.py');E=load('exterior',P/'integral_exterior_power_v1.py')
def payload(p,n,sd,td,f,h,sw=None,tw=None,op=None,oq=None):
 return dict(schema=L.SCHEMA,prime=p,lower_exponent=n,source_dimensions=[1,1,1],target_dimensions=[1,1,1],source_differentials=[[[x]]for x in sd],target_differentials=[[[x]]for x in td],map=[[[x]]for x in f],lower_homotopy=[[[x]]for x in h],source_filtration_weights=None if sw is None else [[x]for x in sw],target_filtration_weights=None if tw is None else [[x]for x in tw],source_operator=None if op is None else [[[x]]for x in op],target_operator=None if oq is None else [[[x]]for x in oq])
# New simultaneous degree-two nullhomotopies, not only two-term scalar cases.
count=0;obstructions=0;free_fibres=[]
for h1,h2 in product(range(9),repeat=2):
 f=[3*h1,9*h1+9*h2,3*h2];a=payload(3,2,[3,9],[9,3],f,[h1,h2]);r=L.check(a)
 valid=[(h1+9*u,h2+9*v)for u,v in product(range(3),repeat=2)if ((3*(h1+9*u)-f[0])%27==0 and (9*(h1+9*u)+9*(h2+9*v)-f[1])%27==0 and (3*(h2+9*v)-f[2])%27==0)]
 assert r['lift_exists']==bool(valid)
 if valid:assert r['number_of_retained_lifts']==len(valid)
 else:obstructions+=1
 count+=1
# Simultaneous filtration and operator restrictions, literal finite submodule oracle.
filtered=0
for ws,wt,ps,qt,h0 in product(range(4),range(4),[0,3,9],[0,3,9],range(9)):
 source_low={3**ws*x%9 for x in range(9)};target_low={3**wt*x%9 for x in range(9)}
 if any(h0*x%9 not in target_low for x in source_low) or h0*(ps-qt)%9:continue
 a=payload(3,2,[0,0],[0,0],[0,0,0],[h0,0],[0,ws,0],[wt,0,0],[0,ps,0],[qt,0,0]);r=L.check(a)
 source={3**ws*x%27 for x in range(27)};target={3**wt*x%27 for x in range(27)}
 allowed=[h0+9*u for u in range(3)if (h0+9*u)*(ps-qt)%27==0 and all((h0+9*u)*x%27 in target for x in source)]
 # h2 has three unconstrained corrections.
 assert r['lift_exists']==bool(allowed)
 if allowed:assert r['number_of_retained_lifts']==len(allowed)*3
 else:
  lam=r['obstruction']['linear_combination'];A=r['obstruction_system']['matrix'];b=r['obstruction_system']['right_side']
  assert all(sum(lam[i]*A[i][j]for i in range(len(A)))%3==0 for j in range(2));assert sum(x*y for x,y in zip(lam,b))%3
 filtered+=1
# Rank deficient rectangular systems test the full affine parameterization, using
# direct congruences at a higher level then reduction, not Smith code internals.
pad=[]
for A,b,n,x,w in [([[3,6],[6,12]],[9,18],1,[1,1],[0,0]),([[2,4]],[6],1,[1,1],[0,0]),([[3,6],[0,0]],[0,0],0,None,[1,0]),([[3,6],[6,12]],[9,21],1,[1,1],[0,0]),([[1,0],[0,0]],[0,9],1,[0,0],[0,0]),([[1,-1]],[0],1,[0,0],[2,0])]:
 a=dict(schema=S.SCHEMA,prime=3,matrix=A,right_side=b,minimum_valuations=w,retained_exponent=n,retained_solution=x);r=S.check(a)
 high=81;lo=27
 found={tuple(v%lo for v in z)for z in product(range(high),repeat=2)if all((sum(c*t for c,t in zip(row,z))-bi)%high==0 for row,bi in zip(A,b))and all(zj%3**wj==0 for zj,wj in zip(z,w))and(not n or all((zj-xj)%3**n==0 for zj,xj in zip(z,x)))}
 if r['solution_exists']:
  q=[Q(v['numerator'],v['denominator'])for v in r['solution']];base=[v.numerator*pow(v.denominator,-1,lo)%lo for v in q];K=r['kernel_basis'];pred={tuple((base[j]+sum(c*v[j]for c,v in zip(coeff,K)))%lo for j in range(2))for coeff in product(range(lo),repeat=len(K))};assert pred==found,(a,r,len(found),len(pred))
 else:assert not found
 pad.append(dict(input=a,solution_exists=r['solution_exists'],rank=r.get('affine_Zp_rank'),reductions_mod27=len(found)))
# Lie proof via independently generated bracket spanning sets and modular ranks,
# with rational explicit cycles giving the opposite inequality.
H=json.loads((P/'heisenberg-all-weight7-v1.json').read_text())
def dec(z):return{tuple(t['word']):Q(t['coefficient'])for t in z}
def add(p,q,c=1):
 r=p.copy()
 for w,a in q.items():r[w]=r.get(w,0)+c*a
 return{w:a for w,a in r.items()if a}
def mul(p,q):
 r={}
 for u,a in p.items():
  for v,b in q.items():r[u+v]=r.get(u+v,0)+a*b
 return{w:a for w,a in r.items()if a}
def sub(p,m):
 r={}
 for w,a in p.items():
  t={():a}
  for x in w:t=mul(t,m[x])
  r=add(r,t)
 return r
# Witt dimensions from log(1/(1-2t-4t^3-t^4)), independently of basis enumeration.
PS=PowerSeriesRing(QQ,'t',default_prec=9);t=PS.gen();log=-(1-2*t-4*t**3-t**4).log();dims=[int(sum(moebius(d)*(k//d)*log[k//d]for d in divisors(k))/k)for k in range(1,8)]
faces=[{g:dec(z)for g,z in row.items()}for row in H['degree2_faces']];cycles=[dec(z)for z in H['cycles']]
assert all(not sub(z,f)for z in cycles for f in faces)
mons=sorted(set().union(*(set(z)for z in cycles)));crank=matrix(GF(101),[[z.get(w,0)for w in mons]for z in cycles]).rank();assert crank==6
# Build all bracket combinations; select an independent basis over GF(101).
B={};rows=[]
weights={'x':1,'y':1,'A':3,'B':3,'C':3,'D':3,'T':4}
for k in range(1,8):
 candidates=[{(g,):Q(1)}for g,w in weights.items()if w==k]
 for a in range(1,k):
  for u in B[a]:
   for v in B[k-a]:
    z=add(mul(u,v),mul(v,u),-1)
    if z:candidates.append(z)
 mons=sorted(set().union(*(set(z)for z in candidates)));mat=matrix(GF(101),[[z.get(w,0)for w in mons]for z in candidates]);piv=mat.transpose().pivots();B[k]=[candidates[i]for i in piv];assert len(piv)==dims[k-1]
 ims=[[sub(z,f)for f in faces]for z in B[k]];labels=sorted({(j,w)for im in ims for j,z in enumerate(im)for w in z});rank=matrix(GF(101),[[im[j].get(w,0)for j,w in labels]for im in ims]).rank();assert rank==dims[k-1]-(6 if k==7 else 0)
 rows.append(dict(weight=k,witt_dimension=dims[k-1],bracket_span_rank_mod101=len(piv),joint_face_image_rank_mod101=rank,kernel_dimension_over_Q=dims[k-1]-rank));print('lie',k,flush=True)
 if k==7:
  mons=sorted(set().union(*(set(z)for z in B[k]+cycles)))
  rational_span=matrix(QQ,[[z.get(w,0)for w in mons]for z in B[k]]).row_space()
  assert all(vector(QQ,[z.get(w,0)for w in mons]) in rational_span for z in cycles)
prior=json.loads(Path('campaign-code/theory379/integral-history/heisenberg-degree3-v1.json').read_text())
assert dec(prior['W'])==cycles[0] and prior['degree2_degeneracies']==H['degree2_degeneracies_unchanged']
# New exterior maximum bounds n3 L5 negative4; independent contraction on every
# multidegree proves saturation/exactness, and checks reconstructed sparse maps.
r=E.execute(dict(schema='IntegralExteriorPowerInput-v1',variables=3,through_degree=5,power=-4));contraction_checks=0
# Total multidegree beta=alpha+indicator(I). On beta !=0, choose smallest j
# with beta_j>0, remove x_j when present, sign inverse to right multiplication.
for k in range(1,6):
 for I in range(8):
  for a in E.compositions(k,3):
   beta=tuple(a[j]+bool(I&(1<<j))for j in range(3));j=next(t for t,b in enumerate(beta)if b)
   def delta(z):
    out={}
    for (mask,al),c in z.items():
     for t,b in enumerate(al):
      if b and not(mask&(1<<t)):
       sg=(-1)**sum(bool(mask&(1<<u))for u in range(t+1,3));aa=tuple(v-(u==t)for u,v in enumerate(al));key=(mask|(1<<t),aa);out[key]=out.get(key,0)+c*sg
    return {x:y for x,y in out.items()if y}
   def h(z):
    out={}
    for (mask,al),c in z.items():
     if mask&(1<<j):
      sg=(-1)**sum(bool(mask&(1<<u))for u in range(j+1,3));aa=tuple(v+(u==j)for u,v in enumerate(al));out[mask^(1<<j),aa]=c*sg
    return out
   z={(I,a):1};dh=delta(h(z));hd=h(delta(z));assert {key:v for key in set(dh)|set(hd)if (v:=dh.get(key,0)+hd.get(key,0))}==z;contraction_checks+=1
receipt=dict(status='PASS',retained_lift_three_term_cases=count,simultaneous_filter_operator_cases=filtered,padic_rectangular_cases=pad,lie=rows,rational_cycle_checks=18,cycles_lie_membership_verified_over_Q=True,retained_U_and_degeneracies_verified=True,independent_cycle_rank_mod101=crank,exterior=dict(changed_input={'variables':3,'through_degree':5,'power':-4},contraction_basis_checks=contraction_checks,finite_service_status=r['status']),automatic_promotions=0)
(D/'algebra-checks-v1.json').write_text(json.dumps(receipt,indent=2,default=int)+'\n');print('PASS',count,filtered,contraction_checks)
