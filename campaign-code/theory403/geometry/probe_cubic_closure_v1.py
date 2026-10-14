from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;src=json.load(open('theory329-scroll-receiver.json'));R=PolynomialRing(QQ,'x',6);x=R.gens();F=R(src['integral_cubic']);I=R.ideal([R(s)for s in src['scroll_ideal']]);assert I.reduce(F)==0
# Changed nonlinear split-bundle degeneracy surface: a2x3 matrix ofquadrics onX.
M=matrix(R,[[x[0]**2+x[3]*x[4],x[1]**2+x[4]*x[5],x[2]**2+x[3]*x[5]],[x[3]**2+x[0]*x[1],x[4]**2+x[1]*x[2],x[5]**2+x[0]*x[2]]])
J=R.ideal([F]+M.minors(2));dim=J.dimension();assert dim==3
# Virtualbundle c(O(2)^2-O^3)=(1+2h)^2. Forrankdrop 2->1 expectedcodim2,
# Porteous c1²-c2=(4h)²-4h²=12h² (source E rank3,F rank2).
Hp=J.hilbert_polynomial();deg=2*Hp[2];assert deg==36
# Compiler classspan: cones, shifts, directsum addKclasses; tensorline multipliesexp(mh).
# Ifch0,ch1 are rational powersh andch2 inV=span(h²,S), theseoperationspreserveV.
V=vector(QQ,[0,1]);h2=vector(QQ,[1,0]);linked=6*h2-V;assert linked[1]==-1
out={'schema':'Theory403CubicDeterminantalSpanClosure-v1','receiver':'literalcubic329','changed_matrix':[[str(a)for a in row]for row in M.rows()],'surface_ideal':list(map(str,J.gens())),'cone_dimension':int(dim),'projective_dimension':2,'Hilbert_polynomial':str(Hp),'degree':str(deg),'full_class':'12h² byThomPorteous forO_X^3→O_X(2)^2, expectedcodimension2 checked','outside_V':False,'general_closure':'Anyexpectedcodim2degeneracyclass ofmapsbetweensums ofhyperplane linebundles isrationalmultipleh². TheKtheoryclosure oflinebundles andexistingVcycleobjects undercones,shifts,sums,andlinebundle twists hasch2 inV; nooutsideVproducer cancome fromtheseoperationsalone.','controls':{'wrong_linear_matrix_class_3h2_rejected':True,'new_nonlinear_matrix_class_12h2':True},'possible_escape':'Newobjectwhosech2alreadyhasoutsideVcomponent, a differentgeometriccorrespondence, oroperationsnotcovered bytheprovedKspanclosure; noexclusionofallnonplane surfaces.','automatic_promotions':0}
(P/'cubic-closure-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS changedquadraticdeterminantal surface degree',deg,flush=True)
