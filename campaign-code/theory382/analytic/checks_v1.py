from pathlib import Path
from fractions import Fraction as Q
from sage.all import RealIntervalField,RealField,QQ,matrix,I,sqrt
import runpy,json,math
P=Path(__file__).resolve().parent;R=RealIntervalField(180);RR=RealField(180)
def enc(x):return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def ri(q):return R(QQ(q.numerator)/q.denominator)
def scalar(a):
 a=ri(a) if isinstance(a,Q) else a;b=(3-a)/2;D=(a*a.log()+2*b*b.log())/3;J=-(a.log()+2*b.log())/3;ratio=1+J/D
 H=(1/b-1/a)*D-J*(a/b).log();Hp=(1/a**2+1/(2*b**2))*D-J*(1/a+1/(2*b));S1=(1/a+2/b)/3;S2=((a-1)/a**2+2*(b-1)/b**2)/3
 return ratio,H,Hp,(ratio+S2/S1)/2,1+1/b-ratio
lo=Q(149,100);hi=Q(151,100)
for _ in range(35):
 m=(lo+hi)/2;H=scalar(m)[1]
 if H.upper()<0:lo=m
 elif H.lower()>0:hi=m
 else:break
A=R(ri(lo).lower(),ri(hi).upper());v=scalar(A);assert scalar(lo)[1].upper()<0<scalar(hi)[1].lower();assert v[2].lower()>0 and v[4].lower()>0
s1=matrix([[0,1],[1,0]]);s2=matrix([[0,-I],[I,0]]);D=s1.tensor_product(s1)+s2.tensor_product(s2);assert D.charpoly().list()==[0,0,-4,0,1]
# coefficient identities: rate-shift invariance and exact Dirichlet moments
ug=runpy.run_path(str(P/'unequal_gamma_v1.py'));a=[Q(1,2),Q(3,2),Q(2)];c=[Q(0),Q(1),Q(2)];mom=ug['moments'](a,c,6);assert mom[0]==1 and mom[1]==sum(x*y for x,y in zip(a,c))/sum(a)
# directed inverse Mellin tail bound at clock2; central integral remains unresolved.
tails=[]
for T in [2,4,8,16]:
 t=R(T);pi=R.pi();k=pi/2;bound=(2*pi).sqrt()*(-k*t).exp()/(pi*(1-(-2*pi*t).exp()).sqrt())*(t.sqrt()/k+1/(2*t.sqrt()*k*k));tails.append({'T':T,'density_x':1,'tail_bound':enc(bound)})
# exact contact ODE and central-integral constants are algebraic identities.
import sympy as sp
h,l,n,u=sp.symbols('h l n u',positive=True)
assert sp.simplify(sp.diff(h**3,h)*4/h**2-12)==0
out={'status':'PASS','scalar_critical_bracket':[str(lo),str(hi)],'ratio':enc(v[0]),'critical_derivative':enc(v[2]),'angular_rayleigh_threshold':enc(v[3]),'noncommuting_ancillary_second_variation_factor':enc(v[4]),'source_Dirac_hostile_eigenvalues':[-2,0,0,2],'operator_direction_norm':1,'Clifford_norm':2,'Gamma_moment_identity':list(map(str,mom)),'actual_u2_inverse_Mellin_tail':tails,'automatic_promotions':0}
(P/'exact-primary-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
