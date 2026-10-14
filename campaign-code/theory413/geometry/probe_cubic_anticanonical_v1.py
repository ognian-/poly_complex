from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;p=json.load(open('campaign-code/theory412/geometry/cubic-nonCI-geometry-output-v1.json'))
R=PolynomialRing(QQ,6,'x');x=R.gens();de=R(p['branch_discriminant']);S=PolynomialRing(QQ,names=('a','b','c'));a,b,c=S.gens();hom=R.hom([a*a,a*b,b*b,a*c,b*c,0],S);quartic=hom(de)
assert quartic.degree()==4
sing=S.ideal([quartic.derivative(v)for v in S.gens()]);proj=sing.saturation(S.ideal(a,b,c))[0];assert proj.radical()==S.ideal(a,b)
aff=quartic.subs({c:1});quad=sum(cc*mm for mm,cc in zip(aff.monomials(),aff.coefficients())if mm.degree()==2)
assert quad==a*a-10*a*b+b*b
assert matrix(QQ,[[2,-10],[-10,2]]).det()==-96
out=dict(schema='Theory413CubicAnticanonicalModel-v1',quartic=str(quartic),scroll_rational_parametrization=['a2','ab','b2','ac','bc'],anticanonical_model='eta²=quartic(a,b,c) in P(1,1,1,2)',unique_branch_singular_point=[0,0,1],tangent_cone=str(quad),tangent_discriminant=96,contraction='Theactual(-2)coniccontracts to theuniqueA1point ofthisdegree2delPezzomodel.',hostile='Smoothquartic/ampleanticanonicalassertions fail the exactnode; thismodeldoesnot change[T]=3h2-S.',remaining='Independentoutside-span component or genuinelynon-tautologicalcategoricalobject, with originalmarkedclass computation.',automatic_promotions=0)
(D/'cubic-anticanonical-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS literalquartic andunique ordinarynode')
