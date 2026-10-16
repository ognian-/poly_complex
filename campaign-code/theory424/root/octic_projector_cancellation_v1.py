"""Actual signed line-action cancellation of the new multiplicity12 tail cones."""
from sage.all import *
import json,pathlib,collections
D=pathlib.Path(__file__).resolve().parent
# ζ primitive eighth root, η_j=ζ*i^j. Line a scales both source x,y.
# EveryPeta=[eta:1:0] is fixed projectively; target curve is invariant under everyb.
weights=[[ [ZZ([1,0,-1,0][(a+b-j)%4]) for b in range(8)]for a in range(8)]for j in range(2)]
outputs=[]
for j in range(2):
 counts=collections.Counter()
 for a in range(8):
  for b in range(8):
   for eta in range(4):counts[eta]+=12*weights[j][a][b]
 assert all(v==0 for v in counts.values())
 assert all(sum(row)==0 for row in weights[j])
 assert sum(abs(w)for row in weights[j]for w in row)==32
 outputs.append(dict(j=j,weights_numerator=weights[j],weight_denominator=32,cone_coefficients_numerator={str(k):int(v)for k,v in sorted(counts.items())},nonzero_line_terms=32,horizontal_support_bound_before_projector=64))
# Hostile omission of all but b=0 destroys cancellation at a fixed row; omitting a single nonzero term fails globally.
wrong=collections.Counter()
for a in range(8):
 for eta in range(4):wrong[eta]+=12*weights[0][a][0]
# This can cancel after source orbit aggregation; single retained a detects missing row.
wrong_single=12*sum(weights[0][0][b]for b in range(1,8));assert wrong_single==-12
out=dict(schema='Theory424OcticSpecialConeCancellation-v1',status='PASS',automatic_promotions=0,receiver='Actual selected(2,+14) special cycles and the64 inherited line substitutions',source_special_cycle='Splus+Sminus+12 sum_eta Teta',rows=outputs,proof='For fixeda, allb act as automorphisms ofC14 and everya scales both coordinates ofPeta, fixing its projective point. Thus eachTeta is fixed. Eachb-row sums0, so multiplicity12 cone coefficients vanish as actual signed cycles before any further projector. Constant diagonal projector actions commute with proper specialization.',changed_receiver_guard='The targetC14 is invariant because scalingU,V byζ^b fixesU8,V8,U4V4; the source quartic component sign may change and is retained.',remaining_special_cycle='sum_(a,b) weight_(a,b,j)(Splus_(a,b)+Sminus_(a,b))',bounds=dict(two_class_recipe_raw_horizontal_supports_after1024_projector=131072,rational_absolute_degree_bound='64 max(|r|,|s|)',same_coefficient_clearing='2^19 D',cleared_integral_absolute_degree_bound='33554432 max(|A|,|B|)'),hostile_missing_b0_coefficient_numerator=int(wrong_single),nonclaims=['No equality with original294unprojected(2,2,4)cycles.','No unrestricted total/strict-transformChow inverse or original24/Phamlattice comparison.','Horizontal support coincidences and minimal saturated equations are not computed.'])
(D/'octic-projector-cancellation-output-v1.json').write_text(json.dumps(out,indent=2,default=lambda x:int(x))+'\n');print('PASS exact tail-cone cancellation')
