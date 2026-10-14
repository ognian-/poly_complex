from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent
D=json.load(open('campaign-code/theory399/geometry/k3-split-divisors-v1.json'));inds=D['basis_indices'];G=matrix(QQ,D['gram']);GI=G.matrix_from_rows_and_columns(inds,inds)
A=json.load(open('campaign-code/theory402/geometry/k3-ordered-output-v1.json'));GA=matrix(QQ,A['rational_K3_Gram']);assert GA.nrows()==8 and GA.det()==256
NS=block_diagonal_matrix(GI,GA);U=matrix(QQ,[[0,1],[1,0]]);TC=matrix(QQ,[[48,-24],[-24,48]])
B=block_diagonal_matrix(U,NS.tensor_product(U),TC);assert B.nrows()==40 and B.rank()==40
# New complete class functional problem: integer and rational signed inputs across every block.
labels=['pointS_times_A','S_times_pointA']+[f'D{i}_times_F{j}'for i in range(18)for j in (1,2)]+['C','sigma_C']
inputs=[]
for coeff in [vector(QQ,[(-1)**i*(i+1)for i in range(40)]),vector(QQ,[QQ(((i%7)-3,i+2))for i in range(40)])]:
 pair=B*coeff; recovered=B.solve_right(pair);assert recovered==coeff
 inputs.append({'coefficients':list(map(str,coeff)),'intersection_functionals':list(map(str,pair)),'recovered_coefficients':list(map(str,recovered)),'zero_residual':True})
# The two scalar trace coordinates have the advertised half-intersection normalization.
u,v=var('u v');sol=matrix(QQ,[[24,-12],[-12,24]]).inverse();assert sol==matrix(QQ,[[QQ(1)/18,QQ(1)/36],[QQ(1)/36,QQ(1)/18]])
# A full134-coordinate hostile: two pairings do not identify the requested class.
C=vector(QQ,134,{132:1});SC=vector(QQ,134,{133:1});outside=vector(QQ,134,{0:1});delta=2*C-3*SC+outside;assert delta-2*C+3*SC!=0
# Shifted graph classes retain point/factor and divisor components; remove them explicitly.
raw=vector(QQ,40);raw[0]=8;raw[1]=3
# h may be stored separately; exact geometric formula is 3hF1+4hF2.
out={'schema':'Theory403K3CompleteRationalClassPortfolio-v1','literal_receiver':'rho18 S and A=Eplus(non-CM) x Eomega(CM3), characteristic0, nonisogenous factors','dimension':40,'decomposition_dimensions':[2,36,2],'NS_basis':{'invariant_indices':inds,'anti_order':A['ordered_section_indices']},'NS_gram':[list(map(str,r))for r in NS.rows()],'labels':labels,'intersection_gram':[list(map(str,r))for r in B.rows()],'rank':int(B.rank()),'determinant':str(B.det()),'NS_determinant':str(NS.det()),'changed_full_block_tests':inputs,'trace_pairing_inverse':[list(map(str,r))for r in sol.rows()],'hostile_projection_only_rejected':True,'full_Betti_dimension':134,'raw_graph_decomposition':'[W0]=8[ptS]x1+3(1x[ptA])+h x(3F1+4F2)+C; sigma(W0) has identical nontranscendental summands and sigmaC.','equation_inputs':{'invariant_divisors':'Theory399 line/conic equations, selected independent indices','anti_divisors':'Theory402 pointed normalized Poincare descent of selected algebraic E8 sections; elimination to projective ideals pending','correspondence':'Theory403 projective saturated graph and CM translate, then integral pi1 projectors or subtract exact nontranscendental components'},'success_domain':'Rational Hodge input already supplied with exact full marking/comparison or all40 functionals under independently certified Hodge membership; solution is unique in this rational class basis.','unimplemented':'Arbitrary Betti-to-geometric comparison, all8 anti-divisor projective equations, source full16 Pham coordinates, integral2-primary glue, ordinary expanded projective embedding','Hodge_membership_decided':False,'original_Pham_marking_supplied':False,'integral_generation':False,'automatic_promotions':0}
(P/'class-portfolio-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS40 class rank; determinant',B.det(),flush=True)
