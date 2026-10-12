"""Changed literal law and global meromorphic representation checks."""
import json,math,sys
from pathlib import Path
import sympy as S
import mpmath as mp
from sage.all import QQ,RealIntervalField,RealBallField,matrix,vector
D=Path(__file__).parent;R=RealIntervalField(160);B=RealBallField(160)
def enc(x):x=R(x);return[str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def save(n,o):o.update(automatic_promotions=0,native_composition=False);(D/(n+'-output-v1.json')).write_text(json.dumps(o,indent=2,default=str)+'\n');return o

def thorin():
 c0=R(B.euler_constant())+R(QQ(3)/4).log()/2;alpha=QQ(5)/2;beta=QQ(1)/2
 theta=(2*(5*c0).exp()/R.pi().sqrt())**R(QQ(2)/5)
 # Positive endpoint quadrature for changed regular Mellin p=1.
 ell=QQ(1)/2**28;cut=QQ(40);per=32;xs=[];a=ell
 while a<cut:
  b=min(2*a,cut);xs +=[a+(b-a)*QQ(i)/per for i in range(per)];a=b
 xs.append(cut);ws=[(-R(a)).exp()-(-R(b)).exp()for a,b in zip(xs,xs[1:])]
 def lap(c):
  if c>=64:
   lo=5*(c0+R(c).log()/2);hi=lo+QQ(20)/(3*c);return R((-hi).exp().lower(),(-lo).exp().upper())
  f=lambda x:(1+R(3*c/4)/R(x)**2).log()
  lo=sum(w*f(b)for w,b in zip(ws,xs[1:]));hi=sum(w*f(a)for w,a in zip(ws,xs[:-1]));tail=R(ell)*(f(ell)+2)+(-R(cut)).exp()*f(cut)
  p=R(QQ(5)/2)*R(lo.lower(),(hi+tail).upper());return(-p).exp()
 grid=[];a=QQ(1)/2**24;big=QQ(2)**24
 while a<big:
  b=min(2*a,big);grid +=[a+(b-a)*QQ(i)/32 for i in range(32)];a=b
 grid.append(big);ls=[lap(c)for c in grid];lo=R(0);hi=R(0)
 for a,b,la,lb in zip(grid,grid[1:],ls,ls[1:]):lo+=(b-a)*R(lb.lower());hi+=(b-a)*R(la.upper())
 moment=R(lo.lower(),(hi+grid[0]+(-5*c0).exp()*R(big)**(-QQ(3)/2)/(QQ(3)/2)).upper());cand=1/(3*theta)
 assert not moment.overlaps(cand)
 return save('thorin',dict(candidate='X=theta*BetaPrime(alpha5/2,beta1/2), theta=(2exp(5c0)/sqrt(pi))^(2/5)',Mellin='theta^-p Gamma(5/2-p)Gamma(1/2+p)/(Gamma(5/2)Gamma(1/2))',full_strip='-1/2<Re(p)<5/2',Fox_H='H_(1,1)^(1,1) with unit slopes; the Mellin formula fixes conventions',scale=enc(theta),first_residue='-exp(-5c0)/Gamma(5/2), exactly matched by definition theta',second_residue='(3/theta)*exp(-5c0)/Gamma(5/2), source requires(8/3)*exp(-5c0)/Gamma(5/2)',second_residue_rejected=bool(theta.lower()>QQ(9)/8),regular_p='1',original_regular_moment=enc(moment),candidate_regular_moment=enc(cand),regular_moment_disjoint=True,quadrature={'x_cells':len(ws),'c_cells':len(grid)-1,'c_low':str(grid[0]),'c_high':str(big)},whole_law_equality=False,unrestricted_FoxH_question_open=True))

def objective():
 old=json.load(open('campaign-code/theory391/analytic/thorin-refine2-output-v1.json'));cs=[QQ(r['c'])for r in old['original_law_rows']];ys=[R(*map(QQ,r['original_mean_under_tilt']))for r in old['original_law_rows']];Ls=[R(*map(QQ,r['original_L_2c']))for r in old['original_law_rows']]
 # The old integral widths do not decide the interpolation determinant: refine actual source derivative.
 ell=QQ(1)/2**30;cut=QQ(40);per=2048;xs=[];aa=ell
 while aa<cut:
  bb=min(2*aa,cut);xs +=[aa+(bb-aa)*QQ(i)/per for i in range(per)];aa=bb
 xs.append(cut);ws=[(-R(a)).exp()-(-R(b)).exp()for a,b in zip(xs,xs[1:])]
 ys=[]
 for c in cs:
  f=lambda x:R(QQ(15)/8)/(R(x)**2+QQ(3)*c/2)
  lo=sum(w*f(b)for w,b in zip(ws,xs[1:]));hi=sum(w*f(a)for w,a in zip(ws,xs[:-1]));tail=R(ell)*f(0)+(-R(cut)).exp()*f(cut)
  ys.append(R(lo.lower(),(hi+tail).upper()))
 M=matrix(R,[[1,-c*y,c-c*c*y]for c,y in zip(cs,ys)]);det=M.det();assert not det.contains_zero()
 sol=[]
 for j in range(3):
  C=matrix(R,M);C.set_column(j,vector(R,ys));sol.append(C.det()/det)
 assert sol[2].upper()<0
 w,s,t=S.symbols('w s t');cc=[S.Rational(str(c))for c in cs]
 coefficient_matrix=S.Matrix([[1,1,1],[s+t,2*t,2*s],[s*t,t*t,s*s]])
 assert S.factor(coefficient_matrix.det()-(t-s)**3)==0
 vand=math.prod(cc[j]-cc[i]for i in range(3)for j in range(i+1,3))
 jac=-w*(1-w)*(t-s)**4*vand/math.prod((1+c*s)**2*(1+c*t)**2 for c in cc)
 def grad(v):return sum(2*L*(R(v)/(1+c*R(v))-y)/(1+c*R(v))**2 for c,y,L in zip(cs,ys,Ls))
 # Interval-bracketed collision/one-atom stationary location; no rounding signs.
 lo=QQ(4);hi=QQ(8);assert grad(lo).upper()<0 and grad(hi).lower()>0;steps=[]
 for k in range(18):
  mid=(lo+hi)/2;g=grad(mid)
  if g.upper()<0:lo=mid;decision='negative'
  elif g.lower()>0:hi=mid;decision='positive'
  else:decision='unresolved-interval';steps.append({'point':str(mid),'gradient':enc(g),'decision':decision});break
  steps.append({'point':str(mid),'gradient':enc(g),'decision':decision})
 # Cross-copy variance is strictly positive even at the best kappa.
 return save('objective',dict(initialization=['3/7-1/10000','2/3','5/2'],refined_original_means=[enc(v)for v in ys],interpolation_determinant=enc(det),objective='literal fixed-evaluation law sum E[e^-2cX(X-kappa(c))²]',Jacobian_determinant=str(jac),interior_stationarity_requires='all3 residuals zero, since w in(0,1),0<s<t gives invertible Jacobian',linear_parameters=['A=w*s+(1-w)*t','S=s+t','P=s*t'],unique_interpolation_parameters=[enc(v)for v in sol],interior_stationary_point=False,obstruction='P interval strictly negative, whereas positive supports require st>0',collision_boundary={'w':'unidentified when s=t','one_atom_stationary_bracket':[str(lo),str(hi)],'bracket_trace':steps,'not_certified_unique_with_current_integral_width':True},other_boundaries=['w0 or1 produce one atom','s→0 and t→infinity require separate compactification; not a global optimum proof'],KSD_Fisher='For h=e^-cX(X-kappa), F=E h²=(E h)²+Var(h). The source independent-copy KSD is(E h)², and Var(h)>0 for the nondegenerate continuous literal law. No equality without an added variance term.'))

def global_trace():
 mp.mp.dps=260;t0=mp.mpc(-4,1);T=QQ(5);b=2;d=1;t=S.symbols('t');C=[S.Integer(1)];N=13
 rs=[None]+[S.Rational((-1)**(j+1)*math.factorial(2*j),2*j)*S.Rational(4,3)**j for j in range(1,N+1)]
 for n in range(1,N+1):C.append(S.expand(-t*sum(j*rs[j]*C[n-j]for j in range(1,n+1))/n))
 def mp_rat(q):return mp.mpf(int(S.numer(q)))/int(S.denom(q))
 cv=[mp.mpc(mp_rat(S.re(v.subs(t,-4+S.I))),mp_rat(S.im(v.subs(t,-4+S.I))))for v in C]
 c0=mp.euler+mp.log(mp.mpf(3)/4)/2
 def rr(k):u=mp.mpf(16)**(-k);return mp.quad(lambda x:mp.exp(-x)*mp.log1p(mp.mpf(4)/3*x*x*u)/2,[0,1,4,16,64,mp.inf])
 K=9;rval={k:mp.exp(-t0*rr(k))for k in range(1,K+1)}
 residual=sum((b*mp.power(4,-t0))**k*(rval[k]-sum(cv[n]*mp.mpf(16)**(-k*n)for n in range(k+1)))for k in range(1,K+1))
 pole=sum(cv[n]*(b*mp.power(4,-t0)*mp.mpf(16)**(-n))**max(1,n)/(1-b*mp.power(4,-t0)*mp.mpf(16)**(-n))for n in range(K+1))
 triangular=1+mp.exp(-c0*t0)*mp.mpf(d)/b*(residual+pole)
 standard=sum(cv[n]*(b*mp.power(4,-t0)*mp.mpf(16)**(-n))/(1-b*mp.power(4,-t0)*mp.mpf(16)**(-n))for n in range(3))
 standard+=sum((b*mp.power(4,-t0))**k*(rval[k]-sum(cv[n]*mp.mpf(16)**(-k*n)for n in range(3)))for k in range(1,K+1))
 standard=1+mp.exp(-c0*t0)*mp.mpf(d)/b*standard
 # Elementary uniform compact tail bounds for |t|<=5; c0<1, exp(35/3)<2^18.
 # Gevrey coefficient and Taylor bounds in proof. First omitted k/n=K+1; ratios<1/2.
 k=K+1
 rem=QQ(2)**18*math.factorial(2*k+2)*(QQ(8)/3)**(k+1)*b**k*QQ(16)**(QQ(5)*k/2-k*(k+1))
 # |q_n|<=b16^(T/2-n), |1-q_n|>=1/2 beyond n>=4.
 pol=QQ(2)**8*math.factorial(2*k)*(QQ(8)/3)**k*(b*QQ(16)**(QQ(5)/2-k))**k*2
 bound=QQ(2)**8*(2*rem+2*pol) # e^(|c0t|)<2^8; d/b<=1
 old_bound=QQ(81)*QQ(52000)/27/(14*8**K)
 assert abs(complex(triangular-standard))<float(old_bound)
 return save('global-trace',dict(global_formula='1+exp(-c0t)(d/b)[sum_(k>=1) b^k16^(-kt/2)(exp(-t r(16^k))-sum_(n=0)^k C_n(t)16^(-kn)) +sum_(n>=0) C_n(t) q_n^max(1,n)/(1-q_n)]',q_n='b16^(-t/2-n)',domain='single globally meromorphic representation; normal absolute convergence on each compact avoiding pole lattices',branches={'classical':[2,1],'matrix':[4,3]},coefficient_bound='|C_n(t)|<=exp(T)(2n)!(8/3)^n for|t|<=T',Taylor_bound='|R_k|<=exp(7T/3)(2k+2)!(8/3)^(k+1)16^(-k(k+1))',third_coefficient=str(S.factor(C[3])),third_lattice_nonzero=True,changed_nonreal_check={'t':'-4+i','K':K,'triangular_approx':[mp.nstr(triangular.real,40),mp.nstr(triangular.imag,40)],'finite2_approx':[mp.nstr(standard.real,40),mp.nstr(standard.imag,40)],'difference_absolute':str(abs(triangular-standard)),'numerical_role':'high precision consistency, not certified quadrature','rigorous_triangular_tail_upper':str(bound),'finite2_tail_upper':str(old_bound)},positive_probability_law=False,finite_FoxH_representation=False))
if __name__=='__main__':
 out={'thorin':thorin,'objective':objective,'global-trace':global_trace}[sys.argv[1]]();print(json.dumps(out,indent=2,default=str))
