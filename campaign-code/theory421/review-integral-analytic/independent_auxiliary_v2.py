from sage.all import *
from pathlib import Path
from collections import defaultdict
import json,gzip,importlib.util
D=Path(__file__).parent; checks=[]
def add(name,**kw):checks.append(dict(name=name,status='PASS',**kw));print('PASS',name,flush=True)
def load(p):return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
# NS relation disks reconstructed as full group-ring telescopes, not finite quotients.
z=load('campaign-code/theory419/root/marking/ns-cellular-prym-matrices-v1.json.gz');J=matrix(ZZ,z['cover']['intersection']);x=load('campaign-code/theory421/integral-history/ns-braid-chains-v1.json');T=matrix(ZZ,x['symplectic_basis_rows']); assert abs(T.det())==1 and T*J*T.T==block_diagonal_matrix(*[matrix(ZZ,[[0,1],[-1,0]])for _ in range(49)])
def mult(a,b):return (a[0]+b[0]+vector(ZZ,a[1])*J*vector(ZZ,b[1]),tuple(vector(ZZ,a[1])+vector(ZZ,b[1])))
def inverse(a):return(-a[0],tuple(-v for v in a[1]))
zero=(0,tuple([0]*98));sigma=(1,zero[1])
for row in x['handle_relations']:
 h=row['handle']; gs=[sigma,(0,tuple(T[2*h])),(0,tuple(T[2*h+1]))];cur=zero;terms=[]
 for l in row['word']:
  g=gs[abs(l)-1]
  if l>0:terms.append((abs(l)-1,cur,1));cur=mult(cur,g)
  else:cur=mult(cur,inverse(g));terms.append((abs(l)-1,cur,-1))
 assert cur==zero
 assert terms==[(i,(g[0],tuple(g[1])),a)for i,g,a in row['Fox_terms']]
 bd=defaultdict(int)
 for i,c,a in terms:bd[mult(c,gs[i])]+=a;bd[c]-=a
 assert not any(bd.values())
add('NS-all49-integral-SCR-Fox-relations',full_basis_det=int(T.det()),original_tethers_supplied=False)
# Actual marked elliptic points rebuilt using the defining group law.
E=EllipticCurve(QQbar,[-1,0]);i=QQbar.zeta(4);xp=1+QQbar(2).sqrt();P=E(xp,-(xp**3-xp).sqrt());Q=E(-xp,i*P[1]);assert P[1].real()<0 and 2*P==E(1,0) and 2*Q==E(-1,0)
x3=(1+2*QQbar(3).sqrt()/3).sqrt();Q3=E(x3,(x3**3-x3).sqrt());assert 3*Q3==E(0);Q3.set_order(3);phi=E.isogeny(Q3);F=phi.codomain();R=-phi(P);S=phi(Q)
z=load('campaign-code/theory421/integral-history/central-marked-four-torsion-v1.json');pts=[]
for row in z['marked_kernel']:
 a,b,c,d=map(QQ,row['period_coordinates']);U=int(4*a)*R+int(4*b)*S;V=int(4*c)*R+int(4*d)*S
 assert next(k for k in [1,2,4]if k*U==F(0)and k*V==F(0))==row['order'];pts.append((U,V))
assert len(set(pts))==8 and all((U+X,V+Y)in pts for U,V in pts for X,Y in pts)
add('CM-marked8-kernel',orders=sorted(next(k for k in [1,2,4]if k*U==F(0)and k*V==F(0))for U,V in pts),quarter_period_orientation='negative y, positive real Abel direction',surface_equations_supplied=False)
# Clock rank obstruction independently from saved 418 source operands and 421 witness.
def imp(name,p):
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
head=imp('head421review','campaign-code/theory416/analytic/quantum_haar_v1.py');pi,G,_,_=head.head();K=G.base_ring();old=load('campaign-code/theory418/analytic/clock-rescaling-output-v1.json');v=vector(K,old['witness_v']);w=vector(K,old['witness_w']);J=matrix(K,81,lambda a,b:pi[b])+QQ(old['epsilon'])*v.column()*w.row();R=diagonal_matrix(K,[4]*40+[1]*41);x=load('campaign-code/theory421/analytic/clock-target-kernel-output-v1.json');z=vector(K,x['exact_kernel_vector']);assert J*z==0 and J*R*z!=0;assert J.rank()==2 and J.stack(J*R).rank()==3
add('clock-arbitrary-target-operator-obstruction',rank_J=2,stacked_rank=3,clock_zero_excluded=True)
# A5 sign independently: local Hensel root is sqrt(-2), never sqrt(2).
x=load('campaign-code/theory421/geometry/target-O-action-output-v1.json')
for row in x['A5']['changed_precisions']:
 n=3**row['precision']; k=ZZ(row['sqrt_minus2']);assert (k*k+2)%n==0 and k%3==1
 B=matrix(Zmod(n),row['B']);sig=(B-1)/2;assert B*B==-3 and sig*sig+sig+1==0
assert all(v*v%3!=2 for v in range(3))
add('A5-sqrt-minus2-sign-check',precisions=[5,8,12],sqrt2_hostile_rejected=True,scope='peer algebra only; global geometry review owns full integral map theorem')
# de Rham monomial cohomology independent tensor-complex construction for changed t truncation.
K=GF(3)
def onevar(n):
 # differential relation n*x^(n-1) dx=0
 m=n if n%3==0 else n-1;d=matrix(K,m,n)
 for j in range(1,n):d[j-1,j]=j
 return d
for nt in [6,12]:
 dt,de=onevar(nt),onevar(10);d0=dt.tensor_product(identity_matrix(K,10)).stack(identity_matrix(K,nt).tensor_product(de));d1=(-identity_matrix(K,nt).tensor_product(de)).augment(dt.tensor_product(identity_matrix(K,9)))
 assert d1*d0==0;h0=d0.ncols()-d0.rank();h1=d0.nrows()-d0.rank()-d1.rank();h2=d1.nrows()-d1.rank();assert [h0,h1,h2]==[4*nt//3,7*nt//3,3*nt//3]
add('ordinary-singular-deRham-independent-tensor-complex',changed_t_truncations=[6,12],module_ranks=[4,7,3],positive_Witt_inference=False)
# Fresh Gamma-tail request and hostiles. This is extra API qualification, not the main mathematical proof.
gem=imp('gem421review','campaign-code/theory421/analytic/gem_stopping_v1.py');req=dict(schema='Theory421GEMTailRequest-v1',receiver='original-Gamma-GEM-external-iid',u='7/3',moment='2/5',tail_threshold='1/7',error_budget='1/2000');r=gem.certificate(req);assert QQ(r['tail_probability_upper'])<=QQ(1)/2000
for ch in [dict(moment='3/4'),dict(u='17'),dict(receiver='finite-observed-posterior')]:
 try:gem.certificate(dict(req,**ch))
 except ValueError:pass
 else:raise AssertionError
add('GEM-new-call-and-guard-hostiles',terms=r['terms'],hostiles=3)
(D/'independent-auxiliary-v2.json').write_text(json.dumps(dict(schema='Theory421IntegralAnalyticAuxiliaryReview-v1',status='PASS',checks=checks,automatic_promotions=0),indent=2,default=int)+'\n')
