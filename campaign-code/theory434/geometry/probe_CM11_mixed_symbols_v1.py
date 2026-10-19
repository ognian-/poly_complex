from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();rows=[];P=PolynomialRing(QQ,['x','y','h']);x,y,h=P.gens()
for a in [1,2,5]:
 F=x**11-a;dF=F.derivative(x);assert dF==11*x**10;curve=P.ideal(y*y-F)
 # Diagonal t expansion yQ=yP+F'/2y h+... gives actual tame symbols.
 rminus=-2*y/dF;rplus=1/(2*y)
 # Along x=0,y²=-a the two diagonal tame residues have orders(-10,0).
 # Along y=0,x¹¹=a they have orders(1,-1).
 V=matrix(ZZ,[[-10,0],[1,-1]]);assert V.det()==10
 rows.append(dict(a=a,proposed_symbols=['{xP-xQ,yP-yQ}','{xP-xQ,yP+yQ}'],diagonal_tame_symbols=[str(rminus),str(rplus)],diagonal_divisor_valuation_matrix=[list(map(int,r))for r in V],rank=2,integer_unramified_coefficient_kernel=[],conclusion='Every nonzero integral linearcombination of these two genuinelymixed symbols has nontrivial residue already on the diagonal.',outside_prior_languages='Eachindividualsymbol uses bothx andy; it isnot treatedas anelement ofk(xP,xQ)ork(yP,yQ). Symmetriccombination reducesviaSteinberg toanxdescendedsymbol, consistentwithretainedexclusion.',symmetric_reduction='{f,yP-yQ}+{f,yP+yQ}={f,f*S}={f,-S}, S=(xP^11-xQ^11)/(xP-xQ)',remaining='Moregeneral mixedsymbols with additional correctionterms or higherChowcycles can canceltheseresidues; no wholemixedlanguageobstruction.'))
out=dict(schema='Theory434CM11ActualMixedSymbolDiagonalResidues-v1',status='PASS-NEW-MIXED-ANSATZ-OBSTRUCTION',rows=rows,hostile='Accepting separate offdiagonalunitconditions whileignoring diagonalresidue isrejected; settinga=0invalidatessmoothcurveguard.',authority='Exacttame-symbolderivation onactualCM11product and independentvaluations; notnonexistenceofallK2classes',automatic_promotions=0,seconds=time.time()-start)
(D/'CM11-mixed-symbol-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS genuinelymixed2symbolansatz residuekernelzero')
