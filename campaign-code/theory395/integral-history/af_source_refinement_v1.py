from pathlib import Path
from itertools import product
from sage.all import matrix,vector,QQ
import json
D=Path(__file__).parent;N=6;Id=matrix.identity(QQ,6)
def unit(i,j):return matrix(QQ,6,6,{(i,j):1})
def E0(X):return X.trace()/6*Id
def E2(X):
 B=matrix(QQ,2,2,lambda a,c:sum(X[3*a+b,3*c+b]for b in range(3))/3)
 return B.tensor_product(matrix.identity(QQ,3))
def L(X):return 4*(E2(X)-E0(X))+8*(X-E2(X))
checks=0
for i,j,k,l in product(range(6),repeat=4):
 X,Y=unit(i,j),unit(k,l);assert (X.transpose()*L(Y)).trace()==(L(X).transpose()*Y).trace();checks+=1
assert L(Id)==0
op=matrix(QQ,36,36,lambda row,col:L(unit(col//6,col%6))[row//6,row%6]);assert op.eigenvalues().count(0)==1 and op.eigenvalues().count(4)==3 and op.eigenvalues().count(8)==32
s=Path('campaign-code/theory393/integral-history/path_laplacian_v1.py').read_text();ns={'matrix':matrix,'vector':vector,'QQ':QQ,'Q':lambda a,b=1:QQ(a)/b,'product':product};exec(s[s.index('def execute('):s.index('a=execute(')],ns);source=matrix(QQ,ns['execute']([2,3])['Laplacian']);diag=matrix(QQ,6,6,lambda i,j:L(unit(j,j))[i,i]);assert diag==-source
rows=[]
for k in range(4):rows.append(dict(block=k,binary_eigenvalue=str(QQ(26*6**k-6)/5),ternary_eigenvalue=str(QQ(46*6**k-6)/5),matrix_detail_multiplicities=[3*36**k,32*36**k],diagonal_detail_multiplicities=[6**k,4*6**k]))
out=dict(schema='Theory395AFSourceOrderedRefinement-v1',test=67,actual_receiver='Actual balancedAF three-step tail has2binary and3ternary legal choices, six uniform PFconditional tails; retain the orderbinarythen ternary.',finite_operator='L=4(E_M2-E_scalar)+8(I-E_M2) on M2 tensor M3=M6; E_M2 is normalizedpartialtraceoverM3.',finite_matrix_eigenmultiplicities={'0':1,'4':3,'8':32},diagonal_eigenmultiplicities={'0':1,'4':1,'8':4},matrixunit_GNS_adjoint_checks=checks,diagonal_source_matrix_exact=True,rows=rows,infinite_operator='At each actualbalancedstage insert A_n tensorM2 tensorI3. WithE_r the successive PFexpectations, use Lsrc=sum_r lambda_r(E_r-E_(r-1)), lambda_(2k+1)=(26*6^k-6)/5,lambda_(2k+2)=(46*6^k-6)/5. The nontracialbasePFdensity tensoreduniformtail ispreserved; allninecentral summandsarefixed.',domain='sum_r lambda_r² ||(E_r-E_(r-1))x||_phi²<infinity; algebraicAFunioncore. Lambda increases, so exp(-tLsrc) is a positiveconvexcombination ofnestedphi-preserving expectations, hence normalunitalCPandphi-preserving. Root395 provides the actualPF expectations; these eigenvalues implement the inspectedsource formula.',important_distinction='Rootcoarse16^n generator isnot the literalorderedsource Laplacian: alreadythefirstsix-tail diagonalhas4 and8, whereas thecoarsedetail givesone16 eigenvalue. The newintermediateM2filtration suppliesanactualoffdiagonalextension matchingthat source, with a differentgrowth/heatlaw.',heat_guard='Fullmatrixdetailgrows36perbalancedstage whileeigenvaluesgrow6; spectralabscissa2 for theM6tail factor, distinctfromlog36/log16 forrootcoarsegenerator and1/4binaryCantor. No originalgraphCstar/physicaloperator/coreidentification.',next='Compare thisordered-source AFgenerator and thecoarsemetric generator byactualrelative forms/expectations; supply originalphysicalstateandfourcolour875-startadapter separately.',automatic_promotions=0)
(D/'af-source-refinement-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('AFsource exactM6',checks,'eigenspaces1,3,32')
