from pathlib import Path
from fractions import Fraction as Q
from math import comb
from hashlib import sha256
import sys,json,itertools
O=Path(__file__).resolve().parents[1];sys.path.insert(0,str(O));import graph_chow_v1 as g
import sympy as s
checks=[]
def check(name,x,scope):
 assert x,name;checks.append(dict(name=name,status='PASS',scope=scope))
P=[g.pair_projector(i)for i in range(5)];E=[[g.matrix_unit(i,j)for j in range(5)]for i in range(5)];R=[[g.cm_matrix_unit(i,j)for j in range(5)]for i in range(5)]
for i in range(5):
 for j in range(5):check(f'orthogonal-projectors.{i}.{j}',g.multiply(P[i],P[j])==(P[i]if i==j else{}),'Exact Q[mu3^5/diagonal] identity; does not prove sum=pi3')
for i,j,k,l in itertools.product(range(5),repeat=4):
 check(f'matrix-units.{i}.{j}.{k}.{l}',g.multiply(E[i][j],E[k][l])==(E[i][l]if j==k else{}),'Full5x5 graph matrix unit relation')
for i,j,k in itertools.product(range(5),repeat=3):
 check(f'CM-compatibility.{i}.{j}.{k}',g.multiply(R[i][j],E[j][k])==R[i][k] and g.multiply(E[i][j],R[j][k])==R[i][k],'Exact coherent CM graph multiplication')
for i in range(5):check(f'CM-polynomial.{i}',g.add(g.add(g.multiply(R[i][i],R[i][i]),R[i][i]),P[i])=={},'Exact R^2+R+P=0 without Betti-to-Chow cast')
for i in range(5):check(f'Galois-invariant-pair.{i}',{((tuple((-v)%3 for v in h)),p):c for(h,p),c in P[i].items()}==P[i],'Rational coefficient cycles invariant under basefield zeta conjugation')
chars=[a for a in itertools.product((1,2),repeat=5)if sum(a)%3==0];check('actual-complex-character-count',len(chars)==10,'Imported primitive character theorem, new projector application')
for i in range(5):
 a=(1,)*i+(2,)+(1,)*(4-i);neg=tuple((-v)%3 for v in a);check(f'pair-character-support.{i}',a in chars and neg in chars,'Two actual compact character lines per rational projector')
# Fourier coefficients of the5-pair sum differ fromidentity in group algebra.
full={}
for p in P:full=g.add(full,p)
check('no-universal-group-algebra-sum-cast',full!=g.singleton(g.IDENT),'Actual carrier finite-dimensional motive is required to kill complement')
check('denominator81-retained',any(v.denominator==81 for v in P[0].values()),'No integral or Z_(3) Fourier projector cast')
# General finite Hermite kernel, checked at small N; general proof supplied.
x=s.Symbol('x')
for n in range(1,7):
 p=s.expand(sum(comb(2*n-1,k)*x**k*(1-x)**(2*n-1-k)for k in range(n,2*n)))
 check(f'hermite-mod-x.{n}',s.rem(p,x**n,x)==0,'Finite exact polynomial identity')
 check(f'hermite-mod-1-x.{n}',s.rem(p-1,(1-x)**n,x)==0,'Finite exact polynomial identity')
 check(f'hermite-idempotence.{n}',s.rem(p*p-p,(x*(1-x))**n,x)==0,'Idempotence under (A^2-A)^N=0')
# Actual Fermat line stabilizer, distinct from fullorder81 group.
H=[r for r in g.G if r[0]==r[1]and r[2]==r[3]];check('actual-line-stabilizer-nine',len(H)==9,'L:Z0+Z1=Z2+Z3=Z4=0; independent diagonal phases')
check('full-group-does-not-lift-line-blowup',g.rho(0)not in H,'A coordinate0 rotation fails preservation of L')
# Reynolds average can fail idempotence although all realizations agree.
eps=s.Symbol('eps');z=s.Symbol('z');e=s.Matrix([[1-eps**2,eps],[eps,eps**2]])
def trunc(M):return M.applyfunc(lambda v:s.rem(s.expand(v),eps**3,eps))
check('nilpotent-projector-fixture',trunc(e*e)==e,'Q(zeta)[eps]/eps^3 exact fixture')
A=s.diag(1-eps**2,eps**2);defect=trunc(A*A-A)
check('reynolds-average-not-idempotent',defect!=s.zeros(2)and trunc(defect*defect)==s.zeros(2),'Threeconjugates by diag(1,zeta) have averageA; realization eps=0 agrees')
fixed=trunc(3*A*A-2*A*A*A);check('hermite-repairs-reynolds-fixture',fixed==s.diag(1,0),'N2 finite correction')
# Char3 invariant complement hostile.
p=3;N=s.Matrix([[0,1],[0,0]]);u=s.eye(2)+N
check('characteristic-three-Maschkefailure',u**3==s.eye(2)+3*N,'Mod3 cyclic action: invariant line span(e1) has no invariant complementary line since N(a,b)=(b,0)')
# Exact orientation selector in coefficient extension Q(zeta).
y=s.Symbol('y');plus=s.expand((y-z*z)/(z-z*z));minus=s.expand((y-z)/(z*z-z))
check('pair-orientation-selectors',s.simplify(plus+minus)==1,'A and B two CM graph generators; two opposite tensor orientations isolated after scalar extension')
check('middle-four-factor-rank',comb(4,2)*5**4==3750,'Written balanced-tensor proof, count not computational Chow group')
a=[[Q(0)for j in range(5)]for i in range(5)];b=[r[:]for r in a];a[2][4]=Q(2,7);b[1][3]=Q(-3,5);c=g.matrix_correspondence(a,b)
check('actual-graph-formula-constructor',c['basefield']=='Q(zeta3)'and c['terms']and not c['search_native'],'Supplied coefficient tuple converted to literal pi3-sandwiched graph cycle')
try:g.tensor_cycle([(0,1),(1,3)],[(a,b),(a,b)]);bad=False
except ValueError:bad=True
check('duplicate-tensor-slot-rejected',bad,'Full disjoint tensor slots retained')
out=O/'checks/exact-receipt-v1.json';assert not out.exists();out.write_text(json.dumps(dict(schema='Theory364GeometryExactReceipt-v1',status='PASS',checks=checks,check_count=len(checks),old_local_proofs_replayed=False,proof_families=3,native_checker_calls=0,automatic_promotions=0,analytic_geometric_foundations_formalized=False),sort_keys=True,indent=2)+'\n');print('PASS',len(checks),'new exact identities/controls',flush=True)
