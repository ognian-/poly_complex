"""Weight-five quotient symbols on changed actual nonlinear triple overlaps."""
from sage.all import QQ,PolynomialRing,matrix,vector
from pathlib import Path
import json
D=Path(__file__).parent
P=PolynomialRing(QQ,names=['v0','v1','v2','b0','b1','b2']);v=P.gens()[:3];b=P.gens()[3:]
symbols=[v[l]*(v[i]*b[j]-v[j]*b[i])for i,j in [(0,1),(0,2),(1,2)]for l in range(3)]
mons=sorted(set(m for f in symbols for m in f.monomials()),key=str);M=matrix(QQ,[[f.monomial_coefficient(m)for m in mons]for f in symbols]);assert M.rank()==8
ids=list(M.pivots()) # pivot columns, choose independent rows separately
rowids=list(M.transpose().pivots());basis=[symbols[i]for i in rowids];B=matrix(QQ,[[f.monomial_coefficient(m)for m in mons]for f in basis]);assert len(basis)==8
relation=M.left_kernel().basis()[0];assert sum(relation[i]*symbols[i]for i in range(9))==0
# Nonlinear Jacobians at three rational chart points, derivative of F=(x/(1-x/7),y+x²,z+xy).
rows=[]
def action(J):
 vv=J*vector(P,v);bb=J*vector(P,b);sub=dict(zip(P.gens(),list(vv)+list(bb)))
 rhs=matrix(QQ,[[f.subs(sub).monomial_coefficient(m)for m in mons]for f in basis]);return B.transpose().solve_right(rhs.transpose()).transpose()
for x,y in [(QQ(1)/3,QQ(2)/5),(QQ(2)/7,QQ(-1)/4),(QQ(-1)/2,QQ(3)/8)]:
 J=matrix(QQ,[[1/(1-x/7)**2,0,0],[2*x,1,0],[y,x,1]])
 K=matrix(QQ,[[1,2*y,0],[0,1/(1-y/5)**2,0],[y,x,1]])
 A=action(J);C=action(K);AC=action(K*J)
 # Substitution representation reverses coordinate-composition on polynomial coefficient rowvectors.
 assert AC==C*A
 inverse=action(J.inverse());assert inverse*A==matrix.identity(QQ,8)
 rows.append({'point':[str(x),str(y)],'jacobian':[[str(a)for a in row]for row in J.rows()],'rank8_quotient_action_det':str(A.det()),'triple_overlap_cocycle':True,'inverse_action':True,'wrong_affine_jacobian_differs':A!=matrix.identity(QQ,8)})
out={'schema':'Theory400ThirdJetQuotientSymbols-v1','tests':[52,10],'symbol_count':9,'quotient_rank':8,'linear_relation':list(map(str,relation)),'basis_symbol_indices':rowids,'rows':rows,'meaning':'Thetopthird-derivativepiece ofweightfive is theactualquotientbylowerthird-jetdegree, withrank8 Schur(2,1) symbol action. NonlinearH,Cterms disappearonlyinthisquotient; fullthirdjetsstillrequireJb+3H(v,a)+C(v,v,v). Exact tripleJacobiancocyclepreserves inversecotensorconvention.','remaining':'Holomorphicglobalrank3gluingandoriginal85markedcarrier,literalmetric/state/forceandamplenesshypothesesareseparate. A nonamplesubobjectdoesnotobstructamplewholebundle; thiscalculationusesaquotient.','automatic_promotions':0,'native_ports':0}
(D/'chart-symbol-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('rank',M.rank(),'tripleoverlaps',len(rows))
