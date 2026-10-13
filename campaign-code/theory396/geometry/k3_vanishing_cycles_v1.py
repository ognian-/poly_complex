from sage.all import *
from pathlib import Path
from itertools import product
import json,hashlib
P=Path(__file__).parent
U=lambda n:matrix(ZZ,n,lambda i,j:int(i==j)-int(j==i+1))
L4=U(4);L5=U(5);L=L4.tensor_product(L5);G=-L-L.transpose()
C=(-L5.inverse()*L5.transpose()).change_ring(ZZ);S=identity_matrix(ZZ,4).tensor_product(C*C)
assert S**3==1 and S.transpose()*G*S==G and G.det()==5
K=(identity_matrix(ZZ,20)+S+S*S).right_kernel().basis_matrix();N=K*G*K.transpose();A=(S*K.transpose()).transpose()*K.transpose().matrix_from_rows(K.pivots()).inverse()if False else K.transpose().solve_right(S*K.transpose())
assert K.nrows()==16 and N.det()==81 and A.denominator()==1 and A**3==1 and A.transpose()*N*A==N
assert N.elementary_divisors()==[1]*12+[3]*4
# Actual saturatedkernel, not rowspace overQ orim(1−S).
assert K.saturation().row_module()==K.row_module()
D,V,W=N.smith_form();inds=[i for i in range(16)if abs(D[i,i])==3];dual=[N.inverse()*V.inverse().column(i)for i in inds];disc=matrix(QQ,4,lambda i,j:dual[i]*N*dual[j])
norms={}
for z in product(range(3),repeat=4):
 q=vector(QQ,z)*disc*vector(QQ,z);q=q-2*floor(q/2);norms[str(q)]=norms.get(str(q),0)+1
assert norms=={'0':21,'2/3':30,'4/3':30}
# Coxeteraction agrees withsixroot rotation inorderedreduced0cycles.
E=matrix(ZZ,6,5,lambda i,j:int(i==j+1)-int(i==j));Rot=matrix(ZZ,6,lambda i,j:int(i==(j+1)%6));Cr=E.solve_right(Rot*E)
# Our Seifert convention usesinversecyclicorientation, recordit ratherthaneraseit.
assert Cr==C and Cr**6==1 and Cr.charpoly()==C.charpoly()
# Periodmatrix onexplicitPhamcycles: full20x20 invertiblecyclotomicmatrix.
F=CyclotomicField(30);z=F.gen();z5=z**6;z6=z**5
Period=matrix(F,20,20,lambda i,j:(z5**((i//5+1)*(j//5+1))-z5**((i//5+1)*(j//5)))*(z6**((i%5+1)*(j%5+1))-z6**((i%5+1)*(j%5)))*(-2))
assert Period.rank()==20
source=Path('../poly-assist/sources/arxiv/2609.27301/source/sections/s02.tex');b=source.read_bytes()
enc=lambda M:[[str(x)for x in r]for r in M.rows()]
out={'schema':'Theory396ActualK3VanishingCycles-v1','automatic_promotions':0,'source':{'path':str(source),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'lines':[403,440],'mechanism':'ActualPhamcycles andthe normalizedBeta-periodformula, not an assertedKugaSatakecorrespondence'},'literal_surface':'V²=X(X−Y)(X−2Y)(X−3Y)(X−4Y)Y−U6 inweightedP(1,1,1,3)','actual_affine_open':'Y!=0: v²=f5(x)−u6','actual_boundary':{'curves':['D+:Y=0,V=iU³','D-:Y=0,V=−iU³'],'Gram':[[-2,3],[3,-2]],'intersection_support':'onepoint [X:Y:U:V]=[1:0:0:0], schemeintersectionmultiplicity3','topological_H1_boundary':0,'sigma_action':'Bothcurves invariant'},'equivariant_deformation':'a_j(t)=(1−t)j+t*zeta5^j, j=0..4, t∈[0,1]; f_t=product(x−a_j(t)). Imaginarypartsoffifthrootsarepairwisedistinct, so rootsnevercollide. Thecompactdouble-sexticfamilyisstayssmooth: branchcurveshavedistinctxrootsandare smoothatY=0 since thecoefficientofYat[1:0:0]is1. BoundaryD±isconstant; nearthecontactpoint theanalyticcoordinateYprime=Y*f_t(1,Y) makesitslocalmodelconstant. Properstratifiedparalleltransportofthispair,averagedoverC3, preservesσandtheaffinecomplement. ThisavoidsassumingnonproperEhresmann.','Pham_fibre':'At t=1, x5−u6−v²=1; changeu andv byconstantphases givesx5+u6+v²=1.','actual_cycles':'Forj=0..3,k=0..4, δ_jk is thealternatingsumofeightoriented2simplices (r_x^(1/5)ζ5^(j+eps_x),r_u^(1/6)ζ6^(k+eps_u),r_v^(1/2)(−1)^eps_v), r_x+r_u+r_v=1, withthecoordinatephasecorrections andtransportbackt=0. Oppositefacescancel.','cycle_basis_count':20,'source_basis_authority':'Sourceexplicitcycles generateintegralhomology;20independentperiodcolumnsprove independence.','Seifert_matrix':enc(L),'intersection_Gram':enc(G),'intersection_derivation':'Orderedpositivepush-offs ofroot-differencearcs haveU_n=diag1,superdiag−1; joinintersectionmultiplicativelygivesU4⊗U5, andsuspensioncomplexdimension2 yields−(L+Lᵗ). Reversingallpush-offconventionsconjugates theCoxeteraction; retainthisorderedconvention.','sigma_matrix':enc(S),'sigma_convention':'Counterclockwiseorderedrootdifferencebasis: C=−U5^-1 U5ᵗ, order6; σ=I4⊗C². This fixeswhichgeneratorζ3 represents.','actual_complement_basis_in_Pham_cycles':enc(K),'complement_Gram':enc(N),'complement_sigma':enc(A),'complement_rank':16,'complement_determinant':81,'complement_Smith':[1]*12+[3]*4,'dual_discriminant_generators':[list(map(str,v))for v in dual],'discriminant_quadratic_Gram':enc(disc),'all81_norm_distribution_mod2':norms,'primitive_compact_complement_argument':'Theactual20cycleintersectionformhasnonzerodeterminant5, sosendingthesecompactcyclesintoH2(S,Z)isinjective. Thelongexactpairsequence hasnoH1oftheboundary (twoP1smeetingatonepoint); itsimageistheorthogonalcomplementofthetwoactualboundaryclasses. Everyσnoninvariantcompactclass isorthogonaltoinvariantboundary, hence liesinthisimage. Thereforetheintegralkernelof1+σ+σ² equals(S^σ)perp integrally. Itsdet81 independentlymatches the395actualprimitiveinvariantlattice.','full_rank16_geometric_Betti_marking':True,'marking_is_algebraic_cycles':False,'ordered_original_radical_quotient_generators_identified':False,'Poincare_KS_normalization':False,'remaining':'Maptheoriginal16radical/quotientgeneratorsintotheseactualtransportedPhamcycles withorderedpathdata, thenidentifythe3primarydiscriminantgluingwiththeactualsixinvariantdivisors. NoneoftheseBetti2spheres isassertedalgebraic, andnoKummerisomorphismorKScyclefollows.','normalized_Pham_period_matrix_rank':20,'periods_on_literal_t0':'Transportedcyclesareliteral; Betaformulaappliesonlyatt1, andt0periodsrequireGaussManintransport, notconstantBeta substitution.'}
P.joinpath('k3-vanishing-cycles-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualPham20sourceadapter; integralrank16complementdet81; fullquadraticdiscriminant')
