from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,names=('T','Z'));T,Z=R.gens();ell=Z*Z-(T+2)*(T**3-3*T+QQ(10)/3);S=QQ(3)/2*(T**3-3*T+(T-1)*Z)+5;N=4*S-4;old=json.load(open('campaign-code/theory420/geometry/same-W-algebraic-output-v1.json'));K=R.fraction_field();assert (K(old['t_squared_norm'])-N).numerator().reduce([ell])==0
assert S(T=-2,Z=0)==2 and N(T=-2,Z=0)==4
A=PolynomialRing(QQ,names=('S','n','tau','t'));s,n,ta,t=A.gens();gb=A.ideal(n*n-(4*s-4),ta*ta-s-2*n).groebner_basis();assert ((t*t-ta*t+n)*(t*t+ta*t+n)-(t**4-s*t*t+4*s-4)).reduce(gb)==0
# Infinity normalization chart q=1/T,V=Z/T² and genuine q-adic expansions.
P=PowerSeriesRing(QQ,'q',default_prec=12);q=P.gen();vp=((1+2*q)*(1-3*q*q+QQ(10)/3*q**3)).sqrt();ss=[]
for e in [1,-1]:
 V=e*vp;sv=QQ(3)/2*(q**-3-3/q+(1/q-1)*V/q**2)+5;nv=4*sv-4
 ss.append(dict(infinity_sign=e,S_series=str(sv),N_series=str(nv),S_valuation=int(sv.valuation()),N_valuation=int(nv.valuation())))
# At S=1,N=0 the quartic is t²(t²−1), so n andreciprocalgauges fail.
# Solve S1 on actual affineE by eliminateZ andfactor: points/branches remain.
I=R.ideal(ell,S-1);el=I.groebner_basis();print('Nzero',el,flush=True)
out=dict(schema='Theory421SameWRemovedPoleAndInfinity-v1',status='PASS',same_object=True,S=str(S),N=str(N),identity='N=4S−4 globally on affineEplus',removed_pole='The oldT+2 denominator is removable moduloEplus equation; S(-2,0)=2,N(-2,0)=4.',new_Tminus2_charts=[dict(n='2',tau_square='6',etale_derivatives='2n=4,2tau units'),dict(n='-2',tau_square='-2',etale_derivatives='2n=-4,2tau units')],same_factorization='(t²−tau*t+n)(t²+tau*t+n)',infinity_series=ss,Nzero_ideal=list(map(str,el)),hostiles=['AtN0 reciprocalgauge1/t and the ncover fail; quartic degenerates t²(t²−1).','At plusinfinity N hasodd valuation, so adjoiningsqrtN isramified andcannot be anetale chart there.','RemovingT+2pole doesnotassemble globalambient resolutions or sixnonfree stalks.'],remaining='Construct normalizationcharts atN0 and bothinfinities, actualambient gluing andCechHom/d2/reducedsemiregularity.',source='2102.05016v3 exactgaugeconstruction and1101.5847v2derivedCech requirements, nowchangedboundaryreceiver',automatic_promotions=0)
(D/'same-W-boundary-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',ss)
