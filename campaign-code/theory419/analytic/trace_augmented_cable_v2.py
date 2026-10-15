"""Actual endpoint completion and corrected action, exact polynomial checks."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
x=json.load(open('campaign-code/theory414/analytic/cable-labels-output-v1.json'));starts=x['edge_starts'];ends=x['edge_ends'];fib=x['outgoing_fibers'];ell=list(map(QQ,x['lengths']))
P=PolynomialRing(QQ,'s');s=P.gen();zero=[P(0)]*324

def trace(f):return [(f[j](0),f[j](ell[j]))for j in range(324)]
def flux(t):
 v=[QQ(0)]*81
 for j,(a,b) in enumerate(t):v[starts[j]]-=a;v[ends[j]]+=b
 return v
def lift(t):
 v=flux(t);fs=[]
 for j,(a,b) in enumerate(t):
  u=s/ell[j];h00=1-3*u*u+2*u**3;h01=3*u*u-2*u**3;h10=s*(1-u)**2;h11=s*s/ell[j]*(u-1)
  fs.append(a*h00+b*h01-v[starts[j]]*h10-v[ends[j]]*h11)
 return fs
def pi(a,b,f):
 out=list(zero)
 for ja,jb in zip(fib[a],fib[b]):out[ja]=sqrt(ell[jb]/ell[ja])*f[jb](s*ell[jb]/ell[ja])
 return out
def T(a,b,t):
 out=[(QQ(0),QQ(0))for _ in range(324)]
 for ja,jb in zip(fib[a],fib[b]):out[ja]=tuple(sqrt(ell[jb]/ell[ja])*v for v in t[jb])
 return out
def domain(f):
 t=trace(f);v=flux(t)
 return all(f[j].derivative()(0)==-v[starts[j]]and f[j].derivative()(ell[j])==-v[ends[j]]for j in range(324))
def project(f):
 t=trace(f);q=lift(t)
 # Remove only the zero-value cubic Hermite derivative jets.
 out=[]
 for j in range(324):
  u=s/ell[j];g=f[j]-q[j]
  out.append(f[j]-g.derivative()(0)*s*(1-u)**2-g.derivative()(ell[j])*s*s/ell[j]*(u-1))
 return out
def action(a,b,pair):
 f,t=pair;q=lift(t);pt=T(a,b,t);pqt=lift(pt);raw=pi(a,b,[f[j]-q[j]for j in range(324)])
 return([raw[j]+pqt[j]for j in range(324)],pt)
def inner(f,g):return sum((f[j]*g[j]).integral()(ell[j])-(f[j]*g[j]).integral()(0)for j in range(324))
def aug_inner(x,y):
 f,t=x;g,u=y;q=lift(t);r=lift(u)
 return inner([f[j]-q[j]for j in range(324)],[g[j]-r[j]for j in range(324)])+sum(ell[j]*(t[j][0]*u[j][0]+t[j][1]*u[j][1])for j in range(324))
t=[(QQ((j%5)-2)/7,QQ((j%7)-3)/11)for j in range(324)];u=[(QQ(j%3)/5,QQ((j%11)-5)/13)for j in range(324)];q=lift(t);assert trace(q)==t and domain(q)
f=[q[j]+s*s*(ell[j]-s)**2*(1+s*(j%3))for j in range(324)];assert domain(f)
g=[s**(j%4)+QQ(j%3)for j in range(324)]
checks=[]
for a,b,c,d in [(0,42,42,80),(42,0,80,42),(80,80,80,0),(0,0,0,0),(42,80,80,42)]:
 z=action(a,b,(f,t));assert trace(z[0])==z[1]and domain(z[0]);assert z[0]==project(pi(a,b,f))
 lhs=action(a,b,action(c,d,(g,u)));rhs=action(a,d,(g,u))if b==c else(zero,[(QQ(0),QQ(0))for _ in range(324)])
 assert lhs==rhs
 assert aug_inner(action(a,b,(f,t)),(g,u))==aug_inner((f,t),action(b,a,(g,u)))
 checks.append(dict(a=a,b=b,c=c,d=d,algebra=True,star=True,original_domain_comparison=True))
# Constant endpoint boundary layers converge to a nonzero vertical vector.
tone=[(QQ(1),QQ(1))for _ in range(324)];qone=lift(tone);vertical_norm=aug_inner((zero,tone),(zero,tone));assert vertical_norm>0
# The forgetful map is not an intertwiner on the new carrier.
vert_action=action(0,0,(zero,tone));forgotten_norm=inner(vert_action[0],vert_action[0]);assert forgotten_norm==QQ(1453903301)/1600967592
# Original energy changes under an actual matrix unit on a zero trace bubble.
bidx,aidx,slot=next((b,a,k)for b in range(81)for a in range(81)for k in range(4)if ell[fib[b][k]]!=ell[fib[a][k]])
jb=fib[bidx][slot];ja=fib[aidx][slot];bub=list(zero);bub[jb]=s*s*(ell[jb]-s)**2;out=pi(aidx,bidx,bub)
def energy(f):
 v=flux(trace(f));return sum((f[j].derivative()**2).integral()(ell[j])-(f[j].derivative()**2).integral()(0)for j in range(324))+sum(z*z for z in v)
ratio=energy(out)/energy(bub);assert ratio==(ell[jb]/ell[ja])**2 and ratio!=1
out={'schema':'Theory419TraceAugmentedCable-v1','status':'PASS','actual_edges':324,'endpoint_coordinates':648,'carrier':'L2(actual324 intervals) directsum C648, completion of D(Hplus) in ||f||L2^2+sum_j ell_j(|f_j(0)|^2+|f_j(ell_j)|^2)','lift':'Q(t)_j=t_j0 h00+t_j1 h01-v_start(t) h10-v_end(t) h11; unique cubic in actual D(Hplus) with endpoints t','action':'R(A)(f,t)=(pi(A)(f-Q(t))+Q(T(A)t), T(A)t)','star_metric':'||f-Q(t)||L2^2+sum_j ell_j(|t_j0|^2+|t_j1|^2); bounded invertible conjugation of pi directsum T','checks':checks,'boundary_layer_vertical_squared_norm':str(vertical_norm),'forgotten_R_E00_vertical_output_squared_norm':str(forgotten_norm),'energy_changed_bubble_ratio':str(ratio),'energy_form':'q(f,t)=sum integral |fprime|^2+sum |vertexflux(t)|^2 on f in directsum H1, t=trace f. Dense closed positive form in either equivalent augmented metric; associated generator is a changed receiver, not identified with original Hplus.','normal_state':'Under explicit unitary normalization, Haug is C81 tensor (C4 tensor L2(0,1) directsum C8). Enumerate the eight endpoint basis vectors first, then the four copies of the normalized sine basis of L2(0,1), and put tau=diag(2^(-m-1)),m>=0. This explicit faithful traceclass density has trace1. The actual faithful PF density sigma from quantum_haar_v1.head() tensor tau induces a normal faithful state and restricts to that prescribed head state on R(M81). This retained auxiliary choice is not canonical and supplies no original L2 state comparison.','forgetful_map':'F(f,t)=f is bounded and onto with kernel {0} directsum C648. It agrees with original L2 inclusion on the embedded domain but does not intertwine R with an original L2 action.','minimality':'648 coordinates suffice; no claim of minimal augmentation. Equivalent original L2 renorming remains impossible.','source_action_scope':'The full retained M81 matrix action is constructed; projective F2/AF source action and one physical clock remain distinct missing maps.','automatic_promotions':0,'native_composable':False}
(D/'trace-augmented-cable-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual648 trace carrier, star action, energy and forgetful obstruction')
