from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
L=LaurentSeriesRing(QQ,'t',default_prec=500);t=L.gen();w=t**4
for _ in range(12):w=w-(w-w**3-t**4+t**2*w**2)/(1-3*w**2+2*t**2*w)
w=w.add_bigoh(420);y=t/w;v=1/w;dy=y.derivative();om=-w/(1-3*w*w+2*t*t*w);fs=[om,y*om,v*om,y*y*om,y*v*om,y*y*v*om]
pr=[sum(f[i]/(i+1)*t**(i+1)for i in range(f.valuation(),360)if i!=-1).add_bigoh(361)for f in fs]
Q=matrix(QQ,6,6,lambda i,j:(pr[i]*fs[j])[-1]);rows=[]
for N in [5,6]:
 Z=Zmod(3**N);K=LaurentPolynomialRing(Z,'t');tt=K.gen();cut=180
 def red(f):return sum(Z(f[i])*tt**i for i in range(f.valuation(),cut))
 yy,vv,dyy=red(y),red(v),red(dy)
 def trunc(f):return K({k:c for k,c in f.dict().items()if k<cut})
 def invden(p):return trunc(sum(trunc((3*p*p)**j)for j in range(N)))
 p=vv+2
 for _ in range(N):p=trunc(p+trunc(p**3-p-(vv**3-vv))*invden(p))
 err=trunc(p**3-p-(vv**3-vv));assert all(err[i]==0 for i in range(-120,30))
 omg=-trunc(dyy*invden(p));ff=[omg,yy*omg,p*omg,yy*yy*omg,yy*p*omg,yy*yy*p*omg]
 cup=matrix(QQ,6,6,lambda i,j:sum(ZZ(ff[j][k])*pr[i][-1-k]for k in range(ff[j].valuation(),1-pr[i].valuation())))
 M=Q.inverse()*cup;Z9=Zmod(9);T=matrix(Z9,6,6,lambda i,j:Z9(M[i,j]));q=Q.change_ring(Z9);F=matrix(Z9,json.load(open('campaign-code/theory418/integral/as3-mod9-fv-v1.json'))['Fmod9']);V=q.inverse()*F.T*q
 assert T**3==1 and T.T*q*T==q and T*F==F*T and T*V==V*T
 assert T*T+T+identity_matrix(Z9,6)==0
 T3=T.change_ring(GF(3));assert (T3-1)**2==0 and (T3-1).rank()==3
 rows.append(dict(working_power=N,lowest_form_exponent=int(min(f.valuation()for f in ff)),deck_mod9=[list(map(int,row))for row in T],order3=True,cyclotomic_norm_zero=True,preserves_cup=True,commutes_F=True,commutes_V=True,mod3_nilpotent_rank=3))
 print('PASS deck',N,rows[-1],flush=True)
assert rows[0]['deck_mod9']==rows[1]['deck_mod9']
T1=matrix(Zmod(9),json.load(open(D/'as3-deck-v1.json'))['rows'][-1]['deck_mod9']);assert matrix(Zmod(9),rows[-1]['deck_mod9'])==T1**2
# Actual elementary obstruction to a polynomial characteristic-zero lift fixing y.
R=PolynomialRing(QQ,'v');vv=R.gen();naive=(vv+1)**3-(vv+1)-(vv**3-vv);assert naive==3*vv*(vv+1)
# precision: at p-adic coefficient k, deck r has pole<=4+8k; denominator factor/order bounds give pullback forms <=14+8k.
checks=[(k,k-floor(log(14+8*k,3)))for k in range(6,30)];assert min(v for k,v in checks)>=2
out=dict(schema='Theory419AS3ActualDaggerDeck-v1',status='PASS-EXACT-MOD9',automatic_promotions=0,rows=rows,precision_proof='Hensel lift sigma(v)=v+2+3u has kth3adic coefficient pole<=4+8k; pulledback sixforms have pole<=14+8k. Primitive pairing costs atmost floor(log3(14+8k)); all k>=6 give residual>=2. Laurentcut180 exceeds retained loss54 plus basiswindow.',actual_receiver='Actual AS3 integral sixform lattice, specialfiber translationby2, dagger lift fixing y. Not an algebraic order3 automorphism of the characteristic-zero proper lift.',naive_translation_residual=str(naive),mod3_Jordan_blocks=[2,2,2],invariant_mod3_dimension=3,rational_invariants_zero_reason='The actual norm operator is zero modulo9 by exact matrix calculation. A fullintegral quotient/trace argument remains separate; finiteprecision doesnot establish a globalZ3 identity.',remaining='Actual globalZ3 module marking and original quotient/Hermitian maps; extension to proper characteristiczero automorphism is not supplied. Nygaard/solid comparisons retain original maps.')
(D/'as3-deck-translation2-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
