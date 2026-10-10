from pathlib import Path
from fractions import Fraction as Q
import sys,json,random
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'apoly'))
import theory348_integral as C,theory349_integral as P
from sage.all import Matrix,QQ
axes=C.AXIS_SETS[2];cycles=[C.coordinate_inclusion(2,{I:1},C.RETAINED)for I in axes]
ks=[{C.cell_address(v,I):Q(1,9)for v in C.VERTICES}for I in axes]
js=[{C.cell_address(v,I):1 for v in C.VERTICES if all(v[i]==0 for i in I)}for I in axes]
assert all(not P.arithmetic_delta(2,j)for j in js)
T=Matrix(QQ,6,486,lambda i,j:cycles[i].get(j,0));K=Matrix(QQ,486,6,lambda i,j:ks[j].get(i,0));J=Matrix(QQ,486,6,lambda i,j:js[j].get(i,0));assert T*K==T*J==Matrix.identity(QQ,6)
b2=C.boundary_columns(2,C.RETAINED);b3=C.boundary_columns(3,C.RETAINED)
D1=Matrix(QQ,486,324,lambda i,j:b2[i].get(j,0));D2=Matrix(QQ,324,486,lambda i,j:b3[i].get(j,0));assert D2*D1==0 and D2*K==0 and T*D1==0
assert D1.rank()==240 and D2.rank()==240 and D1.augment(K).rank()==246
rows=[]
def enc(c):return[[a,str(v)]for a,v in sorted(c.items())if v]
for seed in[37221,37222,37223]:
 rng=random.Random(seed);fprime={i:rng.randrange(-4,5)for i in range(486)};fprime={a:v for a,v in fprime.items()if v};psi={i:Q(rng.randrange(-20,21),37)for i in range(324)};psi={a:v for a,v in psi.items()if v}
 phases=[Q(7,2),Q(-13,2),Q(19,7),Q(-31,11),Q(17,13),Q(-23,17)]
 z=C.add(*[(k,p)for k,p in zip(ks,phases)],(P.arithmetic_delta(1,psi),1));f=C.add((fprime,1),(z,1));assert P.arithmetic_delta(2,f)==P.arithmetic_delta(2,fprime)and P.arithmetic_delta(2,f)
 nearest=[p.numerator//p.denominator if p-p.numerator//p.denominator<Q(1,2)else p.numerator//p.denominator+1 for p in phases]
 g=C.add(*[(k,p-n)for k,p,n in zip(ks,phases,nearest)]);integralcoho=C.add(*[(j,n)for j,n in zip(js,nearest)]);w=C.add((z,1),(g,-1),(integralcoho,-1))
 primitive=P.arithmetic_dual_contraction(2,w);assert P.arithmetic_delta(1,primitive)==w
 bounded={a:P.centered(-v)for a,v in primitive.items()if P.centered(-v)};assert C.inf_norm(bounded)<=Q(1,2)
 corrected=C.add((f,1),(g,-1),(P.arithmetic_delta(1,bounded),1));assert all(Q(v).denominator==1 for v in corrected.values())and P.arithmetic_delta(2,corrected)==P.arithmetic_delta(2,f)
 error=C.inf_norm(C.add((corrected,1),(f,-1)));normg=C.inf_norm(g);assert normg==max(abs(P.centered(p))for p in phases)/9 and error<=normg+2<=Q(37,18)
 rows.append(dict(seed=seed,supplied_integral_filling=enc(fprime),input_f=enc(f),nonzero_integral_coboundary=enc(P.arithmetic_delta(2,f)),phases=[str(p)for p in phases],retained_nearest_integers=nearest,bounded_cohomology_lift=enc(g),full_C1_primitive=enc(primitive),half_unit_representatives=enc(bounded),actual_integral_corrected_filling=enc(corrected),same_coboundary=True,error=str(error),instance_source_bound=str(normg+2),operator_norm_boundary2=4,global_source_bound='37/18'))
out=dict(schema='Theory372EntireNativeDegree2CohomologyIntegralCorrection-v1',status='PASS',automatic_promotions=0,actual_receiver='RetainednativeC1^324,C2^486,C3^324; sixclosed9cellcoordinate2tori; nativeC4absent',matrix_checks=dict(rank_delta1=240,rank_delta2=240,kernel_delta2=246,delta1_plus6harmonics_rank=246,T2K2_andT2J2_identity=True,T2delta1_zero=True,delta2delta1_anddelta2K2_zero=True),whole_cohomology_lifting_volume='For thismarkednativecomplex andeveryreal-subfieldF, L2^F=1/18: anyclosedcochainclass has sixphases, nearestinteger harmonicresidualnormmaxdist(s,Z)/9≤1/18; a half-integerphase pairswith a9cellcloseddualand forces≥1/18.',actual_integral_section='J_I=1 onI-typecellswhose coordinatesinI are0, independentofcomplementcoordinates;9actualentries. delta2J_I=0 andcoordinateperiods=identity.',source_integral_filling_theorem='For ANY actualF-valued2cochainf with a SUPPLIED integral2cochainfprime satisfyingdelta2f=delta2fprime, constructg viaresidualphaseharmonics,p withdelta1p=f−fprime−g−J,halfunit representativeh=centred(-p),then ftilde=f−g+delta1h is integral, hasexactlythesamecoboundary,and||ftilde−f||infinity≤2+1/18=37/18. This is anactualnative finite degree2 adapter for2610.02987 prop:intcohfill.',coefficient_domain='FsubfieldR forwritten theorem; threeactualdense rational f withnonzerointegralcoboundary checked',guard='Suppliedintegralpreimage isessential; integer-valuednessalone remainsinsufficient. L2=1/18 sharp; correctionerror37/18 is a sourcebound,not claimed sharp.',rows=rows,old_source_action_local_component_fulfilled=True,broader_integral_resolution_higher_original_PDE_adapters=False,full_parent_closed=False)
(O/'native-degree2-integral-filling-receipt-v1.json').open('x').write(json.dumps(out,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status='PASS',L2='1/18',bound='37/18',instances=3)))
