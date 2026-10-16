from sage.all import *
from pathlib import Path
import json,itertools,time
D=Path(__file__).parent;start=time.time();C=ComplexBallField(192);ii=C.gen(0);pi=C.pi();tau=matrix(C,[[QQ(1)/5+ii/15,4],[4,3*ii]])
# Finite sums carry an explicit analytic tail enclosure. |Im z_i| <=1 here.
def theta(a,b,z,scale=1,N=32):
 a=list(map(QQ,a));b=list(map(QQ,b));z=list(map(C,z));a=[x-floor(x)for x in a]
 # Im(tau) diagonal: absolute-value tails factor as 1D Gaussian sums.
 vals=[];errors=[]
 for k in range(2):
  c=C(scale)*tau[k,k];h=2*C(scale)*tau[0,1] # offdiagonal is an integer multiple of8 in product constants; generic evaluator below
 total=C(0)
 for m in itertools.product(range(-N,N+1),repeat=2):
  x=vector(C,[C(m[k]+a[k])for k in range(2)])
  total+=(pi*ii*(x*(scale*tau)*x)+2*pi*ii*sum(x[k]*(z[k]+b[k])for k in range(2))).exp()
 # Conservative bound for |Im z_i|<=1: completing the square, tails with |m|>N.
 # For |a_i|<=1 and N>=32, exp(-pi*c*x²+2pi*x) <= exp(-pi*c*x²/2) for x>=4/c.
 # Small c=scale/15 requires N>=60/scale, so use the sharper geometric ratio directly.
 bounds=[];heads=[]
 RR=RealBallField(192);pr=RR.pi()
 for k,c0 in enumerate([QQ(scale)/15,3*scale]):
  c=RR(c0);bim=abs(z[k].imag());assert bim<=1
  H=sum((-pr*c*(RR(n)+RR(a[k]))**2+2*pr*abs(RR(n)+RR(a[k]))*bim).exp()for n in range(-N,N+1))
  x=RR(N) # omitted |n+a|>=N
  term=(-pr*c*x*x+2*pr*x*bim).exp();ratio=(-pr*c*(2*x+1)+2*pr*bim).exp();assert ratio<1
  tail=2*term/(1-ratio);heads.append(H);bounds.append(tail)
 err=bounds[0]*heads[1]+bounds[1]*heads[0]+bounds[0]*bounds[1]
 return total.add_error(err),str(err)
def products(j,k,z,N=32):
 a=[QQ(1)/2,QQ(2*j+1)/18];b=[QQ(1)/2,QQ(2*k+1)/18];beta=[QQ(1)/2,QQ(1)/2]
 lhs1,e1=theta(a,beta,z,N=N);lhs2,e2=theta(b,beta,z,N=N);rhs=C(0);terms=[]
 for eps in itertools.product(range(2),repeat=2):
  h=[(a[x]+b[x]+eps[x])/2 for x in range(2)];d=[(a[x]-b[x]+eps[x])/2 for x in range(2)]
  const,ec=theta(d,[0,0],[0,0],scale=2,N=N)
  phase=(2*pi*ii*sum(h)).exp();target,et=theta(h,[0,0],[2*C(x)for x in z],scale=2,N=N)
  rhs+=const*phase*target;terms.append(dict(index=[int((2*h[0])%2),int((18*h[1])%18)],epsilon=list(eps),constant=str(const*phase),tail=ec))
 diff=lhs1*lhs2-rhs;assert diff.contains_zero(),str(diff)
 return dict(j=j,k=k,z=list(map(str,z)),terms=terms,difference=str(diff),contains_zero=True)
rows=[products(j,k,z)for j,k,z in [(0,0,[QQ(1)/7,QQ(1)/11]),(2,7,[QQ(2)/9,QQ(-1)/13]),(8,8,[QQ(-2)/7,QQ(1)/17])]]
# Exact parity/bijection checks; covers all81 multiplication pairs, each four target indices.
indexrows=[]
for j,k in itertools.product(range(9),repeat=2):
 inds=[((1+e0)%2,(j+k+1+9*e1)%18)for e0,e1 in itertools.product(range(2),repeat=2)];assert len(set(inds))==4
 indexrows.append(dict(j=j,k=k,target_indices=inds))
# Retained 2-torsion conductor shift is not a kernel translation for Theta (odd-degree polarization).
# At power2 the same shift does preserve the line bundle, but its actual original coordinates are still needed.
out=dict(schema='Theory426ActualThetaMultiplication-v1',status='PASS-WRITTEN-IDENTITY-WITH-CERTIFIED-NUMERIC-CHECKS',receiver='425 literal type(1,9) Theta with tau=[[1/5+i/15,4],[4,3i]],alpha=(1/2,1/18),beta=(1/2,1/2)',product_formula='s_j(z)s_k(z)=sum_epsilon theta[(a_j-a_k+epsilon)/2;0](0,2tau) exp(2pi i sum((a_j+a_k+epsilon)/2)) S_(1+epsilon0 mod2,j+k+1+9epsilon1 mod18)(2z;2tau)',proof='In the absolutely convergent double sum use p=m+n and q=m-n, whose component parities agree. Write p=2M+epsilon,q=2N+epsilon. Completing the quadratic square separates the two theta sums. The target lower characteristic 2beta=(1,1) contributes the displayed phase; dropping it changes the actual line bundle rigidification. This proves the identity exactly; interval checks are controls, not its sole proof.',all_81_exact_index_maps=indexrows,changed_valid_checks=rows,hostile='A missing phase would replace exp(2pi i sum h) by1; for j=k=0,epsilon=(0,0), it equals exp(10pi i/9), not1. Principal-polarization replacement is excluded by the target index ranges2x18.',conductor_guard='Specified nonzero2torsion a is not in K(Theta), since deg phi_Theta=81 is odd. T_a acts from H0(Theta^n tensor N^-j) to the appropriately translated twist, not automatically as an endomorphism of the9basis. Theta^2 does have a in its kernel; original a coordinates and rigidification required for that matrix.',guard='Analytic multiplication constants in the actual degree2 36-section basis; no algebraic Weierstrass coordinates, rational algebraic constants, full section ideal, arbitrary conductor translation or original Work2/134 comparison is supplied.',seconds=time.time()-start,root_adjudicated=False,automatic_promotions=0)
(D/'theta-products-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS literal theta products',time.time()-start)
