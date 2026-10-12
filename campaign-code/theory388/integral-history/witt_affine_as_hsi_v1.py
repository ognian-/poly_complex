from pathlib import Path
from itertools import product
from fractions import Fraction as Q
from sage.all import matrix,vector,ZZ,QQ,PolynomialRing,GF
import sympy as S,json,gzip,hashlib
D=Path(__file__).parent
# Finite Roos complex of actual coefficient truncations with compact-family parameter.
# P=[Z --3--> Z] is perfect, so tensorcommutesproductsandfibres termwise.
rows=[]
for n,s in product([2,3,4],[1,2,5]):
 # Integer free resolutions of (Z/3^n)^s and its reduction, including torsion.
 dn=3**n*matrix.identity(ZZ,s);dm=3**(n-1)*matrix.identity(ZZ,s);f0=matrix.identity(ZZ,s);fm=3*matrix.identity(ZZ,s);assert f0*dn==dm*fm
 # Tensor with resolution P: total degrees-2,-1,0. differential signed.
 d2=matrix.block(ZZ,[[dn],[-3*matrix.identity(ZZ,s)]]);d1=matrix.block(ZZ,[[3*matrix.identity(ZZ,s),dn]]);assert d1*d2==0
 # Tensor/reduction naturality at bothresolutiondegrees.
 fmid=matrix.block_diagonal(f0,fm);assert fmid*d2==matrix.block(ZZ,[[dm],[-3*matrix.identity(ZZ,s)]])*fm and f0*d1==matrix.block(ZZ,[[3*matrix.identity(ZZ,s),dm]])*fmid
 rows.append({'length':n,'compact_parameter_cardinality':s,'free_resolution_differential':[list(r)for r in dn],'reduction_degrees_minus1_0':[list(map(list,fm)),list(map(list,f0))],'tensor_dminus2':[list(r)for r in d2],'tensor_dminus1':[list(r)for r in d1],'exchange_map':'identity on bothP summands in everyRoosdegree; commutes with1-shift andtensor signs','exchange_cone':'contractible by h(b,a)=(0,b) for Cone(id); bothcohomologicalpositions0','uniform_bound':'All scalar entriesinZ3; maxp-adicoperatornorm<=1, independentn andfinitecompactcardinalitys.'})
witt={'same_actual_pro_system':'C_n=W_n(k) tensor^L_solid,A_n K_n, with H0=W_n(k)^2,H1=B_n retained from387; C=Rlim C_n','actual_analytic_candidate_functor':'For derivedpcomplete solidA_infmodules M, Fhat(M)=Rlim_n(W_n(k) tensor^L_solid,A_inf M). This definition specifies a derivedadic functor; identifyingitwithaseparately chosenanalyticringspecializationrequiresa typedringmapandbasechange.','actual_partial_exchange':'(Rlim C_n) tensor^L_Z3 Z/3 -> Rlim(C_n tensor^L_Z3 Z/3). This map is an equivalence becauseZ/3 isrepresentedbythe finitefree2termP. It is notthe missingA_inf->W(k) interchange.','finite_exact_checks':rows,'same_system_cohomology_after_mod3':{'Hminus1':'W(k)^2[3]=0','H0_exact_sequence':'0 -> k² -> H0 -> Bhat[3] ->0','H1':'Bhat/3 Bhat','retain_Bhat_nonzero':True},'full_galois':'PerfectscalarP hastrivialGaction; identityexchangecommuteswithdiag(u_g h_g,phi(u_g h_g)) semilinear on bothcosets andtheomega_n dividedtwist. Noadditionalswap.','missing_geometric_period_map':'Originalperiodcomparison target is0at eachlevel, hencemapC->0 hasCone=C[1]:H^-1=W(k)^2,H0=Bhat. This geometriccomparisondefect isdistinct from thezeroexchangecone.','hostile':'Replacingderivedtensorbyunderived deletes H0extensionBhat[3] andfiniteTor; usingperfectZ/3 exchangefornonperfectW(k)change isrejected.','original_SL2_Nygaard':'NoFrobeniussemilinearfilteredSL2 complex withspecifiedincomingd2targetsupplied; p-cone calculationcannotserveasthatproducer.'}
# Same affine cubic, changed primitive deck translation and wholeextension presentation.
J=matrix(ZZ,[[0,1],[-1,0]]);A=matrix.block_diagonal(J,matrix.identity(ZZ,2));v=vector(ZZ,[0,0,3,7]);aa=v/4;branch=[]
for k in range(1,5):
 t=sum((A**i*aa for i in range(k)),vector(QQ,4));branch.append({'k':k,'linear':[list(r)for r in A**k],'translation':list(map(str,t))})
assert t==v
rels=matrix(ZZ,5,5);rels[:4,:4]=A-matrix.identity(ZZ,4);rels[:,4]=vector(ZZ,[-int(x)for x in v]+[4]);sn,uu,vv=rels.smith_form();ds=[abs(int(x))for x in sn.diagonal()if x]
xi=vector(ZZ,[0,0,-1,1]);assert xi*v==4
# Explicit original periodmap85->4 keepscompactrows; rowdependency81stars stayspresent.
P=matrix(ZZ,4,85,{(j,81+j):1 for j in range(4)});assert P.rank()==4
log={'carrier':'Same affinefamily y²=x³+s²x²−x times E_2i; nochangeofopen','branch_roots':'r±=(-s²±sqrt(s^4+4))/2; alpha,beta liftedorientedsegments withalpha dot beta=1','deck':'rho=(-x,-iy,is), J⊕I onmarkedH1','changed_primitive_period':list(v),'all_quarter_deck_transitions':branch,'full_abelian_boundary_cone_presentation':[list(r)for r in rels],'Smith_nonzero':ds,'free_rank':5-len(ds),'xi_functional':list(xi),'xi_extension_value':1,'original_xi_last_coordinate_extension':'7/4 nonintegral','original85_to_compact4_matrix':[list(r)for r in P],'original_star_guard':'81starrows withonerelation=rank80, plus4compact. Completedtorusmapkillsallstarcycles; itdoesnotpreservefull85receiver.','same_open_compactification':'Source31geometrylanechecksseparately; nofullnormalizedsourceperiodfamilyclaimed.'}
# Genus3curve actual quotientnorm: baseP1hasH1=0, so geometric normnecessarilyzero.
C=matrix(ZZ,[[0,-1],[1,-1]]);Om=matrix(ZZ,[[0,1],[-1,0]]);assert C**3==matrix.identity(ZZ,2) and C.transpose()*Om*C==Om
characters=[(0,1),(1,1),(2,1)];deck=[]
for a,b in product(range(3),repeat=2):deck.append(matrix.block_diagonal(*[C**((u*a+v0*b)%3)for u,v0 in characters]))
Norm=sum(deck,matrix.zero(ZZ,6,6));assert Norm==0
asdata={'curve':'v³-v=y⁴-y² overF3; pi to t=y³-y hasdegree9 andbaseP1','geometric_norm_H1':'H1(C,Z_l)->H1(P1,Z_l)=0 for l!=3, so normmapzero. PullbackthenNormzero, not9Id onH1(C). Degree9 occursnormpullback onbaseH0.','integral_rank6_candidate_character_lattice':'ThreeZ2[ζ3]pairs withcharacters(0,1),(1,1),(2,1); preserveJ⊕J⊕J','deck_matrices':[[list(r)for r in m]for m in deck],'sum_deck_trace':[list(r)for r in Norm],'geometric_basis_supplied':False,'geometric_basis_obstruction':'Characterdecompositionandrank6 symplecticmodel do notspecifyactualTatecyclesorprimemarking. NeedJacobianspecialization/étalecomparison carrying thesebasisvectors.','coefficient2':'9unitbuttraceonH1still0becausebaseH1=0','coefficient3':'Prime-to3etaleTatemarkingunavailable;9notinvertible. Crystalline/Dieudonnerealizationdistinct.','Milnor_F4t':'K2symbol{t,a} tameat t=0 givesa^-1underconvention∂{u,t}=u; choosea inF4*order3, soresiduenonzero3torsion. Mod2 quotientF4*/squareszero, mod3retainsorder3. No realizationmapfromchar3curve tochar2field.'}
F4=GF(4,'a');a=F4.gen();assert a**3==1 and a!=1;asdata['Milnor_computed_residue']=str(1/a)
# Strong typedpartialdomainclosure, not impossible totalrealclosurecontainingc=1.
x=S.symbols('x',positive=True);E=lambda a,b:S.exp(a)-S.log(b);macro=[('x',x,'x>0'),('logx',S.log(x),'x>0'),('exp_logx',S.exp(S.log(x)),'x>0'),('E_logx_x',E(S.log(x),x),'x>0'),('reciprocalx',1/x,'x!=0'),('E_neglogx_1',E(-S.log(x),S.Integer(1)),'x>0')];assert S.simplify(macro[-1][1]-1/x)==0
I=lambda x:E(S.Integer(1),x);II=S.simplify(I(I(x)));assert II.subs(x,1)==S.E-1
hsi={'strict_hypothesis':'A typedpartialexponentialfield withconstant1, arithmetic/localizationatnonzeroelements, chosenprincipalLogonC*, exp, andeveryexpressionnode carries itsdomain/branchwitness. Require substitutioncompatibilityonlyoncommonadmissibledomains. This isstrongerthanpositivepolynomialHSIanddoesnotinferpureSgeneration.','total_real_domain_obstruction':'IfDcontains1 andisclosedunderLogwhereLogmustbeeverywhereonD, then0=Log1inD andLog0undefined. ThusnototalrealLog-closedDcontaining1exists.','changed_scalar_macrochain':[{'name':a,'expression':str(b),'guard':c,'at_x_3_2':str(b.subs(x,S.Rational(3,2)))}for a,b,c in macro],'I_II_control':{'I':'E(1,x)=e−Logx','II':str(II),'domain':'0<x<exp(e)','at1':str(S.E-1),'involution':False},'new_invariant':'Affine-onlysourceS=x-y+2 stillhasallmixedsecondderivatives0andI²=id. Literalexp/Logmacrocontains1/xwithsecondderivative2/x³nonzero. Strongerpartialclosurealoneisnotapure-Scompilerproof.','positive_polynomial_receiver':'N[X,Y]->N[T],X=T²,Y=T; localizingrequiresnonzerodenominator; LogTonlydefinedonpositiveT ormarkedcomplexbranch; cannotidentifyfinite tagstatewiththisquotient.'}
out={'schema':'Theory388WittAffineASHsi-v1','witt':witt,'affine':log,'artin_schreier':asdata,'hsi':hsi,'automatic_promotions':0}
(D/'witt-affine-as-hsi-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,default=int).encode(),mtime=0));print('perfectmod3exchange checks',len(rows),'affineSmith',ds,'ASnormzero; HSIpartialdomains')
