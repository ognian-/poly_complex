from sage.all import *
from pathlib import Path
from hashlib import sha256
from itertools import permutations
import json,time
ROOT=Path('campaign-code/theory409');OUT=ROOT/'review-geometry';D=ROOT/'root/marking'; t0=time.time()
read=lambda p:json.loads(Path(p).read_text())
M=lambda x:matrix(QQ,x)
checks={}
def done(key,value=True):
 checks[key]=value;print(key,str(value)[:250],round(time.time()-t0,2),flush=True)
def pin(p):p=Path(p);return dict(path=str(p),sha256=sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size)
inp=read(D/'second-conic-inverse-output-v6.json');actual=read(D/'second-conic-actual-output-v2.json');cat=read('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json')['curves'];catalog=read(D/'integral-cycle-catalog-v1.json')
PX=PolynomialRing(QQ,'x');pol=PX(actual['field_polynomial']);assert pol.is_irreducible();Kb=NumberField(pol,'k');k=Kb.gen()
# Any root of X^3-3 has rational degree3; a degree64 field cannot contain it.
assert pol.degree()==64 and gcd(pol.degree(),3)==1
Q=PolynomialRing(Kb,'r0');r0=Q.gen();K=Q.quotient(r0**3-3,'r');r=K.gen()
R=PolynomialRing(K,names=('t','u','z','y'),order='lex');t,u,z,y=R.gens();env=dict(k=K(k),r=r,t=t,u=u,z=z,y=y)
g=sage_eval(inp['g_in_absolute'],locals=env);c=sage_eval(inp['c_in_absolute'],locals=env);z12=sage_eval(inp['base_generator_in_absolute'],locals=env)
assert z12**4-z12**2+1==0 and z12**6==-1 and c**3==g**2 and r**3==3
# Independently bind the degree64 primitive root to the prescribed g,zeta12 place.
base=read(D/'second-field-output-v1.json');Z=CyclotomicField(12,'zz');zz=Z.gen();GP=PolynomialRing(Z,'G');G=GP.gen();gf=sage_eval(base['g_factor'],locals=dict(G=G,z12=zz));L=Z.extension(gf,'G');AA=L.absolute_field('k');toL,fromL=AA.structure();assert AA.polynomial()==pol
zB=Kb(sage_eval(base['z12'],locals=dict(k=k)));gB=Kb(sage_eval(base['g'],locals=dict(k=k)));assert K(zB)==z12 and K(gB)==g
Qw=PolynomialRing(QQ,'w');gp=Qw(cat[48]['field']['g_polynomial']);ga=QQbar.polynomial_root(gp,CIF(RIF('-2.236','-2.235'),RIF('-0.170','-0.169')));cb=ComplexBallField(1024);za=QQbar.zeta(12)
kball=sum((sum((cb(v)*cb(za)**i for i,v in enumerate(a.list())),cb(0))*cb(ga)**j for j,a in enumerate(toL(AA.gen()).list())),cb(0))
def embedB(a):return sum((cb(v)*kball**j for j,v in enumerate(a.list())),cb(0))
def embed(a):return sum((embedB(v)*cb(QQbar(3)**(QQ(1)/3))**j for j,v in enumerate(K(a).list())),cb(0))
assert (embed(g)-cb(ga)).contains_zero();assert (embed(z12)-cb(za)).contains_zero();assert (embed(c)-cb((ga**2)**(QQ(1)/3))).contains_zero()
assert all(not (embed(c)-cb((ga**2)**(QQ(1)/3)*QQbar.zeta(3)**j)).contains_zero()for j in [1,2])
done('field_degree_and_complex_place',192)
P=t*z*(t*t-z*z)*(t*t-4*z*z);F=y**6+u**6-P
# Independent lexicographic sparse division; no producer code imported.
def quotient(f,q):
 fd={tuple(e):a for e,a in f.dict().items()};qd={tuple(e):a for e,a in q.dict().items()};lead=max(qd);lc=qd[lead];out={};rem={}
 while fd:
  e=max(fd);a=fd[e]
  if all(e[i]>=lead[i] for i in range(4)):
   s=tuple(e[i]-lead[i] for i in range(4));b=a/lc;out[s]=out.get(s,K(0))+b
   for j,v in qd.items():
    ee=tuple(s[i]+j[i] for i in range(4));fd[ee]=fd.get(ee,K(0))-b*v
    if fd[ee]==0:del fd[ee]
  else:rem[e]=fd.pop(e)
 ans=R(out);tail=R(rem);assert f==ans*q+tail
 return ans,tail
def determinant(A):
 out=R(0)
 for perm in permutations(range(4)):
  sg=(-1)**sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))
  out+=sg*prod(A[i][perm[i]] for i in range(4))
 return out
def period(q,B):
 H,rem=quotient(u**6-P+B**2,q);assert rem==0
 fs=[q,H,y**3-B,y**3+B]
 det=determinant([[f.derivative(v)for v in [t,u,z,y]]for f in fs])
 assert all(e[3]==2 for e in det.dict())
 return R({(e[0],e[1],e[2],0):v for e,v in det.dict().items()})
# Binary degree8 Jacobian functional obtained as a nullspace of the eight
# derivative relations, independently of the producer's Groebner/Hessian recipe.
B2=PolynomialRing(QQ,names=('a','b'));a,b=B2.gens();pp=a*b*(a*a-b*b)*(a*a-4*b*b);basis=[a**j*b**(8-j)for j in range(9)]
rels=[d*a**j*b**(3-j)for d in [pp.derivative(a),pp.derivative(b)]for j in range(4)]
A=matrix(QQ,[[f.monomial_coefficient(m)for m in basis]for f in rels]);assert A.rank()==8;rho=A.right_kernel().basis()[0]
def residual(f):return sum((v*rho[e[0]] for e,v in f.dict().items() if e[1]==4 and e[3]==0),K(0))
def mons(d):return [t**a*u**b*z**(d-a-b)for a in range(d+1)for b in range(d-a+1)]
env2=dict(env,g=g,c=c,ii=z12**3,zz3=z12**4,rt2=z12+1/z12,V=y**3)
parts=[]
for idx in [49,52]:
 q=sage_eval(cat[idx]['ideal_generators'][0],locals=env2);BB=y**3-sage_eval(cat[idx]['ideal_generators'][1],locals=env2);parts.append(period(q,BB)/2)
for j,sg in [(1,-1),(2,1)]:
 q=-z12**(4*j)/r**2*u*u-t*z;BB=-z12**3*z12**(8*j)/r*u*(t*t+2*z*z);parts.append(sg*period(q,BB)/2)
pd=sum(parts,R(0));q=sage_eval(actual['quad'],locals=env);B=sage_eval(actual['sheet_polynomial'],locals=env);pn=period(q,B)
assert quotient(P-u**6-B**2,q)[1]==0
assert matrix(K,[[q.derivative(v,w)/2 for w in [t,u,z]]for v in [t,u,z]]).det()!=0
pairs=[residual((pn-pd)*m)for m in mons(6)];assert all(v==0 for v in pairs)
assert any(residual((-pn-pd)*m)!=0 for m in mons(6))
qpair=matrix(K,[[residual(pd*x*y)for y in mons(2)]for x in mons(4)]);bpair=matrix(K,[[residual(pd*x*y)for y in mons(3)]for x in mons(3)])
assert qpair.rank()==5 and bpair.rank()==6
assert all(residual(pd*q*m)==0 for m in mons(4));assert all(residual(pd*B*m)==0 for m in mons(3))
done('inverse_equations_independent_residue_and_opposite_sheet',dict(quadratic_rank=5,cubic_rank=6,all28_degree6_tests=True))
glu=read('campaign-code/theory408/root/marking/integral-gluing-output-v1.json');old=read('campaign-code/theory407/root/marking/compact-original-marking-data-v1.json');N=M(glu['primitive_NS_original22']);U=M(glu['integral_basis_original22']);Gram=M(old['original22_Gram']);K16=M(old['K16_basis_original20']);h=vector(QQ,[0]*20+[1,1]);tau=M(glu['tauplus_conic_original22']);lookup={}
for cc in cat:
 if cc['field']['g_polynomial']==cat[48]['field']['g_polynomial'] and cc['word']['h']==0:
  lookup[(cc['field']['g_root_index'],cc['word']['g'],cc['word']['sigma'])]=vector(QQ,list(vector(QQ,cc['original16'])*K16)+[0,0])+h
seed=(lookup[0,0,1]+lookup[0,1,1]-tau[4]+tau[5])/2
assert seed==vector(QQ,actual['original22']);assert seed*Gram*seed==-2 and seed*Gram*h==2;assert all(v in ZZ for v in seed*U.inverse())
new=catalog['generators'][-12:];orbit=read(D/'second-conic-orbit-output-v2.json')['orbit']
for j,rec in enumerate(orbit):
 aa=rec['g'];bb=rec['sigma'];v=(lookup[0,aa,(1+bb)%3]+lookup[0,(aa+1)%4,(1+bb)%3]+(-1)**aa*(-tau[3+(1+bb)%3]+tau[3+(2+bb)%3]))/2
 assert v==vector(QQ,rec['original22'])==vector(QQ,new[j]['original22'])
 assert N.solve_left(v)==vector(QQ,new[j]['NS_coordinates'])
 inv=[(-1)**aa*t,z12**(-3*aa-4*bb)*u,z,z12**(3*aa)*y**3]
 # Validate the serialized equations against the literal inverse substitution.
 eenv=dict(env,i=z12**3,zeta3=z12**4,V=y**3)
 cq=sage_eval(new[j]['ideal_generators'][0],locals=eenv);ce=sage_eval(new[j]['ideal_generators'][1],locals=eenv)
 assert cq==q.subs({t:inv[0],u:inv[1]})
 assert ce==inv[3]-B.subs({t:inv[0],u:inv[1]})
 cbpoly=(y**3-ce/z12**(3*aa))
 assert quotient(P-u**6-cbpoly**2,cq)[1]==0
rows=matrix(ZZ,[x['NS_coordinates']for x in catalog['generators']]);assert rows.nrows()==174
assert rows[:162].row_module().index_in(ZZ**18)==4
assert rows.row_module()==ZZ**18
T=matrix(ZZ,catalog['basis_to_actual_generators']);assert T*rows==identity_matrix(ZZ,18)
assert seed not in (rows[:162]*N).row_module(ZZ)
done('actual_twelve_orbit_and_integral_NS',dict(prior_index=4,new_index=1,divisors=174,integer_left_inverse=True))
proddata=read('campaign-code/theory408/root/marking/polarized-product-output-v1.json');coords=read(D/'integral40-coordinate-output-v1.json');BH=M(coords['Hodge40_basis_integral134']);HH=M(old['full134_Hodge40_basis']);CH=M(proddata['actual_integral134_to_old_rational134']);original_hodge=HH*CH.inverse()
assert CH==block_diagonal_matrix(identity_matrix(QQ,2),U.tensor_product(identity_matrix(QQ,2)),U.tensor_product(identity_matrix(QQ,4)))
assert BH.row_space()==original_hodge.row_space()
# Reconstruct primitive full134 lattice from rational Hodge subspace, independently
# of the emitted saturation flag and its chosen pivot projection.
primitive=original_hodge.row_space().intersection(ZZ**134);assert BH.row_module(ZZ)==primitive
C=original_hodge[-2:];center=BH.solve_left(C);assert center[:,:38]==0 and abs(center[:,38:].det())==1
hc=N.solve_left(h);correction=vector(QQ,[8,3]+[b*a for b in hc for a in [3,4]]+[0,0]);assert correction==vector(QQ,coords['raw_algebraic_correction'])
raw=(center+matrix(QQ,[correction]*2))*BH;assert raw==M(coords['raw_W_sigmaW_integral134']) and all(a in ZZ for a in raw.list())
# Check all134 coordinates: at least one nonpivot unit cannot be Hodge,
# and a nonsaturated lattice must be detected even with identical rational span.
piv=list(BH.pivots());nonp=next(j for j in range(134)if j not in piv and vector(QQ,[int(i==j)for i in range(134)])not in BH.row_space());v=vector(QQ,[int(i==nonp)for i in range(134)]);assert all(v[i]==0 for i in piv) and v not in BH.row_space()
weak=matrix(ZZ,BH);weak[39]=2*weak[39];assert weak.change_ring(QQ).row_space()==BH.row_space() and weak.row_module().index_in(primitive)==2
recipes=read(D/'retained-target-integral-recipes-v1.json')['targets'];byid={g['id']:vector(ZZ,g['NS_coordinates'])for g in catalog['generators']}
for rec in recipes:
 v=sum((z['coefficient']*byid[z['id']]for z in rec['actual_signed_divisor_coefficients']),vector(ZZ,18));assert v==vector(ZZ,rec['NS_coordinates']);assert v*N==vector(QQ,rec['original22']);assert not rec['single_irreducible_conic_ideal']
done('full134_primitive_Hodge_membership_and_raw_corrections',dict(rank=40,saturated=True,transverse_index=1,nonpivot_hostile_coordinate=nonp,nonsaturated_hostile_index=2,retained_signed_targets=2))
paths=[D/x for x in ['second-conic-actual-output-v2.json','second-conic-inverse-output-v6.json','second-conic-orbit-output-v2.json','integral-cycle-catalog-v1.json','integral40-coordinate-output-v1.json','retained-target-integral-recipes-v1.json']]
out=dict(schema='Theory409IndependentGeometryReconstruction-v1',status='PASS',automatic_promotions=0,method='Independent lex sparse arithmetic, full4by4 determinant, binary Jacobian relation nullspace, emitted equations, independent rational Hodge lattice intersection and original22 catalog action reconstruction; no producer import or service call.',checks=checks,inputs=[pin(p)for p in paths],elapsed_seconds=time.time()-t0)
(OUT/'conic-lattice-reconstruction-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
