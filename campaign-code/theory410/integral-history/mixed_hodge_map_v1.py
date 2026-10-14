from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K=NumberField(PolynomialRing(QQ,'c').gen()**3-3,'c');c=K.gen();F=FunctionField(K,'x');x=F.gen();R=PolynomialRing(F,'w');FF=F.extension(R.gen()**3-x*(x*x-1)*(x*x-4),'w');w=FF.gen();x=FF(x);pol=x*(x*x-1)*(x*x-4);T=(w*w+c*c*x*x)/(c*x*w);Z=(x**4-4)*(w+c*x)/(c*c*x*w*w)
assert Z**2==(T+2)*(T**3-3*T+K(10)/3)
# Derivation through the actual cubic function field.
pprime=5*x**4-15*x*x+4;dw=pprime/(3*w*w)
def deriv(y):
 a=y.list();return sum(FF(a[i].derivative())*w**i+FF(a[i])*i*w**(i-1)*dw for i in range(len(a)))
omega=deriv(T)/Z;cs=omega.list()+[F(0)]*3;low=[cs[0],cs[2]*F(pol),cs[1]*F(pol)]
assert low[0]==0
# omega = low1 /w +low2/w², q2/q4 underw=v².
form=str(low[1])+' dx/v² + ('+str(low[2])+') dx/v⁴'
assert omega==FF(low[1])/w+FF(low[2])/(w*w)
out={'schema':'Theory410ActualMixedSectorCompilerCurveMap-v1','curve':'v^6=x(x²−1)(x²−4), lambda0 inactualperiodfamily viax=t−2','coefficient_field':'Q(c), c³=3, fixedcomplexplace c>0','trigonal_quotient':'w=v²; w³=x(x²−1)(x²−4)','Eplus_equation':'Z²=(T+2)(T³−3T+10/3)','T':str(T),'Z':str(Z),'actual_equation_residual_zero':True,'pullback_dT_over_Z':form,'q2_coefficient':str(low[1]),'q4_coefficient':str(low[2]),'map_degree':8,'degree_provenance':'FullC6→C3degree2 followed by inherited actualC3→Eplusdegree4.','mixed_target':'Pair this actual nonconstantC6→Eplus map with either primitive6 rank2 quotient C6→E_zeta fromhodge-quotient-v1. E_zeta isisomorphic overC to thecompilerEomega(Y²=X³−1). Pullbacks are disjointincharacters: evenq2/q4 versusprimitiveq1/q5, so combined H1 map torationalH1(A) hasrank4 and yields a surjectiveJac(C6)→A overC.','scope':'The Eplus map has actual rationalformulas atlambda0. The Eomegacomponent has an actualintegralHodge existence proof but its polynomialformulas and comparisonnormalization withcompilerEomega remain pending. Thus no fullyeffectiveequations forthepair, integralcompiler134marking orgeometricWork2P isclaimed.','deck_guard':'The Eplus mapmixesq2/q4 and doesnotgivea scalarorder3 actiononthenonCMEplus. Do not impose diag(−I,Phi6) targetdeckaction. Genericfamilylambda lacks this displayed symmetricquintic map.','remaining':'EffectiveEomegaquotientformulas, both pullbacks ontheoriginal20cyclemarking and integralAmarks; cochain/cup/residuecomparison andfamilytransport awayfromlambda0.','automatic_promotions':0}
(D/'mixed-hodge-map-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual Eplus q2/q4 differential',form)
