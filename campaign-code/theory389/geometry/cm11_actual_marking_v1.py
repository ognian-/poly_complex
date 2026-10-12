from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;F=GF(3**5,'a');a=F.multiplicative_generator();K=CyclotomicField(11);z=K.gen();g=sum(kronecker(k,11)*z**k for k in range(1,11));alpha=-12+3*g;log={a**j:j for j in range(242)}
def quad(t):return 0 if not t else (1 if t**121==1 else -1)
jac=-sum(z**(log[t]%11)*quad(t-1)for t in F if t);assert jac in [alpha,alpha.conjugate()]
# Direct rationalpointcount isconsumedonlyasnewJacobi/fullEnd proofinput.
N=1+sum(1+quad(x**11-1)for x in F);assert 244-N==-120
# ExactFrobeniuspolynomial andtwo5dimensionalisotypicblocks.
x=PolynomialRing(QQ,'x').gen();poly=x**10+24*x**5+243;assert poly.is_irreducible()
out={'schema':'Theory389CM11ActualOrientation-v1','automatic_promotions':0,'finite_field_modulus':str(F.modulus()),'multiplicative_generator':str(a),'finite_primitive_eleventh_root':str(a**22),'Jacobi_character':'chi(a^j)=zeta11^j; chi(0)=0','Jacobi_eigenvalue_formula':'−sum_(t∈F243*) chi(t) quadratic(t−1)','Jacobi_eigenvalue':str(jac),'alpha_plus':str(alpha),'matches_plus':jac==alpha,'character_convention_guard':'χversusinverseχ swaps thetwo eigenvalueblocks; thisartifactpinsexplicitfinitecharacterandJacobisum. ζactiononcohomologymustretainpullback/pushforwardvariance. Theglobalinvariants, maximalorder andfixeddegree areinvariantunderconjugatingthecentralchoice.','actual_zeta_orientation':'Choose actualprimitiveautomorphismζ among itsnonsquarerescalings soπ5=−12+3g(ζ). Suchchoiceexistsbecauseπ5centralizesmaximalKandhastherootsα,barα, andnonsquarerescalingexchangesg. Thisfixesanactualmarkedgeneratorwithoutclaimingcompatibilitywithanunprovidedcrystallinemarking.','Endgeom_upper_bound':50,'upper_bound_proof':'π5 has twoeigenvaluesα,barαeachmultiplicity5 onT_l. Everygeometricendomorphismisdefinedoversomefinitefield, so commuteswitha powerofπ5. No suchpoweridentifiestheeigenvalues because3adicvaluationsare1vs4. Itscentralizerhasdimension25+25=50. Theactualgeneratedcyclicdivisionalgebrahasdimension50, so equality.','point_count_F243':int(N),'root_ratio_not_torsion':'valuation difference3ataprimeabove3','absolute_simplicity':'Anyabeliansubvarietyslopedimensionsmustbemultiples5, so anonzero properdimension<5 cannotoccur; retainedNewton1/5,4/5.'}
(P/'CM11-actual-orientation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualJacobi',jac,'matchesplus',jac==alpha,'count',N)
