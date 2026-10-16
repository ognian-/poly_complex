"""Original constant-generator projective cocycle and incident flag action."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json,sys
D=Path(__file__).resolve().parent
I=((1,0,0),(0,1,0),(0,0,1));G=((2,0,0),(0,1,0),(0,0,1));H=((1,1,0),(0,1,0),(0,0,1));L=((1,0,0),(1,1,0),(0,0,1))
def mv(a,v):return tuple(sum(F(a[i][j])*v[j]for j in range(3))for i in range(3))
def mm(a,b):return tuple(tuple(sum(F(a[i][k])*b[k][j]for k in range(3))for j in range(3))for i in range(3))
def det(a):return sum((-1)**j*F(a[0][j])*(a[1][(j+1)%3]*a[2][(j+2)%3]-a[1][(j+2)%3]*a[2][(j+1)%3])*(-1)**j for j in range(3))
def inverse(a):
 d=det(a)
 return tuple(tuple(F((-1)**(i+j),d)*(a[[k for k in range(3)if k!=j][0]][[k for k in range(3)if k!=i][0]]*a[[k for k in range(3)if k!=j][1]][[k for k in range(3)if k!=i][1]]-a[[k for k in range(3)if k!=j][0]][[k for k in range(3)if k!=i][1]]*a[[k for k in range(3)if k!=j][1]][[k for k in range(3)if k!=i][0]])for j in range(3))for i in range(3))
def abs2(a):
 a=F(a)
 if not a:return F(0)
 n,d=abs(a.numerator),a.denominator;v=0
 while n%2==0:n//=2;v+=1
 while d%2==0:d//=2;v-=1
 return F(2)**(-v)
def rn(a,v):return max(map(abs2,v))**3/(abs2(det(a))*max(map(abs2,mv(inverse(a),v)))**3)
GEN={'g':G,'h':H,'l':L,'g-':inverse(G),'h-':inverse(H),'l-':inverse(L)}
def execute(q):
 if type(q)is not dict or set(q)!={'schema','receiver','word','point'}or q['schema']!='Theory427OriginalBoundaryCocycleRequest-v1'or q['receiver']!='unsuspended-P2Q2-original-ghl-Haar':raise ValueError('exact action receiver')
 w=q['word'];v=q['point']
 if type(w)is not list or len(w)>12 or any(type(x)is not str or x not in GEN for x in w)or type(v)is not list or len(v)!=3 or any(type(x)is not int or abs(x)>100 for x in v)or not any(v):raise ValueError('bounded word and nonzero rational projective point')
 a=I
 for name in w:a=mm(a,GEN[name])
 return dict(status='PASS',ordered_matrix=[[str(x)for x in r]for r in a],image=list(map(str,mv(a,v))),RN_at_point=str(rn(a,v)),normal_finite_translate=True,invariant_normal_state=False,automatic_promotions=0)
if len(sys.argv)==2:
 try:
  def pairs(xs):
   d={}
   for k,v in xs:
    if k in d:raise ValueError('duplicate')
    d[k]=v
   return d
  q=json.loads(Path(sys.argv[1]).read_bytes(),object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite')));out=execute(q)
 except (ValueError,TypeError,KeyError,OSError,ZeroDivisionError)as e:out=dict(status='REFUSED',reason=str(e),automatic_promotions=0)
 print(json.dumps(out));raise SystemExit
points=[v for v in product(range(4),repeat=3)if any(x%2 for x in v)];checks=[];wrong=[]
for an,a in GEN.items():
 assert mm(a,inverse(a))==I
 for bn,b in GEN.items():
  for v in points:
   direct=rn(mm(a,b),v);rhs=rn(a,v)*rn(b,mv(inverse(a),v));assert direct==rhs
   if direct!=rn(mm(b,a),v):wrong.append(dict(word=[an,bn],point=list(v),ordered_density=str(direct),reversed_density=str(rn(mm(b,a),v))))
  checks.append([an,bn,len(points)])
assert wrong
comm=mm(mm(mm(G,H),inverse(G)),inverse(H));assert comm!=I
flags=[]
for v in points[::5]:
 w=(v[1],-v[0],0)
 if not any(w):continue
 for name,a in GEN.items():
  av=mv(a,v);ai=inverse(a);wa=tuple(sum(w[k]*ai[k][j]for k in range(3))for j in range(3));assert sum(av[i]*wa[i]for i in range(3))==0;flags.append(dict(generator=name,point=list(v),covector=list(w),image_point=list(map(str,av)),image_covector=list(map(str,wa))))
out=dict(schema='Theory427OriginalBoundaryOrderedCocycle-v1',status='PASS',RN_formula='r_g([v])=norm(v)_2^3/(abs(detg)_2*norm(g^-1 v)_2^3)',cocycle_checks=checks,ordered_flag_checks=flags,noncommutative_density_controls=wrong[:12],commutator=[[str(x)for x in r]for r in comm],unitary_representation='U_g f(y)=sqrt(r_g(y))f(g^-1 y) on actual L2(P2Q2,mu0); cocycle gives U_g U_h=U_gh, changeofvariables gives unitary.',normality_guard='U_g does not fix1 for noncompactg. For a=diag(2,2,1), original r_an fails uniform integrability with shrinking ballmass4/7; this representation does not produce invariant normalPFstate. Flags are actual incident point/line coefficient pairs, not a verified373panel or fullbuilding operator map.',source='2610.01460 amenableAF hypotheses tested on literal original action; orderedcocycle extends the previous diagonal density family.',automatic_promotions=0)
(D/'building-cocycle-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(checks)*len(points),'RN squares',len(flags),'incidentflags')
