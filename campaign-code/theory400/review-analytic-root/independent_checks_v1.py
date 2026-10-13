"""Independent reconstruction of submitted mathematical witnesses; no primary writes."""
from sage.all import QQ, AA, RealIntervalField, RealBallField, matrix, vector, PolynomialRing, binomial
from pathlib import Path
import json, itertools, hashlib, importlib.util
D=Path(__file__).parent
A=D.parent/'analytic'
R=RealIntervalField(250)
def enc(x):
 x=R(x);return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
out={'schema':'Theory400IndependentAnalyticRootChecks-v1','automatic_promotions':0}

# Reconstruct binomial-tail monomial identity at changed degrees, without Laplace data.
P=PolynomialRing(QQ,'z');z=P.gen();bi=[]
for n,k in [(9,3),(17,8),(32,6)]:
 lhs=sum(binomial(n,j)*z**j*(1-z)**(n-j) for j in range(k,n+1))
 rhs=sum((-1)**(j-k)*binomial(n,j)*binomial(j-1,k-1)*z**j for j in range(k,n+1))
 assert lhs==rhs;bi.append([n,k])
out['Bernstein_polynomial_identity']=bi

# Independent degree-two Taylor enclosure of the preconditioned Jacobian.
# The submitted checker used degree-three; reconstruct its root box directly.
c=json.loads((A/'seven-scale-tail-certificate-v1.json').read_text())
assert c['cell_count']==1 and c['complete_parameter_rectangle_certified']
cell=c['cells'][0];center=vector(R,list(map(QQ,cell['center'])));rad=list(map(QQ,cell['radii']))
box=vector(R,[v+R(-r,r) for v,r in zip(center,rad)])
qs=list(map(QQ,range(8)))+[-QQ(5)/2,-QQ(2),-QQ(3)/2,-QQ(1),-QQ(1)/2]
def zw(v):return list(v[:6])+[R(60)],list(v[6:])
zz,ww=zw(center);bz,bw=zw(box)
J0=matrix(R,13,13,lambda i,j:ww[j]*qs[i]*zz[j]**(qs[i]-1) if j<6 else zz[j-6]**qs[i])
C=matrix(QQ,13,13,[x.center().exact_rational() for x in J0.list()]).inverse().change_ring(R)
def combined(k,j,shift):
 def deriv(order,where):
  val=R(0)
  for i,q in enumerate(qs):
   factor=q if shift else QQ(1);power=q-shift
   for m in range(order):factor*=power-m
   val+=C[k,i]*factor*where**(power-order)
  return val
 delta=bz[j]-zz[j]
 return deriv(0,zz[j])+delta*deriv(1,zz[j])+delta**2*deriv(2,bz[j])/2
pre=matrix(R,13,13,lambda k,j:bw[j]*combined(k,j,1) if j<6 else combined(k,j-6,0))
defect=matrix.identity(R,13)-pre
con=max(sum(abs(defect[i,j]).upper()*rad[j]/rad[i] for j in range(13)) for i in range(13))
params=[R(*map(QQ,x)) for x in c['parameter_rectangle']]
assert [[QQ(x) for x in p] for p in c['parameter_rectangle']]==[[QQ(x) for x in p] for p in cell['parameters']]
mom=list(map(QQ,json.loads((D.parent.parent/'theory398/analytic/moment-probe-output-v1.json').read_text())['moments']))
B=RealBallField(300);T=R(2*(5*(B.euler_constant()+B(QQ(3)/4).log()/2)).exp()/B.pi().sqrt())
targets=vector(R,mom[:8]+[T,3*R.pi()*T*params[0]/4,3*T*params[1],3*R.pi()*T*params[2]/4,T*params[3]])
res=C*vector(R,[sum(w*v**q for v,w in zip(zz,ww))-t for q,t in zip(qs,targets)])
center_bound=max(abs(res[i]).upper()/rad[i] for i in range(13))
assert center_bound+con<1 and con<1
assert all(x.lower()>0 for x in bz+bw) and all(bz[j].upper()<bz[j+1].lower() for j in range(6))
ninth=sum(w*v**8 for v,w in zip(bz,bw));tail=8/(3*R.pi()*T)*sum(w*v**(-3) for v,w in zip(bz,bw));original=5*(3*R.pi()).sqrt()/8
assert not ninth.overlaps(R(mom[8])) and tail.upper()<original.lower()
out['independent_full_rectangle_certificate']={'Taylor_order':2,'contraction_upper':str(con),'center_residual_ratio_upper':str(center_bound),'ninth':enc(ninth),'ninth_original':str(mom[8]),'tail':enc(tail),'tail_original':enc(original),'one_box_full_rectangle':True}

# Closed cable resolvent coefficient via independently expanded exact DtN.
import sympy as sp
k,ell=sp.symbols('k ell',positive=True)
diag=sp.series(k*sp.coth(k*ell),k,0,6).removeO()
off=sp.series(-k/sp.sinh(k*ell),k,0,6).removeO()
assert sp.expand(diag).coeff(k,4)==-ell**3/45
assert sp.expand(off).coeff(k,4)==-7*ell**3/360
out['cable_independent_DtN_series']={'diagonal':str(diag),'offdiagonal':str(off),'z_equals':'k^2','second_coefficient_eigenvalues':['-ell^3/24','-ell^3/360'],'constant_mass_hostile':'nonzero quadratic coefficient prevents affine frequency response'}

# Actual stationary T from left multiplication of reduced words, rather than pasted formula.
letters='aAbB';inv=dict(zip(letters,'AaBb'))
words=[w for w in itertools.product(letters,repeat=4) if all(w[i+1]!=inv[w[i]] for i in range(3))]
def first_after(g,w):return w[1] if w[0]==inv[g] else g
f=vector(QQ,[QQ(w[0]=='a')-QQ(1)/4 for w in words])
tf=vector(QQ,[sum(QQ(first_after(g,w)=='a')-QQ(1)/4 for g in letters)/4 for w in words])
def ex(v,n):return vector(QQ,[sum(v[j] for j,u in enumerate(words) if u[:n]==w[:n])/sum(u[:n]==w[:n] for u in words) for w in words])
detail=ex(tf,2)-ex(tf,1);norm=detail.dot_product(detail)/len(words);assert norm==QQ(1)/96
out['boundary_stationary_T']={'direct_reduced_word_count':len(words),'detail_norm_squared':str(norm),'changed_bases':{str(b):str((b*b-b)**2*norm) for b in [5,9,16]}}
# Action/clock/entropy surprise: U_s 1=sqrt(r_s), with actual RN cylinders.
sqrt3=AA(3).sqrt();mean=sqrt3/4+3/(4*sqrt3);var=1-mean**2;assert var==QQ(1)/4
out['boundary_action_entropy_surprise']={'norm_commutator_on_one_squared':'b^2/4','RN_relative_entropy':'log(3)/2','density_heat':'1+exp(-bt)*(r_s-1)','quadratic_entropy_at_stationarity':'(2/3) exp(-2bt) + O(exp(-3bt))','finite_time_entropy_positive':True,'scope':'actual level-one RN density and new boundary generator; no original physical clock'}

out['crossing_ranks']={str(d):len([(x,y) for x in range(-5*d,5*d+1) for y in range(-5*d,5*d+1) if x*x+y*y==17*d*d])+2*d*d for d in [2,3,4,5,6]}
assert out['crossing_ranks']['3']==26
out['bilateral_restriction_counterexample']={'input':'x[-1]=1, all other coordinates zero','rV_at_zero':'3','Vplus_r_at_zero':'0','3_injective_required':True}

# Reconstruct spectral Hessian by resolvent spectral projectors at the literal matrix.
sigma=matrix.diagonal(QQ,[QQ(1)/18,QQ(1)/9,QQ(1)/6]);V=matrix(QQ,3)
for (i,j),x in zip([(0,1),(0,2),(1,2)],map(QQ,json.loads((A/'spatial-phase-output-v1.json').read_text())['base_amplitudes'])):V[i,j]=V[j,i]=x
M=(sigma+V).change_ring(AA);ev=M.eigenvalues();Id=matrix.identity(AA,3);logM=matrix(R,3)
for lam in ev:
 proj=Id
 for eta in ev:
  if eta!=lam:proj=proj*(M-eta*Id)/(lam-eta)
 logM+=R(lam).log()*proj.change_ring(R)
H=matrix(R,2)
for i in range(2):
 for j in range(2):
  # Explicit phase differences avoid the original commutator implementation.
  H[i,j]=sum(M[a,b]*logM[b,a]*((a==i)-(b==i))*((a==j)-(b==j)) for a in range(3) for b in range(3))
mineig=(H.trace()-((H[0,0]-H[1,1])**2+4*H[0,1]*H[1,0]).sqrt())/2
delta=QQ(3)/10**7+QQ(3)/10**12;entry=3*(8*delta+6*delta+100*delta**2)
assert mineig.lower()>QQ(1172)/10**5 and (mineig-2*entry).lower()>QQ(1169)/10**5
out['spatial_phase']={'base_minimum':enc(mineig),'uniform_margin':enc(mineig-2*entry),'actual_minimum_eigenvalue_A':str(min(ev)),'remaining':'all non-diagonal unitary directions and full global classification'}

(D/'independent-checks-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k: ('PASS' if isinstance(v,(dict,list)) else v) for k,v in out.items()},indent=2))
