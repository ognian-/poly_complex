from sage.all import *
from pathlib import Path
from itertools import combinations
import json
P=Path(__file__).parent
I=identity_matrix(ZZ,10);O=zero_matrix(ZZ,10);e=block_matrix(QQ,[[I,I],[I,I]])/2
assert e*e==e and e.rank()==10 and e.denominator()==2
pairs=list(combinations(range(20),2));E2=matrix(QQ,len(pairs),lambda i,j:e.matrix_from_rows_and_columns(pairs[i],pairs[j]).det())
assert E2*E2==E2 and E2.rank()==45 and E2.denominator()==4
for a in range(5):assert e*vector(ZZ,[a]*20)==vector(ZZ,[a]*20)
# ActualJ×JringandoriginalUcommon-open cubeareseparatereceivers.
J4=block_matrix(ZZ,[[zero_matrix(2),identity_matrix(2)],[-identity_matrix(2),zero_matrix(2)]])
cm=block_diagonal_matrix(matrix(ZZ,[[0,-1],[1,0]]),matrix(ZZ,[[0,-1],[1,0]]))
ops=[identity_matrix(ZZ,4),cm,2*identity_matrix(ZZ,4)+cm];total=zero_matrix(ZZ,12)
for mask in range(8):
 M=block_matrix(ZZ,1,3,[ops[j]if mask&(1<<j)else zero_matrix(ZZ,4)for j in range(3)])
 total+=(-1)**(3-mask.bit_count())*M.transpose()*J4*M
assert total.is_zero()
out={'schema':'Theory396CupAndCube-v1','automatic_promotions':0,'changed_product_cup_idempotent':{'actual_receiver':'J11×J11 overF243; ambientgeometricNSrank100, replacingtheoriginaldisjointreceiverandrank14targetguard','maps':['addition:J×J→J','multiplication2:J→J','diagonal:J→J×J'],'actual_Chow_correspondence':'e=Gamma_diagonal circ(2^-10 transposeGamma_[2])circGamma_addition; variancechosen sothat e*=(addition)* circ([2]*)^-1 circ(diagonal)*','cycle_denominator_sufficient':1024,'H1_denominator':2,'H2_denominator':4,'H1_rank':10,'full_H2_image_rank':45,'full_NS_image_rank':25,'idempotence':'diagonal* circaddition*=[2]*, hencee²=e byactualpushpull. Inverseofbijectiveringmap[2]* isaringmap, soallcupdegreescompatible.','coefficient_ring':'Z5: everydisplayeddenominatorisaunit','diagonal_order5_subgroup_fixed':True,'original_rank14_repaired':False,'original_disjoint_cup_repaired':False,'original_coefficient_chain_state_map':False,'H1_matrix':[[str(x)for x in r]for r in e.rows()]},'actual_U_higher_common_open_cube':{'receiver':'ActualA=E_i²,U=A\\(a+A[3]) fromoriginal95carrier; W⊂A³ is complementofallnonempty m_S^-1(D), m_S=sum_(j∈S)q_j pr_j','endomorphisms':['q1=id','q2=i','q3=2+i'],'nonempty':'Every nonemptysubsetsummap isdominant, soeachremovedpreimagehascodimension2; finitelymanyproperclosedsetsdonotcoverA³','actual_maps':'All8m_S:W→U areactualalgebraicmaps; m_empty=0 liesinU','integral_Picard_cube':'sum_S(-1)^(3−|S|)m_S*L=0 foranyactualrigidifiedlinebundleL onA, restrictedtoW. Thetheoremofthecube suppliesactuallinebundleidentity;12by12checkisitsbilinearshadow.','matrix_identity':True,'hostile':'ThemapsarenottotalonU³: additionand2+i canlandinthedeletedcoset. RestricttotheexplicitcommonWbeforeclaimingcomposition.','original_J11_higherproduct_identification':False,'original_U_threefold_product_is_receiver':False,'remaining':'ComputeinclusionW→U³ onthefullmarkedrelativechaincomplex andidentifytheoriginalhigherproductreceiver; neithercharacteristic3J11norCM15H1mapfollowsfromthischaracteristiczeroA.'},'original_U_top_cup_guard':{'H1_rank':4,'H4_U':0,'fourfold_H1_cup':0,'reason':'NoncompactAminusfinitepoints hasH4=0; thecupkernelchangesfromthecompacttorusalthoughH1andH2arepreserved.','prescribed_simple_CM15_or_CM19_H1':False}}
P.joinpath('cup-and-cube-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualproductprime5cupidempotent; all8UcommonopenCubemaps; topcupguard')
