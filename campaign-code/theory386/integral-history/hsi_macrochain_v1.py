from pathlib import Path
from itertools import product
import sympy as S,json
D=Path(__file__).resolve().parent;X,Y,T=S.symbols('X Y T');polys=[S.Integer(1),S.Integer(2),S.Integer(3),X,Y,X+Y,2*X,X*X,X*Y,Y*Y]
def key(p):return S.expand(p.subs({X:T,Y:T}))
def eq(a,b):return a[1]==b[1]and key(a[0])==key(b[0])
def plus(a,b):return(S.expand(a[0]+b[0]),a[1]or b[1])
def mul(a,b):return(S.expand(a[0]*b[0]),a[1]or b[1])
def power(a,b):
 if a==(S.Integer(1),False):return a
 if b[1]or b[0].free_symbols:return(S.Integer(0),True)
 return(S.expand(a[0]**int(b[0])),a[1])
pairs=[((a,e),(b,e))for a,b in product(polys,repeat=2)if key(a)==key(b)for e in(False,True)];checks=0
for a,b in pairs:
 for c,d in pairs:
  for op in(plus,mul,power):assert eq(op(a,c),op(b,d));checks+=1
# Distinctsourcevariablesremainrecorded,eventhoughthedeclaredthetaquotientidentifiesthem.
hostile=dict(source_X='X',source_Y='Y',theta_image='T',argument_DAG_identity_claim=False)
# New admissiblepairM subtraction,foddpower,finitemacrochainsremainalgebraic.
rows=[]
for x in(-512,-8,8,512):
 I=lambda z:-S.real_root(z,3)
 a=I(S.Integer(x));b=I(a);assert S.simplify(b-S.real_root(x,9))==0;rows.append(dict(x=x,I=str(a),II=str(b),inverse_involution_claim=False))
out=dict(schema='Theory386HSIAndMacrochain-v1',corrected_exponent_hypothesis='Semiringcongruencetheta reflectseveryconstantclass: p theta n impliesp=n for eachnonnegativeintegern. Inparticularnonconstantexponentsnevermeetconstantclassesand1singleton.',nontrivial_example='N[X,Y]->N[T], X,YmapT;thetaidentifiesXwithYandX^2withXYwhilefixingallconstantsandreflectingconstant/nonconstant.',operation_checks=checks,proof='Additionandmultiplicationdescendbysemiringcongruence. Forconstant exponentn,p->p^n descends. Fornonconstantormarked-infinity exponent,the1classisdistinguishedandallotherbasesgiveinfinity. Retainpolynomialpartandinfinitymarker separately.',inverse_boundary='NoLogorinverseoperationonlargeexponentialalgebraisasserted. OntherationallocalizationofN[X,Y]/theta, nonzerodenominatorguardsandactualshared-atom substitutiongiveaseparatealgebraicconstructor.',DAG_hostile=hostile,macrochain=dict(M='x-y',f='x^3',inverse='realcuberoot(y)',distinguished_constant=0,Stachowiak_axioms=['M(x,0)=x','M(x,x)=0','M(x,M(y,z))=x-y+z=M(z,M(y,x))'],S='x^3-realcuberoot(y)',branch='Uniquerealoddroot;analyticawayfromzero,continuousglobalrealbijectioninverse.',exact_I_II=rows,all_finite_tree_obstruction='EveryfiniteS-expressionoverrationalconstantsisanalgebraicfunctionoftheinputs,byclosureunderrationalarithmeticandrootextraction. Henceexp(x)andlog(x)cannotbeequaltoanysuchtreeonanonemptyopeninterval:analyticcontinuationwouldmakethesetranscendentalfunctionsalgebraic. EquivalentlygloballydefinedrealS treesaresemialgebraic;expgrowthcontradictspolynomialgrowth.',conclusion='ThethreeMaxiomsandbijectivefalonedonotensureanEML-completepair. Thischangedpairisanexplicitbounded-signaturecounterexample,notafailureoftheoriginalexp/LogEMLoperator.'),automatic_promotions=0)
(D/'hsi-macrochain-v1.json').write_text(json.dumps(out,indent=2));print('HSIquotient',checks,'operationchecks;algebraicmacrochainobstruction')
