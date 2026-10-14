from sage.all import *
from pathlib import Path
import json,time,sys
sys.path.insert(0,'campaign-code/theory409/root/marking')
from tower_polynomial_v1 import divide,det3
D=Path(__file__).parent;OLD=Path('campaign-code/theory409/root/marking');t0=time.time()
cat=json.load(open('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json'))['curves']
base=json.load(open(OLD/'second-field-output-v1.json'));old=json.load(open(OLD/'second-conic-inverse-output-v6.json'))
Q=PolynomialRing(QQ,'x');Kb=NumberField(Q(base['Kpoly']),'k');k=Kb.gen();T=PolynomialRing(Kb,'rr');rr=T.gen();K=T.quotient(rr**3-3,'r');r=K.gen()
env0=dict(k=K(k),r=r)
gB=sage_eval(old['g_in_absolute'],locals=env0);cB=sage_eval(old['c_in_absolute'],locals=env0);z12=sage_eval(old['base_generator_in_absolute'],locals=env0)
root=next(x for x in json.load(open(D/'common-conic-embedding-output-v1.json'))['linear_roots']if x['root_index']==2)
gA=K(sage_eval(root['exact'],locals=dict(k=k)));cA=-sage_eval(cat[24]['field']['c_equation'],locals=dict(g=gA,c=K(0)))
assert Q(cat[24]['field']['g_polynomial'].replace('w','x'))(gA)==0
R=PolynomialRing(K,names=('t','u','z','y'),order='degrevlex');t,u,z,y=R.gens();P=t*z*(t*t-z*z)*(t*t-4*z*z);F=y**6+u**6-P
ii=z12**3;zz3=z12**4
def period(q,B):
 H,rem=divide(F-y**6+B**2,q);assert rem==0
 return -6*det3([[f.derivative(a)for a in [t,u,z]]for f in[q,H,B]])
rring=PolynomialRing(QQ,names=('T','Z'),order='degrevlex');tt,zz=rring.gens();pp=tt*zz*(tt*tt-zz*zz)*(tt*tt-4*zz*zz);JJ=rring.ideal(pp.derivative(tt),pp.derivative(zz));hh=pp.derivative(tt,tt)*pp.derivative(zz,zz)-pp.derivative(tt,zz)**2;hb=JJ.reduce(hh);mon=hb.monomials()[0];hc=hb.monomial_coefficient(mon);rho=[JJ.reduce(tt**j*zz**(8-j)).monomial_coefficient(mon)/hc for j in range(9)]
def res(f):return sum((a*rho[e[0]]for e,a in f.dict().items()if e[1]==4 and e[3]==0),K(0))
def mons(d):return[t**a*u**b*z**(d-a-b)for b in range(d+1)for a in range(d-b+1)]
full=json.load(open(OLD/'integral-cycle-catalog-v1.json'))['generators'];targets=json.load(open(OLD/'retained-target-integral-recipes-v1.json'))['targets']
ids=list(range(24,36))+list(range(48,60))+list(range(96,174));A=matrix(QQ,[full[i]['NS_coordinates']for i in ids]);recipes=[]
for target in targets:
 v=vector(QQ,target['NS_coordinates']);coef=A.solve_left(v);assert coef*A==v;recipes.append({i:c for i,c in zip(ids,coef)if c})
cache={}
for idx in sorted(set().union(*[set(q)for q in recipes])):
 if idx<96:
  g,c=(gA,cA)if idx<36 else(gB,cB)
  env=dict(g=g,c=c,ii=ii,zz3=zz3,rt2=z12+1/z12,t=t,u=u,z=z,V=y**3)
  q=sage_eval(cat[idx]['ideal_generators'][0],locals=env);B=y**3-sage_eval(cat[idx]['ideal_generators'][1],locals=env)
 else:
  assert 96<=idx<102
  env=dict(i=ii,zeta3=zz3,cube_root_3=r,t=t,u=u,z=z,V=y**3)
  q=sage_eval(full[idx]['ideal_generators'][0],locals=env);B=y**3-sage_eval(full[idx]['ideal_generators'][1],locals=env)
 cache[idx]=period(q,B);print('period',idx,time.time()-t0,flush=True)
for n,(target,recipe)in enumerate(zip(targets,recipes)):
 Pd=sum(c*cache[i]for i,c in recipe.items());q2=mons(2);q4=mons(4);M=matrix(K,[[res(Pd*a*b)for a in q2]for b in q4]);ker=M.right_kernel().basis_matrix();assert ker.nrows()==1
 quad=sum(ker[0,j]*q2[j]for j in range(6));quad/=quad.leading_coefficient();print('target',n,'quad',time.time()-t0,flush=True)
 out=dict(schema='Theory410RetainedTargetInverse-v1',status='QUADRATIC-RECOVERED',automatic_promotions=0,field_polynomial=base['Kpoly'],field_degree=192,field_tower_relation='r^3-3',field_tower_base='k',embedding='Exact shared409 secondconic place with certified firstfamilyroot2; r positive real cube root3; z12 positive exp(pi*i/6)',target_index=n,original22=target['original22'],NS_coordinates=target['NS_coordinates'],recipe=[dict(id=full[i]['id'],coefficient=str(c))for i,c in recipe.items()],quadratic=str(quad),period_polynomial=str(Pd),quadratic_kernel_dimension=1,quadratic_matrix_rank=int(M.rank()),elapsed_seconds=time.time()-t0,guard='Quadratic kernel alone is not a cycle equation; sheet,containment,smoothness and fullmarkedperiod checks remain.')
 (D/f'retained-target-{n}-inverse-output-v2.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS both target quadratics',time.time()-t0,flush=True)
