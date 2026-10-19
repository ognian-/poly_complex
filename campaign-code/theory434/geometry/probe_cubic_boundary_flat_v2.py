from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();raw=json.load(open('campaign-code/theory433/geometry/cubic-regular-chart-output-v1.json'));A=PolynomialRing(QQ,8,'a');AF=A.fraction_field();N=matrix(AF,[[AF(s)for s in r]for r in raw['basis_matrix']]);B=PolynomialRing(QQ,2,names=('s','b'));s,b=B.gens();BF=B.fraction_field();pt=[b,0,0,0,s-QQ(1)/3,0,0,-1];T=PolynomialRing(BF,6,'x',order='degrevlex');mons=list(T.monomials_of_degree(2));nn=matrix(BF,[[c.numerator()(*pt)/c.denominator()(*pt)for c in r]for r in N]);I=T.ideal([sum(c*m for c,m in zip(r,mons))for r in nn]);print('computingactual2parameterGB',time.time()-start,flush=True);G=I.groebner_basis();den=lcm(B(c.denominator())for f in G for c in f.coefficients());assert den(0,0);print('GBdone',len(G),'den_degree',den.degree(),'sec',time.time()-start,flush=True)
# Exact Buchberger GB frombackend is monic; prove specialized leadingideal unchangedatbase.
U=PolynomialRing(QQ,6,'x',order='degrevlex');G0=[U({e:QQ(c.numerator()(0,0)/c.denominator()(0,0))for e,c in f.dict().items()})for f in G];assert [f.lm()for f in G0]==[U(f.lm())for f in G];assert U.ideal(G0).groebner_basis()==Sequence(G0,universe=U)
# Coefficients of generatorsinG andGingenerators need denominatorsaswell: equality verifiedbydivisionbothways overBF; saturatingparameterpossible so retain originalNNcoeff denominator+changeofbasis via quotient lifting.
# Since G computed fromI may involve parameterdivision, verify actualideal equality afterlocalizing additionalliftmatrixdenominators.
J=T.ideal(G);assert J==I
# Singular lift givesmatrix expressing G in original4generators.
try:
 liftrows=[f.lift(I)for f in G];assert all(sum(u*v for u,v in zip(row,I.gens()))==f for row,f in zip(liftrows,G));liftden=lcm(B(c.denominator())for row in liftrows for pol in row for c in pol.coefficients());assert liftden(0,0);liftstatus='unitatbase';den=lcm(den,liftden)
except Exception as e:liftstatus='missinggeneratorlift:'+str(e)[:180]
out=dict(schema='Theory434ActualCubicTwoParameterGroebnerChart-v1',parameters={'a0':'b','a4':'s-1/3','allother':'actualbasevalues'},groebner_basis=list(map(str,G)),monic=True,coefficient_denominator=str(den),denominator_at_base=str(den(0,0)),leadingmonomials=list(map(str,[f.lm()for f in G])),base_specialization_is_same_GB=True,generator_lift_status=liftstatus,flatness_claim='MonicGBfamilyflat overD(den); equalitywithactual4generatorfamilyrequiresgeneratorliftstatusunitatbase',remaining='Full8parameterchart, globalHilbertembeddingandoriginalperiod/Hodgecomparison',automatic_promotions=0,seconds=time.time()-start)
(D/'cubic-boundary-flat-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
