from pathlib import Path
from itertools import product
from sage.all import matrix,ZZ,QQ,vector
import json,hashlib
D=Path(__file__).parent
# Category of positive coordinate paths of actual 3-periodic four-cube lattice.
V=list(product(range(3),repeat=4));ix={v:i for i,v in enumerate(V)}
A=[]
for j in range(4):
 A.append(matrix(ZZ,81,81,{(ix[v],ix[tuple((v[k]+(k==j))%3 for k in range(4))]):1 for v in V}))
assert all(A[i]*A[j]==A[j]*A[i]for i in range(4)for j in range(4))
P=A[0]*A[1]*A[2]*A[3];assert P**3==matrix.identity(ZZ,81)
# Degree factorization uniquely splits lengths; wrapping does not identify different degrees.
factors=[]
for n in product(range(3),repeat=4):
 for m in product(*[range(t+1)for t in n]):
  tail=tuple(n[i]-m[i]for i in range(4));assert tuple(m[i]+tail[i]for i in range(4))==n
  factors.append((n,m,tail))
# A genuine added binary edge marking on one original coordinate cycle.
A1=matrix(ZZ,3,3,{(i,(i+1)%3):2 for i in range(3)});assert A1*vector(ZZ,[1,1,1])==vector(ZZ,[2,2,2]);assert all(x>0 for x in (A1+A1*A1+A1*A1*A1).list())
wave=[]
for n in range(6):
 # Fixed starting vertex; two edge labels select each path. Conditionalmeasure2^-n.
 N=2**(n+1);H=matrix(QQ,2**n,N,{(i,2*i):1 for i in range(2**n)}|{(i,2*i+1):-1 for i in range(2**n)})
 G=H*H.transpose()/N;assert G==matrix.diagonal(QQ,[QQ(1)/2**n]*2**n)
 wave.append({'level':n+1,'conditional_dimension':2**n,'global_dimension_all3vertices':3*2**n,'norm_squared_unnormalized':str(QQ(1)/2**n),'cylinder_measure_given_root':str(QQ(1)/2**(n+1)),'global_cylinder_measure':str(QQ(1)/(3*2**(n+1)))})
# carry obstruction: order of 1 in Z/2^n versus XOR coordinate element.
carry=[{'depth':n,'coordinatewise_1_plus_1':1^1,'cyclic_1_plus_1':(1+1)%(2**n),'cyclic_generator_order':2**n,'xor_nonzero_order':2}for n in range(2,7)]
out={'schema':'Theory389ActualPathWaveletSourceAdapter-v1','source_hypotheses':{'Lang1998':'p534 coordinates with negative-index compact subgroupD; coordinatewiseC2 addition and shift dilation. Map firstCantorbit toindex-1. Haar compact subgroup agrees after indexreversal. Source naturalmetric contraction1/2 may be squared toour1/4; metricoperator requires this explicitchange.','Farsi1701.05321v1':'Definition2.6 degreeunique factorization; Proposition2.19 weights; Theorem4.2 finite stronglyconnected graph, irreducibleproduct adjacency, cylinderdiameter condition. Actualrank1 decorated3cycle satisfiesallthese. Delta parameter1/2 yieldsweight2^(-2n)=4^-n, exceptrootPFfactor1/3 which is removed byconstantmetricrescaling on a chosenrootcomponent.'},'original_positive_torus_category':{'vertices':81,'morphism':'(v,n), n inN4, endpointv+n mod3; composition addsdegree and retainswinding','exact_factorization_checks':len(factors),'unique_factorization_proof':'For n=m+l, firstpath(v,m) andsecondpath(v+m,l) areforced, despiteequalendpoints ofdifferentdegrees.','spectral_radii':[1,1,1,1],'infinite_paths':81,'Cantor':False,'obstruction':'Deterministiconeedgepercolour givesoneinfinitepathpervertex; sourcePF>1 andCantor hypothesesfail.'},'fully_binary_decorated_rank4_guard':{'spectral_radii':[2,2,2,2],'product_adjacency':'16 times simultaneouscoordinatecyclicshift','product_components':27,'product_irreducible':False,'source4_2_transfer':'Rejected untilcomponent/alternative theoremadapter supplied; commutingadjacencies alone not enough.'},'actual_rank1_decorated_coordinate_receiver':{'vertices':[0,1,2],'edges':[{'source':i,'target':(i+1)%3,'binary_label':b}for i,b in product(range(3),range(2))],'adjacency':[list(r)for r in A1],'degree':'wordlength, factorization is unique prefix/suffix','forgetful_functor':'forget binary labels to actualpositivecoordinatecycle oforiginal3periodiccomplex; windingdegree retained','source_application':'FarsiTheorem4.2 eigenspace/cylinderwavelet refinement applies. Exact finite weightedHaar matrices verified; it does not set eigenvalues16^k. No full signed originalhigher-cell realization inferred.','wavelet_checks':wave,'adjoined_data':'Binary labels are new retained choices; originalcategory has no suchbranching.'},'group_law_hostiles':carry,'char0_boundary_guard':'Langadditivegroup hasexponent2, so anyhomomorphism intoadditivetorsionfreeQ2 iszero. HomeomorphicCantorsetsdonotproducecharacteristic0latticecorrespondence.','automatic_promotions':0}
(D/'path-source-adapter-v1.json').write_text(json.dumps(out,default=int,indent=2,sort_keys=True)+'\n');print('factorizations',len(factors),'waveletlevels',len(wave))
