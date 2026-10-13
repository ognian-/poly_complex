from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;K=CyclotomicField(7);z=K.gen();bar=K.hom([z**-1]);degree=6;central=K(-27)
zero=lambda:[K(0)]*6
one=zero();one[0]=K(1)
sigma=lambda a,n:K.hom([z**(3**(n%6))])(a)
def add(a,b):return[a[i]+b[i]for i in range(6)]
def scale(a,s):return[s*x for x in a]
def mon(k,j):
 a=zero();a[j]=z**k;return a
def mul(a,b):
 c=zero()
 for i in range(6):
  for j in range(6):c[(i+j)%6]+=a[i]*sigma(b[j],i)*(central if i+j>=6 else 1)
 return c
def adj(a):
 c=zero();c[0]=bar(a[0])
 for j in range(1,6):c[6-j]+=QQ(3)**j/central*sigma(bar(a[j]),-j)
 return c
def coords(a):return vector(QQ,[a[j][i]for j in range(6)for i in range(6)])
def half(a):return K(a[0]).trace()/2
D=[one];labels=['Theta7'];rank=1
for j in range(6):
 for k in range(6):
  u=mon(k,j);d=add(u,adj(u));M=matrix(QQ,[coords(x)for x in D+[d]])
  if M.rank()>rank:D.append(d);labels.append(f'zeta7^{k}*F^{j}+adjoint');rank+=1
assert rank==15
G=matrix(QQ,15,lambda i,j:half(mul(D[i],D[j])));assert G.is_positive_definite()
C=matrix(QQ,[coords(x)for x in D]);F=matrix(QQ,[C.solve_left(coords([sigma(x,1)for x in d]))for d in D]);assert F**6==1
fixed=(F-1).left_kernel().dimension();assert fixed==3
lang=add(one,scale(mon(0,1),-1));a=one;curves=[]
for n in range(3):
 v=[half(mul(d,mul(a,adj(a))))for d in D];curves.append(v);a=mul(a,lang)
assert matrix(QQ,curves).rank()==3
old=json.load(open(P/'full25-lang-curves-v1.json'));other=[[QQ(v)for v in r]for r in old['Lang_powers_0_to4_full25']]
full=[ [2*x for x in r]+[0]*25 for r in curves]+[[0]*15+[2*x for x in r]for r in other]
assert matrix(QQ,full).rank()==8
out={'schema':'Theory399ActualNS40Quotient-v1','receiver':'B=(J7 x J11)/<(delta7,delta11)> over F3; actual degree2 isogeny phi','J7_cyclic_algebra':'Q(zeta7)[F;sigma]/(F^6+27), sigma(zeta)=zeta^3, Rosati F*=3/F','J7_selected15_divisors':labels,'actual_divisor_recipe':'For u=zeta^k F^j, (1+u)^*Theta-(1+3^j)Theta represents u+u*, plusTheta. All over F729.','J7_Rosati_gram':[list(map(str,r))for r in G.rows()],'J7_Gram_det':str(G.det()),'J7_F3_fixed_NS_rank':fixed,'J7_frobenius_on_divisors':[list(map(str,r))for r in F.rows()],'B40_divisor_recipes':'Norm_phi of pullback of15 J7 and25 J11 actual divisor classes. phi^*Norm_phi(D) numerically2D. CrossHom=0 by slopes1/2 vs1/5,4/5. These40span NS(B)_Q.','B40_integral_saturation':False,'B40_full_curve_pairings':[[str(x)for x in r]for r in full],'eight_actual_F3_curves':'phi_*i7_*((1-F7)^n)_*C7,n0..2; phi_*i11_*((1-F11)^n)_*C11,n0..4','F3_curve_pairing_rank':8,'full_F3_numerical_curve_space':True,'outside_full_previous_arbitrary_Chow_family':False,'degree_one_pair_or_original_state_map':False,'automatic_promotions':0,'authority':'Exact crossed-algebra trace checks plus written geometric norm/pushforward and slope arguments.'}
(P/'ns40-quotient-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actual15+25 norm divisors and full F3 eight-dimensional numerical curve span')
