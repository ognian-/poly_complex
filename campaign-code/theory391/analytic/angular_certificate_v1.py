import json,math
from pathlib import Path
import sympy as S
from sage.all import QQ,RealIntervalField
R=RealIntervalField(192)
a,b,c,e,h,m2,m3,m4,j1,j2,j3,lam=S.symbols('a b c e h m2 m3 m4 j1 j2 j3 lam');vars=[a,b,c]
old=json.load(open('campaign-code/theory390/analytic/quartic-output-v1.json'));D0=[S.sympify(old[k],locals={'a':a,'b':b,'c':c})for k in ['D2','D3','D4']]
D=[];I=[]
for n,f in enumerate(D0,2):
 ff=S.expand(f.subs(a,a+e*h));pol=S.Poly(ff,h);dd=S.expand(sum(co*{0:1,1:0,2:m2,3:m3,4:m4}[es[0]]for es,co in pol.terms()));D.append(dd);cp=S.Poly(S.expand(e*S.diff(ff,a)),h);extra=S.expand(sum(co*{0:0,1:j1,2:j2,3:j3}[es[0]]for es,co in cp.terms()));I.append(n*lam*dd+extra)
def co_interval(x):
 if x.is_Number:return R(QQ(str(x)))
 if x.func==S.log:return co_interval(x.args[0]).log()
 if x.is_Add:return sum(co_interval(z)for z in x.args)
 if x.is_Mul:return math.prod(co_interval(z)for z in x.args)
 if x.is_Pow:return co_interval(x.args[0])**int(x.args[1])
 raise ValueError(str(x))
allvars=[a,b,c,e,m2,m3,m4,j1,j2,j3,lam];base=[QQ(1)/500,QQ(13)/5000,QQ(9)/4000];box={z:R(v,v*QQ(21)/20)for z,v in zip(vars,base)};box.update({e:R(QQ(1)/10**6),m2:R(0,1),m3:R(-1,1),m4:R(0,1),j1:R(0,2),j2:R(-2,2),j3:R(-2,2),lam:R(1,10)})
def evaluate(poly):
 p=S.Poly(S.expand(poly),*allvars);return sum(co_interval(co)*math.prod(box[v]**ex for v,ex in zip(allvars,es))for es,co in p.terms())
d=sum(D);i=sum(I);d0=sum(D0);i0=sum((n+2)*lam*f for n,f in enumerate(D0));rows=[]
for n,v in enumerate(vars):
 G=S.diff(i,v)*d-i*S.diff(d,v);G0=S.diff(i0,v)*d0-i0*S.diff(d0,v);diff=evaluate(G-G0);oldG=R(*[QQ(z)for z in old['quartic_gradient_numerators'][n]])*box[lam];total=oldG+diff;assert total.upper()<0
 rows.append(dict(variable=str(v),change=[str(diff.lower().exact_rational()),str(diff.upper().exact_rational())],full_gradient_numerator=[str(total.lower().exact_rational()),str(total.upper().exact_rational())]))
print(json.dumps(dict(epsilon='1/1000000',q='991/200',lambda_value='Psi(2973/200), enclosed in[1,10]',D2_D3_D4=list(map(str,D)),I2_I3_I4=list(map(str,I)),certified_rows=rows,all_gradients_strictly_negative=True,operator='B=Psi(A+2973/200)-Psi(2973/200)',actual_g='(1+B)^-1 ((cos(u1)-mu(cos(u1)))/2)',actual_resolvent_moments_not_numerically_identified=True,global_optimum=False,automatic_promotions=0),indent=2))
