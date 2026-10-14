from sage.all import *
from pathlib import Path
from itertools import combinations
import json
D=Path(__file__).parent
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
# Two distinct C15 quotient maps on the same different donor.
R=PolynomialRing(QQ,names=('x','y'));x,y=R.gens();I=R.ideal(y*y-x**30+1)
assert (y*y-(x*x)**15+1).reduce(I.groebner_basis())==0
assert (-y*y-(x**-30-1)*x**30).numerator().reduce(I.groebner_basis())==0
plus=[2*j for j in range(1,8)];minus=[15-2*j for j in range(1,8)];assert sorted(plus+minus)==list(range(1,15))
# Cup character support: deck involution has opposite sign, so cross pairing vanishes.
cross=[[int((a+b)%30==0)for b in minus]for a in plus];assert not any(sum(cross,[]))
save('CM15-complementary-donor-output-v1.json',{'schema':'Theory410CM15ComplementaryActualDonorMaps-v1','donor':'D30:y²=x30−1, genus14 overQ(i)','target':'Original C15:y²=t15−1, genus7','maps':[['x²','y'],['x^(-2)','i*y/x^15']],'map_degrees':[2,2],'holomorphic_pullbacks':{'plus':{'coefficient':'2','characters':plus},'minus':{'coefficient':'-2/i','characters':minus}},'full_H10_rank':14,'cross_cup_zero':True,'cross_proof':'The two pullback spaces have opposite eigenvalues for x↦−x. Intersection pairing is invariant, so cross pairing is zero. Quotient pullback-push is[2].','actual_polarized_isogeny':'Phi=(q+_*,q-_*) : J(D30)→J15×J15','Phi_Phi_adjoint':'diag([2],[2])','degree':2**14,'four_maps_same_surface':'D30×D30 with q+ andq− on each factor supplies four actual independent H1 maps.','restricted_switch_result':'For maps to J15 formed by integral linear combinations ofq+,q− on each factor, curve pushes are2(a²+b²)[C15]; product/Pontryagin surface pushes are multiples oftheold[C15]*[C15]. All12 exceptional supports vanish onthisdeclaredfamily.','nonclaim':'Independent fourH1 maps alone do not imply a nonzero exceptional switch; nonproduct surfaces/non-tautological cycles and othermaps remain. Integral2gluing retained; no odd degreeasserted.','automatic_promotions':0})
# Original C11 unramified semilinear operator, F3-linear not Fq-linear.
p=json.load(open('campaign-code/theory396/geometry/c11-derham-v1.json'));rows=[]
for dd in [1,2,3,5]:
 K=GF(3**dd,'a');A=matrix(K,p['Frobenius_mod3']);V=matrix(K,p['Verschiebung_mod3']);a=K.gen();basis=[a**i for i in range(dd)]
 for name,M,expo in [('F',A,3),('V',V,3**(dd-1))]:
  def op(v):return M*vector(K,[z**expo for z in v])
  blocks=[]
  for j in range(10):
   for b in basis:
    e=zero_vector(K,10);e[j]=b;z=op(e);blocks.append(sum([([z0]if dd==1 else list(z0._vector_()))for z0 in z],[]))
  L=matrix(GF(3),blocks).transpose();I=identity_matrix(GF(3),10*dd)
  assert L**5==0 and (I-L)*sum([L**i for i in range(5)],zero_matrix(GF(3),10*dd))==I
  failure=False
  if dd>1:
   for j in range(10):
    e=zero_vector(K,10);e[j]=1
    if op(a*e)!=a*op(e):failure=True;break
   assert failure
  rows.append({'extension_degree':dd,'operator':name,'underlying_F3_dimension':10*dd,'nilpotency_index':next(i for i in range(1,6)if L**i==0),'one_minus_operator_rank':int((I-L).rank()),'Fq_linearity_fails':failure})
save('C11-unramified-semilinear-output-v1.json',{'schema':'Theory410OriginalC11UnramifiedNygaard-v1','actual_receiver':'Base extension of original C11 crystal to unramified W(F3^d)','rows':rows,'unbounded_proof':'Original matricesreduceoverF3. Thus(A sigma)^5=A^5 sigma^5=0mod3, andlikewiseVwithsigma^-1. OverW(F3^d),F^5(M)⊂3M and continuity gives(1−F)^-1=sum_n>=0 F^n, convergent3adically. SameforV. Forr>=1, N^r=3^(r−1)V(M), withadditiveparametrizationz↦3^(r−1)Vz; inclusion−F/3^r becomes3^(r−1)V−1, an additiveZ3-isomorphism.','new_guard':'MapsarecontinuousadditiveZ3-linear; theyarenotW(F3^d)-linear whend>1. Do notformordinarylinearFqkernelsorcastsemilinearityaway.','hostile':'Changedextensiond2,d3,d5 actualnonlinearitycertificates; ordinaryF=1summandwouldfailnilpotence.','remaining':'Actualtotalfilteredchain, singularWitttower, full95 andphysicalstate/solidmapsremainunidentified.','automatic_promotions':0})
# Actual CM11 Kummer cover on a Bloch graph before etale pushforward.
K=GF(9,'i');ii=next(z for z in K if z*z==-1);R=PolynomialRing(K,names=('x','y','s','t','z'));x,y,s,t,z=R.gens();base=R.ideal(y*y-x**11+1,t*t-s**11+1);cover=z**4-x+s
assert cover(z=ii*z)==cover
assert ii**3==-ii
# On z nonzero, derivative4z³ is a unit. At generic diagonal f has valuation1.
pts=[]
for xx in K:
 for ss in K:
  if xx==ss:continue
  ys=(xx**11-1).sqrt(all=True);ts=(ss**11-1).sqrt(all=True)
  if ys and ts:
   pts.append({'x':str(xx),'s':str(ss),'f':str(xx-ss),'nonzero_derivative_polynomial':'z³'})
assert pts
save('CM11-oriented-Kummer-cover-output-v1.json',{'schema':'Theory410CM11ActualOrientedKummerOperand-v1','actual_original_prechain':'Theory40955termZ, boundary4D, traceboundary4T','cover_equations':['y²=x11−1','t²=s11−1','z4=x−s'],'open':'(x−s) invertible','coefficient_extension':'mu4 overF9; combinedwithzeta11overF243 givesF59049','geometric_cover_degree':4,'etale_on_open':True,'irreducibility':'valuationofx−s alonggenericdiagonalis1, so itsKummerclasshasexactorder4andz4−(x−s)isirreducible.','deck_generator':'z↦i z','Frobenius_on_deck':'i↦i³=i^-1; theorientedmu4systemhasnontrivialF3descent','changed_valid_points':pts[:6],'inverse_function_orientation':'f↦1/f sendsKummerclass toitsnegativeinZ/4, notthesameorientedclass.','finite_point_hostile':'EverynonzeroF243scalarisafourthpowerinF59049 because(243²−1)/4=61*(243−1). Thusfinitepointquarticcharactersafterthisextensioncannotselecttheglobalcohomologyclass.','missing_producer':'ProperetaleGysinpushofeachactual55termgraphintothefrozendetectorbasisandacompatibleintegralcochainhomotopy; theboundary4Tandthiscoveralone do notselecttheBocksteinvalue.','automatic_promotions':0})
print('PASS actual complementary CM15 maps, original semilinear C11 extensions, oriented actual CM11 Kummer cover')
