"""Differentiated exact entropy tails; adapt amplitudes before signing gradients."""
import json,math
from pathlib import Path
import sympy as S
from sage.all import QQ,RealIntervalField
Dpath=Path(__file__).parent;R=RealIntervalField(192)
a,b,c,e,h,m2,m3,m4,j1,j2,j3,lam=S.symbols('a b c e h m2 m3 m4 j1 j2 j3 lam');vars=[a,b,c];allvars=[a,b,c,e,m2,m3,m4,j1,j2,j3,lam]
old=json.load(open('campaign-code/theory391/analytic/angular-certificate-v1.json'));Dp=[S.sympify(x)for x in old['D2_D3_D4']];Ip=[S.sympify(x)for x in old['I2_I3_I4']];dd=sum(Dp);ii=sum(Ip)
def coeff(x):
 if x.is_Number:return R(QQ(str(x)))
 if x.func==S.log:return coeff(x.args[0]).log()
 if x.is_Add:return sum(coeff(v)for v in x.args)
 if x.is_Mul:return math.prod(coeff(v)for v in x.args)
 if x.is_Pow:return coeff(x.args[0])**int(x.args[1])
 raise ValueError(str(x))
polys={}
def ev(expr,box):
 key=str(expr)
 if key not in polys:
  polys[key]=[(lp[0],[(powers,coeff(co))for powers,co in S.Poly(S.expand(part),*allvars[:-1]).terms()])for lp,part in S.Poly(S.expand(expr),lam).terms()]
 return sum(box[lam]**lp*sum(co*math.prod(box[v]**n for v,n in zip(allvars[:-1],powers))for powers,co in terms)for lp,terms in polys[key])
def enc(v):return[str(v.lower().exact_rational()),str(v.upper().exact_rational())]
rows=[]
for scale in [QQ(1),QQ(1)/10,QQ(1)/100]:
 vals=[scale*QQ(21)/10000,scale*QQ(273)/100000,scale*QQ(189)/80000];eps=scale*scale/10**6
 box={v:R(x)for v,x in zip(vars,vals)};box.update({e:R(eps),m2:R(0,1),m3:R(-1,1),m4:R(0,1),j1:R(0,2),j2:R(-2,2),j3:R(-2,2),lam:R(1,10)})
 v=max(vals[0]+eps+vals[1],vals[0]+eps+vals[2],vals[1]+vals[2]);m=QQ(1)/18;delta=v/m;hv=10*v+2*eps
 dErr=3*m*delta**5/(20*(1-delta));iErr=3*hv*delta**4/(4*(1-delta));dDer=3*delta**4/(4*(1-delta));iDer=3*10*delta**4/(4*(1-delta))+3*hv/m*delta**3/(1-delta)
 d=ev(dd,box);ii0=ev(ii,box);sub=[]
 for vv in vars:
  dp=ev(S.diff(dd,vv),box);ip=ev(S.diff(ii,vv),box);G=ev(S.diff(ii,vv)*dd-ii*S.diff(dd,vv),box)
  err=abs(ip).upper()*dErr+iDer*abs(d).upper()+iDer*dErr+abs(ii0).upper()*dDer+iErr*abs(dp).upper()+iErr*dDer
  total=G+R(-R(err).upper(),R(err).upper());sub.append({'amplitude':str(vv),'quartic_numerator':enc(G),'absolute_tail_bound':str(R(err).upper().exact_rational()),'full_numerator':enc(total),'negative':total.upper()<0})
 rows.append({'scale':str(scale),'amplitudes':list(map(str,vals)),'epsilon':str(eps),'relative_norm':str(delta),'entropy_tail':str(dErr),'production_tail':str(iErr),'entropy_derivative_tail':str(dDer),'production_derivative_tail':str(iDer),'gradients':sub})
 if all(x['negative']for x in sub):break
(Dpath/'angular-attempts-v1.json').write_text(json.dumps(rows,indent=2)+'\n')
assert all(x['negative']for x in rows[-1]['gradients'])
out={'schema':'Theory393AngularGradient-v1','adaptation_rows':rows,'certified_actual_ratio_gradients_negative':True,'actual_resolvent_moments':'bounded from392 actual g; not replaced by sampled moments','same_reference':['1/18','1/9','1/6'],'q':'991/200','global_optimality':False,'automatic_promotions':0,'native_composition':False}
(Dpath/'angular-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
