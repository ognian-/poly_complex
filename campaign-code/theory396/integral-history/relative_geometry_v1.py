from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations
import sys,json
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).parent
# Actual relative chain connecting map of (T4,X), with every oriented cube retained.
cols=[C.boundary(4,{v:1},C.COMPLETED)for v in range(81)];summ=C.add(*[(x,1)for x in cols]);assert not summ
labels=C.top_labels();dual=C.top_dual();basis=C.top_basis();connecting=[[C.evaluate(dual[l],z)for z in cols]for l in labels]
for i,l in enumerate(labels):
 if l[0]=='boundary':assert connecting[i]==[int(v==l[1])-int(v==C.DEFAULT_ROOT)for v in range(81)]
 else:assert connecting[i]==[0]*81
pairing=[[C.evaluate(dual[l],basis[k])for k in labels]for l in labels];assert pairing==[[int(i==j)for j in range(84)]for i in range(84)]
# Cellwise radial map around exact centers c_v=v+(1/2,...,1/2), in side1cubes.
def retract(v,x):
 c=tuple(Q(a)+Q(1,2)for a in v);delta=tuple(a-b for a,b in zip(x,c));r=max(map(abs,delta))
 if not r:raise ValueError('puncture center excluded')
 return tuple(a+d/(2*r)for a,d in zip(c,delta))
checks=[]
for v in C.VERTICES:
 c=tuple(Q(a)+Q(1,2)for a in v)
 for direction in product([-1,0,1],repeat=4):
  if not any(direction):continue
  x=tuple(a+Q(d,7)for a,d in zip(c,direction));q=retract(v,x);assert max(abs(a-b)for a,b in zip(q,c))==Q(1,2);assert retract(v,q)==q
  for t in[Q(0),Q(1,3),Q(1)]:
   h=tuple((1-t)*a+t*b for a,b in zip(x,q));assert h!=c and retract(v,h)==q
 checks.append(v)
# Shared faces use identity, making all boundary and torus seams agree.
for v in C.VERTICES:
 for axis in range(4):
  x=[Q(a)+Q(1,3)for a in v];x[axis]=v[axis]+1;assert retract(v,x)==tuple(x)
  vn=list(v);vn[axis]+=1;assert retract(vn,x)==tuple(x)
# Geometric sphere marks: oriented boundary of a tiny4cube radial-maps to literal B_v degree+1.
# Full cup ring through degree3 is the inherited torus exterior algebra; residue classes have nopositive-degreeproduct inthis3type.
cup_rows=[]
for i,j,k in combinations(range(4),3):
 z=C.coordinate_inclusion(3,{(i,j,k):1});periods=[C.evaluate(dual[l],z)for l in labels];assert periods[labels.index(('torus',(i,j,k)))]==1;cup_rows.append(dict(axes=[i,j,k],periods=periods))
# A same-open ordinaryMassey obstruction: independentdegree1classes have nonzero wedgeinH2.
# If a cup b=b cup c=0 overQ then nonzerob forcesa,c proportionaltob; in formalambienttorus chooseclosedconstantforms=>zero defining system.
out=dict(schema='Theory396OriginalGraded95PuncturedTorus-v1',tests=[2,3,7,37,39,46,55],actual_source='Literal periodic3 four-torus three-skeleton X with81vertices324edges486squares324cubes',actual_geometric_carrier='M=(R/3Z)^4 minus the81 points v+(1/2,1/2,1/2,1/2), one ineach original4cube',construction='For x in cubev minuscenterc, r(x)=c+(x-c)/(2||x-c||infinity). H_t=(1-t)x+t r(x). Itfixeseveryboundarypoint,gluesacrossallsidesincludingperiodicseams,andnevermeetsthecenter. Thus M stronglydeformationretractsontoX withtheliteralcellinclusion.',smoothness_guard='M is a smooth noncompact4manifold. The explicit radial map iscontinuousPLpiecewise-rational, notgloballysmoothalongequal-maximumrays; thehomotopyequivalenceandintegralperiods donotrequireaC1retraction. An originalanalytic/CDF chart or affine/logMHS map stillneedsits ownproducer.',graded_ranks=[1,4,6,84],relative_sequence='0 -> H4(T4)=Z --diagonal--> H4(T4,X)=Z81 --boundary--> H3(X)=Z84 -> H3(T4)=Z4 ->0',connecting_matrix=connecting,integral84pairing=pairing,all81puncture_sphere_cycles=cols,torus_triple_cup_columns=cup_rows,exact_radial_direction_checks=81*80,all_shared_face_checks=81*4,orientation='Increasing-axis4orientation induces theliteralboundary signs on each puncturesphere. The 81orientedpuncturespheres sumto0; dropping thisrelation wouldinventan85thH3class.',actual_Work2_map='Everyoriginal85period rowis evaluated on theunchangedoriginal324cochain; the geometricadapter isidentityonX. This transports85marks with alllinear relations, withoutclaiming85independentclasses.',secondary_result='The80extraH3directions arise from the actualrelative connectingmorphism, not ordinarytriplesofH1. OverQ, H1=Q4 andwedge2H1->H2 isisomorphism. A definedtripleMasseyofdegree1classes withnonzeromiddleclass haslinearlydependentadjacentpairs andcontains0 via constantambientforms. A nonzeroHeisenberg-type<x,x,y> cannotbe produced withindependentx,y onthisoriginalcarrier.',nonabelian_guard='This geometriccarrierhaspi1Z4, so thepreviousallmaps-toHeisenbergH3obstructionremains. Its84periods arepreservedonitself, not bya prohibitednilmanifoldmap.',Conduche_guard='The deformationretractionisinjectiveonX andretainsallfourpi1axes andall84H3marks, butaone-vertexpathquotientstillcollapsesidentitiesandcannotbe inferreduniquelyfactorizing. Use actualpathliftingdata separately.',automatic_promotions=0)
(D/'original-graded95-relative-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('originalgraded95 carrier, all81residues, identity84pairing,6480radialrays')
